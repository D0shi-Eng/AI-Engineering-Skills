"""تقييم دقة تفعيل المهارات: هل يختار الموجّه المهارة الصحيحة لطلب المستخدم؟

الواجهات الخلفية:
  lexical    بلا شبكة وبلا GPU: ترتيب BM25 على name + description (مقياس تمايز الأوصاف).
  openai     أي خادم متوافق مع OpenAI (مثل llama-server المحلي) عبر --base-url.
  anthropic  واجهة Claude الرسمية؛ يتطلب ANTHROPIC_API_KEY في البيئة.
  claude-cli أداة claude المثبتة محلياً (claude -p)؛ تستهلك من اشتراكك.

مثال:
  python tools/eval/run_trigger_eval.py --backend lexical
  python tools/eval/run_trigger_eval.py --backend anthropic --model claude-haiku-5-5 --limit 30
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import os
import random
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CASES = Path(__file__).with_name("trigger_cases.tsv")
RESULTS = Path(__file__).with_name("results")
STOP = set("a an the and or of to for in on with by is are be it this that my our we i you your how what which "
           "do does use using when from into as at me can should will make get not don't".split())


def load_skills() -> list[dict]:
    manifest = json.loads((ROOT / "SKILLS-MANIFEST.json").read_text(encoding="utf-8"))
    return [{"name": s["name"], "description": s["description"], "category": s["category"]} for s in manifest["skills"]]


def load_cases(path: Path) -> list[tuple[str, str]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            expected, prompt = line.split("\t", 1)
            rows.append((expected, prompt))
    return rows


def tokens(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9][a-z0-9+#.]*", text.lower().replace("-", " ")) if t not in STOP]


class BM25:
    """مرتّب BM25 بسيط بلا اعتماديات خارجية."""

    def __init__(self, docs: list[list[str]], k1: float = 1.4, b: float = 0.75):
        self.docs, self.k1, self.b = docs, k1, b
        self.avg = sum(map(len, docs)) / len(docs)
        df = collections.Counter(t for d in docs for t in set(d))
        self.idf = {t: math.log(1 + (len(docs) - n + 0.5) / (n + 0.5)) for t, n in df.items()}
        self.tf = [collections.Counter(d) for d in docs]

    def scores(self, query: list[str]) -> list[float]:
        out = []
        for tf, d in zip(self.tf, self.docs):
            s = 0.0
            for t in query:
                if t in tf:
                    s += self.idf[t] * tf[t] * (self.k1 + 1) / (tf[t] + self.k1 * (1 - self.b + self.b * len(d) / self.avg))
            out.append(s)
        return out


def router_prompt(skills: list[dict]) -> str:
    listing = "\n".join(f"- {s['name']}: {s['description']}" for s in skills)
    return ("You route user requests to Agent Skills. Below are the available skills.\n"
            f"{listing}\n\nReply with exactly one skill name from the list that best fits the request, "
            "or 'none' if no skill is relevant. Output only the name.")


def ask_llm(backend: str, model: str, base_url: str, system: str, prompt: str) -> str:
    if backend == "claude-cli":
        # يمرّر الطلب عبر stdin لتجاوز حد طول سطر الأوامر في Windows
        import shutil
        import subprocess
        exe = shutil.which("claude") or "claude"
        full = system + "\n\nRequest: " + prompt
        out = subprocess.run([exe, "-p", "--model", model or "haiku"], input=full, capture_output=True,
                             text=True, encoding="utf-8", timeout=300)
        return out.stdout.strip() or "ERROR"
    if backend == "anthropic":
        body = {"model": model, "max_tokens": 20,
                "system": [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
                "messages": [{"role": "user", "content": prompt}]}
        req = urllib.request.Request("https://api.anthropic.com/v1/messages", json.dumps(body).encode(),
                                     {"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01",
                                      "content-type": "application/json"})
        data = json.load(urllib.request.urlopen(req, timeout=120))
        return data["content"][0]["text"].strip()
    body = {"model": model, "temperature": 0, "max_tokens": 20,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}]}
    req = urllib.request.Request(base_url.rstrip("/") + "/v1/chat/completions", json.dumps(body).encode(),
                                 {"content-type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=300))["choices"][0]["message"]["content"].strip()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", choices=["lexical", "openai", "anthropic", "claude-cli"], default="lexical")
    ap.add_argument("--model", default="")
    ap.add_argument("--base-url", default="http://127.0.0.1:8080")
    ap.add_argument("--cases", default="trigger_cases.tsv", help="ملف الحالات داخل tools/eval")
    ap.add_argument("--limit", type=int, default=0, help="عيّنة عشوائية ثابتة البذرة لتقليل التكلفة")
    args = ap.parse_args()

    skills, cases = load_skills(), load_cases(CASES.with_name(args.cases))
    names = [s["name"] for s in skills]
    if args.limit:
        cases = random.Random(7).sample(cases, args.limit)
    ranker = BM25([tokens(s["name"] + " " + s["description"]) for s in skills])
    system = router_prompt(skills)
    rows, started = [], time.time()
    for expected, prompt in cases:
        if args.backend == "lexical":
            sc = ranker.scores(tokens(prompt))
            ranked = sorted(range(len(names)), key=lambda i: -sc[i])
            top = [names[i] for i in ranked[:3]]
            rows.append({"expected": expected, "prompt": prompt, "top3": top, "topScore": round(sc[ranked[0]], 3)})
        else:
            answer = ask_llm(args.backend, args.model, args.base_url, system, prompt).split()[0].strip("`.'\"")
            rows.append({"expected": expected, "prompt": prompt, "top3": [answer]})

    pos = [r for r in rows if r["expected"] != "none"]
    neg = [r for r in rows if r["expected"] == "none"]
    top1 = sum(r["top3"][0] == r["expected"] for r in pos)
    top3 = sum(r["expected"] in r["top3"] for r in pos)
    confusions = collections.Counter((r["expected"], r["top3"][0]) for r in pos if r["top3"][0] != r["expected"])
    per_cat = collections.defaultdict(lambda: [0, 0])
    cat = {s["name"]: s["category"] for s in skills}
    for r in pos:
        per_cat[cat[r["expected"]]][1] += 1
        per_cat[cat[r["expected"]]][0] += r["top3"][0] == r["expected"]
    summary = {"caseSet": args.cases, "backend": args.backend, "model": args.model or None, "cases": len(rows), "positives": len(pos),
               "top1": round(top1 / len(pos), 4) if pos else None,
               "top3": round(top3 / len(pos), 4) if pos and args.backend == "lexical" else None,
               "seconds": round(time.time() - started, 1),
               "perCategoryTop1": {k: round(a / b, 3) for k, (a, b) in sorted(per_cat.items())}}
    if args.backend == "lexical":
        posmed = sorted(r["topScore"] for r in pos)[len(pos) // 2]
        summary["negativesTopScoreMax"] = max((r["topScore"] for r in neg), default=None)
        summary["positivesTopScoreMedian"] = posmed
    else:
        summary["noneCorrect"] = sum(r["top3"][0] == "none" for r in neg)
        summary["invalidNames"] = sum(r["top3"][0] not in names and r["top3"][0] != "none" for r in rows)
    RESULTS.mkdir(exist_ok=True)
    tag = Path(args.cases).stem + "-" + args.backend + (f"-{args.model}" if args.model else "")
    (RESULTS / f"{tag}.json").write_text(json.dumps({"summary": summary, "misses": [
        r for r in rows if r["top3"][0] != r["expected"]], "rows": rows}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    print("top confusions:", confusions.most_common(15))


if __name__ == "__main__":
    main()
