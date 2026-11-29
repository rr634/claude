"""Add (or refresh) FAQPage structured data built from each page's own <details> FAQ.

Usage: python3 tools/faq_schema.py index.html probate.html es/index.html es/probate.html
"""
import html, json, re, sys

def text(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()

for path in sys.argv[1:]:
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'\n?<script type="application/ld\+json" id="faq-ld">.*?</script>', '', s, flags=re.S)
    qa = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', s, flags=re.S)
    if not qa:
        print(path, 'no FAQ found'); continue
    ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "inLanguage": "es" if '<html lang="es">' in s else "en-US",
          "mainEntity": [{"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(a)}} for q, a in qa]}
    block = '<script type="application/ld+json" id="faq-ld">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n</script>\n'
    s = s.replace('</head>', block + '</head>', 1)
    open(path, 'w', encoding='utf-8').write(s)
    print(path, len(qa), 'questions')
