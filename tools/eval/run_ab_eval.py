"""مقارنة أ/ب للمهارات المكتوبة يدويًا: المهمة نفسها بلا المهارة ثم معها، بعدة تكرارات وعدة نماذج.

يستعمل العزل والحكم نفسيهما من run_quality_eval.py. المهام في ab_tasks.json، وسيناريوهاتها مختلفة عن أمثلة المهارات.

  python tools/eval/run_ab_eval.py --models haiku,sonnet --reps 3
"""
from __future__ import annotations

import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run_quality_eval import BASE_SYSTEM, claude, judge_rubric, skill_body

HERE = Path(__file__).parent


def run(job: tuple[dict, str, str, int]) -> dict:
    task, model, arm, rep = job
    system = BASE_SYSTEM
    if arm == "skill":
        system += f"\n\nFollow this skill where it applies:\n\n{skill_body(task['skill'])}"
    answer = claude(task["task"], model, system)
    return {"skill": task["skill"], "model": model, "arm": arm, "rep": rep,
            "scores": judge_rubric(task, answer, "sonnet"), "answer": answer}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default="haiku,sonnet")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--skills", default="", help="أسماء مفصولة بفواصل؛ الافتراضي كل المهام")
    args = ap.parse_args()
    tasks = json.loads((HERE / "ab_tasks.json").read_text(encoding="utf-8"))
    chosen = set(filter(None, args.skills.split(",")))
    jobs = [(t, m, arm, r) for t in tasks if not chosen or t["skill"] in chosen
            for m in args.models.split(",") for arm in ("base", "skill") for r in range(args.reps)]
    with ThreadPoolExecutor(6) as pool:
        rows = list(pool.map(run, jobs))
    (HERE / "results" / "ab-eval.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for arm in ("base", "skill"):
        flat = [s for r in rows if r["arm"] == arm for s in r["scores"]]
        print(f"{arm}: {sum(flat)}/{len(flat)}")


if __name__ == "__main__":
    main()
