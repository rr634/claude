/* Majestic Realty LLC — site scripts */

/* ------------------------------------------------------------------
   SITE SETTINGS — edit once; every page picks these up.
   ------------------------------------------------------------------ */
const SITE = {
  phone: "(954) 555-0100",              // TODO: real office number
  email: "info@majesticrealty.example", // TODO: real inbox
  // Optional Formspree / Basin / Getform endpoint. Left blank, forms open
  // the visitor's email app with the message pre-filled.
  formEndpoint: ""
};

/* ------------------------------------------------------------------
   PHOTOS — free-license Unsplash images used as stand-ins until real
   listing photography is available. Replace with your own files
   (e.g. "img/listings/123-main.jpg"). If a photo fails to load, a
   neutral placeholder with the Majestic monogram shows instead.
   ------------------------------------------------------------------ */
const U = id => `https://images.unsplash.com/${id}?auto=format&fit=crop&w=1200&q=75`;
const PHOTO = {
  villa:     U("photo-1613490493576-7fde63acd811"),
  pool:      U("photo-1512917774080-9991f1c4c750"),
  modern:    U("photo-1600596542815-ffad4c1539a9"),
  modern2:   U("photo-1600585154340-be6161a56a0c"),
  family:    U("photo-1564013799919-ab600027ffc6"),
  suburban:  U("photo-1568605114967-8130f3a36994"),
  ranch:     U("photo-1500382017468-9049fed747ef"),
  interior:  U("photo-1600607687939-ce8a6c25118c"),
  condo:     U("photo-1545324418-cc1a3fa10c00"),
  retail:    U("photo-1441986300917-64674bd600d8"),
  office:    U("photo-1497366216548-37526070297c"),
  warehouse: U("photo-1553413077-190dd305871c"),
  kitchen:   U("photo-1600566753190-17f0baa2a6c3"),
  living:    U("photo-1600210492486-724fe5c67fb0"),
  bedroom:   U("photo-1600607687644-c7171b42498b"),
  bath:      U("photo-1600566752355-35792bedcfea")
};

/* ------------------------------------------------------------------
   LISTINGS — SAMPLE placeholders (each card is marked "Sample listing").
   cat:    buy | rent | commercial
   photo:  key from PHOTO above, or a full image URL/path
   price:  number (monthly for rentals) or null for "Price upon request"
   status: "For Sale" | "For Rent" | "For Lease" | "Sold"
   gallery:  extra photos shown on the property page (optional)
   desc:     property description (optional)
   features: bullet list on the property page (optional)
   ------------------------------------------------------------------ */
