# Majestic Realty LLC — website

Static website for Majestic Realty LLC (Davie, FL), led by Joelle Eisner.
Playful-editorial design (big serif type, bold color, stickers and badges):
homes, ranches, rentals and commercial. Features a rotating hero headline,
tabbed search, "pick your vibe" tiles, saveable favorites (stored in the
visitor's browser), neighborhood guide, mortgage calculator and
home-value lead forms.

No build step — plain HTML/CSS/JS in `site/`. Open `site/index.html` or serve it:

    cd majestic/site && python3 -m http.server 8000

## Pages
- `index.html` — home
- `listings.html` — all properties; filter/sort/search/saved (`?cat=buy|rent|commercial&q=pool`)
- `sell.html` — seller process, home-value form, FAQ
- `commercial.html` — commercial services + listings
- `about.html` — Joelle Eisner, team, values
- `contact.html` — contact details + inquiry form

## Fill in before launch
1. **Phone & email** — `site/js/main.js`, `SITE` object at the top (used on every page).
2. **Form delivery** — set `SITE.formEndpoint` to a Formspree/Basin/Getform URL; otherwise the form opens the visitor's email app.
3. **Listings** — `LISTINGS` array in `site/js/main.js`. Current entries (prices included) are SAMPLES, labeled "Sample" on the cards. Remove the `badge--sample` span in `cardHTML()` once real.
4. **Office address** — `site/contact.html` (`[Street address…]`).
5. **Joelle Eisner** — headshot (`site/img/joelle-eisner.jpg`; see comments in `index.html` / `about.html`), confirm title ("Team Leader"), confirm the quote on the home page is OK to attribute to her, and add bio in `about.html`.
6. **Team** — placeholder members in `about.html`.
7. **Photos** — artwork in `site/img/*.svg` are illustrations; swap for real property photography when available.
8. **License line** — footer states "Licensed Real Estate Broker, State of Florida"; confirm wording / add license number.
