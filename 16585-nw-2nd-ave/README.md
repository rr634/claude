# 16585 NW 2nd Ave: Suite 300 leasing site

> **Suite 300 = 1,504 SF (BOMA).** That is 1,640 SF less the 13'3" × 10'3" front-left office (135.8 SF), which is no longer part of Suite 300. The sign says ±1,500 SF so it stays easy to read.

A one-page leasing website for Suite 300, the ground-floor corner suite at 16585 NW 2nd Ave, North Miami Beach, FL 33169. The page is `site/index.html`, a self-contained file with no build step. Its images are in `site/assets/`.

## Data sources
- **BOMA areas**: Marc Huffman (Affordable Floor Plans), email of Aug 11 2026. The 1st floor has 4,010 SF rentable, the 2nd floor 1,701 SF, for 5,711 SF in total.
- **Suite breakdown**: Josh Rosa (APEX), email of Aug 19 2026. Suite 100 is 1,221 SF, Suite 150 is 920 SF, Suite 300 is 1,640 SF, the micro office is 229 SF, and the 1st floor totals 4,010 SF.
- **Floor plans**: from Affordable Floor Plans (PBM, LLC). Their terms grant a one-year, non-exclusive marketing license once paid in full. Renew it before Aug 2027 if the site is still live.
- **Leasing contact**: Josh Rosa, APEX Capital Realty, mobile (954) 815-5195, office (305) 570-2600, JoshRosa@ApexCapitalRealty.com.

## Confirm before launch
- The asking rent is **$40/SF/YR NNN**, taken from the earlier public listing. Confirm it for Suite 300.
- The availability is shown as **"Now"**.
- Add exterior photos of the corner and storefront if you have them.
- The form opens the visitor's email app addressed to Josh. To capture submissions instead, switch it to Formspree or Netlify Forms.

## Furnished test-fit plans
`site/assets/testfit-dental.svg` and `testfit-medical.svg` are illustrative furnished layouts with 4 operatories or exam rooms. Regenerate them with:

```bash
python3 tools/build_testfit.py
```

## APEX brand theme
The website, one-pagers and sign follow the APEX Capital Realty look, taken from the APEX offering memorandum Josh sent:
- **Colors:** navy `#0A1240` and royal blue `#295CD6`.
- **Logo:** `site/assets/apex-logo-white.png` and `apex-logo-navy.png`, extracted from the OM cover.
- **Fonts** (open licenses, in `site/assets/fonts/`): Hanken Grotesk for body text and Archivo Condensed for headlines. Archivo stands in for APEX's paid Roc Grotesk Condensed. IBM Plex Mono is used for labels.

**Get Josh's or APEX's approval before publishing anything with their logo.**

## Marketing files (`marketing/`)
- `16585-Suite300-OnePager-Medical.pdf`: landscape letter, medical and dental edition (dental test-fit).
- `16585-Suite300-OnePager-Office.pdf`: landscape letter, general office edition (office test-fit).
- `16585-Suite300-Sign-96x48in.pdf`: the 8' × 4' storefront sign.

To rebuild:

```bash
python3 tools/build_testfit.py && python3 tools/build_onepagers.py && node tools/build_marketing.js
```