const LISTINGS = [
  { id: 1,  cat: "buy",        photo: "pool",      status: "For Sale",  price: 849000,  title: "Pool Home with Summer Kitchen", addr: "Davie, FL", facts: ["4 Beds", "3 Baths", "2,650 Sq Ft"],
    gallery: ["interior","kitchen","bath"],
    desc: "A bright single-story pool home on a quiet Davie street, with an open kitchen, split bedroom plan and a covered patio and summer kitchen overlooking the pool.",
    features: ["Heated pool","Summer kitchen","Impact windows","Two-car garage","No HOA"] },
  { id: 2,  cat: "buy",        photo: "ranch",     status: "For Sale",  price: 1695000, title: "Equestrian Estate on Two Acres", addr: "Southwest Ranches, FL", facts: ["5 Beds", "4 Baths", "2 Acres", "Barn"],
    gallery: ["living","kitchen","bedroom"],
    desc: "A private equestrian estate on two fenced acres with a center-aisle barn, paddocks and room for a riding ring, minutes from the trails of Southwest Ranches.",
    features: ["Center-aisle barn","Fenced paddocks","Circular drive","Pool & spa","Generator"] },
  { id: 3,  cat: "buy",        photo: "modern",    status: "For Sale",  price: 1249000, title: "Contemporary New Construction", addr: "Weston, FL", facts: ["5 Beds", "5 Baths", "3,900 Sq Ft"],
    gallery: ["interior","kitchen","bath"],
    desc: "Newly built contemporary residence with soaring ceilings, a chef’s kitchen, primary suite with spa bath and a resort-style backyard.",
    features: ["New construction","Smart-home system","Chef’s kitchen","Pool & spa","Three-car garage"] },
  { id: 4,  cat: "buy",        photo: "suburban",  status: "For Sale",  price: 489000,  title: "Updated Corner Townhome", addr: "Cooper City, FL", facts: ["3 Beds", "2.5 Baths", "1,780 Sq Ft"],
    gallery: ["living","kitchen","bedroom"],
    desc: "An updated corner townhome with an open living plan, renovated kitchen and private patio in a well-kept Cooper City community.",
    features: ["Corner unit","Renovated kitchen","Private patio","Community pool","Attached garage"] },
  { id: 5,  cat: "rent",       photo: "condo",     status: "For Rent",  price: 3200,    title: "Water-View Condominium", addr: "Fort Lauderdale, FL", facts: ["2 Beds", "2 Baths", "1,150 Sq Ft"],
    gallery: ["living","bedroom","bath"],
    desc: "A light-filled condominium with water views, a split floor plan and full-service building amenities close to the beach and Las Olas.",
    features: ["Water views","Fitness center","Covered parking","24-hour security","Pet-friendly"] },
  { id: 6,  cat: "rent",       photo: "family",    status: "For Rent",  price: 3650,    title: "Pool Home near Nova Southeastern", addr: "Davie, FL", facts: ["3 Beds", "2 Baths", "1,640 Sq Ft"],
    gallery: ["interior","kitchen","bedroom"],
    desc: "A well-maintained pool home for lease near Nova Southeastern University, with tile throughout, an updated kitchen and a fenced yard.",
    features: ["Private pool","Fenced yard","Washer & dryer","Lawn care included","Pets considered"] },
  { id: 7,  cat: "commercial", photo: "retail",    status: "For Lease", price: null,    title: "University Drive Retail", addr: "Davie, FL", facts: ["1,200–4,800 Sq Ft", "Retail"],
    gallery: ["retail","office"],
    desc: "Retail bays available in a well-located center on University Drive with strong traffic counts, ample parking and pylon signage.",
    features: ["High traffic counts","Pylon signage","Ample parking","Flexible bay sizes"] },
  { id: 8,  cat: "commercial", photo: "warehouse", status: "For Sale",  price: null,    title: "Flex Industrial near I-595", addr: "Davie, FL", facts: ["18,500 Sq Ft", "Dock-high"],
    gallery: ["warehouse","office"],
    desc: "Flex industrial building near the I-595 corridor with dock-high and grade-level loading, office build-out and generous clear height.",
    features: ["Dock-high loading","Grade-level door","Office build-out","Near I-595 & Turnpike"] },
  { id: 9,  cat: "commercial", photo: "office",    status: "For Lease", price: null,    title: "Professional Office Suites", addr: "Davie, FL", facts: ["900–6,200 Sq Ft", "Office"],
    gallery: ["office","interior"],
    desc: "Professional office suites in Davie with flexible floor plans, shared conference space and convenient access to I-595.",
    features: ["Flexible suite sizes","Conference room","Covered parking","Near I-595"] },
  { id: 10, cat: "buy",        photo: "modern2",   status: "Sold",      price: 765000,  title: "Renovated Pool Residence", addr: "Plantation, FL", facts: ["4 Beds", "2 Baths", "2,210 Sq Ft"],
    gallery: ["interior","kitchen","bath"],
    desc: "A renovated pool residence in Plantation with an updated kitchen and baths, sold by Majestic Realty.",
    features: ["Renovated kitchen","Updated baths","Pool","Two-car garage"] }
];

const photoSrc = p => PHOTO[p] || p;
const money = n => "$" + n.toLocaleString("en-US");
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

/* Favorites (saved in the visitor's browser) */
const FAV_KEY = "majestic-favs";
const favs = new Set(JSON.parse(localStorage.getItem(FAV_KEY) || "[]"));
function saveFavs() { localStorage.setItem(FAV_KEY, JSON.stringify([...favs])); updateSavedBar(); }
function updateSavedBar() {
  const bar = $("#saved-bar");
  if (!bar) return;
  bar.style.display = favs.size ? "block" : "none";
  bar.textContent = `${favs.size} saved ${favs.size === 1 ? "property" : "properties"} on this device.`;
}

