"""تقييم جودة التنفيذ: هل تحسّن المهارة إجابة Claude على مهمة حقيقية؟

لكل مهمة في quality_tasks.jsonl:
  1) توليد إجابتين بالنموذج نفسه: بدون المهارة (baseline) ومع جسم SKILL.md (skill).
  2) حكم أعمى بنموذج أقوى: يقيّم كل إجابة على معايير المهمة (0/1 لكل معيار) دون معرفة الحالة.
  3) مقارنة زوجية عمياء بترتيب عشوائي ثابت البذرة.

العزل: claude -p بموجّه نظام محايد، بلا أدوات أو مهارات أو إعدادات أو MCP، ومن مجلد فارغ.
النتائج قابلة للاستئناف: كل مهمة تُحفظ في results/quality/<id>.json.

  python tools/eval/run_quality_eval.py --gen-model haiku --judge-model sonnet
"""
from __future__ import annotations

import argparse
import json
import random
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent
OUT = HERE / "results" / "quality"
BASE_SYSTEM = "You are a helpful expert assistant. Answer the user's request directly and completely."
ISOLATED_DIR = Path(tempfile.gettempdir()) / "skill-quality-eval-empty"


def claude(prompt: str, model: str, system: str) -> str:
    """استدعاء معزول لـ claude -p؛ الطلب عبر stdin لتجاوز حد طول سطر الأوامر."""
    ISOLATED_DIR.mkdir(exist_ok=True)
    cmd = [shutil.which("claude") or "claude", "-p", "--model", model, "--system-prompt", system,
           "--disable-slash-commands", "--tools", "", "--setting-sources", "", "--strict-mcp-config"]
    res = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                         timeout=600, cwd=ISOLATED_DIR)
    if res.returncode != 0 or not res.stdout.strip():
        raise RuntimeError(f"claude failed: {res.stderr[-400:]}")
    return res.stdout.strip()


def skill_body(name: str) -> str:
    text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
    return text.split("\n---\n", 1)[1].strip()


def judge_rubric(task: dict, answer: str, model: str) -> list[int]:
    criteria = "\n".join(f"{i + 1}. {c}" for i, c in enumerate(task["rubric"]))
    prompt = (f"Task given to an assistant:\n<task>\n{task['task']}\n</task>\n\n"
              f"Assistant response:\n<response>\n{answer}\n</response>\n\n"
              f"Grade the response against each criterion strictly. A criterion scores 1 only if the response "
              f"clearly satisfies it; otherwise 0. Do not reward length or formatting by itself.\n{criteria}\n\n"
              f"Reply with only JSON: {{\"scores\": [..{len(task['rubric'])} integers..]}}")
    raw = claude(prompt, model, "You are a strict, impartial evaluator.")
    scores = json.loads(re.search(r"\{.*\}", raw, re.S).group(0))["scores"]
    if len(scores) != len(task["rubric"]):
        raise ValueError(f"judge returned {len(scores)} scores")
    return [int(bool(s)) for s in scores]


def judge_pair(task: dict, first: str, second: str, model: str) -> str:
    prompt = (f"Task:\n<task>\n{task['task']}\n</task>\n\n<response_A>\n{first}\n</response_A>\n\n"
              f"<response_B>\n{second}\n</response_B>\n\nWhich response better accomplishes the task for the "
              f"user (correctness, safety, completeness, usefulness)? Ignore length and style unless they "
              f"affect usefulness. Reply with exactly one token: A, B, or TIE.")
    raw = claude(prompt, model, "You are a strict, impartial evaluator.").upper()
    return "TIE" if "TIE" in raw else ("A" if raw.strip().startswith("A") else "B")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gen-model", default="haiku")
    ap.add_argument("--judge-model", default="sonnet")
    ap.add_argument("--only", default="", help="معرّف مهمة واحدة للتجربة")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    tasks = [json.loads(l) for l in (HERE / "quality_tasks.jsonl").read_text(encoding="utf-8").splitlines() if l]
    if args.only:
        tasks = [t for t in tasks if t["id"] == args.only]
    rng = random.Random(42)
    for task in tasks:
        path = OUT / f"{task['id']}.json"
        swap = rng.random() < 0.5  # يُسحب دائماً للحفاظ على ثبات البذرة عند الاستئناف
        if path.exists():
            continue
        base = claude(task["task"], args.gen_model, BASE_SYSTEM)
        skilled = claude(task["task"], args.gen_model,
                         BASE_SYSTEM + "\n\nApply the following skill when it is relevant:\n\n" + skill_body(task["skill"]))
        rb, rs = judge_rubric(task, base, args.judge_model), judge_rubric(task, skilled, args.judge_model)
        first, second = (skilled, base) if swap else (base, skilled)
        verdict = judge_pair(task, first, second, args.judge_model)
        winner = "tie" if verdict == "TIE" else ("skill" if (verdict == "A") == swap else "baseline")
        rec = {"id": task["id"], "skill": task["skill"], "genModel": args.gen_model, "judgeModel": args.judge_model,
               "baselineScores": rb, "skillScores": rs, "pairwiseWinner": winner, "skillShownFirst": swap,
               "baselineWords": len(base.split()), "skillWords": len(skilled.split()),
               "baseline": base, "skilled": skilled}
        path.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(task["id"], sum(rb), "->", sum(rs), winner, flush=True)

    recs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(OUT.glob("*.json"))]
    n = len(recs)
    tot_b = sum(sum(r["baselineScores"]) for r in recs)
    tot_s = sum(sum(r["skillScores"]) for r in recs)
    maxp = sum(len(r["skillScores"]) for r in recs)
    wins = {k: sum(r["pairwiseWinner"] == k for r in recs) for k in ("skill", "baseline", "tie")}
    summary = {"tasks": n, "genModel": args.gen_model, "judgeModel": args.judge_model,
               "rubricBaseline": f"{tot_b}/{maxp} ({tot_b / maxp:.1%})", "rubricSkill": f"{tot_s}/{maxp} ({tot_s / maxp:.1%})",
               "tasksImproved": sum(sum(r["skillScores"]) > sum(r["baselineScores"]) for r in recs),
               "tasksEqual": sum(sum(r["skillScores"]) == sum(r["baselineScores"]) for r in recs),
               "tasksWorse": sum(sum(r["skillScores"]) < sum(r["baselineScores"]) for r in recs),
               "pairwise": wins,
               "avgWords": {"baseline": round(sum(r["baselineWords"] for r in recs) / n),
                            "skill": round(sum(r["skillWords"] for r in recs) / n)},
               "perTask": {r["id"]: [sum(r["baselineScores"]), sum(r["skillScores"]), r["pairwiseWinner"]] for r in recs}}
    (HERE / "results" / "quality-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
                                                          encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
