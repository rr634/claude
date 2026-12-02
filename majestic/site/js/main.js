/* Majestic Realty LLC — site scripts */

/* ------------------------------------------------------------------
   SITE SETTINGS — edit these once and every page picks them up.
   ------------------------------------------------------------------ */
const SITE = {
  phone: "(954) 555-0100",              // TODO: replace with the real office number
  email: "info@majesticrealty.example", // TODO: replace with the real inbox
  // Optional: paste a Formspree / Basin / Getform endpoint to receive
  // form submissions directly. Left blank, the form opens the visitor's
  // email app with the message pre-filled.
  formEndpoint: ""
};

/* ------------------------------------------------------------------
   LISTINGS — these are SAMPLE placeholders. Replace with real
   inventory. type: retail | office | industrial | land | multifamily | medical
   status: "For Sale" | "For Lease" | "Sold" | "Leased"
   ------------------------------------------------------------------ */
const LISTINGS = [
  { title: "University Drive Retail Center", addr: "University Dr, Davie, FL", type: "retail", status: "For Lease", size: "1,200 – 4,800 SF", price: "Call for rate", extra: "High traffic" },
  { title: "Griffin Road Flex Industrial", addr: "Griffin Rd, Davie, FL", type: "industrial", status: "For Sale", size: "18,500 SF", price: "Call for price", extra: "Dock-high" },
  { title: "Pine Island Professional Plaza", addr: "Pine Island Rd, Davie, FL", type: "office", status: "For Lease", size: "900 – 6,200 SF", price: "Call for rate", extra: "Near I-595" },
  { title: "Orange Drive Development Site", addr: "Orange Dr, Davie, FL", type: "land", status: "For Sale", size: "2.4 Acres", price: "Call for price", extra: "Zoning: verify" },
  { title: "Davie Road Medical Office", addr: "Davie Rd, Davie, FL", type: "medical", status: "For Lease", size: "3,400 SF", price: "Call for rate", extra: "Built-out" },
  { title: "Stirling Road Garden Apartments", addr: "Stirling Rd, Davie, FL", type: "multifamily", status: "For Sale", size: "24 Units", price: "Call for price", extra: "Value-add" },
  { title: "SW 12th Street Warehouse", addr: "SW 12th St, Davie, FL", type: "industrial", status: "Leased", size: "9,800 SF", price: "—", extra: "Recently leased" },
  { title: "Nob Hill Road Outparcel", addr: "Nob Hill Rd, Broward County, FL", type: "retail", status: "Sold", size: "1.1 Acres", price: "—", extra: "Recently sold" },
  { title: "Turnpike Corridor Office", addr: "Broward County, FL", type: "office", status: "For Sale", size: "12,000 SF", price: "Call for price", extra: "Owner-user" }
];

const TYPE_LABEL = { retail: "Retail", office: "Office", industrial: "Industrial", land: "Land", multifamily: "Multifamily", medical: "Medical Office" };

function cardHTML(l) {
  const tagClass = l.status.startsWith("For") ? "tag" : "tag tag--gold";
  return `
  <article class="card reveal" data-type="${l.type}" data-status="${l.status}">
    <div class="card-media">
      <img class="art" src="img/${l.type}.svg" alt="${TYPE_LABEL[l.type]} property illustration" loading="lazy">
      <span class="${tagClass}">${l.status}</span>
      <span class="tag tag--right">Sample</span>
    </div>
    <div class="card-body">
      <div class="card-type">${TYPE_LABEL[l.type]}</div>
      <h3>${l.title}</h3>
      <div class="addr">${l.addr}</div>
      <div class="card-facts">
        <div><strong>${l.size}</strong>Size</div>
        <div><strong>${l.price}</strong>Pricing</div>
        <div><strong>${l.extra}</strong>Highlight</div>
      </div>
    </div>
  </article>`;
}

function renderListings(el, items) {
  el.innerHTML = items.map(cardHTML).join("");
  observeReveals(el);
}