function priceHTML(l) {
  if (l.price == null) return `<div class="price" style="font-size:1.4rem">Price upon request</div>`;
  return `<div class="price">${money(l.price)}${l.cat === "rent" ? " <small>/ month</small>" : ""}</div>`;
}
function cardHTML(l) {
  const dark = l.status === "Sold" ? " card-tag--dark" : "";
  return `
  <a class="card reveal" href="property.html?id=${l.id}">
    <div class="ph">
      <img src="${photoSrc(l.photo)}" alt="${l.title}" loading="lazy" onerror="this.style.display='none'">
      <span class="card-tag${dark}">${l.status}</span>
      <span class="card-sample">Sample listing</span>
      <button class="save${favs.has(l.id) ? " on" : ""}" data-id="${l.id}" aria-label="Save ${l.title}" aria-pressed="${favs.has(l.id)}">
        <svg viewBox="0 0 24 24"><path d="M12 20.5s-7.5-4.9-7.5-10.4A4.3 4.3 0 0 1 12 7.3a4.3 4.3 0 0 1 7.5 2.8c0 5.5-7.5 10.4-7.5 10.4z"/></svg>
      </button>
    </div>
    <div class="card-body">
      ${priceHTML(l)}
      <h3>${l.title}</h3>
      <div class="addr">${l.addr}</div>
      <div class="facts">${l.facts.map(f => `<span>${f}</span>`).join("")}</div>
    </div>
  </a>`;
}
function renderListings(el, items) {
  el.innerHTML = items.map(cardHTML).join("");
  $$(".save", el).forEach(h => h.addEventListener("click", e => {
    e.preventDefault(); e.stopPropagation();
    const id = +h.dataset.id;
    favs.has(id) ? favs.delete(id) : favs.add(id);
    h.classList.toggle("on", favs.has(id));
    h.setAttribute("aria-pressed", favs.has(id));
    saveFavs();
  }));
  observeReveals(el);
}

/* Nav */
function initNav() {
  const btn = $(".nav-toggle"), nav = $(".nav");
  if (!btn) return;
  btn.addEventListener("click", () => btn.setAttribute("aria-expanded", nav.classList.toggle("open")));
}

/* Phone / email placeholders */
function initContactBits() {
  $$("[data-phone]").forEach(el => { if (!el.dataset.keep) el.textContent = SITE.phone; if (el.tagName === "A") el.href = "tel:" + SITE.phone.replace(/[^\d+]/g, ""); });
  $$("[data-email]").forEach(el => { if (!el.dataset.keep) el.textContent = SITE.email; if (el.tagName === "A") el.href = "mailto:" + SITE.email; });
  $$("[data-year]").forEach(el => el.textContent = new Date().getFullYear());
}

/* Scroll reveal */
let io;
function observeReveals(root = document) {
  const els = $$(".reveal:not(.in)", root);
  if (!("IntersectionObserver" in window)) return els.forEach(e => e.classList.add("in"));
  io = io || new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: .1 });
  els.forEach(e => io.observe(e));
}

/* Rotating hero word */
function initRotator() {
  const el = $(".rotator");
  if (!el) return;
  const words = el.dataset.words.split("|");
  let i = 0;
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  setInterval(() => { i = (i + 1) % words.length; el.innerHTML = `<span class="word">${words[i]}</span>`; }, 2400);
}

/* Home search */
function initSearch() {
  const form = $("#hero-search");
  if (!form) return;
  let cat = "buy";
  $$(".search-tab", form).forEach(t => t.addEventListener("click", () => {
    $$(".search-tab", form).forEach(x => x.classList.toggle("active", x === t));
    cat = t.dataset.cat;
    if (cat === "sell") { location.href = "sell.html"; }
  }));
  form.addEventListener("submit", e => {
    e.preventDefault();
    const p = new URLSearchParams({ cat });
    const q = form.elements.q.value.trim();
    if (q) p.set("q", q);
    location.href = "listings.html?" + p;
  });
}

/* Featured on home */
function initFeatured() {
  const el = $("#featured");
  if (el) renderListings(el, LISTINGS.filter(l => l.cat === "buy" && l.status !== "Sold").slice(0, 3));
  const c = $("#featured-commercial");
  if (c) renderListings(c, LISTINGS.filter(l => l.cat === "commercial"));
}

