# Eight at Rio — brochure

An 8-page landscape brochure, 11″ × 8.5″ trim, laid out for saddle-stitch binding.

| File | Use |
|---|---|
| `Eight-at-Rio-Brochure-print-bleed.pdf` | Send to the printer: 11.25″ × 8.75″ pages, 0.125″ bleed on every side |
| `Eight-at-Rio-Brochure-screen.pdf` | Email or on-screen: trimmed 11″ × 8.5″ pages |
| `preview/page-1.jpg` … `page-8.jpg` | Quick previews |

Pages: 1 cover · 2 the idea · 3 architecture · 4 site plan · 5 residences (models and allocation)
· 6 interiors · 7 options and Rio Vista · 8 back cover with QR code and disclosures.

## Editing

- Edit `brochure.template.html`, then run `python3 build.py`. That writes `brochure.html`, pulling the
  site plan drawing and the residence data (`MODELS` / `UNITS`) from `../site/index.html`, so the
  brochure and the website always show the same numbers.
- Re-render by printing `brochure.html` to PDF in Chromium with background graphics on.
  Add `?screen` to the URL for the trimmed, no-bleed version.

## Print notes

- Recommended stock: 100 lb cover (or 80 lb cover plus 100 lb text), matte or silk, with soft-touch laminate on the cover.
- Renderings are from the presentation board. The smaller interior and architecture images are about
  100–150 ppi at their printed size, so ask for a hard proof. Higher-resolution renderings would improve them.
- The back-cover QR code points to **https://rio8.com/?src=brochure**, so interest-list sign-ups arrive
  tagged "Source: brochure". It only works once rio8.com is live.
