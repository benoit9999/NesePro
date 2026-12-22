# -*- coding: utf-8 -*-
"""Assemble les pages statiques Nese Pro (partials + contenu)."""
import hashlib, re, sys, pathlib

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
PARTIALS = ROOT / "partials"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent

PAGES = [
    ("index.html", "home", "Nese Pro — Société de nettoyage à Ottignies-Louvain-la-Neuve",
     "Nese Pro, société de nettoyage basée à Ottignies-Louvain-la-Neuve : ménage chez les particuliers et les seniors, grand nettoyage, vitres, fin de bail, bureaux et restaurants, partout en Belgique."),
    ("services.html", "services", "Nos services de nettoyage — Nese Pro",
     "Ménage régulier, ménage seniors, grand nettoyage, repassage, vitres et façades, fin de bail, après travaux, bureaux, commerces et restaurants : tous les services Nese Pro."),
    ("tarifs.html", "tarifs", "Tarifs & formules — Nese Pro",
     "Formules Essentielle, Confort et Sérénité dès 55 € la visite. Devis gratuit, tarifs négociables."),
    ("a-propos.html", "apropos", "À propos — Nese Pro",
     "Plus de 10 ans d'expérience dans le nettoyage. Découvrez l'histoire de Nese Pro, ses valeurs et ses engagements."),
    ("recrutement.html", "jobs", "Jobs nettoyage — Rejoindre Nese Pro",
     "Nese Pro recrute des aide-ménagères et agents d'entretien expérimentés : période d'essai puis CDD ou CDI, missions chez les particuliers et les professionnels."),
    ("contact.html", "contact", "Contact & devis gratuit — Nese Pro",
     "Demandez votre devis gratuit en 1 minute. Nese Pro vous répond sous 24 h, tous les jours de 9 h à 17 h. Intervention partout en Belgique."),
    ("mentions-legales.html", "legal", "Mentions légales — Nese Pro",
     "Mentions légales du site de Nese Pro SRL."),
    ("confidentialite.html", "privacy", "Politique de confidentialité — Nese Pro",
     "Comment Nese Pro SRL traite vos données personnelles, et vos droits."),
]

NAV = [("index.html", "home", "Accueil"), ("services.html", "services", "Services"),
       ("tarifs.html", "tarifs", "Tarifs"), ("a-propos.html", "apropos", "À propos"),
       ("recrutement.html", "jobs", "Jobs"), ("contact.html", "contact", "Contact")]

# --- Coordonnées : à remplacer par les vraies dès qu'on les a ---
PHONE = "0485 00 13 91"
PHONE_TEL = "+32485001391"
EMAIL = "contact@nesepro.com"
HOURS = "Tous les jours, 9 h – 17 h"

NEODASTES = (ROOT / "partials" / "neodastes.svg").read_text(encoding="utf-8").strip()

def asset(path):
    """Adresse d'un fichier avec l'empreinte de son contenu : elle change a chaque
    modification, donc un navigateur ne melange jamais une nouvelle page et d'anciens styles."""
    data = (ROOT.parent / path).read_bytes().replace(b"\r\n", b"\n")
    return f"{path}?v={hashlib.md5(data).hexdigest()[:8]}"

