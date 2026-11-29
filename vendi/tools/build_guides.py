"""Build the seller guides (answer-first articles) from index.html's header and footer.

Usage: python3 tools/build_guides.py .   (run from the repository root)

Each guide opens with a short direct answer, which is what search engines and
AI assistants quote, then the detail, an FAQ (also emitted as FAQPage
structured data), and a disclaimer.
"""
import html, json, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
SITE = 'https://vendicre.com/'
UPDATED = '2026-11-29'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
DISCLAIMER = ('Vend&iacute; is a real estate buyer and brokerage, not a law firm. This guide is general information about '
              'Florida commercial real estate, not legal or tax advice. Laws change and every property is different, so '
              'please talk to a Florida attorney about your specific situation.')

GUIDES = [
  {
    'slug': 'sell-commercial-property-holdover-tenant-florida',
    'title': 'How to Sell a Commercial Property With a Holdover Tenant in Florida',
    'short': 'Selling with a holdover tenant',
    'desc': 'Yes, you can sell a Florida commercial property with a holdover tenant in place. Here are your options, what buyers will ask for, and how a cash buyer can take the tenant as-is.',
    'answer': ('Yes. You can sell a Florida commercial property with a holdover tenant still in possession. The tenant '
               'stays with the property, so the buyer inherits the situation. You have two realistic paths: resolve it '
               'first (a new lease, a negotiated move-out, or an eviction), or sell to a buyer who accepts the tenant '
               'as-is and prices it in. Lender-financed buyers usually want the situation resolved first, which is why '
               'a cash buyer that takes holdovers as-is is often the fastest way out.'),
    'body': '''
<h2>What is a holdover tenant?</h2>
<p>A holdover tenant is a tenant who stays in the space after the lease term ends, without a new lease. In commercial
property this is common: a lease expires, the tenant keeps paying (or stops paying), and nobody signs anything new.
Nonresidential tenancies in Florida are governed by Part I of Chapter 83 of the Florida Statutes, which addresses
situations like holding over and removing a tenant. Depending on the facts, a landlord who has demanded possession may
be entitled to remedies such as double rent, but whether those apply to your property is a question for your attorney.</p>

<h2>Why holdover tenants scare most buyers</h2>
<ul>
  <li><b>Uncertain income.</b> A buyer can&rsquo;t underwrite rent that isn&rsquo;t backed by a signed lease.</li>
  <li><b>Lender requirements.</b> Commercial lenders usually require signed leases and tenant estoppel certificates.
  A holdover often can&rsquo;t provide either, so the buyer&rsquo;s financing stalls.</li>
  <li><b>Time and cost to resolve.</b> If the tenant must be removed, the buyer is pricing in legal fees, lost rent,
  and months of delay.</li>
  <li><b>Late surprises.</b> Holdovers often surface during due diligence, which is when buyers cut the price or walk.</li>
</ul>

<h2>Your options, side by side</h2>
<div class="compare-wrap"><table class="compare">
  <thead><tr><th></th><th>Resolve first, then list</th><th class="us">Sell as-is to a cash buyer</th></tr></thead>
  <tbody>
    <tr><td>Best when</td><td>The tenant is cooperative and you have time</td><td class="us">The tenant won&rsquo;t sign or won&rsquo;t leave, or you need certainty</td></tr>
    <tr><td>Timeline</td><td>Months to negotiate or evict, then a full marketing period</td><td class="us">Weeks, on your closing date</td></tr>
    <tr><td>Your cost</td><td>Legal fees, lost rent, commissions</td><td class="us">Priced into the offer; no commissions</td></tr>
    <tr><td>Price</td><td>Potentially higher once stabilized</td><td class="us">Reflects the risk the buyer takes on</td></tr>
  </tbody>
</table></div>

<h2>What any buyer will ask you for</h2>
<ol>
  <li>The expired lease (if there is one) and any amendments or side letters.</li>
  <li>A rent ledger showing what the tenant has actually paid since the lease ended.</li>
  <li>Security deposit records.</li>
  <li>Copies of any notices or demands you&rsquo;ve sent, and any court filings.</li>
  <li>An estoppel certificate, if the tenant will sign one. Many holdovers won&rsquo;t, which is fine for an as-is buyer.</li>
</ol>
<p>Missing paperwork doesn&rsquo;t have to stop a sale. A buyer experienced with problem tenancies can rebuild the picture
from bank deposits and a conversation with the tenant.</p>

<h2>How Vend&iacute; handles holdover tenants</h2>
<p>We buy South Florida commercial property with holdover tenants, month-to-month tenants, and handshake arrangements in
place. We price the situation in up front, buy as-is, and deal with the tenancy after closing, so you don&rsquo;t have to
paper anything or evict anyone first. We&rsquo;re focused on Miami-Dade, Broward, and Palm Beach and buy throughout Florida.</p>
''',
    'faq': [
      ('Can I sell my building if the tenant’s lease has expired?', 'Yes. The sale can close with the tenant in possession. The buyer takes the property subject to the tenancy, so what matters is finding a buyer willing to accept it, or resolving the tenancy before you sell.'),
      ('Do I have to evict a holdover tenant before selling?', 'No. Eviction is one option, but it takes time and money. Many sellers instead sell to a cash buyer who accepts the tenant as-is and handles the tenancy after closing.'),
      ('Will a holdover tenant lower my sale price?', 'Often, yes, because the buyer is taking on uncertain income and possible legal costs. A buyer who regularly handles holdovers can price that risk more precisely than one who simply fears it.'),
    ],
  },
  {
    'slug': 'sell-inherited-commercial-property-florida-probate',
    'title': 'Selling Inherited Commercial Property in Florida: A Probate Guide',
    'short': 'Selling inherited property in probate',
    'desc': 'How to sell a commercial property you inherited in Florida: who has authority to sell, when court approval is needed, LLC and trust ownership, and timelines.',
    'answer': ('In Florida, a commercial property owned by someone who has died usually has to go through probate before it '
               'can be sold, unless it was held in a trust, an LLC, or another form that passes outside probate. Once the '
               'court appoints a personal representative and issues Letters of Administration, the personal representative '
               'can generally sign a contract to sell. Some sales need court approval first, depending on the will and the '
               'type of administration. A cash buyer can sign a contract that fits the court’s timeline and buy the '
               'property as-is, so the estate doesn’t have to manage, repair, or clean it out first.'),
    'body': '''
<h2>Step 1: Find out how the property is titled</h2>
<p>This one question changes everything about the sale:</p>
<ul>
  <li><b>In the deceased owner&rsquo;s individual name:</b> it generally passes through probate.</li>
  <li><b>In a revocable or living trust:</b> the successor trustee can often sell without probate.</li>
  <li><b>In an LLC or corporation:</b> very common for commercial property. The LLC still owns the building, so the
  property itself may not need probate. What passes through the estate is the ownership interest in the LLC, and the
  operating agreement controls who can sign.</li>
  <li><b>Jointly with right of survivorship:</b> it may pass directly to the surviving owner.</li>
</ul>
<p>A title search, which any title company can run, answers this quickly.</p>

<h2>Step 2: Get someone with authority to sell</h2>
<p>If the property is in probate, the court appoints a personal representative (often called an executor) and issues
<b>Letters of Administration</b>. Whether the personal representative needs a separate court order to sell depends largely
on whether the will grants a power of sale. Florida also offers <b>summary administration</b>, a shorter process
generally available for smaller estates or when the owner died more than two years ago. The estate&rsquo;s attorney will
know which applies.</p>

<h2>Step 3: Keep the property stable in the meantime</h2>
<ul>
  <li>Confirm the <b>property insurance</b> is still in force. Policies can lapse or exclude vacant buildings.</li>
  <li>Keep up with <b>property taxes</b> and any <b>mortgage payments</b> to avoid penalties and default.</li>
  <li>Collect rent and keep records. Tenants keep their lease rights after an owner dies.</li>
  <li>Watch for <b>code enforcement</b> notices, which add up quickly on vacant property.</li>
</ul>

<h2>Step 4: Choose how to sell</h2>
<p><b>Listing</b> with a commercial broker can bring a higher price for a stabilized, well-leased property, but it takes
months and usually needs repairs, cleanout, and cooperation from every heir. <b>A cash sale</b> to a direct buyer trades
some price for speed and certainty: no repairs, no showings, tenants and contents included, and a closing date that fits
the court&rsquo;s timeline. When heirs disagree, a firm written cash number often gives everyone something concrete to
agree on.</p>

<h2>How long does it take?</h2>
<p>Summary administration can move relatively quickly. Formal administration commonly takes several months to a year
or more. A cash sale doesn&rsquo;t speed up the court, but it removes the time otherwise spent repairing, listing, and
waiting for a financed buyer.</p>

<h2>How Vend&iacute; helps estates</h2>
<p>We buy commercial property from estates, personal representatives, heirs, and trusts across Florida, as-is, with
tenants in place, at any stage of probate. We work alongside the estate&rsquo;s attorney, and our team&rsquo;s background
in title, mortgage, and brokerage helps the real estate side close cleanly. <a href="probate.html">See how we work with estates &rarr;</a></p>
''',
    'faq': [
      ('Can an heir sell inherited property before probate is finished?', 'Usually not on their own. The person with authority to sell is typically the court-appointed personal representative. Once Letters of Administration are issued, the estate can generally sign a contract, sometimes subject to court approval.'),
      ('Does commercial property owned by an LLC go through probate?', 'Often not directly. The LLC continues to own the property. What passes through the estate is the deceased owner’s interest in the LLC, and the operating agreement governs who can act. An attorney should confirm.'),
      ('Do all heirs have to agree to sell?', 'It depends on the will, the court’s orders, and who holds authority to sell. The estate’s attorney can advise. A firm written offer often helps heirs reach agreement.'),
    ],
  },
  {
    'slug': 'cash-offer-vs-listing-commercial-property-florida',
    'title': 'Cash Offer vs. Listing a Commercial Property in Florida: Which Nets More?',
    'short': 'Cash offer vs. listing',
    'desc': 'Compare selling a Florida commercial property for cash versus listing with a broker: net proceeds, timelines, risks, and the questions to ask any cash buyer.',
    'answer': ('Listing with a commercial broker often brings a higher sale price for a stabilized, well-leased property '
               'when the owner has time. A cash sale usually means a lower headline price, but no commissions, no repairs, '
               'no financing risk, and a closing in weeks rather than months. Once you subtract commissions, repairs, '
               'carrying costs, and price cuts during due diligence, the gap is often smaller than it looks, and for '
               'problem properties a cash sale can net more.'),
    'body': '''
<h2>Compare net proceeds, not headline price</h2>
<p>The number that matters is what you walk away with. Here is a <b>hypothetical example</b> for a $2,000,000 property.
The figures are illustrative only; your numbers will differ.</p>
<div class="compare-wrap"><table class="compare">
  <thead><tr><th>Hypothetical</th><th>List with a broker</th><th class="us">Sell for cash</th></tr></thead>
  <tbody>
    <tr><td>Sale price</td><td>$2,000,000</td><td class="us">$1,760,000</td></tr>
    <tr><td>Commission (example 5%)</td><td>&minus;$100,000</td><td class="us">$0</td></tr>
    <tr><td>Repairs and cleanup before listing</td><td>&minus;$60,000</td><td class="us">$0</td></tr>
    <tr><td>Carrying costs while marketed (taxes, insurance, debt, ~8 months)</td><td>&minus;$80,000</td><td class="us">$0</td></tr>
    <tr><td>Price cut after inspection (example 2%)</td><td>&minus;$40,000</td><td class="us">$0</td></tr>
    <tr><td><b>Approximate net</b></td><td><b>$1,720,000</b></td><td class="us"><b>$1,760,000</b></td></tr>
  </tbody>
</table></div>
<p>For a clean, fully leased building, listing may well come out ahead. For a property with vacancies, deferred
maintenance, holdover tenants, or a deadline, the math often tilts toward cash.</p>

<h2>When listing usually makes sense</h2>
<ul>
  <li>The property is stabilized and well leased, with signed leases and estoppels available.</li>
  <li>You have six to twelve months and can carry the costs.</li>
  <li>The building will pass a buyer&rsquo;s inspection and lender review without major issues.</li>
</ul>

<h2>When a cash sale usually makes sense</h2>
<ul>
  <li>A loan maturity, partnership dispute, estate, or other deadline is driving the sale.</li>
  <li>There are holdover or problem tenants, missing leases, liens, or code issues.</li>
  <li>The building needs work you don&rsquo;t want to fund.</li>
  <li>You value certainty and privacy over squeezing out the last dollar.</li>
</ul>

<h2>Five questions to ask any cash buyer</h2>
<ol>
  <li><b>Are you buying with your own funds?</b> Ask for proof of funds. Some &ldquo;cash buyers&rdquo; are wholesalers who
  plan to assign your contract to someone else.</li>
  <li><b>What contingencies are in your offer?</b> Fewer is better. Watch for open-ended inspection periods.</li>
  <li><b>How much is the deposit, and when does it become non-refundable?</b></li>
  <li><b>Who pays closing costs, and which title company will you use?</b></li>
  <li><b>How did you get to your number?</b> A serious buyer will walk you through the math.</li>
</ol>

<h2>How Vend&iacute; approaches it</h2>
<p>We do both. We make a written cash offer, usually within 48 hours, and if listing would put more in your pocket, our
brokerage can take the property to market instead, with our cash offer staying on the table as a backstop. We focus on
Miami-Dade, Broward, and Palm Beach and buy throughout Florida.</p>
''',
    'faq': [
      ('Is a cash offer always lower than market value?', 'The headline price is usually lower, but net proceeds can be close or even higher once you subtract commissions, repairs, carrying costs, and price cuts during due diligence.'),
      ('How fast can a commercial cash sale close in Florida?', 'Often in a few weeks, depending on title work and the seller’s schedule, versus several months for a financed sale.'),
      ('How do I know a cash buyer is real?', 'Ask for proof of funds, a meaningful deposit, few contingencies, and a reputable title company. Ask whether they plan to assign the contract to someone else.'),
    ],
  },
]


