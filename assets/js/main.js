/* ==========================================================================
   NESE PRO — Interactions (démo, aucun envoi de données)
   ========================================================================== */
(() => {
  "use strict";

  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const fmt = (n, d = 0) => n.toLocaleString("fr-BE", { minimumFractionDigits: d, maximumFractionDigits: d });

  /* ---------- Header : masque au scroll, menu mobile ---------- */
  const header = $(".header");
  const mnav = $(".mnav");
  const burger = $(".burger");
  let lastY = window.scrollY;

  window.addEventListener("scroll", () => {
    const y = window.scrollY;
    if (!header || document.body.classList.contains("menu-open")) return;
    if (y > 320 && y > lastY + 6) header.classList.add("is-hidden");
    else if (y < lastY - 6 || y < 320) header.classList.remove("is-hidden");
    lastY = y;
  }, { passive: true });

  const toggleMenu = (open) => {
    if (!mnav) return;
    mnav.classList.toggle("is-open", open);
    document.body.classList.toggle("menu-open", open);
    burger.setAttribute("aria-expanded", open);
    burger.innerHTML = open
      ? '<svg class="i"><use href="#i-close"/></svg>'
      : '<svg class="i"><use href="#i-menu"/></svg>';
  };
  burger?.addEventListener("click", () => toggleMenu(!mnav.classList.contains("is-open")));
  $$(".mnav a").forEach(a => a.addEventListener("click", () => toggleMenu(false)));
  document.addEventListener("keydown", e => { if (e.key === "Escape") toggleMenu(false); });

  /* ---------- Apparitions au scroll ---------- */
  const io = new IntersectionObserver((entries) => {
    entries.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
    });
  }, { threshold: 0.14, rootMargin: "0px 0px -6% 0px" });
  $$("[data-reveal], .split-line").forEach(el => io.observe(el));

  /* ---------- Mot qui tourne dans le titre ---------- */
  $$(".rotator").forEach(rot => {
    const words = rot.dataset.words.split(",");
    rot.innerHTML = words.map((w, i) => `<span class="${i ? "is-next" : ""}">${w}</span>`).join("");
    const spans = $$("span", rot);
    let i = 0;
    const setW = () => { rot.style.width = spans[i].offsetWidth + "px"; };
    document.fonts?.ready.then(setW); setW();
    window.addEventListener("resize", setW);
    if (reduce) return;
    setInterval(() => {
      const cur = spans[i];
      i = (i + 1) % spans.length;
      const nxt = spans[i];
      cur.classList.add("is-out");
      nxt.classList.remove("is-next", "is-out");
      setW();
      setTimeout(() => { cur.classList.remove("is-out"); cur.classList.add("is-next"); }, 750);
    }, 2600);
  });

  /* ---------- Compteurs ---------- */
  const countIO = new IntersectionObserver(entries => {
    entries.forEach(en => {
      if (!en.isIntersecting) return;
      const el = en.target; countIO.unobserve(el);
      const end = parseFloat(el.dataset.count), dec = +(el.dataset.decimals || 0);
      const dur = 1700, t0 = performance.now();
      const tick = t => {
        const p = clamp((t - t0) / dur, 0, 1), e = 1 - Math.pow(1 - p, 3);
        el.textContent = fmt(end * e, dec);
        if (p < 1) requestAnimationFrame(tick);
      };
      reduce ? (el.textContent = fmt(end, dec)) : requestAnimationFrame(tick);
    });
  }, { threshold: 0.5 });
  $$("[data-count]").forEach(el => countIO.observe(el));

  /* ---------- Texte qui se révèle au scroll ---------- */
  const splitWords = (node) => {
    [...node.childNodes].forEach(n => {
      if (n.nodeType === 3) {
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(part => {
          if (!part) return;
          if (/^\s+$/.test(part)) frag.appendChild(document.createTextNode(part));
          else { const s = document.createElement("span"); s.className = "w"; s.textContent = part; frag.appendChild(s); }
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1) splitWords(n);
    });
  };
  const revealTexts = $$(".reveal-text").map(el => { splitWords(el); return { el, words: $$(".w", el) }; });
  const updateReveal = () => {
    const vh = window.innerHeight;
    revealTexts.forEach(({ el, words }) => {
      const r = el.getBoundingClientRect();
      const p = clamp((vh * 0.82 - r.top) / (r.height + vh * 0.3), 0, 1);
      const n = Math.round(p * words.length);
      words.forEach((w, i) => w.classList.toggle("on", i < n));
    });
  };
  if (revealTexts.length) {
    window.addEventListener("scroll", updateReveal, { passive: true });
    updateReveal();
  }

  /* ---------- Accordéons ---------- */
  $$("[data-acc]").forEach(group => {
    const single = group.dataset.acc === "single";
    $$("[data-acc-item]", group).forEach(item => {
      const head = $("[data-acc-head]", item);
      head.setAttribute("aria-expanded", item.classList.contains("is-open"));
      head.addEventListener("click", () => {
        const open = !item.classList.contains("is-open");
        if (single) $$("[data-acc-item].is-open", group).forEach(o => {
          if (o !== item) { o.classList.remove("is-open"); $("[data-acc-head]", o).setAttribute("aria-expanded", "false"); }
        });
        item.classList.toggle("is-open", open);
        head.setAttribute("aria-expanded", open);
      });
    });
  });

  /* ---------- Avant / Après ---------- */
  $$(".ba").forEach(ba => {
    const range = $(".ba__range", ba);
    const set = v => { ba.style.setProperty("--pos", v + "%"); range.value = v; };
    range.addEventListener("input", () => set(range.value));
    if (reduce) return;
    const baIO = new IntersectionObserver(([en]) => {
      if (!en.isIntersecting) return;
      baIO.disconnect();
      const keys = [[0, 50], [700, 82], [1500, 24], [2300, 50]];
      const t0 = performance.now();
      const ease = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
      const tick = t => {
        const el = t - t0;
        let k = keys.findIndex(([kt]) => kt > el);
        if (k === -1) { set(50); return; }
        const [ta, va] = keys[k - 1], [tb, vb] = keys[k];
        set(va + (vb - va) * ease((el - ta) / (tb - ta)));
        requestAnimationFrame(tick);
      };
      setTimeout(() => requestAnimationFrame(tick), 300);
    }, { threshold: 0.55 });
    baIO.observe(ba);
  });

  /* ---------- Petite gerbe de gouttes (confirmation de formulaire) ---------- */
  const burst = (box, x, y, n = 9) => {
    for (let k = 0; k < n; k++) {
      const d = document.createElement("span");
      d.className = "drop";
      const a = (Math.PI * 2 * k) / n, r = 26 + Math.random() * 22;
      d.style.cssText = `left:${x}px;top:${y}px;--dx:${Math.cos(a) * r}px;--dy:${Math.sin(a) * r}px`;
      box.appendChild(d);
      setTimeout(() => d.remove(), 650);
    }
  };

  /* ---------- Boucles infinies (rubans, avis) ---------- */
  $$(".ribbon__track, .tcol__track").forEach(t => {
    const clone = t.innerHTML;
    t.insertAdjacentHTML("beforeend", clone);
    [...t.children].slice(t.children.length / 2).forEach(c => c.setAttribute("aria-hidden", "true"));
  });

  /* ---------- Switch Particuliers / Professionnels ---------- */
  $$("[data-toggle]").forEach(tg => {
    const pill = $(".toggle__pill", tg);
    const btns = $$("button", tg);
    const place = btn => {
      pill.style.width = btn.offsetWidth + "px";
      pill.style.transform = `translateX(${btn.offsetLeft - 6}px)`;
    };
    btns.forEach(btn => btn.addEventListener("click", () => {
      btns.forEach(b => { b.classList.toggle("is-active", b === btn); b.setAttribute("aria-pressed", b === btn); });
      place(btn);
      btns.forEach(b => {
        const panel = $(b.dataset.show);
        if (!panel) return;
        const on = b === btn;
        panel.hidden = !on;
        if (on) { panel.classList.remove("is-entering"); void panel.offsetWidth; panel.classList.add("is-entering"); }
      });
    }));
    const init = () => place(btns.find(b => b.classList.contains("is-active")) || btns[0]);
    document.fonts?.ready.then(init); init();
    window.addEventListener("resize", init);
  });

  /* ---------- Zone d'intervention ---------- */
  const TOWNS = {
    "1300": "Wavre", "1301": "Bierges", "1310": "La Hulpe", "1315": "Incourt", "1320": "Beauvechain",
    "1325": "Chaumont-Gistoux", "1330": "Rixensart", "1331": "Rosières", "1332": "Genval",
    "1340": "Ottignies", "1341": "Céroux-Mousty", "1342": "Limelette", "1348": "Louvain-la-Neuve",
    "1360": "Perwez", "1370": "Jodoigne", "1380": "Lasne", "1390": "Grez-Doiceau", "1400": "Nivelles",
    "1410": "Waterloo", "1420": "Braine-l'Alleud", "1435": "Mont-Saint-Guibert", "1450": "Chastre",
    "1457": "Walhain", "1470": "Genappe", "1490": "Court-Saint-Étienne", "1495": "Villers-la-Ville",
    "5030": "Gembloux"
  };
  // Grandes villes : plage de codes postaux -> [nom, clé sur la carte]
  const CITIES = [[1000, 1299, "Bruxelles", "bxl"], [3000, 3012, "Leuven", "leuven"],
                  [5000, 5101, "Namur", "namur"], [6000, 6061, "Charleroi", "charleroi"]];
  $$("[data-zip]").forEach(form => {
    const input = $("input", form);
    const out = $(".zip-result", form.parentElement);
    const scope = form.closest("section") || document;
    const say = (cls, icon, html) => {
      out.className = "zip-result " + cls;
      out.innerHTML = `<span class="zip-result__ico"><svg class="i"><use href="#i-${icon}"/></svg></span><span>${html}</span>`;
    };
    const check = () => {
      const v = input.value.replace(/\D/g, "").slice(0, 4);
      input.value = v;
      $$(".is-hit", scope).forEach(e => e.classList.remove("is-hit"));
      if (v.length < 4) return say("is-idle", "pin", "Entrez vos 4 chiffres, on vous répond tout de suite.");
      const n = +v;
      const city = CITIES.find(([a, b]) => n >= a && n <= b);
      const key = city ? city[3] : v;
      $$(`[data-zips~="${key}"]`, scope).forEach(e => e.classList.add("is-hit"));
      const core = TOWNS[v] || (key === "bxl" && city[2]) || (n >= 1300 && n <= 1499 ? "votre commune du Brabant wallon" : null);
      if (core) say("is-ok", "check", `<b>Bonne nouvelle !</b> ${core} fait partie de notre zone principale. Votre aide-ménagère peut commencer sous 72 h.`);
      else if (city) say("is-ok", "check", `<b>Bonne nouvelle !</b> Nous nous déplaçons aussi à ${city[2]}. Contactez-nous pour organiser votre prestation.`);
      else if (n >= 1000) say("is-ok", "check", "<b>Bonne nouvelle !</b> Nous intervenons partout en Belgique. Contactez-nous pour organiser votre prestation.");
      else say("is-ko", "close", "<b>Ce code ne semble pas belge.</b> Vérifiez vos 4 chiffres, ou appelez-nous.");
    };
    input.addEventListener("input", check);
    form.addEventListener("submit", e => { e.preventDefault(); check(); });
  });

  /* ---------- Simulateur : formule recommandée ---------- */
  const sim = $("#simulateur");
  if (sim) {
    const PRESET = { kot: 25, appart: 70, maison: 120, villa: 180 };
    const surface = $("#sim-surface", sim);
    const out = {
      formula: $("#sim-formula"), price: $("#sim-price"), unit: $("#sim-unit"),
      hours: $("#sim-hours"), detail: $("#sim-detail"), prod: $("#sim-prod")
    };
    // Temps estimé par visite selon la surface (à ajuster avec Jean-Jacques)
    const baseHours = m2 => m2 <= 70 ? 2 : m2 <= 110 ? 2.5 : m2 <= 150 ? 3 : 3 + Math.ceil((m2 - 150) / 50) * 0.5;
    let shown = 0, raf = 0;
    const tween = to => {
      cancelAnimationFrame(raf);
      const from = shown, t0 = performance.now(), dur = 600;
      const tick = t => {
        const p = clamp((t - t0) / dur, 0, 1), e = 1 - Math.pow(1 - p, 3);
        shown = from + (to - from) * e;
        out.price.textContent = fmt(Math.round(shown), 0);
        if (p < 1) raf = requestAnimationFrame(tick);
      };
      raf = requestAnimationFrame(tick);
    };
    const calc = () => {
      const freq = $("input[name=freq]:checked", sim).value;
      const m2 = +surface.value;
      $("#sim-surface-out", sim).textContent = m2 + " m²";
      surface.style.setProperty("--fill", ((m2 - surface.min) / (surface.max - surface.min) * 100) + "%");
      const h = baseHours(m2);
      const confort = $$("input[data-confort]:checked", sim).length > 0;
      const extra = $("#sim-extra", sim).checked;
      out.prod.textContent = $("#sim-products", sim).checked ? "Les nôtres (supplément)" : "Les vôtres";
      let f;
      if (freq === "weekly") f = !extra && h <= 2 ? ["Sérénité", 220, "€ / mois", "Tâches selon vos besoins", "4 × 2 h par mois"]
                                                  : ["Sérénité sur mesure", null, "Sur devis", "Un rendez-vous par semaine", "À définir ensemble"];
      else f = extra || h > 3 ? ["Sur mesure", null, "Sur devis", "Adapté à votre logement", "À définir ensemble"]
             : confort || h > 2 ? ["Confort", 80, "€ / visite", "Général, draps, linge simple", "3 heures"]
             : ["Essentielle", 55, "€ / visite", "Sols, poussière, cuisine, sanitaires", "2 heures"];
      out.hours.textContent = f[4];
      out.formula.textContent = f[0];
      out.detail.textContent = f[3];
      out.unit.textContent = f[2];
      out.price.parentElement.classList.toggle("is-quote", f[1] === null);
      if (f[1] === null) { cancelAnimationFrame(raf); out.price.textContent = ""; shown = 0; }
      else tween(f[1]);
    };
    $$("input[name=home]", sim).forEach(r => r.addEventListener("change", () => { surface.value = PRESET[r.value]; calc(); }));
    sim.addEventListener("input", calc);
    sim.addEventListener("change", calc);
    calc();
  }

  /* ---------- Formulaires de démo ---------- */
  const validate = (scope) => {
    let ok = true, first = null;
    $$("[required]", scope).forEach(f => {
      const field = f.closest(".field") || f.closest(".check") || f.parentElement;
      let valid;
      if (f.type === "radio") valid = !!$(`input[name="${f.name}"]:checked`, scope);
      else if (f.type === "checkbox") valid = f.checked;
      else valid = f.value.trim() !== "" && f.checkValidity();
      field.classList.toggle("is-invalid", !valid);
      if (!valid) { ok = false; first = first || f; }
    });
    if (first) first.focus({ preventScroll: false });
    return ok;
  };
  const celebrate = (form) => {
    const icon = $(".form-success__icon", form);
    if (!icon || reduce) return;
    const box = form.closest(".quote-card, .form-card") || form;
    box.style.position = box.style.position || "relative";
    setTimeout(() => {
      const r = icon.getBoundingClientRect(), br = box.getBoundingClientRect();
      burst(box, r.left - br.left + r.width / 2, r.top - br.top + r.height / 2, 14);
    }, 250);
  };
  $$("form[data-fake], form[data-wizard]").forEach(form => {
    const clear = e => {
      const t = e.target;
      t.closest(".field, .check")?.classList.remove("is-invalid");
      if (t.type === "radio") $$(`input[name="${t.name}"]`, form).forEach(r => r.parentElement.classList.remove("is-invalid"));
    };
    form.addEventListener("input", clear);
    form.addEventListener("change", clear);
  });
  $$("form[data-fake]").forEach(form => {
    form.addEventListener("submit", e => {
      e.preventDefault();
      if (!validate(form)) return;
      form.classList.add("is-sent");
      celebrate(form);
    });
  });
  $$("form[data-newsletter]").forEach(form => form.addEventListener("submit", e => {
    e.preventDefault();
    const btn = $("button", form);
    btn.textContent = "Merci ✓";
    $("input", form).value = "";
  }));

  /* ---------- Formulaire multi-étapes ---------- */
  $$("[data-wizard]").forEach(wz => {
    const steps = $$(".wstep", wz);
    const bars = $$(".wizard__progress span", wz);
    const back = $(".wizard__back", wz);
    const next = $(".wizard__next", wz);
    const label = $(".wizard__steplabel", wz);
    const err = $(".wizard__error", wz);
    let cur = 0;
    const show = () => {
      steps.forEach((s, i) => s.classList.toggle("is-active", i === cur));
      bars.forEach((b, i) => b.classList.toggle("is-done", i <= cur));
      back.hidden = cur === 0;
      $(".btn__label", next).textContent = cur === steps.length - 1 ? "Envoyer ma demande" : "Continuer";
      label.textContent = `Étape ${cur + 1} sur ${steps.length}`;
      err.textContent = "";
    };
    back.addEventListener("click", () => { cur = Math.max(0, cur - 1); show(); });
    wz.addEventListener("submit", e => {
      e.preventDefault();
      if (!validate(steps[cur])) { err.textContent = "Il manque une petite info pour continuer."; return; }
      if (cur < steps.length - 1) { cur++; show(); wz.scrollIntoView({ behavior: "smooth", block: "start" }); return; }
      wz.classList.add("is-sent");
      wz.scrollIntoView({ behavior: "smooth", block: "start" });
      celebrate(wz);
    });
    wz.addEventListener("change", () => { err.textContent = ""; });
    show();
  });

  /* ---------- Divers ---------- */
  $$("[data-year]").forEach(el => { el.textContent = new Date().getFullYear(); });
})();
