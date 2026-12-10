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

  // Pages can be prerendered by the speculation rules. Count them only once someone actually opens them.
  var engaged = 0, since = 0, maxScroll = 0, sent = false;
  function activate() {
    track("pageview");
    if (document.visibilityState === "visible") since = Date.now();
  }
  if (document.prerendering) document.addEventListener("prerenderingchange", activate, { once: true });
  else activate();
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
    if (document.prerendering) return;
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

// Fallback for the reading progress bar where scroll-driven animations aren't supported
(function () {
  var bar = document.querySelector(".progress");
  if (!bar || (window.CSS && CSS.supports && CSS.supports("animation-timeline: scroll()"))) return;
  var queued = false;
  function update() {
    queued = false;
    var d = document.documentElement;
    var max = Math.max(d.scrollHeight - window.innerHeight, 1);
    bar.style.setProperty("--p", Math.min(1, window.scrollY / max).toFixed(4));
  }
  window.addEventListener("scroll", function () { if (!queued) { queued = true; requestAnimationFrame(update); } }, { passive: true });
  update();
})();

// Timeline: the year and the meter follow the step in the middle of the screen
(function () {
  var root = document.querySelector("[data-tl]");
  if (!root || !("IntersectionObserver" in window)) return;
  var steps = Array.prototype.slice.call(root.querySelectorAll(".tl-steps li"));
  var year = root.querySelector("[data-tl-year]");
  var meter = root.querySelector(".tl-meter");
  var reachedEnd = false;
  function setActive(i) {
    steps.forEach(function (li, j) { li.classList.toggle("on", j <= i); });
    if (year) year.textContent = steps[i].getAttribute("data-year");
    if (meter) meter.style.setProperty("--tl", ((i + 1) / steps.length * 100).toFixed(1) + "%");
    if (i === steps.length - 1 && !reachedEnd) { reachedEnd = true; if (window.bcgTrack) window.bcgTrack("timeline", { l: "end" }); }
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) setActive(steps.indexOf(en.target)); });
  }, { rootMargin: "-45% 0px -45% 0px" });
  steps.forEach(function (li) { io.observe(li); });
  setActive(0);
})();

// Nutrient bars grow in the first time the chart scrolls into view
(function () {
  var fig = document.querySelector(".nutchart");
  if (!fig || !("IntersectionObserver" in window) || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var r = fig.getBoundingClientRect();
  if (r.top < window.innerHeight) return;
  fig.classList.add("is-waiting");
  var io = new IntersectionObserver(function (entries) {
    if (entries[0].isIntersecting) { fig.classList.remove("is-waiting"); io.disconnect(); }
  }, { threshold: 0.35 });
  io.observe(fig);
})();

// State map: choose a state to read its rule
(function () {
  var fig = document.querySelector("[data-map]");
  if (!fig) return;
  var data = JSON.parse(document.getElementById("map-data").textContent);
  var card = fig.querySelector(".sm-card");
  var paths = fig.querySelectorAll(".usmap .st[role=button]");
  var chips = fig.querySelectorAll("[data-pick-state]");
  function esc(t) { var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
  function pick(name, fromUser) {
    var d = data[name]; if (!d) return;
    card.className = "sm-card" + (d.status === "conditions" ? " is-conditions" : "");
    card.innerHTML = "<h3>" + esc(name) + '</h3><p class="sm-status">' + esc(d.label) + "</p><p>" + esc(d.text) +
      '</p><p class="sm-src">Source: <a href="' + esc(d.url) + '" rel="noopener">' + esc(d.src) + "</a></p>";
    paths.forEach(function (p) { p.classList.toggle("on", p.getAttribute("data-state") === name); });
    chips.forEach(function (c) { c.setAttribute("aria-pressed", c.getAttribute("data-pick-state") === name ? "true" : "false"); });
    if (fromUser && window.bcgTrack) window.bcgTrack("map", { l: name });
  }
  paths.forEach(function (p) {
    p.addEventListener("click", function () { pick(p.getAttribute("data-state"), true); });
    p.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pick(p.getAttribute("data-state"), true); }
    });
  });
  chips.forEach(function (c) { c.addEventListener("click", function () { pick(c.getAttribute("data-pick-state"), true); }); });
})();

