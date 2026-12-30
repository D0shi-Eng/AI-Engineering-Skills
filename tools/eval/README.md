**English** · [العربية](README.ar.md)

# Skill Evaluation

Two questions are measured:

1. **Trigger accuracy:** when a user writes an ordinary request, does Claude pick the right skill out of 300, or `none` when no skill fits?
2. **Task quality:** does loading the skill actually improve Claude's answer?

## 1) Trigger accuracy

### Files

| File | Content |
|---|---|
| `trigger_cases.tsv` | **Dev set:** one realistic request per skill (300) plus 10 requests that must trigger no skill |
| `heldout_cases.tsv` | **Held-out set:** 60 requests for skills sampled at random (seed 2026), written before any tuning with different phrasing and never used for tuning; the 10 negatives were added |
| `run_trigger_eval.py` | The runner, with no external dependencies |
| `baseline/` | v2.0 results before description tuning |
| `results/` | Current results; each file holds the summary, the misses and every row |

### Backends

```bash
python tools/eval/run_trigger_eval.py --backend lexical --cases heldout_cases.tsv          # BM25, instant, offline
python tools/eval/run_trigger_eval.py --backend claude-cli --model haiku --cases heldout_cases.tsv
python tools/eval/run_trigger_eval.py --backend anthropic --model claude-haiku-5-5 --limit 30  # ANTHROPIC_API_KEY
python tools/eval/run_trigger_eval.py --backend openai --base-url http://127.0.0.1:8080         # local llama-server
```

- **lexical:** measures how distinct the descriptions are using words only. A strict, cheap test that does not understand meaning.
- **claude-cli / anthropic:** shows the model the list of 300 skills (name and description), as Claude actually sees them, and asks for exactly one skill name or `none`.

### Results (2026-11-29)

| Metric | Backend | Set | v2.0 (before) | v2.1 (after) |
|---|---|---|---|---|
| Top-1 | lexical | dev (300) | 74.7% | **89.7%** |
| Top-3 | lexical | dev (300) | 84.7% | **94.3%** |
| Top-1 | lexical | held-out (60) | 33.3% | **55.0%** |
| Top-3 | lexical | held-out (60) | 36.7% | **66.7%** |
| Top-1 | Claude Haiku (`claude -p`) | held-out (60) | not run | **100% (60/60)** |
| Rejecting off-topic requests (`none`) | Claude Haiku | 10 negatives | not run | **9/10** → **10/10 after the fix*** |

\* The only error: *"Translate 'good morning' to French"* triggered `technical-translation`. Its keywords were narrowed and *"Not for translating a casual word or phrase"* was added. Re-testing gave `none`, and real technical translation requests still trigger the skill. This fix was made after seeing the case, so it does not count as a held-out result.

**The v2.1 improvement:** every description gained a `Keywords:` line with the words users actually type (e.g. *slow*, *bug*, *VRAM*, *pitch deck*), sourced from `tools/skill-src/keywords.txt`.

## 2) Task quality (with the skill vs without it)

**Files:** `quality_tasks.jsonl` (20 tasks, each with 5 criteria written independently of the skill text), `run_quality_eval.py`; results in `results/quality/` and `results/quality-summary.json`.

**Method:**

1. Claude Haiku answers each task twice with a neutral system prompt: without the skill, and with the `SKILL.md` body.
2. Isolation: `claude -p --system-prompt … --disable-slash-commands --tools "" --setting-sources "" --strict-mcp-config` from an empty folder. It was verified that the model sees none of the user's instructions or skills.
3. Claude Sonnet grades each answer blind, 0/1 per criterion, with explicit instructions not to reward length.
4. A blind pairwise comparison in randomized order (seed 42).

| Metric | Without skill | With skill |
|---|---|---|
| Rubric score | 86/100 | **99/100** |
| Improved / equal / worse | — | **10 / 10 / 0** (sign test p ≈ 0.002) |
| Pairwise preference | 8 | **11** (1 tie), not significant (p ≈ 0.65) |
| Average length | 511 words | 660 words |

**Interpretation:** the skill consistently raises coverage of the essential steps, but in the holistic comparison the judge sometimes preferred the shorter answer without the skill. The sample size (20 tasks, one run) gives a direction, not a precise number.

```bash
python tools/eval/run_quality_eval.py --gen-model haiku --judge-model sonnet   # resumable
python tools/eval/run_quality_eval.py --only debug-flaky                       # a single task
```

## Limits (honestly)

- One author wrote the evaluation sets, the rubrics and the descriptions. The held-out set was written before tuning, but it does not come from real users.
- The Claude trigger test measures **choosing a skill from its list**, not Claude Code's exact internal discovery mechanism.
- Haiku was used for generation and Sonnet for judging. Larger models are expected to do as well or better, but that was not measured.
- 60 held-out cases leave a fairly wide margin of error (the lower bound of a 95% confidence interval at 60/60 is about 94%).

## Version 2.2

- `ab_tasks.json` and `run_ab_eval.py`: the four hand-written skills, with and without, Haiku and Sonnet, three runs each. Results with full answers: `results/ab-eval.json`.
- `v2_2_cases.tsv`: 12 requests for the new skills, 10 for neighbours they must not steal and 2 that should trigger nothing. Two descriptions were tuned on this set, so treat it as a dev set.
