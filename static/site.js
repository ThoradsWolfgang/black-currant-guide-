// Cookieless analytics: page views, referring sites, clicks out, form funnel.
// No cookies or local storage. Events go to a first-party endpoint (see /privacy/).
(function () {
  "use strict";
  var URL_ = "https://efzmijaeopaxkpjlknqf.supabase.co/functions/v1/bcg-track";
  var h = location.hostname;
  var off = h === "localhost" || h === "127.0.0.1" || location.protocol === "file:" || navigator.webdriver;
  var params = new URLSearchParams(location.search);
  var utm = {};
  ["utm_source", "utm_medium", "utm_campaign"].forEach(function (k) { if (params.get(k)) utm[k] = params.get(k).slice(0, 120); });
  var tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}

  function track(e, extra) {
    if (off) return;
    var d = { e: e, p: location.pathname, t: document.title, r: document.referrer, u: utm, w: window.innerWidth, tz: tz, lang: navigator.language || "" };
    if (extra) for (var k in extra) d[k] = extra[k];
    var body = JSON.stringify(d);
    try {
      if (navigator.sendBeacon && navigator.sendBeacon(URL_, new Blob([body], { type: "text/plain" }))) return;
    } catch (err) {}
    try { fetch(URL_, { method: "POST", body: body, keepalive: true, mode: "cors", headers: { "Content-Type": "text/plain" } }); } catch (err) {}
  }
  window.bcgTrack = track;
  track("pageview");

  var engaged = 0, since = document.visibilityState === "visible" ? Date.now() : 0, maxScroll = 0, sent = false;
  function scrolled() {
    var doc = document.documentElement;
    var pct = Math.round(((window.scrollY + window.innerHeight) / Math.max(doc.scrollHeight, 1)) * 100);
    if (pct > maxScroll) maxScroll = Math.min(100, pct);
  }
  window.addEventListener("scroll", scrolled, { passive: true }); scrolled();
  function leave() {
    if (since) { engaged += Date.now() - since; since = 0; }
    if (sent || engaged < 1000) return;
    sent = true;
    track("leave", { ms: engaged, sc: maxScroll });
  }
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") leave(); else if (!sent) since = Date.now();
  });
  window.addEventListener("pagehide", leave);

  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest("a[href]");
    if (!a) return;
    var url; try { url = new URL(a.href, location.href); } catch (e) { return; }
    if (url.hostname && url.hostname !== location.hostname) {
      var shop = /(^|\.)currantc\.com$/.test(url.hostname);
      track(shop ? "shop" : "outbound", { to: url.origin + url.pathname, l: (a.textContent || "").trim().slice(0, 80) });
    } else if (a.classList.contains("btn") || url.pathname === "/wholesale/") {
      track("cta", { l: (url.pathname + " " + (a.textContent || "").trim()).slice(0, 120) });
    }
  }, true);

  var form = document.getElementById("request-form");
  if (form) {
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        if (entries.some(function (x) { return x.isIntersecting; })) { track("form_view"); io.disconnect(); }
      }, { threshold: 0.4 });
      io.observe(form);
    }
    var started = false;
    form.addEventListener("focusin", function () { if (!started) { started = true; track("form_start"); } });
  }
})();

// Mobile menu
(function () {
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("site-nav");
  if (!toggle || !nav) return;
  toggle.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  });
})();