// Myth or fact: flip the cards
(function () {
  var root = document.querySelector("[data-myths]");
  if (!root) return;
  var score = document.querySelector("[data-myth-score]");
  var cards = root.querySelectorAll(".myth");
  var seen = {};
  function report() {
    var n = Object.keys(seen).length;
    if (!score || !n) return;
    score.textContent = n === cards.length ? "All " + cards.length + " flipped. The full stories are in History and Science."
      : n + " of " + cards.length + " flipped.";
  }
  cards.forEach(function (card, i) {
    var front = card.querySelector(".m-front");
    var back = card.querySelector(".m-back");
    front.addEventListener("click", function () {
      card.classList.add("flipped");
      back.focus({ preventScroll: true });
      if (!seen[i]) { seen[i] = 1; report(); if (window.bcgTrack) window.bcgTrack("myth", { l: String(i + 1) }); }
    });
    card.querySelector(".m-again").addEventListener("click", function () {
      card.classList.remove("flipped");
      front.focus({ preventScroll: true });
    });
  });
})();

// Fruit calculator: frozen Black Currants for a batch
(function () {
  var fig = document.querySelector("[data-calc]");
  if (!fig) return;
  var GAL = { bbl: 31, gal: 1, hl: 26.4172, l: 0.264172 };
  var LEVEL = { subtle: [0.25, 0.5], balanced: [0.5, 1], bold: [1, 2] };
  var LABEL = { bbl: "bbl", gal: "gal", hl: "hL", l: "L" };
  var size = fig.querySelector("#calc-size"), unit = fig.querySelector("#calc-unit");
  var lbOut = fig.querySelector(".calc-lb"), detail = fig.querySelector(".calc-detail");
  var cta = fig.querySelector("[data-calc-cta]");
  function n(v) { return v >= 100 ? Math.round(v).toLocaleString("en-US") : v >= 10 ? String(Math.round(v)) : String(Math.round(v * 10) / 10); }
  function state() {
    var s = parseFloat(size.value);
    var lv = fig.querySelector('input[name="calc-level"]:checked');
    return { size: s > 0 ? s : 0, unit: unit.value, level: lv ? lv.value : "balanced" };
  }
  function update() {
    var st = state();
    var gal = st.size * GAL[st.unit];
    var lo = gal * LEVEL[st.level][0], hi = gal * LEVEL[st.level][1];
    if (!gal) { lbOut.textContent = "Enter a batch size"; detail.textContent = ""; return; }
    lbOut.textContent = n(lo) + " to " + n(hi) + " lb";
    var cases = hi >= 50 ? "about " + Math.ceil(hi / 50) + " × 50 lb cases" : hi >= 25 ? "about " + Math.ceil(hi / 25) + " × 25 lb cases" : "about " + Math.ceil(hi / 5) + " × 5 lb packs";
    detail.textContent = n(lo * 0.4536) + " to " + n(hi * 0.4536) + " kg of frozen Black Currants. The top of the range is " + cases + ".";
  }
  fig.addEventListener("input", update);
  fig.addEventListener("change", update);
  update();
  if (cta) cta.addEventListener("click", function () {
    var st = state();
    var form = document.getElementById("request-form");
    if (window.bcgTrack) window.bcgTrack("calc", { l: n(st.size * GAL[st.unit]) + " gal, " + st.level });
    if (!form) return;
    var f = form.elements;
    if (f.application && !f.application.value) f.application.value = "Black Currant beer, " + n(st.size) + " " + LABEL[st.unit] + " batch, " + st.level + " fruit character";
    var sel = document.getElementById("f-product");
    if (sel) { sel.value = "frozen-black-currants"; sel.dispatchEvent(new Event("change")); }
    if (f.business_type && !f.business_type.value && /\/uses\/brewing\//.test(location.pathname)) f.business_type.value = "brewery";
  });
})();

// On-this-page links follow the reader
(function () {
  var nav = document.querySelector("[data-toc]");
  if (!nav) return;
  var links = Array.prototype.slice.call(nav.querySelectorAll("a"));
  var targets = links.map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); });
  var queued = false;
  function update() {
    queued = false;
    var current = -1;
    for (var i = 0; i < targets.length; i++) {
      if (targets[i] && targets[i].getBoundingClientRect().top < 160) current = i;
    }
    links.forEach(function (a, i) { if (i === current) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
  }
  window.addEventListener("scroll", function () { if (!queued) { queued = true; requestAnimationFrame(update); } }, { passive: true });
  update();
})();

// Mobile sample bar: shows after the intro, hides when the request form is on screen
(function () {
  var bar = document.querySelector("[data-sticky-cta]");
  var form = document.getElementById("request");
  if (!bar || !form || !("IntersectionObserver" in window)) return;
  var formVisible = false, queued = false;
  function update() {
    queued = false;
    bar.classList.toggle("show", window.scrollY > window.innerHeight * 0.8 && !formVisible);
  }
  new IntersectionObserver(function (entries) { formVisible = entries[0].isIntersecting; update(); }, { rootMargin: "0px 0px 120px 0px" }).observe(form);
  window.addEventListener("scroll", function () { if (!queued) { queued = true; requestAnimationFrame(update); } }, { passive: true });
})();

