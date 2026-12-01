"""Builds brochure.html from the template, pulling the site plan SVG and plan data/builder from ../site/index.html
so the brochure always matches the website. Run: python3 build.py"""
import pathlib
here = pathlib.Path(__file__).parent
site = (here / '../site/index.html').read_text()
a = site.index('<svg id="sitePlan"'); b = site.index('</svg>', a) + 6
j0 = site.index('  // ---- Residence data'); j1 = site.index('  // ---- Plan interactions')
tpl = (here / 'brochure.template.html').read_text()
out = tpl.replace('{{SITEPLAN_SVG}}', site[a:b]).replace('{{PLAN_JS}}', site[j0:j1])
(here / 'brochure.html').write_text(out)
print('wrote brochure.html')