/* Listings page */
function initListings() {
  const grid = $("#all-listings");
  if (!grid) return;
  const p = new URLSearchParams(location.search);
  const state = { cat: p.get("cat") || "all", sort: "featured", saved: false, q: (p.get("q") || "").toLowerCase() };
  const qInput = $("#q");
  if (qInput) qInput.value = p.get("q") || "";

  function apply() {
    let items = LISTINGS.filter(l =>
      (state.cat === "all" || l.cat === state.cat) &&
      (!state.saved || favs.has(l.id)) &&
      (!state.q || (l.title + " " + l.addr + " " + l.facts.join(" ")).toLowerCase().includes(state.q)));
    if (state.sort === "low") items = [...items].sort((a, b) => (a.price ?? 9e9) - (b.price ?? 9e9));
    if (state.sort === "high") items = [...items].sort((a, b) => (b.price ?? -1) - (a.price ?? -1));
    renderListings(grid, items);
    $("#empty").style.display = items.length ? "none" : "block";
    $$(".chip[data-cat]").forEach(c => c.classList.toggle("active", c.dataset.cat === state.cat));
    $(".chip[data-saved]").classList.toggle("active", state.saved);
    $("#count").textContent = `${items.length} ${items.length === 1 ? "property" : "properties"}`;
  }
  $$(".chip[data-cat]").forEach(c => c.addEventListener("click", () => { state.cat = c.dataset.cat; apply(); }));
  $(".chip[data-saved]").addEventListener("click", () => { state.saved = !state.saved; apply(); });
  $("#sort").addEventListener("change", e => { state.sort = e.target.value; apply(); });
  if (qInput) qInput.addEventListener("input", () => { state.q = qInput.value.trim().toLowerCase(); apply(); });
  apply();
  updateSavedBar();
}

/* Mortgage calculator */
function initCalc() {
  const f = $("#calc");
  if (!f) return;
  const out = n => $(`output[for="${n}"]`, f);
  function calc() {
    const price = +f.price.value, downPct = +f.down.value, rate = +f.rate.value, years = +f.term.value;
    out("price").textContent = money(price);
    out("down").textContent = downPct + "% · " + money(Math.round(price * downPct / 100));
    out("rate").textContent = rate.toFixed(2) + "%";
    out("term").textContent = years + " yrs";
    const loan = price * (1 - downPct / 100), r = rate / 100 / 12, n = years * 12;
    const pi = r ? loan * r / (1 - Math.pow(1 + r, -n)) : loan / n;
    $("#calc-result").textContent = money(Math.round(pi));
    $("#calc-loan").textContent = money(Math.round(loan));
  }
  f.addEventListener("input", calc);
  calc();
}

/* Forms */
function initForms() {
  $$("form.js-form").forEach(form => {
    const status = $(".form-status", form) || $(".form-status");
    const interest = new URLSearchParams(location.search).get("interest");
    if (interest && form.elements.interest) form.elements.interest.value = interest;
    form.addEventListener("submit", async e => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const data = Object.fromEntries(new FormData(form).entries());
      if (SITE.formEndpoint) {
        try {
          const r = await fetch(SITE.formEndpoint, { method: "POST", headers: { Accept: "application/json" }, body: new FormData(form) });
          if (!r.ok) throw 0;
          form.reset();
          status.textContent = "Thank you. A member of our team will be in touch shortly.";
        } catch { status.textContent = "We could not send your message. Please call or email us directly."; }
        status.style.display = "block";
        return;
      }
      const body = Object.entries(data).filter(([, v]) => v).map(([k, v]) => `${k[0].toUpperCase() + k.slice(1)}: ${v}`).join("\n");
      location.href = `mailto:${SITE.email}?subject=${encodeURIComponent(form.dataset.subject || "Website inquiry")}&body=${encodeURIComponent(body)}`;
      status.textContent = "Opening your email application. If nothing happens, please email " + SITE.email;
      status.style.display = "block";
    });
  });
}