def ico(name, cls="i"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'

S = 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "arrow-ur": '<path d="M7 17 17 7M8 7h9v9"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "chevron": '<path d="m9 6 6 6-6 6"/>',
    "sparkle": '<path fill="currentColor" stroke="none" d="M12 2c.8 5.5 4.5 9.2 10 10-5.5.8-9.2 4.5-10 10-.8-5.5-4.5-9.2-10-10 5.5-.8 9.2-4.5 10-10z"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "mail": '<rect x="2.5" y="4.5" width="19" height="15" rx="2.5"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "clock": '<circle cx="12" cy="12" r="9.5"/><path d="M12 7v5l3.5 2"/>',
    "star": '<path fill="currentColor" stroke="none" d="m12 2.5 2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z"/>',
    "home": '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
    "building": '<rect x="4" y="2.5" width="16" height="19" rx="2"/><path d="M9 21.5v-4h6v4M8.5 7h.01M12 7h.01M15.5 7h.01M8.5 11h.01M12 11h.01M15.5 11h.01M8.5 15h.01M15.5 15h.01"/>',
    "iron": '<path d="M3 18h18l-1.6-6.2A3.5 3.5 0 0 0 16 9.2H10A7 7 0 0 0 3 16z"/><path d="M9 9.2V6.5A1.5 1.5 0 0 1 10.5 5H18"/>',
    "window": '<rect x="3.5" y="3" width="17" height="18" rx="2"/><path d="M12 3v18M3.5 12h17"/>',
    "box": '<path d="m21 8-9-5-9 5v8l9 5 9-5z"/><path d="m3 8 9 5 9-5M12 13v8"/>',
    "roller": '<rect x="3" y="3" width="15" height="6" rx="2"/><path d="M18 6h2.5v5.5H11V15"/><rect x="9" y="15" width="4" height="6.5" rx="1"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10Z"/><path d="M2 21c0-3 1.9-5.4 5.1-6"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/><path d="m9 12 2 2 4-4"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
    "user-check": '<circle cx="9" cy="7" r="4"/><path d="M2 21v-2a4 4 0 0 1 4-4h6a4 4 0 0 1 4 4v2"/><path d="m16 11 2 2 4-4"/>',
    "calendar": '<rect x="3" y="4.5" width="18" height="17" rx="2"/><path d="M16 2.5v4M8 2.5v4M3 10h18"/>',
    "euro": '<path d="M18 7a7 7 0 1 0 0 10M4 10h10M4 14h10"/>',
    "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h10"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "spray": '<path d="M9 10h6l1 11H8z"/><path d="M10.5 10V6.5h3V10M13.5 6.5H17l2-2"/><path d="M19.5 8h.01M21 10.5h.01M21 5.5h.01"/>',
    "smile": '<circle cx="12" cy="12" r="9.5"/><path d="M8 14s1.5 2 4 2 4-2 4-2M9 9.5h.01M15 9.5h.01"/>',
    "car": '<path d="M5 17H3v-4l2-5.5h14L21 13v4h-2"/><circle cx="7.5" cy="17" r="2"/><circle cx="16.5" cy="17" r="2"/><path d="M9.5 17h5M3 13h18"/>',
    "grad": '<path d="M22 9.5 12 4.5 2 9.5l10 5z"/><path d="M6 11.5V16c3 2.2 9 2.2 12 0v-4.5M22 9.5V15"/>',
    "refresh": '<path d="M21 12a9 9 0 1 1-2.6-6.4L21 8"/><path d="M21 3v5h-5"/>',
    "key": '<circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 9.8-9.8M16 7l3 3M18.5 4.5l2 2"/>',
    "store": '<path d="M3 9.5 4.5 4h15L21 9.5"/><path d="M3 9.5a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/><path d="M5 12.5V20h14v-7.5M10 20v-5h4v5"/>',
    "bath": '<path d="M3 12h18v3a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5z"/><path d="M6 12V5.5A2.5 2.5 0 0 1 8.5 3c1.2 0 2.2.8 2.5 2M7 20l-1 1.5M17 20l1 1.5"/>',
    "oven": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 8h18"/><rect x="7" y="11" width="10" height="6.5" rx="1"/><path d="M7 5.5h.01M10 5.5h.01"/>',
    "fridge": '<rect x="5" y="2.5" width="14" height="19" rx="2"/><path d="M5 10h14M8.5 6v1.5M8.5 13v3"/>',
    "paw": '<circle cx="11" cy="4.5" r="2"/><circle cx="18" cy="8.5" r="2"/><circle cx="4" cy="8.5" r="2"/><path d="M8 14.5a4 4 0 0 1 7 0l1.5 2.6a2.5 2.5 0 0 1-2.9 3.6c-1-.3-1.8-.5-2.6-.5s-1.6.2-2.6.5a2.5 2.5 0 0 1-2.9-3.6z"/>',
    "shirt": '<path d="M20.4 6.6 16 3.5a4 4 0 0 1-8 0L3.6 6.6a1 1 0 0 0-.4 1.1l1 3a1 1 0 0 0 1.2.6L7 10.8V20a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1v-9.2l1.6.5a1 1 0 0 0 1.2-.6l1-3a1 1 0 0 0-.4-1.1z"/>',
    "sofa": '<path d="M4 11V8a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v3"/><path d="M2 16a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-4a2 2 0 0 0-4 0v1.5H6V12a2 2 0 0 0-4 0z"/><path d="M5 18v2M19 18v2"/>',
    "drag": '<path d="m9 7-5 5 5 5M15 7l5 5-5 5"/>',
    "heart": '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "award": '<circle cx="12" cy="8.5" r="6"/><path d="M8.5 13.5 7 22l5-3 5 3-1.5-8.5"/>',
    "broom": '<path d="m19.5 2.5-7.2 7.2"/><path d="M14.5 12.2 11.8 9.5c-2.3-.7-4.7.3-5.9 2.4L3 17l4 4 5.1-2.9c2.1-1.2 3.1-3.6 2.4-5.9z"/><path d="m7.5 14.5 2 2"/>',
    "bubbles": '<circle cx="9" cy="14" r="6.5"/><circle cx="18" cy="6" r="3.5"/><path d="M5.8 11.6a3.6 3.6 0 0 1 2.4-2.1"/>',
    "gift": '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7M7.5 8a2.5 2.5 0 0 1 0-5C10 3 12 8 12 8s2-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
    "route": '<circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/>',
    "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
    "facebook": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6zM2 9h4v12H2z"/><circle cx="4" cy="4" r="2"/>',
    "thumb": '<path d="M7 10v11M15 5.9 14 10h5.8a2 2 0 0 1 1.9 2.6l-2.3 7A2 2 0 0 1 17.5 21H4a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1h2.8a2 2 0 0 0 1.8-1.1L12 2a3.1 3.1 0 0 1 3 3.9z"/>',
}

SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24" {S}>{v}</symbol>' for k, v in ICONS.items()
) + (
    '<symbol id="logo-mark" viewBox="0 0 40 40">'
    '<circle cx="17" cy="23" r="15" fill="#FFE8A3"/>'
    '<circle cx="33" cy="7.5" r="4.5" fill="none" stroke="#FFE8A3" stroke-width="2.2"/>'
    '<path d="M17 13c.7 5 3.3 8.3 8.5 10-5.2 1.7-7.8 5-8.5 10-.7-5-3.3-8.3-8.5-10 5.2-1.7 7.8-5 8.5-10z" fill="#0B3B33"/>'
    '<path d="M7.2 19.4a10.6 10.6 0 0 1 5.2-6.3" stroke="#fff" stroke-width="2" stroke-linecap="round" fill="none" opacity=".85"/>'
    '</symbol>'
) + '</defs></svg>'

def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="fr-BE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0B3B33">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@300..800&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{asset("assets/css/style.css")}">
</head>'''


def header(active):
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{h}"{cur if k == active else ""}>{t}</a>' for h, k, t in NAV)
    arrow = ico("arrow-ur")
    mlinks = "".join(f'<a href="{h}"{cur if k == active else ""}>{t}{arrow}</a>' for h, k, t in NAV)
    return f'''
<a class="sr-only" href="#main">Aller au contenu</a>
<header class="header">
  <div class="header__bar">
    <a href="index.html" class="logo" aria-label="Nese Pro — accueil"><svg aria-hidden="true"><use href="#logo-mark"/></svg><span>Nese <em>Pro</em></span></a>
    <nav class="nav" aria-label="Navigation principale">{links}</nav>
    <div class="header__actions">
      <a class="header__phone" href="tel:{PHONE_TEL}">{ico("phone")}<span>{PHONE}</span></a>
      <a class="btn btn--butter" href="contact.html">Devis gratuit <span class="btn__icon">{ico("arrow-ur")}</span></a>
      <button class="burger" type="button" aria-label="Menu" aria-expanded="false">{ico("menu")}</button>
    </div>
  </div>
</header>
<div class="mnav" aria-label="Menu mobile">
  <nav class="mnav__links">{mlinks}</nav>
  <div class="mnav__foot">
    <a class="btn btn--butter" href="contact.html">Demander mon devis gratuit <span class="btn__icon">{ico("arrow-ur")}</span></a>
    <a class="btn btn--ghost-light" href="tel:{PHONE_TEL}">{ico("phone")} {PHONE}</a>
  </div>
