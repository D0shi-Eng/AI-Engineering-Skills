<div align="center" dir="rtl">

<a href="README.md"><img src="https://img.shields.io/badge/English-Read_in_English-0f2238?style=for-the-badge&labelColor=f59e0b" alt="English"/></a>
<a href="README.ar.md"><img src="https://img.shields.io/badge/العربية-الصفحة_الحالية-0f2238?style=for-the-badge&labelColor=22d3ee" alt="العربية"/></a>

<img src="assets/architecture.svg" alt="AI Engineering Skills: 304 مهارات لـ Claude في 15 مجالاً هندسياً" width="100%"/>

# AI Engineering Skills

**مكتبة من 304 مهارات احترافية لـ Claude: هندسة برمجيات، ذكاء اصطناعي، وكلاء، أمن، عتاد، بحث علمي، وسائط، أعمال ومحتوى.**

![Skills](https://img.shields.io/badge/skills-304-f59e0b?style=for-the-badge)
![Domains](https://img.shields.io/badge/domains-15-38bdf8?style=for-the-badge)
![Format](https://img.shields.io/badge/format-Agent%20Skills%20(SKILL.md)-a78bfa?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-94a3b8?style=for-the-badge)
![Validation](https://img.shields.io/badge/structural%20validation-PASS%20304%2F304-4ade80?style=for-the-badge)
![Trigger eval](https://img.shields.io/badge/trigger%20accuracy%20(held--out)-60%2F60-22d3ee?style=for-the-badge)
![Quality eval](https://img.shields.io/badge/task%20quality-86%25%20%E2%86%92%2099%25-fb7185?style=for-the-badge)

[نظرة عامة](#-نظرة-عامة) · [الفئات](#️-الفئات-الـ15) · [التثبيت](#️-التثبيت) · [دليل المستخدم](#-استعمال-المهارات) · [التقييم](#-نتائج-التقييم) · [الفهرس](CATALOG-AR.md)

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
| 6 | التحقق والاختبار | 21 | `systematic-debugging`, `test-driven-development`, `mock-detection` |
| 7 | الأمن السيبراني | 15 | `threat-modeling`, `prompt-injection-defense`, `ai-security-audit` |
| 8 | العتاد وأنظمة التشغيل | 20 | `windows-internals`, `nvidia-hardware-optimization`, `thermal-management` |
| 9 | البحث العلمي والرياضيات | 30 | `ablation-study`, `citation-verification`, `numerical-methods` |
| 10 | الواجهات وتطبيقات سطح المكتب | 16 | `tauri-engineering`, `webview2-engineering`, `accessibility-engineering` |
| 11 | الوسائط والفيديو والصوت | 20 | `ffmpeg-engineering`, `remotion-engineering`, `character-consistency` |
| 12 | تنفيذ المشاريع والعمليات | 16 | `autonomous-task-execution`, `rollback-engineering`, `observability-engineering` |
| 13 | ريادة الأعمال والاستراتيجية | 15 | `startup-strategy`, `pricing-strategy`, `go-to-market-strategy` |
| 14 | المحتوى والكتابة | 15 | `arabic-professional-writing`, `technical-translation`, `pdf-engineering` |
| 15 | جودة عمل الذكاء الاصطناعي | 21 | `anti-hallucination`, `evidence-first-execution`, `scope-control`, `skill-creator` |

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

### ‏Claude Code: أمر واحد (ويندوز وماك ولينكس)

اكتب هذا داخل Claude Code (الإصدار 2.1.275 أو أحدث):

<div dir="ltr">

```text
/plugin install starter --marketplace D0shi-Eng/AI-Engineering-Skills
```

</div>

حزمة `starter` فيها 10 مهارات يومية، وتكلّف نحو 1,400 رمز في كل جلسة. وأضف حزم مجالك بالطريقة نفسها:

| الحزمة | المجال | الحزمة | المجال |
|---|---|---|---|
| `software-systems` | المعمارية وواجهات API وقواعد البيانات | `research-science` | البحث والإحصاء والرياضيات |
| `programming-languages` | 20 لغة برمجة | `ui-desktop` | React وTauri والتصميم والتعريب |
| `ai-models` | النماذج اللغوية وRAG | `media` | الفيديو والصوت وFFmpeg |
| `training-inference` | التدريب والتكميم وVRAM | `project-execution` | التخطيط وCI/CD والإصدارات |
| `agents` | الوكلاء والأدوات وMCP | `business` | الاستراتيجية والتسعير |
| `verification` | تتبّع الأخطاء والاختبار | `content` | الكتابة والترجمة والتواصل |
| `security` | نمذجة التهديدات والكود الآمن | `ai-quality` | الدليل والنطاق ومنع الهلوسة |
| `hardware-os` | ويندوز ولينكس وكرت الشاشة | | |

في الإصدارات الأقدم اكتب `/plugin marketplace add D0shi-Eng/AI-Engineering-Skills` ثم `/plugin install starter@ai-engineering-skills`.

### مهارات مفردة

<div dir="ltr">

```bash
npx skills add D0shi-Eng/AI-Engineering-Skills --skill systematic-debugging -a claude-code -g
```

</div>

ضع `--list` بدل `--skill` لعرض كل المهارات، أو احذف `-g` للتثبيت في المشروع الحالي فقط.

### تطبيق Claude ‏(claude.ai وسطح المكتب)

1. نزّل المستودع (**Code ← Download ZIP**) وفك ضغطه.
2. اضغط **مجلد مهارة واحدة** في ملف ZIP، مثل `skills/rag-engineering`. يجب أن يكون المجلد نفسه في أعلى الملف المضغوط.
3. في Claude فعّل تنفيذ الكود من **Settings ← Capabilities**.
4. افتح قائمة مهاراتك (**Customize ← Skills**)، واضغط **+** ثم **Create skill ← Upload a skill**، واختر الملف.

أسماء القوائم تتغيّر أحيانًا، والخطوات الحالية في [مركز مساعدة Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### مثبّت ويندوز مع فحص البصمات

‏`Install-Skills.ps1` يتحقق من بصمات SHA256 ولا يستبدل أي مجلد موجود:

<div dir="ltr">

```powershell
.\Install-Skills.ps1 -Name systematic-debugging,anti-hallucination -WhatIf   # معاينة
.\Install-Skills.ps1 -Name systematic-debugging,anti-hallucination
```

</div>

## 📘 استعمال المهارات

### كيف تعمل المهارة؟

1. يرى Claude دائمًا **اسم ووصف** كل مهارة مثبّتة، ولا شيء غيرهما.
2. عندما يطابق طلبك وصف مهارة، يفتحها ويقرأ خطواتها.
3. يتبع الخطوات، وينفّذ الفحوص، ويسجّل كل فحص بحالة PASS أو FAIL أو NOT_RUN.

المهارة تعليمات مكتوبة، ولا تضيف أدوات أو صلاحيات أو حسابات.

### ثلاث طرق لاستعمالها

- **اطلب مباشرة.** «هذا الاختبار يفشل مرة من كل خمس، اعرف السبب» تفعّل `systematic-debugging`.
- **نادها باسمها في Claude Code.** اكتب `/` واخترها. مهارات الحزم يسبقها اسم الحزمة: `/starter:systematic-debugging`، والمثبّتة منفردة بدونه: `/systematic-debugging`.
- **اذكر اسمها في أي تطبيق.** «استخدم مهارة threat-modeling وراجع تصميم تسجيل الدخول».

| تريد أن… | قل لـ Claude | المهارة |
|---|---|---|
| تصلح خطأ | «هذا الاختبار يفشل، اعرف السبب قبل أي تغيير» | `systematic-debugging` |
| تنهي طلبات Dependabot الفاشلة | «كل طلبات التحديث فاشلة، ادمجها» | `dependency-update-triage` |
| تفحص اختبارات كتبها الذكاء الاصطناعي | «هل هذه الاختبارات تفحص شيئًا فعلًا؟» | `vacuous-test-detection` |
| تكمل في محادثة جديدة | «السياق قارب ينتهي، اكتب ملخص تسليم» | `session-handoff` |
| تعرّب تطبيقًا | «المسارات والأسهم شكلها غلط في العربي» | `rtl-localization` |
| تبني خادم MCP | «اعمل خادم MCP لواجهة المهام عندي» | `mcp-server-engineering` |

### التأكد والتحديث والحذف

- **التأكد:** اكتب `/skills` في Claude Code، أو اسأل: «ما المهارات المتوفرة عندك؟»
- **تحديث حزمة أو حذفها:** افتح `/plugin`.
- **تحديث مهارة مفردة أو حذفها:** `npx skills update -g` و`npx skills remove -g <name>`.
- **المهارة لا تتفعّل؟** نادها باسمها، وتأكد أنها تظهر في `/skills`.

> **نصيحة:** ثبّت ما تحتاجه فقط. الأوصاف تبقى في السياق دائمًا، فـ20 إلى 60 مهارة لمجالك أفضل من الـ304 كلها.

**ونماذج غير Claude؟** صيغة `SKILL.md` مفتوحة وتقرأها أدوات أخرى، لكن هذه المكتبة مكتوبة ومقيَّمة على Claude.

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

### مهارات الإصدار 2.2: معها وبدونها

قبل كتابة أي مهارة لهذا الإصدار قست تسعة مواضيع بدون مهارة. كان أداء Claude جيدًا أصلًا في توقيع برامج ويندوز وترحيل SQLite وقياس المحللات، فلم أكتب لها مهارات. وظهر نقص متكرر في أربعة مواضيع فصارت مهارات.

ثم اختُبرت كل مهارة على سيناريو جديد يختلف عن مثالها، مع Haiku وSonnet، ثلاث مرات لكل منهما (2026-12-30):

| المهارة | بدونها | معها |
|---|---|---|
| `dependency-update-triage` | 19/42 | **42/42** |
| `session-handoff` | 29/42 | **41/42** |
| `rtl-localization` | 28/36 | **34/36** |
| `vacuous-test-detection` | 28/30 | **30/30** |
| **المجموع** | **104/150 (69%)** | **147/150 (98%)** |

السيناريوهات والمعايير كتبها مؤلف المهارات نفسه، ولكل مهارة سيناريو واحد، والإجابات أطول بنحو 29%. ومكسب `vacuous-test-detection` صغير هنا لأن النماذج تعالج الحالات الواضحة أصلًا. البيانات: [ab-eval.json](tools/eval/results/ab-eval.json).

### التحقق البنيوي

| الفحص | النتيجة |
|---|---|
| العدد والأسماء ومطابقة الفهرس | **PASS** (304/304) |
| صحة YAML (PyYAML)، والوصف ≤ 1024 حرفاً | **PASS** (304/304) |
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
python tools/build_skills.py                                   # إعادة بناء المهارات والحزم والبصمات
.\Validate-Skills.ps1                                          # فحص البنية والأسماء والبصمات
python tools/eval/run_trigger_eval.py --backend lexical        # فحص تفعيل سريع بلا شبكة
python tools/eval/run_quality_eval.py --gen-model haiku        # مقارنة الجودة مع المهارة وبدونها
```

المولّد يرفض: مهارة ناقصة من الفهرس أو زائدة عليه، ووصفاً أطول من 1024 حرفاً أو بلا شرط تفعيل، وأقل من 5 خطوات.

## 📄 الترخيص

[MIT](LICENSE). لك أن تستعمل المهارات وتعدّلها وتشاركها، حتى تجاريًا، بشرط الإبقاء على إشعار حقوق النشر.

<div align="center"><sub>بُنيت لمهندسين يريدون من Claude أن يعمل بالدليل، والانضباط في النطاق، والعمق في المجال.</sub></div>

</div>
