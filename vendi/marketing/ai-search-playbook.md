# Vendí: getting found and cited by Google, ChatGPT, Claude and Perplexity

**How AI answers work:** there's no way to submit a site to ChatGPT, Claude or Perplexity directly.
- When they search the web, they draw on search indexes (Google, and Bing, which ChatGPT search uses) and on pages they crawl themselves.
- They tend to cite pages that answer a question directly, and businesses that other credible sites mention consistently.

So the plan is three steps: get indexed fast, then earn mentions, then keep publishing answers.

## Already done on the site
- `robots.txt` explicitly allows Google, Bing, GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Applebot and others.
- `llms.txt`: a plain-English summary of Vendí for AI systems.
- Structured data:
  - business details (phone, service area) on the main pages
  - FAQPage data on the home and probate pages, in English and Spanish
  - Article and FAQ data on every guide
- Three answer-first guides plus a guides hub (`guides.html`), each opening with a quotable "Short answer".
- `sitemap.xml` covering all pages, `hreflang` tags for English and Spanish, and an IndexNow key file.

---

## Day 1: get indexed (about 1 hour total; do these once vendicre.com loads)

### 1. Google Search Console (search.google.com/search-console)
1. Add property: **Domain** → `vendicre.com`.
2. Google shows a `TXT` record. In GoDaddy DNS, add a `TXT` record with Name `@` and that value, then click Verify.
3. Go to **Sitemaps**, submit `sitemap.xml`.
4. Go to **URL Inspection**, paste each URL from `indexnow-links.md`, and click **Request indexing**.

### 2. Bing Webmaster Tools (bing.com/webmasters)
1. Sign in and choose **Import from Google Search Console**, which is fastest. It verifies and imports the sitemap.
2. Open each link in `marketing/indexnow-links.md` once. That pushes every page to Bing immediately.

### 3. Google Business Profile (business.google.com)
This is the single biggest local signal, and Google's AI answers lean on it.
- **Business type:** service-area business, with no street address shown. Choose Miami-Dade, Broward and Palm Beach as service areas, and add more Florida counties if you like.
- **Category:** "Commercial real estate agency". Add "Real estate agency" as a secondary category.
- **Phone and website:** (305) 735-1709 and https://vendicre.com.
- **Description:** use the first paragraph of `llms.txt`.
- **Profile details:** add services (Cash offers, Probate & estate sales, Commercial brokerage), business hours, the logo, and real photos.
- **Posts:** post weekly, for example one tip from a guide with a link to it.

### 4. Apple Business Connect (businessconnect.apple.com)
This covers Apple Maps and Siri. Use the same name, phone and website.

**Use the exact same name, phone and website everywhere:** Vendí Commercial · (305) 735-1709 · vendicre.com.
Consistency across listings is how both search engines and AI systems decide a business is real.

---

## Week 1: build citations (where AI answers find corroboration)
- **LinkedIn company page** "Vendí Commercial". Each team member links to it from their own profile and posts each guide once, with a short personal take.
- **Crexi and LoopNet** broker or company profiles, linking to vendicre.com. These are the most authoritative sites in commercial real estate.
- **Better Business Bureau** listing (free to list), plus **Yelp** and **Nextdoor** business pages.
- **Local chambers:** Greater Miami, Greater Fort Lauderdale and Palm Beach. Member directories give strong local links.
- **Probate attorney outreach.** Email 20–30 South Florida probate and estate attorneys with the probate page and the probate guide, offering to be their real-estate resource. A link from an attorney's "resources" page is gold.

## Weeks 2–4: earned media
- **Pitch local business press** (South Florida Business Journal, The Real Deal Miami, local Spanish-language outlets): "A new buyer focused on the commercial properties nobody else wants: holdover tenants, probate, code violations." Offer a quote on commercial distress or inherited property trends.
- **Answer real questions,** helpfully and with disclosure, on Reddit (r/CommercialRealEstate, r/Miami, r/florida) and on BiggerPockets. Link a guide only where it truly answers the question. AI search pulls heavily from these forums.
- **Short videos** (YouTube Shorts, Instagram, TikTok): one per FAQ, 30–45 seconds, with the guide linked in the description. YouTube is frequently cited in AI answers.

## Ongoing: publish one new answer-first guide every 1–2 weeks
Each guide should target one question a seller would type into ChatGPT. Next topics:
1. How to sell a commercial building with code violations in Miami-Dade
2. What to do when a commercial loan is maturing and you can't refinance
3. Selling a property when business partners disagree in Florida
4. 40/50-year recertification and milestone inspections: sell or fix?
5. How estoppel certificates work when selling a leased building
6. Selling a warehouse or industrial property for cash in Broward
7. Spanish versions of the three existing guides

## Measuring it (monthly, 10 minutes)
- **Ask the assistants the same questions each month** and note whether Vendí appears:
  - in **ChatGPT** (with search on), **Claude** (with web search), **Perplexity**, and **Google** (AI Overviews)
  - e.g. "Who buys commercial property with holdover tenants in Miami?", "How do I sell inherited commercial property in Florida?", "Cash buyers for commercial buildings in Broward"
- **Search Console:** impressions and clicks per guide.
- **FormSubmit emails:** the "Topic" and "Language" fields show which pages produce leads.

**Expect it to take time:** indexing usually happens within days, while AI citations typically build over weeks to a few months as mentions accumulate. The listings and attorney links do the most to speed that up.