</div>'''

FOOTER = f'''
<footer class="footer">
  <div class="container">
    <div class="footer__top">
      <div class="footer__brand">
        <a href="index.html" class="logo" aria-label="Nese Pro — accueil"><svg aria-hidden="true"><use href="#logo-mark"/></svg><span style="color:#fff">Nese <em>Pro</em></span></a>
        <p>Société de nettoyage basée à Ottignies-Louvain-la-Neuve. Particuliers, seniors et professionnels, partout en Belgique.</p>
        <a class="btn btn--butter" href="contact.html" style="margin-top:26px">Devis gratuit <span class="btn__icon">{ico("arrow-ur")}</span></a>
      </div>
      <div>
        <h4>Services</h4>
        <ul>
          <li><a href="services.html#menage">Ménage régulier</a></li>
          <li><a href="services.html#seniors">Ménage seniors</a></li>
          <li><a href="services.html#grand-nettoyage">Grand nettoyage</a></li>
          <li><a href="services.html#vitres">Vitres &amp; façades</a></li>
          <li><a href="services.html#fin-de-bail">Fin de bail</a></li>
          <li><a href="services.html#pros">Bureaux &amp; restaurants</a></li>
        </ul>
      </div>
      <div>
        <h4>Nese Pro</h4>
        <ul>
          <li><a href="a-propos.html">Notre histoire</a></li>
          <li><a href="tarifs.html">Tarifs &amp; formules</a></li>
          <li><a href="recrutement.html">Jobs — on recrute !</a></li>
          <li><a href="contact.html">Devis gratuit</a></li>
          <li><a href="index.html#faq">Questions fréquentes</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul class="footer__contact">
          <li>{ico("phone")}<a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li>{ico("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{ico("pin")}<span>Ottignies-Louvain-la-Neuve<br>Partout en Belgique</span></li>
          <li>{ico("clock")}<span>{HOURS}</span></li>
        </ul>
      </div>
    </div>
    <div class="footer__bottom">
      <span>© <span data-year>2026</span> Nese Pro SRL · BCE / TVA BE 1044.241.325</span>
      <nav aria-label="Liens légaux"><a href="mentions-legales.html">Mentions légales</a><a href="confidentialite.html">Confidentialité</a><a href="confidentialite.html#cookies">Cookies</a></nav>
      <a class="footer__credit" href="https://neodastes.com/" target="_blank" rel="noopener">Site créé par <b>Neodastes</b>{NEODASTES}</a>
    </div>
  </div>
  <div class="footer__giant" aria-hidden="true">nese <em>pro</em></div>
</footer>
<nav class="mbar" aria-label="Actions rapides">
  <a href="tel:{PHONE_TEL}">{ico("phone")} Appeler</a>
  <a href="contact.html">{ico("sparkle")} Devis gratuit</a>
</nav>
<script src="{asset("assets/js/main.js")}" defer></script>
</body>
</html>
'''

CTA = f'''
<section class="cta section--tight" aria-labelledby="cta-title">
  <div class="cta__box">
    <div style="position:relative;z-index:2" data-reveal>
      <span class="eyebrow">{ico("sparkle")} Prêt·e pour un intérieur impeccable&nbsp;?</span>
      <h2 class="h2" id="cta-title" style="margin-top:18px">Ce soir, rentrez dans un lieu <em>qui sent bon le propre.</em></h2>
      <p class="lead">Dites-nous ce dont vous avez besoin : on vous répond sous 24 h avec un devis clair et gratuit. Et nos tarifs restent négociables.</p>
      <div class="cta__btns">
        <a class="btn btn--butter" href="contact.html">Obtenir mon devis gratuit <span class="btn__icon">{ico("arrow-ur")}</span></a>
        <a class="btn btn--ghost-light" href="tel:{PHONE_TEL}">{ico("phone")} {PHONE}</a>
      </div>
      <ul class="perks">
        <li><span class="tick">{ico("check")}</span> Devis gratuit sous 24 h</li>
        <li><span class="tick">{ico("check")}</span> Démarrage sous 72 h</li>
        <li><span class="tick">{ico("check")}</span> −20 % sur le premier grand nettoyage</li>
      </ul>
    </div>
    <div class="cta__media" data-reveal="scale" style="--d:.15s">
      <div class="arch arch--1"><img src="{{{{U:photo-1713110824336-f78c320dcf8e:700}}}}" alt="Plumeau dépoussiérant un plan de travail" loading="lazy"></div>
      <div class="arch arch--2"><img src="{{{{U:photo-1585421514284-efb74c2b69ba:700}}}}" alt="Mains gantées essuyant une surface" loading="lazy"></div>
      <div class="cta__sticker"><div><span>−20%</span><small>1er grand<br>nettoyage</small></div></div>
    </div>
  </div>
</section>'''

# ---------- Carte de la zone (rayon ~30 km autour d'Ottignies) ----------
# nom, lat, lon, clé(s) de surbrillance, ancre (s = droite, e = gauche, m = au-dessus), décalage y, grande ville ?
TOWNS = [
    ("Louvain-la-Neuve", 50.668, 4.612, "1348", "s", 4, False),
    ("Wavre", 50.717, 4.601, "1300 1301", "s", 4, False),
    ("Rixensart", 50.712, 4.527, "1330 1331 1332", "m", -11, False),
    ("Waterloo", 50.715, 4.399, "1410", "e", 4, False),
    ("Braine-l'Alleud", 50.683, 4.368, "1420", "e", 4, False),
    ("Nivelles", 50.598, 4.329, "1400", "e", 4, False),
    ("Genappe", 50.611, 4.451, "1470", "e", 4, False),
    ("Court-St-Étienne", 50.633, 4.568, "1490", "e", 4, False),
    ("Mont-St-Guibert", 50.635, 4.611, "1435", "s", 4, False),
    ("Gembloux", 50.561, 4.691, "5030", "s", 4, False),
    ("Grez-Doiceau", 50.739, 4.698, "1390", "s", 4, False),
    ("Chaumont-Gistoux", 50.677, 4.718, "1325", "s", -8, False),
    ("Jodoigne", 50.723, 4.869, "1370", "s", 4, False),
    ("Perwez", 50.624, 4.813, "1360", "s", 4, False),
    ("Bruxelles", 50.8466, 4.3528, "bxl", "e", 5, True),
    ("Leuven", 50.8798, 4.7005, "leuven", "s", 5, True),
    ("Namur", 50.4674, 4.8718, "namur", "s", 5, True),
    ("Charleroi", 50.4108, 4.4446, "charleroi", "s", 5, True),
]
C_LAT, C_LON, K = 50.665, 4.566, 8.4  # Ottignies, px par km

def radar_svg():
    parts = ['<svg viewBox="0 0 600 600" role="img" aria-label="Carte de la zone d\'intervention : Brabant wallon, Bruxelles, Leuven, Namur, Charleroi et partout en Belgique">',
             '<defs><radialGradient id="rg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#DCEBE3"/><stop offset="1" stop-color="#F8F5EE" stop-opacity="0"/></radialGradient></defs>',
             '<circle cx="300" cy="300" r="262" fill="url(#rg)"/>']
    for km in (10, 20, 30):
        r = km * K
        parts.append(f'<circle class="ring" cx="300" cy="300" r="{r:.1f}"/>')
        parts.append(f'<text class="ring-label" x="306" y="{300 - r - 6:.1f}">{km} km</text>')
    parts.append('<path d="M300 40v520M40 300h520" stroke="rgba(11,59,51,.07)"/>')
    parts.append('<text class="ring-label" x="300" y="28" text-anchor="middle" font-weight="600">N</text>')
    for name, lat, lon, zips, anc, dy, city in TOWNS:
        x = 300 + (lon - C_LON) * 70.6 * K
        y = 300 - (lat - C_LAT) * 111 * K
        if anc == "s":   tx, a = x + 11, "start"
        elif anc == "e": tx, a = x - 11, "end"
        else:            tx, a = x, "middle"
        r = 7 if city else 5
        style = ' style="font-weight:700;font-size:15px"' if city else ""
        parts.append(f'<g class="town" data-zips="{zips}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>'
                     f'<text x="{tx:.1f}" y="{y + dy:.1f}" text-anchor="{a}"{style}>{name}</text></g>')
    parts.append('<g class="town" data-zips="1340 1341 1342"><circle class="hq-pulse" cx="300" cy="300" r="10"/>'
                 '<circle cx="300" cy="300" r="11" style="fill:#0B3B33"/>'
                 '<path d="M300 293.5c.4 3 2 5 5.2 6.5-3.2 1.5-4.8 3.5-5.2 6.5-.4-3-2-5-5.2-6.5 3.2-1.5 4.8-3.5 5.2-6.5z" fill="#FFE8A3"/>'
                 '<text x="286" y="296" text-anchor="end" style="font-weight:700;font-size:14px">Ottignies</text></g>')
    parts.append('</svg>')
    return "".join(parts)

COMMUNES = [("Ottignies", "1340"), ("Louvain-la-Neuve", "1348"), ("Wavre", "1300"), ("Rixensart", "1330"),
            ("Waterloo", "1410"), ("Braine-l'Alleud", "1420"), ("Nivelles", "1400"), ("Gembloux", "5030"),
            ("Jodoigne", "1370"), ("Bruxelles", "bxl"), ("Leuven", "leuven"), ("Namur", "namur"), ("Charleroi", "charleroi")]

ZONE = f'''
<section class="section" id="zone" aria-labelledby="zone-title">
  <div class="container zone__grid">
    <div data-reveal>
      <span class="eyebrow">{ico("route")} Zone d'intervention</span>
      <h2 class="h2" id="zone-title" style="margin-top:18px">Basés à Ottignies, <em>présents partout en Belgique.</em></h2>
      <p class="lead" style="margin-top:20px">Notre cœur d'activité, c'est le Brabant wallon et Bruxelles. Mais pour une maison, un bureau ou un restaurant, on se déplace partout en Belgique.</p>
      <form class="zip-check" data-zip>
        {ico("pin")}
        <label class="sr-only" for="zip">Votre code postal</label>
        <input id="zip" inputmode="numeric" autocomplete="postal-code" maxlength="4" placeholder="Votre code postal (ex. 1300)">
        <button class="btn btn--plain" type="submit">Vérifier</button>
      </form>
      <div class="zip-result is-idle" aria-live="polite"><span class="zip-result__ico">{ico("pin")}</span><span>Entrez vos 4 chiffres, on vous répond tout de suite.</span></div>
      <ul class="communes">{"".join(f'<li data-zips="{z}">{n}</li>' for n, z in COMMUNES)}<li>+ partout en Belgique</li></ul>
    </div>
    <div data-reveal="scale" style="--d:.1s">
      <div class="radar"><div class="radar__sweep"></div>{radar_svg()}</div>
      <div class="radar__legend"><span><i class="hq"></i> Siège Nese Pro</span><span><i></i> Quelques villes desservies</span><span>Et partout en Belgique</span></div>
    </div>
  </div>
</section>'''

def U(m):
    pid, w = m.group(1), m.group(2)
    return f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}&q=80"

def render(text):
    text = text.replace("{{CTA}}", CTA).replace("{{ZONE}}", ZONE)
    text = text.replace("{{BA_DIRT}}", (PARTIALS / "ba-dirt.svg").read_text(encoding="utf-8"))
    text = text.replace("{{PHONE}}", PHONE).replace("{{PHONE_TEL}}", PHONE_TEL).replace("{{EMAIL}}", EMAIL).replace("{{HOURS}}", HOURS)
    text = re.sub(r"\{\{ico:([a-z\-]+)\}\}", lambda m: ico(m.group(1)), text)
    text = re.sub(r"\{\{U:([\w\-]+):(\d+)\}\}", U, text)
    return text

for fname, key, title, desc in PAGES:
    if not (SRC / fname).exists():
        print("-- source absente :", fname)
        continue
    body = (SRC / fname).read_text(encoding="utf-8")
    html = head(title, desc) + f'\n<body data-page="{key}">\n' + SPRITE + header(key) + \
        '\n<main id="main">\n' + render(body) + '\n</main>' + render(FOOTER)
    leftovers = re.findall(r"\{\{[^}]+\}\}", html)
    if leftovers:
        print("!! placeholders restants dans", fname, leftovers[:5])
    (OUT / fname).write_text(html, encoding="utf-8")
    print("ok", fname, len(html))
