"""Writes the APEX-style landscape one-pagers (medical + office editions).

Output: marketing/one-pager-medical.html, marketing/one-pager-office.html
Render to PDF with: node tools/build_marketing.js
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = "../site/assets/"

EDITIONS = {
    "medical": dict(
        uses="MEDICAL / DENTAL / OFFICE",
        title="Built for a medical or dental practice",
        intro="Suite 300 is the end-cap corner of a two-story building that new ownership is fully renovating. "
              "Patients walk in through the suite's own double doors on NW 2nd Ave, and a rear door handles staff and deliveries.",
        bullets=[
            "Fits <b>4 operatories or exam rooms</b>, plus sterilization or lab, a doctor's office, a break room and reception",
            "Existing plumbing and an ADA restroom",
            "End-cap corner suite with its own street entrance and a rear door",
            "On NW 2nd Ave (SR-9), minutes from I-95 and the Golden Glades Interchange",
            "<b>Room to grow:</b> an additional ±1,000 SF of offices directly above, available as needed",
        ],
        fit="Medical · Dental · Chiropractic · Therapy",
        plan="testfit-dental.svg", plan_label="Dental test-fit: 4 operatories",
    ),
    "office": dict(
        uses="PROFESSIONAL OFFICE",
        title="A corner office with its own front door",
        intro="Suite 300 is the end-cap corner of a two-story building that new ownership is fully renovating. "
              "Clients walk in through the suite's own double doors on NW 2nd Ave, and a rear door gives staff a private entrance.",
        bullets=[
            "Fits <b>3 private offices</b>, an <b>open workspace for 6</b> and a <b>conference room for 8</b>",
            "Reception at the street entrance, a break room and an ADA restroom",
            "End-cap corner suite with its own street entrance and a rear door",
            "On NW 2nd Ave (SR-9), minutes from I-95 and the Golden Glades Interchange",
            "<b>Room to grow:</b> an additional ±1,000 SF of offices directly above, available as needed",
        ],
        fit="Law · Insurance · Tax &amp; Accounting · Real Estate · Staffing",
        plan="testfit-office.svg", plan_label="Office test-fit: 3 offices, open workspace, conference",
    ),
}

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<title>Suite 300 For Lease ({edition}): 16585 NW 2nd Ave</title>
<style>
  @font-face{{font-family:"Hanken Grotesk";src:url({A}fonts/hanken-grotesk-latin-wght-normal.woff2) format("woff2");font-weight:100 900}}
  @font-face{{font-family:"Archivo";src:url({A}fonts/archivo-latin-wdth-normal.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%}}
  @font-face{{font-family:"Plex Mono";src:url({A}fonts/ibm-plex-mono-latin-500-normal.woff2) format("woff2");font-weight:500}}
  @page{{size:11in 8.5in;margin:0}}
  *{{box-sizing:border-box;margin:0;padding:0}}
  :root{{--navy:#0a1240;--blue:#295cd6;--ink:#1a2033;--muted:#5a6275;--line:#dfe3ec;--mist:#f4f6fa}}
  html,body{{width:11in;height:8.5in}}
  body{{font-family:"Hanken Grotesk",Helvetica,Arial,sans-serif;color:var(--ink);font-size:9pt;line-height:1.42;-webkit-print-color-adjust:exact;print-color-adjust:exact;position:relative;overflow:hidden;display:grid;grid-template-columns:3.7in 1fr}}
  .h{{font-family:"Archivo",sans-serif;font-stretch:72%;font-weight:800;text-transform:uppercase;line-height:.98}}
  .mono{{font-family:"Plex Mono",ui-monospace,monospace;text-transform:uppercase;letter-spacing:.08em}}
  /* left navy panel */
  aside{{background:var(--navy);color:#fff;padding:.42in .4in .34in;display:flex;flex-direction:column;position:relative}}
  aside .logo{{height:.5in;width:auto;align-self:flex-start}}
  .tagrow{{display:flex;align-items:center;gap:.12in;margin-top:.42in}}
  .tag{{background:var(--blue);font-weight:800;font-size:12pt;padding:.06in .14in}}
  .tagrow .mono{{font-size:7pt;color:#c9d2ee}}
  .suite{{font-size:44pt;margin-top:.18in}}
  .addr{{font-size:20pt;margin-top:.06in}}
  .city{{font-size:7.2pt;color:#c9d2ee;margin-top:.08in}}
  .sf{{margin-top:.3in;display:flex;align-items:baseline;gap:.1in}}
  .sf .n{{font-size:38pt;white-space:nowrap}}
  .sf .mono{{font-size:7pt;color:#c9d2ee}}
  .rate{{background:var(--blue);margin-top:.2in;padding:.16in .2in}}
  .rate .mono{{font-size:6.8pt;color:#dfe6fb}}
  .rate .v{{font-size:25pt;margin:.04in 0 .03in}}
  .who{{margin-top:auto;border-top:1px solid rgba(255,255,255,.18);padding-top:.16in}}
  .who .name{{font-size:15pt}}
  .who .mono{{font-size:6.6pt;color:#9fb0e0;margin:.03in 0 .08in}}
  .who .c{{font-size:8.6pt;line-height:1.6;color:#e6eafa}}
  .who .c b{{color:#fff;font-size:11pt}}
  /* right content */
  main{{padding:.42in .42in .6in .4in;display:grid;grid-template-columns:1fr 3.05in;gap:.26in;position:relative}}
  .eyebrow{{font-size:7pt;color:var(--blue);display:flex;align-items:center;gap:.08in}}
  .eyebrow::before{{content:"";width:.25in;height:1.5px;background:var(--blue)}}
  h2{{font-size:19pt;color:var(--navy);margin:.05in 0 .1in}}
  p.intro{{color:#323a4f;margin-bottom:.1in}}
  ul.hl{{list-style:none;margin:0 0 .14in}}
  ul.hl li{{padding:.045in 0 .045in .16in;position:relative;border-bottom:1px solid var(--line)}}
  ul.hl li::before{{content:"";position:absolute;left:0;top:.1in;width:.065in;height:.065in;background:var(--blue)}}
  table{{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}}
  th{{background:var(--navy);color:#fff;text-align:left;font-family:"Plex Mono",monospace;font-weight:500;font-size:6.6pt;letter-spacing:.1em;text-transform:uppercase;padding:.06in .1in}}
  td{{padding:.05in .1in;border-bottom:1px solid var(--line);font-size:8.4pt}}
  td:first-child{{font-family:"Plex Mono",monospace;font-size:6.6pt;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}}
  td:last-child{{text-align:right;font-weight:700;color:var(--navy)}}
  .fit{{margin-top:.12in;font-size:8pt;color:#323a4f}}
  .fit .mono{{font-size:6.6pt;color:var(--blue);display:block;margin-bottom:.02in}}
  figure{{border-left:1px solid var(--line);padding:0 0 0 .14in;display:flex;flex-direction:column;align-items:center;justify-content:center}}
  figure img{{width:100%;height:auto;max-height:6.6in;object-fit:contain}}
  figcaption{{font-size:6.4pt;color:var(--muted);margin-top:.05in;text-align:center}}
  .toplogo{{position:absolute;top:.34in;right:.42in;height:.3in}}
  footer{{position:absolute;left:3.7in;right:0;bottom:0;height:.42in;border-top:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;padding:0 .42in 0 .4in;gap:.3in}}
  footer .d{{font-size:5pt;color:#8a90a0;line-height:1.3;max-width:4.3in}}
  footer .mono{{font-size:6.4pt;color:var(--navy);white-space:nowrap}}
</style></head>
<body>
<aside>
  <img class="logo" src="{A}apex-logo-white.png" alt="APEX Capital Realty">
  <div class="tagrow"><span class="tag h">For Lease</span><span class="mono">{uses}</span></div>
  <div class="suite h">Suite 300</div>
  <div class="addr h">16585 NW 2nd Ave</div>
  <div class="city mono">North Miami Beach, FL 33169 &nbsp;|&nbsp; NW 2nd Ave (SR-9)</div>
  <div class="sf"><span class="n h">1,504 SF</span><span class="mono">BOMA rentable<br>Ground-floor corner<br>+ ±1,000 SF above</span></div>
  <div class="rate">
    <div class="mono">Asking rate</div>
    <div class="v h">$40 PSF + NNN</div>
    <div class="mono">NNN est. $7.00 PSF &nbsp;·&nbsp; Available now</div>
  </div>
  <div class="who">
    <div class="name h">Josh Rosa</div>
    <div class="mono">Commercial Advisor</div>
    <div class="c"><b>(954) 815-5195</b><br>JoshRosa@ApexCapitalRealty.com<br>Office (305) 570-2600</div>
  </div>
</aside>
<main>
  <div>
    <div class="eyebrow mono">Suite 300 · Property highlights</div>
    <h2 class="h">{title}</h2>
    <p class="intro">{intro}</p>
    <ul class="hl">{bullets}</ul>
    <table>
      <tr><th colspan="2">Suite 300 at a glance</th></tr>
      <tr><td>Size</td><td>1,504 SF (BOMA)</td></tr>
      <tr><td>Asking rent</td><td>$40.00 / SF / YR NNN</td></tr>
      <tr><td>Base rent</td><td>≈ $5,013 / month</td></tr>
      <tr><td>Est. NNN</td><td>$7.00 / SF (≈ $877 / mo)</td></tr>
      <tr><td>Term</td><td>Negotiable</td></tr>
      <tr><td>Expansion</td><td>+ ±1,000 SF offices above</td></tr>
      <tr><td>TI allowance</td><td>Negotiable</td></tr>
      <tr><td>Zoning · Parking</td><td>BU-2 · On-site lot</td></tr>
      <tr><td>Building</td><td>5,711 SF · 2 stories · renovated</td></tr>
    </table>
    <div class="fit"><span class="mono">Ideal for</span>{fit}</div>
  </div>
  <figure>
    <img src="{A}{plan}" alt="{plan_label}">
    <figcaption>{plan_label}. Illustrative only, not to scale.</figcaption>
  </figure>
</main>
<footer>
  <div class="d">The information herein has been obtained from sources believed reliable but is not guaranteed. Areas are BOMA calculations; test-fit plans are illustrative only. NNN is an estimate, subject to annual reconciliation. Subject to change, prior lease or withdrawal without notice.</div>
  <div class="mono">Josh Rosa &nbsp;|&nbsp; (954) 815-5195 &nbsp;|&nbsp; JoshRosa@ApexCapitalRealty.com</div>
</footer>
</body></html>
"""

for k, e in EDITIONS.items():
    html = TEMPLATE.format(A=A, edition=k, uses=e["uses"], title=e["title"], intro=e["intro"],
                           bullets="".join(f"<li>{b}</li>" for b in e["bullets"]),
                           fit=e["fit"], plan=e["plan"], plan_label=e["plan_label"])
    out = ROOT / "marketing" / f"one-pager-{k}.html"
    out.write_text(html)
    print("wrote", out)
