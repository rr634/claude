# Eight at Rio — website (rio8.com)

Single-page marketing site for **Eight at Rio**: eight residences on SE 12th Street in Rio Vista,
Fort Lauderdale (Richard N. Rosa, P.A.). It was rebranded around the updated design: board-formed
concrete, perforated blackened steel, warm oak and full-height glass. Each residence has a double-height gallery about
25′ clear behind the glass, a mezzanine set at about 12′ over the rear (the living level) and an optional rooftop.

- `site/index.html` — the whole site (HTML, CSS and JS inline, no build step)
- `site/assets/` — renderings cut from the owner's presentation board, plus location photography
- `deploy/pages.yml` — GitHub Pages workflow for a dedicated `rr634/rio8` repository

## Data on the site (from the conceptual site plan)

| | Model A · Corner | Model B · Interior |
|---|---|---|
| Residences | 1, 4, 5, 8 (1 and 5 are premier corners with an elevator shown on the plan) | 2, 3, 6, 7 |
| Frontage × depth | 25′-1″ × 38′-6″ | 18′-0½″ × 38′-6″ |
| First floor / mezzanine / total | 951 / 511 / 1,462 SF | 688 / 316 / 1,004 SF |
| Car storage (with lifts) | 8 | 4 |
| Overhead door | 20′ | 12′ |

The site is 125′ × 135′, with two 40′-deep rows 90′ long, a 25′ motor court and 10′ side yards.
The per-residence figures live in the `MODELS` / `UNITS` objects at the top of the page script.
The interactive site plan and the availability table are both built from those objects.

## Layered site plan

The plan in the Site Plan section is an inline SVG with toggleable layers (configurations, car
storage, motor court, landscape, dimensions). Clicking or hovering a residence fills the detail
card. A second tab shows the aerial site-plan rendering.

## Still to confirm

- Lift placement: per the owner, the about 25′ clear volume is at the front (glass and court side), so the site plan,
  model diagrams and section show the lift bays there. The CAD plan still hatches them toward the back, so update the CAD to match.

- "Three configurations" is read as Interior (B), Corner (A) and Premier Corner (A with an elevator,
  at the street end). Confirm that matches the intent.
- Which end the elevators are on: the CAD plan shows them at the two street-end corners.
- The rooftop, the wine vault and the other customization options are shown as options. Confirm
  what's included.
- Building height and FAR for the new design (they're no longer stated on the site).
- Drive times (approximate) and the footer disclosures (have counsel confirm).

## Deploying to rio8.com (GitHub Pages)

1. Create an empty **public** repository `rr634/rio8`.
2. Put the contents of `site/` at its root (including `CNAME`) and `deploy/pages.yml` at
   `.github/workflows/pages.yml`. Push to `main`.
3. In the repository, open Settings → Pages and set Source to "GitHub Actions". Set the custom
   domain to `rio8.com`, then turn on "Enforce HTTPS".
4. Add DNS records: `A` @ → 185.199.108.153, .109.153, .110.153, .111.153, and `CNAME` www →
   rr634.github.io.

The first live form submission triggers a one-time FormSubmit activation email to the inbox in the form.
