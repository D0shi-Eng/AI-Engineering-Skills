---
name: rtl-localization
description: "Builds and fixes right-to-left user interfaces for Arabic, Hebrew, Persian or Urdu: layout mirroring, bidirectional text isolation, plural forms, numerals, icons and verification in both directions. Use when adding Arabic or RTL support, or when paths, versions, numbers, punctuation or buttons look reversed or misplaced in a right-to-left interface. Covers application code, not translating documents. Keywords: Arabic UI, RTL, bidi, right to left, dir=rtl, i18n, plural, mirrored layout, واجهة عربية."
---

# RTL Localization

`dir="rtl"` mirrors the layout. It does not fix mixed text, plurals or icons. Those are separate jobs.

## Workflow

1. Set `lang` and `dir` on the root element from the active locale. Popups and portals must inherit them.
2. Replace physical CSS (`left`, `margin-right`, `text-align: left`) with logical properties (`inset-inline-start`, `margin-inline-end`, `text-align: start`).
3. Isolate left-to-right fragments inside Arabic text: paths, versions, code, URLs, phone numbers.
4. Give content of unknown language its own direction: `dir="auto"` on user text, chat messages, inputs and file names.
5. Move whole sentences into message templates with ICU plurals. Arabic has six categories: `zero`, `one`, `two`, `few`, `many`, `other`.
6. Mirror icons that show direction (back, next, send, progress). Keep the rest: media play, checkmarks, clocks, logos, code.
7. Choose the numeral system once (`ar-u-nu-latn` or `ar-u-nu-arab`) and format through `Intl`.
8. Verify in the running app with the matrix in Verification. Do not stop at reading the code.

## Example

```tsx
// Broken: concatenation, no isolation, two plural forms
<p>{'تم حفظ ' + n + ' ملف في ' + path}</p>

// Correct
const files = {
  zero: 'لم يُحفظ أي ملف', one: 'حُفظ ملف واحد', two: 'حُفظ ملفان',
  few: 'حُفظت {n} ملفات', many: 'حُفظ {n} ملفًا', other: 'حُفظ {n} ملف',
};
const rule = new Intl.PluralRules('ar').select(n);          // 3 -> few, 11 -> many, 100 -> other
const count = new Intl.NumberFormat('ar-u-nu-latn').format(n);

<p>{files[rule].replace('{n}', count)}: <bdi dir="ltr">{path}</bdi></p>
<p dir="auto">{userMessage}</p>
```

```css
.panel { margin-inline-start: 1rem; text-align: start; }
[dir='rtl'] .icon-directional { transform: scaleX(-1); }
```

## Verification

- Screenshots of each main screen in both languages, at a narrow and a wide width, compared side by side.
- A test page renders `C:\Users\a\file.txt`, `v1.10.0`, `+966 50 000 0000`, `(3/10)` and an English sentence ending in a full stop. Each one reads correctly inside Arabic text.
- Plural messages are checked with 0, 1, 2, 3, 11 and 100.
- Tab order and arrow keys follow the visual order.
- A search finds no physical `left`/`right` CSS, apart from listed exceptions.
- Report each check as PASS / FAIL / NOT_RUN with its evidence; never claim a result that was not observed.

## Pitfalls

- Letter spacing on Arabic text: it breaks the joined letters.
- Uppercase or italic styles used for emphasis: Arabic has neither.
- Mirroring charts, code blocks, terminals or video controls.
- A font without Arabic glyphs, so the fallback changes the line height.

## Ground rules

- Have a native speaker review the wording. A correct layout does not make a correct translation.
- Keep both locale files complete, and fail the build on a missing key.

## Output

The changed components and locale files, the screenshot pairs, and a list of what was mirrored and what was deliberately left alone.
