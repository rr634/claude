# Majestic Realty LLC — website

Static website for Majestic Realty LLC (Davie, FL), led by Joelle Eisner.
Domain: https://majesticrealtyllc.com (canonical URLs, sitemap.xml and robots.txt point here).
Refined editorial design inspired by luxury-brokerage sites: black and
white palette, serif display type (Cormorant Garamond) with Inter, full-bleed
photography, tabbed property search, saveable listings, neighborhood guide,
payment estimator and valuation / inquiry forms.

No build step — plain HTML/CSS/JS in `site/`. Open `site/index.html` or serve it:

    cd majestic/site && python3 -m http.server 8000

## Pages
- `index.html` — home
- `listings.html` — all properties; filter/sort/search/saved (`?cat=buy|rent|commercial&q=pool`)
- `sell.html` — seller process, home-value form, FAQ
- `commercial.html` — commercial services + listings
- `about.html` — Joelle Eisner, team, values
- `contact.html` — contact details + inquiry form
- `property.html` — property detail page (`?id=N`), built from the `LISTINGS` data
- `privacy.html` — privacy policy (template; review before launch)
- `404.html` — not-found page

## Fill in before launch
1. **Phone & email** — `site/js/main.js`, `SITE` object at the top (used on every page).
2. **Form delivery** — set `SITE.formEndpoint` to a Formspree/Basin/Getform URL; otherwise the form opens the visitor's email app.
3. **Listings** — `LISTINGS` array in `site/js/main.js`. Current entries (prices included) are SAMPLES, labeled "Sample" on the cards. Remove the `badge--sample` span in `cardHTML()` once real.
4. **Office address** — `site/contact.html` (`[Street address…]`).
5. **Joelle Eisner** — headshot is in (`site/img/joelle-eisner.jpg`, upscaled from a 260×208 original; swap in a high-resolution version for sharper display), confirm title ("Team Leader"), confirm the quote on the home page ("Every client deserves clear advice…") is OK to attribute to her, and add bio in `about.html`.
6. **Team** — placeholder members in `about.html`.
7. **Photos** — pages currently hotlink free-license Unsplash stock photos as stand-ins (listing photos: `PHOTO` map in `site/js/main.js`; page photos: the `images.unsplash.com` URLs in each HTML file). Replace with real listing/office photography. Any photo that fails to load falls back to a neutral panel with the M monogram.
8. **License line** — footer states "Licensed Real Estate Broker, State of Florida"; confirm wording / add license number.