def esc(s):
    return html.escape(s, quote=True)


def faq_ld(pairs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}


def chrome():
    idx = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    head_tail = idx[idx.index('<link rel="preconnect"'):idx.index('</head>')]
    body_start = idx[idx.index('</head>'):idx.index('<main id="top">')]
    footer = idx[idx.index('</main>'):]
    body_start = body_start.replace('href="#top" class="logo"', 'href="index.html" class="logo"')
    footer = footer.replace('href="#top" class="logo"', 'href="index.html" class="logo"')
    for a in ['#offer', '#options', '#buy', '#faq', '#how']:
        body_start = body_start.replace(f'href="{a}"', f'href="index.html{a}"')
        footer = footer.replace(f'href="{a}"', f'href="index.html{a}"')
    # no Spanish guide yet: the language link goes to the Spanish home page
    return head_tail, body_start, footer


def page(g, head_tail, body_start, footer):
    url = SITE + g['slug'] + '.html'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": g['title'], "description": g['desc'], "datePublished": UPDATED,
         "dateModified": UPDATED, "mainEntityOfPage": url, "inLanguage": "en-US",
         "author": {"@type": "Organization", "name": "Vendí Commercial", "url": SITE},
         "publisher": {"@type": "Organization", "name": "Vendí Commercial", "url": SITE,
                       "logo": {"@type": "ImageObject", "url": SITE + "assets/favicon.svg"}}},
        faq_ld(g['faq'])]}
    faq_html = ''.join(f'      <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>\n' for q, a in g['faq'])
    others = ''.join(f'<li><a href="{o["slug"]}.html">{esc(o["title"])}</a></li>' for o in GUIDES if o is not g)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{esc(g['title'])} | Vendí</title>