// Search: ⌘K, Ctrl+K or "/" opens it. The index is a small JSON file loaded on first use.
(function () {
  var dlg = document.getElementById("search");
  if (!dlg || typeof dlg.showModal !== "function") {
    document.querySelectorAll("[data-search-open]").forEach(function (b) { b.hidden = true; });
    return;
  }
  var input = document.getElementById("search-input");
  var list = document.getElementById("search-results");
  var index = null, results = [], sel = 0, lastQ = "";
  var isMac = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent);
  document.querySelectorAll(".search-btn kbd").forEach(function (k) { k.textContent = isMac ? "⌘K" : "Ctrl K"; });

  function load() {
    if (index) return Promise.resolve(index);
    return fetch("/search.json").then(function (r) { return r.json(); }).then(function (j) { index = j; return j; });
  }
  function norm(t) { return (t || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function score(item, words) {
    var t = norm(item.t), h = norm(item.h.join(" ")), d = norm(item.d), k = item.k || "", total = 0;
    for (var i = 0; i < words.length; i++) {
      var w = words[i], s = 0;
      if (t.indexOf(w) > -1) s += t.indexOf(w) === 0 ? 6 : 4;
      if (h.indexOf(w) > -1) s += 2;
      if (d.indexOf(w) > -1) s += 1;
      if (k.indexOf(w) > -1) s += 0.5;
      if (!s) return 0;
      total += s;
    }
    return total;
  }
  function esc(t) { var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
  function render() {
    var q = norm(input.value.trim());
    var words = q.split(/\s+/).filter(Boolean);
    if (!words.length) results = index.filter(function (x) { return x.s === "Guide"; });
    else results = index.map(function (x) { return { x: x, s: score(x, words) }; })
      .filter(function (r) { return r.s > 0; })
      .sort(function (a, b) { return b.s - a.s; }).slice(0, 8).map(function (r) { return r.x; });
    sel = 0;
    if (!results.length) {
      list.innerHTML = '<li class="sd-empty">Nothing matches "' + esc(input.value.trim()) + '". Try a format, a drink or a state, like "concentrate", "cider" or "Maine".</li>';
      return;
    }
    list.innerHTML = results.map(function (r, i) {
      return '<li><a id="sr-' + i + '" role="option" href="' + r.u + '" aria-selected="' + (i === 0) + '"><span class="sr-s">' + esc(r.s) +
        '</span><span class="sr-t">' + esc(r.t) + '</span><span class="sr-d">' + esc(r.d) + "</span></a></li>";
    }).join("");
    input.setAttribute("aria-activedescendant", "sr-0");
  }
  function move(by) {
    if (!results.length) return;
    sel = (sel + by + results.length) % results.length;
    list.querySelectorAll("a").forEach(function (a, i) { a.setAttribute("aria-selected", i === sel ? "true" : "false"); });
    var a = document.getElementById("sr-" + sel);
    input.setAttribute("aria-activedescendant", "sr-" + sel);
    if (a) a.scrollIntoView({ block: "nearest" });
  }
  function open() {
    if (dlg.open) return;
    dlg.showModal();
    input.value = "";
    list.innerHTML = "";
    load().then(render).catch(function () { list.innerHTML = '<li class="sd-empty">Search couldn’t load. Use the menu to browse the guide.</li>'; });
  }
  document.querySelectorAll("[data-search-open]").forEach(function (b) { b.addEventListener("click", open); });
  dlg.querySelector("[data-search-close]").addEventListener("click", function () { dlg.close(); });
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
  input.addEventListener("input", function () { if (index) render(); });
  input.addEventListener("keydown", function (e) {
    if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
    else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
    else if (e.key === "Enter" && results[sel]) { e.preventDefault(); list.querySelectorAll("a")[sel].click(); }
  });
  list.addEventListener("click", function (e) {
    var a = e.target.closest("a"); if (!a) return;
    lastQ = input.value.trim();
    if (window.bcgTrack && lastQ) window.bcgTrack("search", { l: lastQ.slice(0, 80) + " > " + a.getAttribute("href") });
    if (a.getAttribute("href").split("#")[0] === location.pathname) dlg.close();
  });
  document.addEventListener("keydown", function (e) {
    var t = e.target, typing = t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName));
    if ((e.key === "k" || e.key === "K") && (e.metaKey || e.ctrlKey)) { e.preventDefault(); open(); }
    else if (e.key === "/" && !typing && !e.metaKey && !e.ctrlKey && !e.altKey) { e.preventDefault(); open(); }
  });
})();
