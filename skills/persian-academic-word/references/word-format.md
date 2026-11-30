# Word formatting profile

## Typography
| Element | Persian | Latin |
|---|---|---|
| Body | B Nazanin 14 | Times New Roman 12 |
| Heading 1/2/3 | B Titr 18/16/14 | Times New Roman as appropriate |
| Captions and lists | B Nazanin 14 | Times New Roman 12 |
| Tables | B Nazanin 12–14 | Times New Roman 11–12 |
| Footnotes | B Nazanin 11 | Times New Roman 10 |
| References | B Nazanin 13 | Times New Roman 12 |
| Equations | Cambria Math | Cambria Math |
| Code | Consolas 10–11 | Consolas 10–11 |

Set complex-script and Latin font attributes separately, including sizes. Preserve requested font names if unavailable; never distribute proprietary font files. Persian prose uses RTL and justified alignment; standalone English, code and English bibliography use LTR. Use consistent spacing, normally 1.15, and Persian half-spaces.

## Layout and border
Prefer the institution's margins; otherwise A4 with right 3 cm and other margins 2.5 cm. Apply native single-line 0.5 pt dark gray borders to all sections, including front matter. Start around 22 pt from page edge, then adjust against actual page geometry. Keep headers, footers, page numbers, tables and heading labels within the border. Use proper section/page breaks and keep headings with following content.

## RTL numbering regression
Use native multilevel list definitions linked to Heading 1–3. Reset lower levels on parent changes. For chapter 4, visual labels must be 1-4, 2-4, 1-2-4 (chapter digit at right). Do not assume logical XML order equals rendered order. Check asymmetrical examples in body and TOC. Preserve automatic counters. Set list alignment, paragraph direction and indentation together; inspect rightmost glyphs. If labels protrude, reserve sufficient right inset for widest label and verify actual rendered bounds. Never fix by adding manual spaces or converting to static numbers. Avoid applying one universal inset blindly across templates.

## Fields and lists
Use a real TOC field for heading levels 1–3, and separate TOC caption fields for figures and tables based on matching SEQ identifiers. Captions use Persian labels شکل and جدول, concise scientific titles, figures below and tables above unless institutional rules override. Preserve hyperlinks and bookmarks. Right-align titles and place page numbers at left with dot leaders; indent by level. Keep native fields intact after updating cached results. Page numbers use PAGE fields. On Word, update all three lists via Update entire table; verify section-based numbering. Do not report cached page numbers as guaranteed across rendering engines.

## Tables, figures, equations
Keep native tables editable, repeat headers and prevent avoidable split rows. Fit widths to available content area; keep captions with objects. Preserve image aspect ratio and use print-quality raster or vector assets. Persian diagram labels B Nazanin, English Times New Roman where available. Preserve editable equation objects and define symbols. Do not replace equations or pages with screenshots. Add actual native footnotes for first-use English equivalents when useful, avoiding duplicates. Preserve technical identifiers, model names and code.

## Word-specific regression requirements
Check native w:bidi, w:lvlJc, w:ind and numbering-linked styles jointly; reserve a right-side label area inside the content box, with hanging indentation in the correct direction. Test long level-3 labels and compare the body, navigation pane and refreshed TOC. Inspect actual Microsoft Word rendering when available; LibreOffice is not equivalent evidence. Use separate complex-script font attributes and sizes.
Use readable Persian words such as پوشش، خارج از محور، نیازمند بررسی and پیشنهادی in evidence matrices when glyph support is uncertain. Keep the legend consistent and never turn unknown evidence into a negative finding. For narrow columns, use landscape sections or shorter defined labels instead of breaking technical terms.
Use SVG with shaped text converted to paths, embedded in DOCX with a compatible PNG fallback; preserve editable SVG source separately. Validate viewBox, aspect ratio, clipping, Persian joining and numerals. Never claim a particular font was used if unavailable.