// Wholesale request form
(function () {
  "use strict";
  var ENDPOINT = "https://efzmijaeopaxkpjlknqf.supabase.co/functions/v1/bcg-request";
  var form = document.getElementById("request-form");
  if (!form) return;
  var opened = Date.now();
  var status = form.querySelector(".form-status");
  var button = form.querySelector("button[type=submit]");
  var params = new URLSearchParams(location.search);
  var f = form.elements;

  // Presets from links: ?type=quote&product=frozen-black-currants&business=brewery
  var preset = params.get("type");
  if (preset) { var radio = form.querySelector('input[name="request_type"][value="' + preset + '"]'); if (radio) radio.checked = true; }
  var sel = document.getElementById("f-product");
  function syncProduct() {
    if (!sel) return;
    var o = sel.options[sel.selectedIndex];
    f.product_name.value = o && o.value ? o.getAttribute("data-name") : "";
  }
  if (sel) {
    if (params.get("product")) sel.value = params.get("product");
    sel.addEventListener("change", syncProduct);
    syncProduct();
  }
  if (params.get("business") && f.business_type) f.business_type.value = params.get("business");

  function setError(name, msg) {
    var field = f[name];
    var holder = document.getElementById("err-" + name);
    if (field && field.setAttribute) field.setAttribute("aria-invalid", msg ? "true" : "false");
    if (holder) holder.textContent = msg || "";
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var ok = true;
    var email = (f.email.value || "").trim();
    setError("email", ""); setError("company", ""); setError("first_name", "");
    if (!f.first_name.value.trim()) { setError("first_name", "Enter your first name."); ok = false; }
    if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(email)) { setError("email", "Enter an email address, like name@yourbusiness.com."); ok = false; }
    if (!f.company.value.trim()) { setError("company", "Enter your business name."); ok = false; }
    if (!ok) { status.className = "form-status err"; status.textContent = "Check the highlighted fields."; return; }

    var utm = {};
    ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content"].forEach(function (k) { if (params.get(k)) utm[k] = params.get(k); });
    var typeInput = form.querySelector('input[name="request_type"]:checked');
    var payload = {
      request_type: typeInput ? typeInput.value : "sample",
      product_slug: f.product_slug.value || null,
      product_name: f.product_name.value || null,
      business_type: f.business_type.value || null,
      first_name: f.first_name.value.trim(),
      last_name: f.last_name.value.trim(),
      email: email,
      company: f.company.value.trim(),
      company_website: f.company_website.value.trim(),
      country: f.country.value.trim(),
      application: f.application.value.trim(),
      message: f.message.value.trim(),
      page_url: location.href,
      referrer: document.referrer || null,
      utm: utm,
      website_url: f.website_url.value,
      elapsed_ms: Date.now() - opened
    };
    button.disabled = true;
    button.textContent = "Sending…";
    status.className = "form-status";
    status.textContent = "";
    function fail(msg) {
      status.className = "form-status err";
      status.textContent = msg;
      button.disabled = false;
      button.textContent = "Send request";
    }
    fetch(ENDPOINT, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) })
      .then(function (res) { return res.json().then(function (j) { return { status: res.status, body: j }; }); })
      .then(function (r) {
        if (r.status === 200 && r.body.ok) {
          if (window.bcgTrack) window.bcgTrack("form_submit", { l: payload.request_type + (payload.product_slug ? ":" + payload.product_slug : "") });
          form.reset();
          status.className = "form-status ok";
          status.textContent = "Request sent. CurrantC™ will reply to " + email + ".";
          button.textContent = "Request sent";
          return;
        }
        if (window.bcgTrack) window.bcgTrack("form_error", { l: String(r.status) + (r.body && r.body.error ? ":" + r.body.error : "") });
        fail(r.status === 429 ? "Too many requests from this connection. Try again in an hour, or use the contact page on currantc.com."
          : r.body && r.body.error === "invalid_email" ? "That email address wasn't accepted. Check it and try again."
          : "Your request wasn't sent. Try again, or use the contact page on currantc.com.");
      })
      .catch(function () { fail("Your request wasn't sent because the connection failed. Try again, or use the contact page on currantc.com."); });
  });
})();

