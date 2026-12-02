# Vendí ("Sell to Vendí"): we buy real estate

Vendí is a direct buyer of residential and commercial real estate in South Florida, with two divisions: **Vendí Residential** (homes, condos, 2–4 units, land) and **Vendí Commercial** (retail, office, mixed-use, 5+ multifamily).

## Brand, websites and signage

Signage for Vendí ("Sell to Vendí"), which will run out of the lockout room and office at 16585 NW 2nd Ave.

## Brand (first draft)
- **Name:** vendí. In Spanish, *vendí* means "I sold." The "í" is set in orange.
- **Colors:** ink `#111111`, warm paper `#F6F3EE`, "sold" orange `#FF5A1F`.
- **Type:** Archivo Black for the wordmark, Archivo Condensed for headlines, Hanken Grotesk for body text, IBM Plex Mono for labels. All are open-license fonts, shared from `16585-nw-2nd-ave/site/assets/fonts`.

## Signage (`signage/`)
All signs are designed from the website's top section: black background, a faint oversized "vendí" mark behind the text, the white "Own real estate?" headline with orange "Sell to Vendí.", and an orange contact bar.
- `Vendi-Banner-96x48in.pdf`: 8' × 4' storefront or fence banner, with the Direct / Fast / As-is / Discreet strip.
- `Vendi-Door-Decal-24x36in.pdf`: Vendí office door or window graphic, listing both divisions.
- `Vendi-Residential-Yard-Sign-24x18in.pdf`: standard corrugated yard sign: "Own a home? Sell to Vendí."

To rebuild:

```bash
node vendi/signage/build.js
```

## Confirm before printing
- Spelling and name: Vendí vs. "VendriCRE" / "VendiCRE".
- The domain SellToVendi.com, and whether it is registered.
- The phone number: (305) 735-1709, the Vendí number from the live vendicre.com site.
- If Vendí will advertise brokerage services for other owners, add the Florida broker or brokerage license line.

## Websites
| Domain | Folder | What it does |
|---|---|---|
| **VendiCRE.com** | `site/` | Main relaunched site: hero, what we buy, how it works, why Vendí, the seller-lead form and a "Now leasing: Suite 300" card. |
| **SellToVendi.com** | `selltovendi/` | v1 is redirect-only: a 301 from any path to `vendicre.com/#sell`, tagged `utm_source=selltovendi`. |

### Deploy (Netlify; you already use it for DeedGuard)
1. **VendiCRE.com:** create a new site from this repo with base directory `vendi`. `vendi/netlify.toml` publishes `site/`. Add the domain `vendicre.com` (and `www`) under Domain settings. Turn on **Forms → email notifications** so seller leads reach your inbox.
2. **SellToVendi.com:** create a second site from this repo with base directory `vendi/selltovendi`. Add the domain `selltovendi.com`. The 301 lives in `vendi/selltovendi/netlify.toml`.
   - **Simpler alternative:** use your domain registrar's "URL forwarding" (301) from selltovendi.com to `https://vendicre.com/#sell`. That needs no hosting at all.
3. **Accented domain:** if the registered domain really contains an accent (vendícre.com), it is an internationalized domain (punycode `xn--…`). The site links currently use plain `vendicre.com`; update them if the accented version is the real one.
