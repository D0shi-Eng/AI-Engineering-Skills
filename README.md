<div align="center">

<img src="assets/architecture.svg" alt="AI Engineering Skills: 300 Claude Agent Skills across 15 engineering domains" width="100%"/>

# AI Engineering Skills

**مكتبة من 300 مهارة احترافية لـ Claude: هندسة برمجيات، ذكاء اصطناعي، وكلاء، أمن، عتاد، بحث علمي، وسائط، أعمال ومحتوى.**

![Skills](https://img.shields.io/badge/skills-300-f59e0b?style=for-the-badge)
![Domains](https://img.shields.io/badge/domains-15-38bdf8?style=for-the-badge)
![Format](https://img.shields.io/badge/format-Agent%20Skills%20(SKILL.md)-a78bfa?style=for-the-badge)
![Validation](https://img.shields.io/badge/structural%20validation-PASS%20300%2F300-4ade80?style=for-the-badge)
![Trigger eval](https://img.shields.io/badge/trigger%20accuracy%20(held--out%2C%20Haiku)-60%2F60-22d3ee?style=for-the-badge)

[العربية](#-نظرة-عامة) · [English](#-english) · [الفهرس العربي](CATALOG-AR.md)

</div>

---

## 🧭 نظرة عامة

هذه المكتبة مصممة على **صيغة Agent Skills** التي يستخدمها Claude (Claude Code وتطبيق Claude). كل مهارة مجلد مستقل يحتوي `SKILL.md` بواجهة YAML، ويُحمَّل بأسلوب **الإفصاح التدريجي (Progressive Disclosure)**:

1. **البيانات الوصفية** (`name` + `description`): هي فقط ما يبقى دائماً في سياق Claude، بنحو 100 رمز لكل مهارة. الوصف يحدد **ماذا تفعل المهارة** و**متى تُستخدم**، ليعرف Claude متى يفعّلها تلقائياً.
2. **جسم المهارة**: لا يُحمَّل إلا عند تفعيل المهارة، ويحتوي خطوات متخصصة قابلة للتنفيذ.

### بنية كل مهارة

| القسم | المحتوى |
|---|---|
| **Workflow** | من 5 إلى 7 خطوات عملية مرتبة، خاصة بالمجال، وتذكر أدوات وأوامر حقيقية |
| **Verification** | فحوصات قابلة للتنفيذ مع حالة PASS / FAIL / NOT_RUN ودليل لكل منها |
| **Pitfalls** | الأخطاء الشائعة التي يقع فيها المهندسون والنماذج في هذا المجال |
| **Ground rules** | قواعد أمان ونطاق خاصة بالفئة (البيانات، العتاد، الصلاحيات، المصادر) |
| **Output** | المخرج الملموس المتوقع وما يجب الإفصاح عنه |

### ما الذي تغيّر في الإصدار 2.0

راجعتُ النسخة الأولى وأعدت بناءها كاملة. كانت المهارات الـ300 مولّدة من قالب واحد، ونحو 70% من كل ملف نص مكرر حرفياً، وفي كل مهارة ثلاث خطوات عامة فقط، والأوصاف من نوع *"Use for X tasks involving…"* لا تخبر Claude متى يفعّل المهارة.

| المعيار | v1 | v2 |
|---|---|---|
| خطوات العمل لكل مهارة | 3 خطوات عامة | **5–7 خطوات متخصصة** |
| الوصف (محفّز التفعيل) | عام بلا شروط تفعيل | **ماذا + متى** مع عبارات المستخدم الفعلية |
| النص المكرر في كل ملف | ~70% (فقرة موارد طويلة في 300 ملف) | **قواعد قصيرة حسب الفئة فقط** |
| الأخطاء الشائعة | غير موجودة | **3 لكل مهارة** |
| فحوصات التحقق | سطر عام | **3 فحوصات محددة + قاعدة الدليل** |
| مصدر البناء | ملفات منفصلة يدوية | **مولّد واحد من مصدر قابل للمراجعة** (`tools/`) |

## 🗂️ الفئات الـ15

| # | الفئة | العدد | أمثلة |
|---|---|---|---|
| 1 | هندسة البرمجيات والأنظمة | 20 | `software-architecture`, `domain-driven-design`, `distributed-systems` |
| 2 | لغات البرمجة | 20 | `rust-engineering`, `python-engineering`, `powershell-engineering`, `cuda-programming` |
| 3 | نماذج الذكاء الاصطناعي | 25 | `llm-architecture`, `rag-engineering`, `mechanistic-interpretability` |
| 4 | التدريب والاستدلال | 25 | `qlora-training`, `grpo-training`, `llama-cpp-engineering`, `vram-optimization` |
| 5 | الوكلاء | 25 | `agent-harness-engineering`, `mcp-server-engineering`, `agent-sandboxing` |
| 6 | التحقق والاختبار | 20 | `systematic-debugging`, `test-driven-development`, `mock-detection` |
| 7 | الأمن السيبراني | 15 | `threat-modeling`, `prompt-injection-defense`, `ai-security-audit` |
| 8 | العتاد وأنظمة التشغيل | 20 | `windows-internals`, `nvidia-hardware-optimization`, `thermal-management` |
| 9 | البحث العلمي والرياضيات | 30 | `ablation-study`, `citation-verification`, `numerical-methods` |
| 10 | الواجهات وتطبيقات سطح المكتب | 15 | `tauri-engineering`, `webview2-engineering`, `accessibility-engineering` |
| 11 | الوسائط والفيديو والصوت | 20 | `ffmpeg-engineering`, `remotion-engineering`, `character-consistency` |
| 12 | تنفيذ المشاريع والعمليات | 15 | `autonomous-task-execution`, `rollback-engineering`, `observability-engineering` |
| 13 | ريادة الأعمال والاستراتيجية | 15 | `startup-strategy`, `pricing-strategy`, `go-to-market-strategy` |
| 14 | المحتوى والكتابة | 15 | `arabic-professional-writing`, `technical-translation`, `pdf-engineering` |
| 15 | جودة عمل الذكاء الاصطناعي | 20 | `anti-hallucination`, `evidence-first-execution`, `scope-control`, `skill-creator` |

القائمة الكاملة بالوصف العربي في [CATALOG-AR.md](CATALOG-AR.md)، والبيانات الآلية في [SKILLS-MANIFEST.json](SKILLS-MANIFEST.json).

## 🔬 مثال: مهارة كاملة

<details>
<summary><code>skills/systematic-debugging/SKILL.md</code></summary>

```markdown
---
name: systematic-debugging
description: "Debugs systematically: reproduce, observe, form hypotheses, test them one at a time, bisect, find the root cause and verify the fix with a regression test. Use when encountering a bug, crash, failing test, flaky behavior or any unexpected result, before proposing a fix."
---

# Systematic Debugging

## Workflow
1. Reproduce the problem reliably with the smallest input and record exact error text.
2. Gather facts: logs, stack traces, recent changes (git log/diff), environment versions.
3. Form explicit hypotheses ranked by likelihood and cheapness to test.
4. Test one hypothesis at a time with a decisive experiment (log, breakpoint, assertion).
5. Narrow down with bisection (git bisect, input reduction, disabling components).
6. Identify the root cause and explain the full causal chain.
7. Write a failing test, fix, confirm it passes, run the broader suite.

## Verification
- Regression test fails before the fix and passes after.
...
```
</details>

## ⚙️ التثبيت

### Claude Code (موصى به)

```powershell
git clone https://github.com/D0shi-Eng/AI-Engineering-Skills.git
cd AI-Engineering-Skills
.\Validate-Skills.ps1
```

**تثبيت مهارات مختارة** (اعرض الخطة بـ `-WhatIf` أولاً):

```powershell
.\Install-Skills.ps1 -Name systematic-debugging,anti-hallucination,evidence-first-execution -WhatIf
.\Install-Skills.ps1 -Name systematic-debugging,anti-hallucination,evidence-first-execution
```

**تثبيت فئة كاملة:**

```powershell
$m = Get-Content .\SKILLS-MANIFEST.json -Raw -Encoding UTF8 | ConvertFrom-Json
.\Install-Skills.ps1 -Name @($m.skills | Where-Object category -eq 'agents' | ForEach-Object name)
```

**مهارات لمشروع واحد فقط:** أضف `-Destination 'D:\MyProject\.claude\skills'`.

المسار الافتراضي هو `%USERPROFILE%\.claude\skills`. المثبّت يتحقق من البصمات، ويرفض استبدال مجلد موجود، ولا يحذف شيئاً. على macOS/Linux انسخ مجلدات المهارات المطلوبة إلى `~/.claude/skills/`.

> **نصيحة:** الأوصاف تُحمَّل دائماً، لذا لا تثبّت الـ300 دفعة واحدة إلا إذا احتجت إليها. ابدأ بفئة جودة عمل الذكاء الاصطناعي، ثم أضف فئات مجالك.

### تطبيق Claude (claude.ai / Desktop)

من **Settings → Capabilities → Skills** ارفع المهارة كملف ZIP يحتوي مجلدها:

```powershell
Compress-Archive -Path .\skills\rag-engineering -DestinationPath .\rag-engineering.zip
```

## 📘 دليل المستخدم: كيف تحمّل المهارات وتستخدمها

### 1) اختر المكان المناسب

| أين تعمل؟ | أين تضع المهارة؟ | من يراها؟ |
|---|---|---|
| Claude Code لكل مشاريعك | `~/.claude/skills/<skill-name>/SKILL.md` (Windows: `%USERPROFILE%\.claude\skills`) | أنت، في كل المشاريع |
| Claude Code لمشروع واحد | `<project>/.claude/skills/<skill-name>/SKILL.md` | كل من يعمل على المستودع |
| تطبيق Claude (الويب وسطح المكتب) | ارفع ZIP لمجلد المهارة من **Settings → Capabilities → Skills** | حسابك |

> المهم أن يكون **مجلد المهارة نفسه** داخل `skills/`، وليس مجلد المكتبة كاملاً.

### 2) التحميل خطوة بخطوة

**بدون أي سكربت (كل الأنظمة):**

1. نزّل المستودع: زر **Code → Download ZIP** أو `git clone`.
2. افتح مجلد `skills/` واختر المهارات التي تحتاجها.
3. انسخ مجلد كل مهارة كما هو إلى `~/.claude/skills/`.
4. افتح جلسة Claude Code جديدة. تُكتشف المهارات عند بدء الجلسة.

**على Windows بالمثبّت الآمن:** استخدم `Install-Skills.ps1` كما في قسم التثبيت أعلاه. يتحقق من البصمات، ولا يستبدل شيئاً موجوداً.

**على تطبيق Claude:** فعّل Code execution/Skills من الإعدادات إن طُلب منك ذلك، ثم ارفع ZIP لكل مهارة على حدة.

### 3) كيف تتعامل معها

- **تلقائياً:** اكتب طلبك عادياً، مثل *"عندي اختبار يفشل بشكل متقطع"*. يقرأ Claude أوصاف المهارات ويفعّل المناسبة منها (`systematic-debugging` هنا) دون أن تذكرها.
- **صراحةً في Claude Code:** اكتب اسم المهارة كأمر:
  ```text
  /rag-engineering حلّل لماذا يجيب نظام البحث عندي بإجابات غير موجودة في المستندات
  ```
- **بالاسم في أي واجهة:** *"استخدم مهارة threat-modeling وراجع تصميم تسجيل الدخول"*.
- **دمج المهارات:** تعمل المهارات معاً، مثل `anti-hallucination` + `literature-review` لمراجعة أبحاث بمراجع موثقة.

### 4) أمثلة جاهزة

| تريد أن… | اكتب لـ Claude | المهارة التي تتفعّل |
|---|---|---|
| تصلح خطأ | "هذا الاختبار يفشل، اعرف السبب قبل أي تعديل" | `systematic-debugging` |
| تراجع كوداً | "راجع هذا الـ PR وركّز على الأخطاء المنطقية" | `code-review` |
| تشغّل نموذجاً محلياً | "llama-server بطيء على كرت 16GB، حسّن الإعدادات" | `llama-cpp-engineering` |
| تبني خادم MCP | "اعمل MCP server يعرض API المهام عندي" | `mcp-server-engineering` |
| تكتب بالعربية | "اكتب خطاب عرض رسمي لعميل حكومي" | `arabic-professional-writing` |
| تسعّر منتجاً | "كيف أسعّر اشتراك SaaS للسوق السعودي؟" | `pricing-strategy` |

### 5) كيف تتأكد أن المهارة اشتغلت؟

- في Claude Code تظهر في قائمة `/` بعد بدء جلسة جديدة، ويُذكر اسمها عند تفعيلها.
- اسأل: *"ما المهارات المتاحة لديك؟"*.
- علامة عملية: الرد يتبع بنية المهارة، فيه خطوات وفحوصات بحالة PASS/FAIL/NOT_RUN، ويوضح ما لم يُتحقق منه.

### 6) نصائح لأفضل نتيجة

- **ثبّت ما تحتاجه فقط.** كل وصف يأخذ مساحة دائمة من السياق، و20–60 مهارة لمجالك أفضل من 300 لا تستخدمها.
- **ابدأ بحزمة الأساس:** `anti-hallucination`, `evidence-first-execution`, `scope-control`, `non-destructive-execution`, `systematic-debugging`.
- **أعطِ سياقاً:** الإصدارات، والقيود، وما لا يجب لمسه. المهارة تحدد الطريقة، وأنت تحدد الهدف.
- **للتحديث:** احذف مجلد المهارة القديم ثم انسخ الجديد. المثبّت لا يستبدل عمداً.
- **للإزالة:** احذف مجلد المهارة من `skills/`.

### ❓ أسئلة شائعة

**هل تعمل مع نماذج أخرى غير Claude؟** صيغة `SKILL.md` معيار مفتوح تدعمه أدوات أخرى، لكن المكتبة مصممة لـ Claude ومختبرة بنيوياً فقط.

**هل تعطي Claude صلاحيات جديدة؟** لا. المهارة تعليمات فقط، والصلاحيات تبقى كما تضبطها أنت.

**المهارة لا تتفعّل تلقائياً؟** اذكر اسمها صراحةً أو استخدم `/name`، وتأكد أن المجلد في المسار الصحيح وأنك بدأت جلسة جديدة.

## 🛠️ التطوير والصيانة

المحتوى مكتوب في ملفات مصدر قابلة للمراجعة، والملفات تُبنى منها آلياً:

```text
tools/
├── build_skills.py     # المولّد: يتحقق من المصدر ويبني SKILL.md ويحدّث الفهرس والبصمات
├── skill-src/          # 15 ملف مصدر لكل فئة (D / S / C / P / O) + keywords.txt
└── eval/               # تقييم دقة التفعيل (lexical / Claude) مع مجموعة محجوزة
```

```powershell
python tools/build_skills.py   # إعادة بناء الـ300 مهارة
.\Validate-Skills.ps1          # فحص البنية والأسماء والبصمات
```

المولّد يرفض: مهارة ناقصة أو زائدة عن الفهرس، وصفاً أطول من 1024 حرفاً أو بلا شرط تفعيل، وأقل من 5 خطوات.

## ✅ التحقق والحدود (بصراحة)

| الفحص | النتيجة |
|---|---|
| العدد والأسماء ومطابقة الفهرس | **PASS** (300/300) |
| صحة YAML (PyYAML) والتزام الوصف بحد 1024 حرفاً | **PASS** (300/300) |
| تطابق SHA256 والحجم لكل ملف | **PASS** |
| دقة التفعيل مع Claude Haiku على 60 طلباً محجوزاً | **PASS (60/60)** |
| رفض الطلبات غير المناسبة (none) | **10/10** بعد إصلاح حالة واحدة |
| دقة التفعيل اللفظية (BM25، أصعب اختبار) | dev 89.7% · held-out 55.0% |
| جودة تنفيذ المهام مع المهارة وبدونها | **NOT_RUN** |

التفاصيل والمنهجية في [tools/eval/README.md](tools/eval/README.md).

المهارات تعليمات إجرائية. لا تضيف أدوات أو صلاحيات أو قدرات للنموذج، ولا تغني عن الاختبار الفعلي. مهارات الأمن مخصصة للأنظمة المصرّح لك بفحصها فقط. مهارات الأعمال تحليل، وليست استشارة قانونية أو مالية.

---

## 🌐 English

**AI Engineering Skills** is a library of **300 Agent Skills for Claude** across 15 domains: software architecture, programming languages, AI models, training and inference, agents and MCP, verification, security, hardware and OS, research and math, desktop UI, media, project execution, business, content, and AI work quality.

**Design principles**

- **Trigger-ready descriptions.** Every `description` states *what* the skill does and *when* to use it, using the words users actually say, so Claude picks the right skill.
- **Specialized procedures.** Each skill has 5–7 domain-specific workflow steps that name real tools and commands, plus concrete verification checks and known pitfalls.
- **Evidence over claims.** Every check is reported as PASS / FAIL / NOT_RUN with evidence. No skill lets Claude claim an outcome it did not observe.
- **Lean context.** Shared boilerplate is cut to short, category-specific ground rules, so tokens go to domain knowledge.
- **Reproducible build.** All 300 files are generated from reviewable sources in `tools/skill-src/` by `tools/build_skills.py`, and every file is pinned by SHA256 in the manifest.

**Quick start (Claude Code)**

```bash
git clone https://github.com/D0shi-Eng/AI-Engineering-Skills.git
cp -r AI-Engineering-Skills/skills/systematic-debugging ~/.claude/skills/
```

On Windows, use `Install-Skills.ps1` (validated, non-overwriting, `-WhatIf` supported).

**Using the skills**

- *Where:* `~/.claude/skills/<name>/` (all projects), `<project>/.claude/skills/<name>/` (one repo), or upload a per-skill ZIP in the Claude app under **Settings → Capabilities → Skills**.
- *Automatic:* describe your task normally; Claude matches it against the skill descriptions.
- *Explicit:* `/systematic-debugging …` in Claude Code, or "use the threat-modeling skill …" anywhere.
- *Tip:* install only the 20–60 skills you use. Descriptions are always in context; bodies load on demand.

**Status:** structural validation passes for all 300 skills. Trigger evaluation: Claude Haiku picked the correct skill for **60/60** held-out prompts and rejected 10/10 off-topic prompts after one fix (see [tools/eval](tools/eval/README.md)). Task-quality uplift has not been measured yet.

<div align="center"><sub>Built for engineers who want Claude to work with evidence, scope discipline and domain depth.</sub></div>