<meta name="description" content="{esc(g['desc'])}" />
<link rel="canonical" href="{url}" />
<meta name="theme-color" content="#0B1620" />
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml" />
<meta property="og:type" content="article" />
<meta property="og:site_name" content="Vendí" />
<meta property="og:title" content="{esc(g['title'])}" />
<meta property="og:description" content="{esc(g['desc'])}" />
<meta property="og:url" content="{url}" />
<meta name="twitter:card" content="summary" />
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
{head_tail}</head>
{body_start[len('</head>'):]}<main id="top">

<article class="guide">
  <div class="wrap narrow">
    <p class="crumbs"><a href="index.html">Home</a> &rsaquo; <a href="guides.html">Seller guides</a></p>
    <span class="kicker">Seller guide &middot; Florida</span>
    <h1>{esc(g['title'])}</h1>
    <p class="updated">Updated November 29, 2026 &middot; By the Vend&iacute; team</p>
    <div class="answer"><b>Short answer</b><p>{esc(g['answer'])}</p></div>
{g['body']}
    <div class="guide-cta">
      <div><b>Want a straight answer on your property?</b><p>Tell us about it. We&rsquo;ll send a written cash offer, usually within 48 hours, with no obligation.</p></div>
      <div class="gc-btns"><a href="index.html#offer" class="btn btn-signal">Get My Cash Offer {ARROW}</a><a href="sms:+13057351709" class="btn btn-ink">Text (305) 735-1709</a></div>
    </div>

    <h2>Frequently asked questions</h2>
    <div class="faq">
{faq_html}    </div>

    <h2>More seller guides</h2>
    <ul class="more">{others}</ul>
    <p class="disclaim">{DISCLAIMER}</p>
  </div>
