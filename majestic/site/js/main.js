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
   LISTINGS — SAMPLE placeholders (shown with a "Sample" badge).
   cat:   buy | rent | commercial
   art:   pool-home | ranch | modern | townhome | condo | commercial | warehouse | land
   price: number (monthly for rentals) or null for "Call for pricing"
   status: "For Sale" | "For Rent" | "For Lease" | "Sold"
   ------------------------------------------------------------------ */
const LISTINGS = [
  { id: 1,  cat: "buy",        art: "pool-home",  status: "For Sale",  price: 849000,  title: "Pool Home with Summer Kitchen", addr: "Davie, FL", facts: ["4 bd", "3 ba", "2,650 sf", "Pool"] },
  { id: 2,  cat: "buy",        art: "ranch",      status: "For Sale",  price: 1695000, title: "Equestrian Estate on 2 Acres", addr: "Southwest Ranches, FL", facts: ["5 bd", "4 ba", "Barn", "Paddocks"] },
  { id: 3,  cat: "buy",        art: "modern",     status: "For Sale",  price: 1249000, title: "Modern New Build", addr: "Weston, FL", facts: ["5 bd", "5 ba", "3,900 sf", "Smart home"] },
  { id: 4,  cat: "buy",        art: "townhome",   status: "For Sale",  price: 489000,  title: "Bright Corner Townhome", addr: "Cooper City, FL", facts: ["3 bd", "2.5 ba", "1,780 sf", "Garage"] },
  { id: 5,  cat: "rent",       art: "condo",      status: "For Rent",  price: 3200,    title: "Water-View Condo", addr: "Fort Lauderdale, FL", facts: ["2 bd", "2 ba", "1,150 sf", "Gym"] },
  { id: 6,  cat: "rent",       art: "townhome",   status: "For Rent",  price: 3650,    title: "Townhome Near Nova Southeastern", addr: "Davie, FL", facts: ["3 bd", "2.5 ba", "Pet-friendly"] },
  { id: 7,  cat: "commercial", art: "commercial", status: "For Lease", price: null,    title: "University Drive Retail Bay", addr: "Davie, FL", facts: ["1,200–4,800 sf", "High traffic"] },
  { id: 8,  cat: "commercial", art: "warehouse",  status: "For Sale",  price: null,    title: "Flex Industrial Near I-595", addr: "Davie, FL", facts: ["18,500 sf", "Dock-high"] },
  { id: 9,  cat: "commercial", art: "land",       status: "For Sale",  price: null,    title: "Development Site", addr: "Broward County, FL", facts: ["2.4 acres", "Verify zoning"] },
  { id: 10, cat: "buy",        art: "pool-home",  status: "Sold",      price: 765000,  title: "Family Pool Home", addr: "Plantation, FL", facts: ["4 bd", "2 ba", "Just sold"] }
];

const ART_ALT = { "pool-home": "pool home", ranch: "equestrian ranch", modern: "modern home", townhome: "townhomes", condo: "condo tower", commercial: "retail storefronts", warehouse: "warehouse", land: "land parcel" };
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
  bar.textContent = `♥ ${favs.size} saved ${favs.size === 1 ? "home" : "homes"} — we'll remember them on this device.`;
}

function badgeClass(l) {
  if (l.status === "Sold") return "badge badge--sold";
  return { buy: "badge badge--sale", rent: "badge badge--rent", commercial: "badge badge--commercial" }[l.cat];
}
function priceHTML(l) {
  if (l.price == null) return `<div class="price">Call <small>for pricing</small></div>`;
  return `<div class="price">${money(l.price)}${l.cat === "rent" ? " <small>/mo</small>" : ""}</div>`;
}
function cardHTML(l) {
  return `
  <article class="card reveal">
    <div class="card-media">
      <img src="img/${l.art}.svg" alt="Illustration of a ${ART_ALT[l.art]}" loading="lazy">
      <span class="${badgeClass(l)}">${l.status}</span>
      <span class="badge badge--sample">Sample</span>
      <button class="heart${favs.has(l.id) ? " on" : ""}" data-id="${l.id}" aria-label="Save ${l.title}" aria-pressed="${favs.has(l.id)}">
        <svg viewBox="0 0 24 24"><path d="M12 21s-8-5.3-8-11a4.6 4.6 0 0 1 8-3 4.6 4.6 0 0 1 8 3c0 5.7-8 11-8 11z"/></svg>
      </button>
    </div>
    <div class="card-body">
      ${priceHTML(l)}
      <h3>${l.title}</h3>
      <div class="addr">${l.addr}</div>
      <div class="facts">${l.facts.map(f => `<span>${f}</span>`).join("")}</div>
    </div>
  </article>`;
}
function renderListings(el, items) {
  el.innerHTML = items.map(cardHTML).join("");
  $$(".heart", el).forEach(h => h.addEventListener("click", () => {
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
          status.textContent = "🎉 Got it! Someone from our team will reach out shortly.";
        } catch { status.textContent = "Hmm, that didn't send. Please call or email us directly."; }
        status.style.display = "block";
        return;
      }
      const body = Object.entries(data).filter(([, v]) => v).map(([k, v]) => `${k[0].toUpperCase() + k.slice(1)}: ${v}`).join("\n");
      location.href = `mailto:${SITE.email}?subject=${encodeURIComponent(form.dataset.subject || "Website inquiry")}&body=${encodeURIComponent(body)}`;
      status.textContent = "Opening your email app… if nothing happens, email us at " + SITE.email;
      status.style.display = "block";
    });
  });
}

document.addEventListener("DOMContentLoaded", () => {
  initNav(); initContactBits(); initRotator(); initSearch(); initFeatured();
  initListings(); initCalc(); initForms(); observeReveals();
});
