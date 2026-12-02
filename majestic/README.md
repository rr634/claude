# Majestic Realty LLC — website

Static website for Majestic Realty LLC (Davie, FL), led by Joelle Eisner.
Commercial-brokerage layout: hero + property search, property-type tiles,
featured listings, services, market map, process, leadership, CTA.

No build step — plain HTML/CSS/JS in `site/`. Open `site/index.html` or serve it:

    cd majestic/site && python3 -m http.server 8000

## Pages
- `index.html` — home
- `listings.html` — properties, filterable by type and status (`?type=office&status=For Sale`)
- `services.html` — services + FAQ
- `about.html` — firm story, Joelle Eisner, team
- `contact.html` — contact details + inquiry form

## Fill in before launch
1. **Phone & email** — `site/js/main.js`, `SITE` object at the top (used on every page).
2. **Form delivery** — set `SITE.formEndpoint` to a Formspree/Basin/Getform URL; otherwise the form opens the visitor's email app.
3. **Listings** — `LISTINGS` array in `site/js/main.js`. Current entries are SAMPLES (and labeled "Sample" on the cards). Remove the "Sample" tag in `cardHTML()` once real.
4. **Office address** — `site/contact.html` (`[Street address…]`).
5. **Joelle Eisner** — headshot (`site/img/joelle-eisner.jpg`; see comments in `index.html` / `about.html`), confirm title ("Team Leader"), and add bio in `about.html`.
6. **Team** — placeholder members in `about.html`.
7. **Photos** — artwork in `site/img/*.svg` are illustrations; swap for real property photography when available.
8. **License line** — footer states "Licensed Real Estate Broker, State of Florida"; confirm wording / add license number.
