# Quality gates

- [ ] DOCX opens and original is preserved separately.
- [ ] Inventory of content, equations, images, tables, notes and sections reconciled.
- [ ] Persian/Latin fonts and script-specific sizes checked.
- [ ] All numbered headings and their TOC entries use native fields/lists; no duplicated numbering.
- [ ] Asymmetrical RTL labels checked in Word or equivalent renderer.
- [ ] TOC, figures list and tables list retain updateable fields and matching caption sequences.
- [ ] All pages rendered and inspected where possible; headers, footers, borders and heading glyphs remain inside permitted bounds.
- [ ] Tables fit margins, header rows repeat, captions stay adjacent.
- [ ] Equations and footnotes remain editable; no missing media or broken links.
- [ ] Bibliography and citations checked; no unsupported claims or fabricated results.
- [ ] Report any checks not completed, including Word-specific rendering differences.

Regression cases: heading 4 with children 1 and 2; third-level child 1 of section 2; long headings with two-digit counters; page border on cover and all sections; captions wrapping across lines; table spanning pages; mixed Persian and English footnote. Add new headings and captions on a disposable copy and refresh fields to test future editability.

## Mandatory regression checks before release
- [ ] Every requested section reconciled with its approved revision, including tables, equations, figures and citations.
- [ ] Level-3 numbering inside border; compare asymmetrical labels and two-digit labels in body and refreshed TOC.
- [ ] No broken glyphs, split model names, reversed mixed-script labels or corrupted matrix symbols.
- [ ] SVG assets actually embedded, fallback renders, outlined glyphs visually correct, source retained.
- [ ] Each additional reference supports a specific claim and has verified bibliographic metadata; no arbitrary citation quota.
- [ ] Handbook edition and exact rules recorded; unresolved discrepancies listed.
- [ ] Final package validated after last edit, with missing fonts and unavailable Word rendering explicitly reported.