// Nutrient comparison: pick a nutrient, the rows re-sort and the bars move
(function () {
  var fig = document.querySelector("[data-nut]");
  if (!fig) return;
  var data = JSON.parse(document.getElementById("nut-data").textContent);
  var list = fig.querySelector(".nc-rows");
  var note = fig.querySelector(".nc-note");
  var sv = fig.querySelector(".nc-sv");
  var chips = fig.querySelectorAll("[data-n]");
  var rows = {};
  list.querySelectorAll("li").forEach(function (li) { rows[li.getAttribute("data-food")] = li; });
  function fmt(v, unit) {
    var s = v >= 100 ? Math.round(v).toLocaleString("en-US") : String(v);
    return s + " " + unit;
  }
  function pick(key) {
    var n = data.nutrients.filter(function (x) { return x.key === key; })[0];
    var foods = data.foods.slice().sort(function (a, b) { return b.v[key] - a.v[key]; });
    var top = foods[0].v[key];
    foods.forEach(function (food) {
      var li = rows[food.key];
      li.style.setProperty("--w", (food.v[key] / top * 100).toFixed(1) + "%");
      li.querySelector(".nc-val").textContent = fmt(food.v[key], n.unit);
      list.appendChild(li);
    });
    var bc = data.foods.filter(function (x) { return x.hero; })[0].v[key];
    var dv = n.dv ? ", " + Math.round(bc / n.dv * 100) + "% of the Daily Value" : "";
    sv.textContent = (key === "kcal" ? fmt(bc, n.unit) : fmt(bc, n.unit) + " " + n.lower) + " per 100 g" + dv;
    note.textContent = data.notes[key];
    chips.forEach(function (c) { c.setAttribute("aria-pressed", c.getAttribute("data-n") === key ? "true" : "false"); });
  }
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      pick(c.getAttribute("data-n"));
      if (window.bcgTrack) window.bcgTrack("nutrient", { l: c.getAttribute("data-n") });
    });
  });
})();

// "What are you making?" finder
(function () {
  var root = document.querySelector("[data-finder]");
  if (!root) return;
  var data = JSON.parse(document.getElementById("finder-data").textContent);
  var ans = root.querySelector(".finder-answer");
  var chips = root.querySelectorAll("[data-pick]");
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      var d = data[c.getAttribute("data-pick")]; if (!d) return;
      if (window.bcgTrack) window.bcgTrack("finder", { l: d.id });
      chips.forEach(function (x) { x.setAttribute("aria-pressed", x === c ? "true" : "false"); });
      ans.classList.remove("swap"); void ans.offsetWidth; ans.classList.add("swap");
      ans.querySelector(".fa-photo").innerHTML = d.photo;
      ans.querySelector(".fa-title").textContent = d.h1;
      ans.querySelector(".fa-why").textContent = d.why;
      var links = ans.querySelectorAll(".fa-ctas a");
      links[0].href = d.href;
      links[1].href = "/wholesale/?product=" + encodeURIComponent(d.slug) + "&business=" + encodeURIComponent(d.business);
      if (window.matchMedia("(max-width: 680px)").matches) ans.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  });
})();

// Blister rust life cycle: step through, or play it
(function () {
  document.querySelectorAll(".diagram.rust").forEach(function (fig) {
    var buttons = fig.querySelectorAll("[data-go]");
    var play = fig.querySelector("[data-play]");
    var timer = null;
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    function go(n) {
      fig.setAttribute("data-step", String(n));
      buttons.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-go") === String(n) ? "true" : "false"); });
    }
    function stop() { clearInterval(timer); timer = null; if (play) play.textContent = "Play the cycle"; }
    buttons.forEach(function (b) { b.addEventListener("click", function () { stop(); go(+b.getAttribute("data-go")); }); });
    if (!play) return;
    play.addEventListener("click", function () {
      if (timer) { stop(); return; }
      if (window.bcgTrack) window.bcgTrack("rust", { l: location.pathname });
      var n = 1; go(n); play.textContent = "Stop";
      timer = setInterval(function () {
        n += 1;
        if (n > 4) { stop(); play.textContent = "Play again"; return; }
        go(n);
      }, reduce ? 4000 : 2600);
    });
  });
})();
