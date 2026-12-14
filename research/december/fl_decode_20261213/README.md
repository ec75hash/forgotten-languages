# Forgotten Languages, 13 December 2026

Open the single-page edition in a browser. The complete post comes first. Its full-length image preview uses the same text, a new cover and all four transcribed figures. The original FL page is linked from the header. The former local filename also opens this edition.

Below the post, each of the five English passages sits directly above the corresponding lines of the Opus 5.5 system card. Shared words are marked in gold. Hovering highlights a pair. Clicking or tapping shows the neighboring words, the positions in each text and a link to the PDF page. Keyboard readers can use Tab and the arrow keys. Escape closes a word note. Everything needed to read the comparison is already on the page.

## Sources

The December 13 study and its source record supply the article and the report. The PDF excerpts are on pages 126, 3, 123, 123 and 125 in FL reading order. The word data records each position. Each links entry gives the FL word index, excerpt word index, both starting indices of the matching phrase, and its length. These indices start at zero. Display numbers and PDF page word ranges start at one.

We matched 240 of 252 words within the five English passages. The other twelve belong to two openings. This figure describes only these passages. The 35 words in paragraph 15 also appear without a break on [page 131 of the Fable 5.2 and Mythos 5.2 card](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf#page=131). That second match rules out treating Opus’s four extra words as a demonstrated edit by FL. The private research edition records the evidence for every Omsari position. We use the four words in paragraphs 2 and 13 here because the first figure lets readers check the result for themselves. The closing example draws on a separate alignment from 2021, using R. Swinburne Clymer’s *Christisis* (1911), printed pages 61 and 63.

## Deliverables

- Standalone HTML works offline. External sources open online.
- Website ZIP contains the 14 static hosting files, including the full text of FL’s post. Original FL image files are excluded. The cover and prompt are documented separately.
- Reddit draft, screenshot and alt text accompany a link post. The draft refers to the reading page. No public URL has been assigned. Nothing has been published.

Keep the research folder private. It contains source copies and earlier designs. Only the single-page files above reflect the current reading.

## Rebuilding

With the two sibling studies, Python 3 and pdftotext available, run `python3 -B align_article.py` and `python3 -B build.py`. Set PUBLIC_URL to the final HTTPS directory when a canonical URL is available. Run `python3 -B preview.py` to serve the build on a temporary loopback port.

Use Node, Playwright and Chrome for previews. PW_MODULE can point to a local Playwright module. If the article layout changes, run `node look.cjs http://127.0.0.1:PORT image` and `magick output/playwright/long.png -quality 91 src/article.webp`, then rebuild. Run `node look.cjs http://127.0.0.1:PORT` for screenshots. Run `node qa.cjs http://127.0.0.1:PORT` for browser checks. Set AXE to a local axe.min.js for automated accessibility checks. Finally run `python3 -B package.py` for the Reddit preview and release verification.

See the browser results, website manifest and release checksums.
