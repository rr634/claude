# Eight at Rio — 4′ × 4′ pre-sale signs

Two designs, each provided as a full-size print PDF and editable HTML source.

| File | Design |
|---|---|
| `sign-a-rendering-48x48-print.pdf` | Light: the entry rendering across the top, with the wordmark, key facts and QR code below |
| `sign-b-perforated-48x48-print.pdf` | Dark: an all-vector perforated-steel pattern behind the wordmark, with the pitch and the QR code on a light panel |

## Print specs

- **Artboard:** 48.5″ × 48.5″ = 48″ × 48″ finished size plus **0.25″ bleed** on every side.
  Text and the QR code sit inside a 1.5″ safe margin.
- **Sign A** uses the rendering upscaled to about 97 ppi at full size. That's fine for a sign read
  from several feet away, but ask the printer to proof it. **Sign B** is all vector and stays sharp at any size.
- **Material:** 3 mm ACM (aluminum composite) or 4–10 mm coroplast. Use a matte or luster
  laminate, not gloss, because glare on the QR code stops it from scanning in direct sun.
- **Color:** convert to CMYK at the printer. Keep the QR code pure dark on light; don't invert it or add a tint.

## QR code

- Points to **https://rio8.com/?src=sign**. Interest-list sign-ups from the sign arrive tagged
  "Source: sign", with "(sign QR)" in the subject line.
- `assets/qr-rio8-sign.svg` is the vector version and `assets/qr-rio8-sign.png` is a 3000 px version with
  a quiet zone. The code is 29 × 29 modules at error-correction level Q. At about 13–14″ on the sign it
  scans from roughly 10–12 ft.
- Both sign renders decoded correctly in testing. **The code only works once rio8.com is live.**
  Test it with two or three phones on the printer's proof before the full run.

## Re-rendering

Edit the HTML, then print to PDF at 48.5″ × 48.5″ with background graphics on (Chromium), or hand
the HTML or PDF to a designer to rebuild in Illustrator or InDesign.