</article>

{footer}'''


def hub(head_tail, body_start, footer):
    url = SITE + 'guides.html'
    cards = ''.join(f'''      <a class="type" href="{g['slug']}.html"><h4>{esc(g['title'])}</h4><p>{esc(g['desc'])}</p><span class="read">Read the guide &rarr;</span></a>\n''' for g in GUIDES)
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Seller guides", "url": url,
          "hasPart": [{"@type": "Article", "headline": g['title'], "url": SITE + g['slug'] + '.html'} for g in GUIDES]}
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Seller Guides: Selling Commercial Property in Florida | Vendí</title>
<meta name="description" content="Plain-English guides to selling Florida commercial property: holdover tenants, inherited property and probate, and cash offers versus listing." />
<link rel="canonical" href="{url}" />
<meta name="theme-color" content="#0B1620" />
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml" />
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
{head_tail}</head>
{body_start[len('</head>'):]}<main id="top">
<section>
  <div class="wrap">
    <div class="head">
      <span class="kicker">Seller guides</span>
      <h2>Selling commercial property in Florida, <span class="hl">explained.</span></h2>
      <p class="lede">Straight answers to the questions owners ask us most, written by people who buy, broker, finance, and close commercial deals.</p>
    </div>
    <div class="types guides-grid">
{cards}    </div>
    <p class="disclaim">{DISCLAIMER}</p>
  </div>
</section>
{footer}'''


head_tail, body_start, footer = chrome()
for g in GUIDES:
    open(os.path.join(ROOT, g['slug'] + '.html'), 'w', encoding='utf-8').write(page(g, head_tail, body_start, footer))
open(os.path.join(ROOT, 'guides.html'), 'w', encoding='utf-8').write(hub(head_tail, body_start, footer))
print('built', len(GUIDES), 'guides + hub')
