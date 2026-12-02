# 16585 NW 2nd Ave: Suite 300 leasing site

> **Dec 2 2026:** the front-left room of Suite 300 (approx. 10'3" × 13'3") has been removed from the offering. The site now shows **±1,500 SF**, an estimate made by subtracting that room from the 1,640 SF BOMA figure. **Ask Marc Huffman for a revised BOMA calculation** and replace ±1,500 with the exact number, including in the base-rent math.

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