/* Mobile nav */
function initNav() {
  const btn = document.querySelector(".nav-toggle");
  const nav = document.querySelector(".nav");
  if (!btn || !nav) return;
  btn.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    btn.setAttribute("aria-expanded", open);
  });
  nav.querySelectorAll("a").forEach(a => a.addEventListener("click", () => nav.classList.remove("open")));
}

/* Fill phone / email placeholders */
function initContactBits() {
  document.querySelectorAll("[data-phone]").forEach(el => {
    el.textContent = SITE.phone;
    if (el.tagName === "A") el.href = "tel:" + SITE.phone.replace(/[^\d+]/g, "");
  });
  document.querySelectorAll("[data-email]").forEach(el => {
    el.textContent = SITE.email;
    if (el.tagName === "A") el.href = "mailto:" + SITE.email;
  });
  document.querySelectorAll("[data-year]").forEach(el => el.textContent = new Date().getFullYear());
}

/* Scroll reveal */
let io;
function observeReveals(root = document) {
  const els = root.querySelectorAll(".reveal:not(.in)");
  if (!("IntersectionObserver" in window)) { els.forEach(e => e.classList.add("in")); return; }
  io = io || new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { threshold: 0.12 });
  els.forEach(e => io.observe(e));
}

/* Home page: featured listings + quick search */
function initHome() {
  const featured = document.getElementById("featured-listings");
  if (featured) renderListings(featured, LISTINGS.filter(l => l.status.startsWith("For")).slice(0, 3));

  const form = document.getElementById("quick-search");
  if (form) form.addEventListener("submit", e => {
    e.preventDefault();
    const p = new URLSearchParams();
    ["type", "status"].forEach(k => { const v = form.elements[k].value; if (v) p.set(k, v); });
    window.location.href = "listings.html" + (p.toString() ? "?" + p : "");
  });
}

/* Listings page: filter chips */
function initListings() {
  const grid = document.getElementById("all-listings");
  if (!grid) return;
  const empty = document.getElementById("empty");
  const params = new URLSearchParams(location.search);
  const state = { type: params.get("type") || "all", status: params.get("status") || "all" };

  function apply() {
    const items = LISTINGS.filter(l =>
      (state.type === "all" || l.type === state.type) &&
      (state.status === "all" || l.status === state.status));
    renderListings(grid, items);
    empty.style.display = items.length ? "none" : "block";
    document.querySelectorAll(".chip").forEach(c =>
      c.classList.toggle("active", state[c.dataset.group] === c.dataset.value));
  }
  document.querySelectorAll(".chip").forEach(c => c.addEventListener("click", () => {
    state[c.dataset.group] = c.dataset.value;
    apply();
  }));
  apply();
}

/* Contact / inquiry form */
function initForms() {
  document.querySelectorAll("form.form").forEach(form => {
    const status = form.querySelector(".form-status");
    // Pre-select interest from ?interest=
    const interest = new URLSearchParams(location.search).get("interest");
    if (interest && form.elements.interest) form.elements.interest.value = interest;

    form.addEventListener("submit", async e => {
      e.preventDefault();
      const data = Object.fromEntries(new FormData(form).entries());
      if (SITE.formEndpoint) {
        try {
          const r = await fetch(SITE.formEndpoint, { method: "POST", headers: { "Accept": "application/json" }, body: new FormData(form) });
          if (!r.ok) throw new Error();
          form.reset();
          status.textContent = "Thank you — a member of our team will be in touch shortly.";
        } catch {
          status.textContent = "Sorry, something went wrong. Please call or email us directly.";
        }
        status.style.display = "block";
        return;
      }
      const body = Object.entries(data).map(([k, v]) => `${k[0].toUpperCase() + k.slice(1)}: ${v}`).join("\n");
      window.location.href = `mailto:${SITE.email}?subject=${encodeURIComponent("Website inquiry — " + (data.interest || "General"))}&body=${encodeURIComponent(body)}`;
      status.textContent = "Opening your email app… If nothing happens, email us directly at " + SITE.email + ".";
      status.style.display = "block";
    });
  });
}

document.addEventListener("DOMContentLoaded", () => {
  initNav();
  initContactBits();
  initHome();
  initListings();
  initForms();
  observeReveals();
});