/* Property detail page (property.html?id=N) */
function toggleFav(id, btn) {
  if (favs.has(id)) favs.delete(id); else favs.add(id);
  btn.classList.toggle("on", favs.has(id));
  btn.setAttribute("aria-pressed", favs.has(id));
  saveFavs();
}
function estPayment(price, downPct = 20, rate = 6.5, years = 30) {
  const loan = price * (1 - downPct / 100), r = rate / 100 / 12, n = years * 12;
  return loan * r / (1 - Math.pow(1 + r, -n));
}
function initProperty() {
  const root = $("#property");
  if (!root) return;
  const l = LISTINGS.find(x => x.id === +new URLSearchParams(location.search).get("id"));
  if (!l) {
    root.innerHTML = `<div class="container section center"><h1>Property not found</h1><p class="lead">This listing is no longer available.</p><a class="btn btn--dark" href="listings.html">View all properties</a></div>`;
    return;
  }
  document.title = `${l.title}, ${l.addr} | Majestic Realty LLC`;
  const photos = [l.photo, ...(l.gallery || [])].slice(0, 4);
  const img = (p, cls) => `<div class="${cls}"><img src="${photoSrc(p)}" alt="${l.title}" onerror="this.style.display='none'"></div>`;
  const catLabel = { buy: "For Sale", rent: "For Rent", commercial: "Commercial" }[l.cat];
  const heart = `<svg viewBox="0 0 24 24"><path d="M12 20.5s-7.5-4.9-7.5-10.4A4.3 4.3 0 0 1 12 7.3a4.3 4.3 0 0 1 7.5 2.8c0 5.5-7.5 10.4-7.5 10.4z"/></svg>`;
  const facts = l.facts.map(f => {
    const m = f.match(/^([\d.,–-]+)\s+(.*)$/);
    return m ? `<div><strong>${m[1]}</strong>${m[2]}</div>` : `<div><strong>&#10003;</strong>${f}</div>`;
  }).join("");
  const showEst = l.cat === "buy" && l.price && l.status !== "Sold";
  root.innerHTML = `
  <div class="container">
    <div class="crumbs"><a href="listings.html">Properties</a> &nbsp;/&nbsp; <a href="listings.html?cat=${l.cat}">${catLabel}</a> &nbsp;/&nbsp; ${l.title}</div>
    <div class="gallery g-${photos.length}">${photos.map((p, i) => img(p, "ph g" + i)).join("")}</div>
    <div class="prop-grid">
      <div>
        <div class="prop-head">
          <div><span class="label">${l.status} &middot; Sample listing</span><h1>${l.title}</h1><p class="addr">${l.addr}</p></div>
          <div class="prop-price">${priceHTML(l)}<button class="save save--inline${favs.has(l.id) ? " on" : ""}" aria-pressed="${favs.has(l.id)}">${heart}<span>Save</span></button></div>
        </div>
        <div class="prop-facts">${facts}</div>
        ${l.desc ? `<h2 class="prop-h">Overview</h2><p class="prop-desc">${l.desc}</p>` : ""}
        ${l.features ? `<h2 class="prop-h">Features</h2><ul class="checks">${l.features.map(f => `<li>${f}</li>`).join("")}</ul>` : ""}
        ${showEst ? `<p class="prop-est">Estimated payment <strong>${money(Math.round(estPayment(l.price)))} / month</strong> with 20% down at 6.5% over 30 years. <a class="textlink" href="index.html#calc">Adjust</a></p>` : ""}
      </div>
      <aside class="prop-side">
        <div class="side-agent"><div class="portrait portrait--photo"><img src="img/joelle-eisner.jpg" alt="Joelle Eisner"></div><div><strong>Joelle Eisner</strong><span>Team Leader</span><a data-phone href="#">phone</a></div></div>
        <form class="form js-form" data-subject="Inquiry: ${l.title}, ${l.addr}" style="grid-template-columns:1fr;gap:22px">
          <input type="hidden" name="property" value="${l.title}, ${l.addr} (#${l.id})">
          <div class="field"><label for="p-name">Name</label><input id="p-name" name="name" required autocomplete="name"></div>
          <div class="field"><label for="p-email">Email</label><input id="p-email" name="email" type="email" required autocomplete="email"></div>
          <div class="field"><label for="p-phone">Phone</label><input id="p-phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="field"><label for="p-msg">Message</label><textarea id="p-msg" name="message">I would like more information about ${l.title}.</textarea></div>
          <button class="btn btn--dark" type="submit">${l.status === "Sold" ? "Ask about similar homes" : "Request information"}</button>
          <p class="form-status"></p>
        </form>
      </aside>
    </div>
    <div class="similar">
      <div class="head head--split"><div><span class="label">You may also like</span><h2>Similar Properties</h2></div><a class="btn btn--light" href="listings.html?cat=${l.cat}">View all</a></div>
      <div class="grid-3" id="similar"></div>
    </div>
  </div>`;
  const save = $(".save--inline", root);
  save.addEventListener("click", () => toggleFav(l.id, save));
  const sim = LISTINGS.filter(x => x.id !== l.id && x.cat === l.cat)
    .concat(LISTINGS.filter(x => x.cat !== l.cat)).slice(0, 3);
  renderListings($("#similar"), sim);
}

document.addEventListener("DOMContentLoaded", () => {
  initProperty();
  initNav(); initContactBits(); initRotator(); initSearch(); initFeatured();
  initListings(); initCalc(); initForms(); observeReveals();
});
