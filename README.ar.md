<div align="center" dir="rtl">

<a href="README.md"><img src="https://img.shields.io/badge/English-Read_in_English-0f2238?style=for-the-badge&labelColor=f59e0b" alt="English"/></a>
<a href="README.ar.md"><img src="https://img.shields.io/badge/العربية-الصفحة_الحالية-0f2238?style=for-the-badge&labelColor=22d3ee" alt="العربية"/></a>

<img src="assets/architecture.svg" alt="AI Engineering Skills: 300 مهارة لـ Claude في 15 مجالاً هندسياً" width="100%"/>

# AI Engineering Skills

**مكتبة من 300 مهارة احترافية لـ Claude: هندسة برمجيات، ذكاء اصطناعي، وكلاء، أمن، عتاد، بحث علمي، وسائط، أعمال ومحتوى.**

![Skills](https://img.shields.io/badge/skills-300-f59e0b?style=for-the-badge)
![Domains](https://img.shields.io/badge/domains-15-38bdf8?style=for-the-badge)
![Format](https://img.shields.io/badge/format-Agent%20Skills%20(SKILL.md)-a78bfa?style=for-the-badge)
![Validation](https://img.shields.io/badge/structural%20validation-PASS%20300%2F300-4ade80?style=for-the-badge)
![Trigger eval](https://img.shields.io/badge/trigger%20accuracy%20(held--out)-60%2F60-22d3ee?style=for-the-badge)
![Quality eval](https://img.shields.io/badge/task%20quality-86%25%20%E2%86%92%2099%25-fb7185?style=for-the-badge)

[نظرة عامة](#-نظرة-عامة) · [الفئات](#️-الفئات-الـ15) · [التثبيت](#️-التثبيت) · [دليل المستخدم](#-دليل-المستخدم-كيف-تحمّل-المهارات-وتستخدمها) · [التقييم](#-نتائج-التقييم) · [الفهرس](CATALOG-AR.md)

</div>

<div dir="rtl">

---

## 🧭 نظرة عامة

هذه المكتبة مبنية على **صيغة Agent Skills** التي يستخدمها Claude (Claude Code وتطبيق Claude). كل مهارة مجلد مستقل فيه ملف `SKILL.md` بواجهة YAML، ويُحمَّل بأسلوب **الإفصاح التدريجي (Progressive Disclosure)**:

1. **البيانات الوصفية** (`name` + `description`): الجزء الوحيد الذي يبقى دائماً في سياق Claude، بنحو 100 رمز لكل مهارة. الوصف يحدد **ماذا تفعل المهارة** و**متى تُستخدم**، فيعرف Claude متى يفعّلها من تلقاء نفسه.
2. **جسم المهارة**: لا يُحمَّل إلا عند تفعيل المهارة، ويحتوي خطوات متخصصة قابلة للتنفيذ.

### بنية كل مهارة

| القسم | المحتوى |
|---|---|
| **Workflow** | من 5 إلى 7 خطوات عملية مرتبة خاصة بالمجال، تذكر أدوات وأوامر حقيقية |
| **Verification** | فحوصات قابلة للتنفيذ، تُسجَّل كل منها بحالة PASS / FAIL / NOT_RUN مع الدليل |
| **Pitfalls** | الأخطاء الشائعة التي يقع فيها المهندسون والنماذج في هذا المجال |
| **Ground rules** | قواعد أمان ونطاق خاصة بالفئة (البيانات، العتاد، الصلاحيات، المصادر) |
| **Output** | المخرج الملموس المتوقع وما يجب الإفصاح عنه |

### ما الذي تغيّر في الإصدار الثاني

راجعنا النسخة الأولى وأعدنا بناءها من الصفر. كانت المهارات الـ300 مولّدة من قالب واحد: نحو 70% من كل ملف نص مكرر حرفياً، وفي كل مهارة ثلاث خطوات عامة فقط، وأوصاف من نوع *"Use for X tasks involving…"* لا تخبر Claude متى يفعّل المهارة.

| المعيار | v1 | v2 |
|---|---|---|
| خطوات العمل لكل مهارة | 3 خطوات عامة | **5–7 خطوات متخصصة** |
| الوصف (محفّز التفعيل) | عام بلا شروط تفعيل | **ماذا + متى**، مع الكلمات التي يكتبها المستخدمون فعلاً (`Keywords:`) |
| النص المكرر في كل ملف | ~70% (فقرة موارد طويلة في 300 ملف) | **قواعد قصيرة حسب الفئة فقط** |
| الأخطاء الشائعة | غير موجودة | **3 لكل مهارة** |
| فحوصات التحقق | سطر عام | **3 فحوصات محددة + قاعدة الدليل** |
| مصدر البناء | ملفات منفصلة مكتوبة يدوياً | **مولّد واحد من مصادر قابلة للمراجعة** (`tools/`) |
| التقييم | غير موجود | **دقة التفعيل + جودة التنفيذ** (`tools/eval/`) |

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

<div dir="ltr">

```markdown
---
name: systematic-debugging
description: "Debugs systematically: reproduce, observe, form hypotheses, test them one at a time, bisect, find the root cause and verify the fix with a regression test. Use when encountering a bug, crash, failing test, flaky behavior or any unexpected result, before proposing a fix. Keywords: bug, debug, error, crash, failing test, flaky, broken, not working, exception, investigate."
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

</div>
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

المسار الافتراضي هو `%USERPROFILE%\.claude\skills`. المثبّت يتحقق من البصمات، ويرفض استبدال أي مجلد موجود، ولا يحذف شيئاً. على macOS/Linux انسخ مجلدات المهارات المطلوبة إلى `~/.claude/skills/`.

> **نصيحة:** الأوصاف تُحمَّل دائماً، فلا تثبّت الـ300 دفعة واحدة إلا إذا احتجت إليها. ابدأ بفئة جودة عمل الذكاء الاصطناعي، ثم أضف فئات مجالك.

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

1. نزّل المستودع: **Code → Download ZIP** أو `git clone`.
2. افتح مجلد `skills/` واختر المهارات التي تحتاجها.
3. انسخ مجلد كل مهارة كما هو إلى `~/.claude/skills/`.
4. افتح جلسة Claude Code جديدة؛ تُكتشف المهارات عند بدء الجلسة.

**على Windows بالمثبّت الآمن:** استخدم `Install-Skills.ps1` كما في قسم التثبيت أعلاه. يتحقق من البصمات، ولا يستبدل أي شيء موجود.

**على تطبيق Claude:** فعّل Code execution/Skills من الإعدادات إن طُلب منك، ثم ارفع ZIP لكل مهارة على حدة.

### 3) كيف تتعامل معها

- **تلقائياً:** اكتب طلبك عادياً، مثل *"عندي اختبار يفشل بشكل متقطع"*. يقرأ Claude أوصاف المهارات ويفعّل المناسبة منها (هنا `systematic-debugging`) دون أن تذكرها.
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

**هل تعمل مع نماذج أخرى غير Claude؟** صيغة `SKILL.md` معيار مفتوح تدعمه أدوات أخرى، لكن المكتبة مصممة لـ Claude ومقيّمة عليه.

**هل تعطي Claude صلاحيات جديدة؟** لا. المهارة تعليمات فقط، والصلاحيات تبقى كما تضبطها أنت.

**المهارة لا تتفعّل تلقائياً؟** اذكر اسمها صراحةً أو استخدم `/name`، وتأكد أن المجلد في المسار الصحيح وأنك بدأت جلسة جديدة.

## 📊 نتائج التقييم

أُجري تقييمان بتاريخ 2026-11-29. المنهجية الكاملة والبيانات ومخرجات كل حالة في [tools/eval](tools/eval/README.ar.md).

### دقة التفعيل: هل يختار Claude المهارة الصحيحة من بين 300؟

| المقياس | الأداة | المجموعة | v2.0 | v2.1 |
|---|---|---|---|---|
| Top-1 | Claude Haiku | محجوزة (60) | لم يُقَس | **100% (60/60)** |
| رفض الطلبات غير المناسبة (`none`) | Claude Haiku | 10 سلبية | لم يُقَس | 9/10 ← **10/10** بعد إصلاح حالة واحدة |
| Top-1 | مطابقة لفظية BM25 (أصعب مقياس تقريبي) | التطوير (300) | 74.7% | **89.7%** |
| Top-1 | مطابقة لفظية BM25 | محجوزة (60) | 33.3% | **55.0%** |

### جودة التنفيذ: مع المهارة مقابل بدونها

20 مهمة حقيقية على 20 مهارة. أجاب Claude Haiku عن كل مهمة مرتين في جلسة معزولة (بلا أدوات ولا إعدادات مستخدم): **بدون** المهارة و**مع** المهارة. ثم قيّم Claude Sonnet كل إجابة دون أن يعرف مصدرها، على 5 معايير خاصة بالمهمة كُتبت بمعزل عن نص المهارة، وقارن الإجابتين جنباً إلى جنب بترتيب عشوائي.

| المقياس | بدون المهارة | مع المهارة |
|---|---|---|
| درجة المعايير (100 معيار) | 86/100 (86%) | **99/100 (99%)** |
| مهام تحسّنت / تساوت / ساءت | — | **10 / 10 / 0** (اختبار الإشارة p ≈ 0.002) |
| التفضيل في المقارنة العمياء | 8 | **11** (وتعادل 1)، الفرق غير دال إحصائياً |
| متوسط طول الإجابة | 511 كلمة | 660 كلمة |

أكبر المكاسب: `debug-flaky` من 2 إلى 5، و`decision-db` من 3 إلى 5، و+1 في `scope-fix`, `tdd-feature`, `refactor-safe`, `ffmpeg-compress`, `dpo-setup`, `anti-halluc`, `incident`, `pitch-deck`.

**قراءة النتيجة بصدق:** مع المهارة تغطي الإجابات بثبات الخطوات المهمة (إعادة إنتاج المشكلة أولاً، والإصلاح الحتمي، وخطة التراجع، والتحقق). أما المقارنة الشاملة جنباً إلى جنب فنتيجتها مختلطة: في 8 مهام فضّل المُقيِّم الإجابة التي بدون المهارة، أحياناً رغم أنها أقل في المعايير (مثل `decision-db`, `anti-halluc`, `incident`). إجابات المهارة أطول بنحو 29% في المتوسط. المهارات تجعل الإجابة أكمل، لكن ليس دائماً أوجز.

### التحقق البنيوي

| الفحص | النتيجة |
|---|---|
| العدد والأسماء ومطابقة الفهرس | **PASS** (300/300) |
| صحة YAML (PyYAML)، والوصف ≤ 1024 حرفاً | **PASS** (300/300) |
| تطابق SHA256 والحجم لكل ملف | **PASS** |
| فحص الأسرار في كل الملفات وتاريخ git | **PASS** (لا شيء) |

### الحدود

- مهام التقييم والطلبات والمعايير كتبها من كتب المهارات نفسه. المجموعة المحجوزة كُتبت قبل التحسين، لكنها ليست من مستخدمين حقيقيين.
- نموذج توليد واحد (Haiku)، ومُقيِّم واحد (Sonnet)، وتشغيل واحد لكل مهمة. 20 مهمة تعطي اتجاهاً واضحاً، لا حجم أثر دقيقاً.
- المهارات تعليمات إجرائية، لا تضيف أدوات أو صلاحيات أو قدرات للنموذج. مهارات الأمن مخصصة للأنظمة المصرّح لك بفحصها فقط، ومهارات الأعمال تحليل وليست استشارة قانونية أو مالية.

## 🛠️ التطوير والصيانة

المحتوى مكتوب في ملفات مصدر قابلة للمراجعة، وملفات المهارات تُولَّد منها:

```text
tools/
├── build_skills.py     # المولّد: يتحقق من المصادر، يبني SKILL.md، ويحدّث الفهرس والبصمات
├── skill-src/          # 15 ملف مصدر لكل فئة (D / S / C / P / O) + keywords.txt
└── eval/               # تقييم دقة التفعيل وجودة التنفيذ، مع مجموعة محجوزة
```

```powershell
python tools/build_skills.py                                   # إعادة بناء الـ300 مهارة
.\Validate-Skills.ps1                                          # فحص البنية والأسماء والبصمات
python tools/eval/run_trigger_eval.py --backend lexical        # فحص تفعيل سريع بلا شبكة
python tools/eval/run_quality_eval.py --gen-model haiku        # مقارنة الجودة مع المهارة وبدونها
```

المولّد يرفض: مهارة ناقصة من الفهرس أو زائدة عليه، ووصفاً أطول من 1024 حرفاً أو بلا شرط تفعيل، وأقل من 5 خطوات.

<div align="center"><sub>بُنيت لمهندسين يريدون من Claude أن يعمل بالدليل، والانضباط في النطاق، والعمق في المجال.</sub></div>

</div>
