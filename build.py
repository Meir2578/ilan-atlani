#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the trilingual site for Ilan Atlani (rideaux / meubles sur mesure / revêtements muraux)."""
import os, json, html

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://meir2578.github.io/ilan-atlani/"
WA = "972586781896"
WA_DISPLAY = "058 678 1896"

L = {}

L["fr"] = {
    "code": "fr", "dir": "ltr", "file": "index.html", "label": "FR", "lang_name": "Français",
    "title": "JLM Design — Rideaux, meubles sur mesure et revêtements muraux",
    "desc": "JLM Design : rideaux sur mesure, meubles sur mesure et revêtements muraux intérieurs. Basé à Jérusalem, déplacements dans tout Israël. WhatsApp : 058 678 1896.",
    "brand": "JLM Design",
    "area": "Jérusalem, et déplacements dans tout Israël",
    "area_label": "Zone d'intervention",
    "brand_sub": "Rideaux · Sur mesure · Revêtements muraux",
    "nav": [("metiers", "Les métiers"), ("process", "Comment ça se passe"), ("contact", "Contact")],
    "nav_aria": "Navigation principale",
    "skip": "Aller au contenu",
    "cta_short": "WhatsApp",
    "cta": "Écrire sur WhatsApp",
    "wa_text": "Bonjour Ilan, j'ai vu votre site. J'aimerais un devis pour : ",
    "hero_eyebrow": "Artisan sur mesure",
    "hero_h1": "Rideaux, meubles sur mesure et revêtements muraux",
    "hero_lead": "Trois savoir-faire, un seul artisan. On prend les mesures chez vous, on choisit les matières ensemble, et on pose. Vous écrivez sur WhatsApp, on cale une visite.",
    "hero_alt": "Rideaux sur mesure devant une fenêtre",
    "hero_secondary": "Voir les trois métiers",
    "hero_note": "Devis après visite. Sans engagement.",
    "metiers_eyebrow": "Ce que je fais",
    "metiers_h2": "Trois métiers, la même exigence",
    "metiers_lead": "Chaque projet part de la pièce : ses mesures, sa lumière, ce qu'on veut y faire.",
    "cards": [
        {"icon": "curtain", "title": "Rideaux",
         "text": "Des rideaux faits à la mesure de vos fenêtres : le tissu choisi avec vous, un tombé franc, une pose nette.",
         "items": ["Prise de mesures à domicile", "Choix du tissu et des finitions", "Confection et pose"]},
        {"icon": "furniture", "title": "Meubles sur mesure",
         "text": "Du meuble qui s'adapte à la pièce, pas l'inverse. Dessiné à vos dimensions, pour un mur, un angle ou un renfoncement.",
         "items": ["Plan et dimensions relevés sur place", "Fabrication aux mesures de la pièce", "Livraison et installation"]},
        {"icon": "wall", "title": "Revêtements muraux intérieurs",
         "text": "L'habillage des murs intérieurs : la matière, la couleur et la pose, du premier échantillon au dernier raccord.",
         "items": ["Choix de la matière et des teintes", "Préparation du mur", "Pose soignée"]},
    ],
    "process_eyebrow": "Le déroulé",
    "process_h2": "Comment ça se passe",
    "process_lead": "Quatre étapes, sans surprise.",
    "steps": [
        {"n": "1", "title": "Vous écrivez sur WhatsApp",
         "text": "Une photo de la pièce, les dimensions approximatives si vous les avez, et ce que vous aimeriez."},
        {"n": "2", "title": "Visite et prise de mesures",
         "text": "On passe voir sur place et on relève tout ce qu'il faut."},
        {"n": "3", "title": "Matières et devis",
         "text": "Vous choisissez les tissus, les matières et les finitions, avec un devis clair."},
        {"n": "4", "title": "Fabrication et pose",
         "text": "On fabrique, on livre et on pose."},
    ],
    "contact_eyebrow": "Contact",
    "contact_h2": "Parlons de votre projet",
    "contact_lead": "Le plus simple, c'est WhatsApp : vous envoyez une photo et deux lignes, et vous avez une réponse.",
    "contact_name": "Ilan Atlani",
    "contact_phone_label": "Téléphone et WhatsApp",
    "pending_title": "À compléter",
    "pending_lead": "Ces informations ne sont pas encore sur le site. Elles s'ajoutent en une ligne dès qu'elles sont confirmées.",
    "pending": ["Horaires d'ouverture", "Adresse exacte, si elle doit figurer", "Photos de réalisations"],
    "pending_tag": "à confirmer",
    "footer_note": "Site en cours de finalisation : horaires, adresse exacte et photos de réalisations à venir.",
    "footer_rights": "Tous droits réservés.",
    "lang_aria": "Langue",
    "call": "Appeler",
}

L["en"] = {
    "code": "en", "dir": "ltr", "file": "en.html", "label": "EN", "lang_name": "English",
    "title": "JLM Design — Curtains, custom furniture and wall coverings",
    "desc": "JLM Design: made-to-measure curtains, custom furniture and interior wall coverings. Based in Jerusalem, working throughout Israel. WhatsApp: 058 678 1896.",
    "brand": "JLM Design",
    "area": "Jerusalem, and anywhere in Israel",
    "area_label": "Service area",
    "brand_sub": "Curtains · Custom furniture · Wall coverings",
    "nav": [("metiers", "The trades"), ("process", "How it works"), ("contact", "Contact")],
    "nav_aria": "Main navigation",
    "skip": "Skip to content",
    "cta_short": "WhatsApp",
    "cta": "Message on WhatsApp",
    "wa_text": "Hello Ilan, I saw your website. I'd like a quote for: ",
    "hero_eyebrow": "Made to measure",
    "hero_h1": "Curtains, custom furniture and wall coverings",
    "hero_lead": "Three trades, one craftsman. We measure at your home, choose the materials together, and fit them. Message on WhatsApp and we'll set up a visit.",
    "hero_alt": "Made-to-measure curtains in front of a window",
    "hero_secondary": "See the three trades",
    "hero_note": "Quote after the visit. No obligation.",
    "metiers_eyebrow": "What I do",
    "metiers_h2": "Three trades, the same care",
    "metiers_lead": "Every project starts with the room: its dimensions, its light, what you want to do in it.",
    "cards": [
        {"icon": "curtain", "title": "Curtains",
         "text": "Curtains made to your windows: the fabric chosen with you, a clean fall, a neat fit.",
         "items": ["Measured at your home", "Fabric and finish chosen together", "Made and fitted"]},
        {"icon": "furniture", "title": "Custom furniture",
         "text": "Furniture built to the room, not the other way round. Designed to your dimensions, for a wall, a corner or an alcove.",
         "items": ["Planned and measured on site", "Built to the room's dimensions", "Delivered and installed"]},
        {"icon": "wall", "title": "Interior wall coverings",
         "text": "Interior walls, covered: the material, the shade and the fitting, from the first sample to the last seam.",
         "items": ["Material and shades chosen together", "Wall prepared", "Careful fitting"]},
    ],
    "process_eyebrow": "Step by step",
    "process_h2": "How it works",
    "process_lead": "Four steps, no surprises.",
    "steps": [
        {"n": "1", "title": "Message on WhatsApp",
         "text": "A photo of the room, approximate dimensions if you have them, and what you have in mind."},
        {"n": "2", "title": "Visit and measurements",
         "text": "We come and see the space, and take everything down properly."},
        {"n": "3", "title": "Materials and quote",
         "text": "You choose the fabrics, materials and finishes, with a clear quote."},
        {"n": "4", "title": "Making and fitting",
         "text": "We make it, deliver it and fit it."},
    ],
    "contact_eyebrow": "Contact",
    "contact_h2": "Let's talk about your project",
    "contact_lead": "WhatsApp is easiest: send a photo and two lines, and you get an answer.",
    "contact_name": "Ilan Atlani",
    "contact_phone_label": "Phone and WhatsApp",
    "pending_title": "Still to add",
    "pending_lead": "These details are not on the site yet. Each one takes a single line once it is confirmed.",
    "pending": ["Opening hours", "Exact address, if it should appear", "Photos of work"],
    "pending_tag": "to confirm",
    "footer_note": "Site being finished: opening hours, exact address and photos of work still to come.",
    "footer_rights": "All rights reserved.",
    "lang_aria": "Language",
    "call": "Call",
}

L["he"] = {
    "code": "he", "dir": "rtl", "file": "he.html", "label": "עב", "lang_name": "עברית",
    "title": "JLM Design — וילונות, ריהוט בהתאמה אישית וחיפויי קירות",
    "desc": "JLM Design: וילונות בהתאמה אישית, ריהוט לפי מידה וחיפויי קיר פנימיים. מבוסס בירושלים, עם נסיעות בכל הארץ. וואטסאפ: 058-678-1896.",
    "brand": "JLM Design",
    "area": "ירושלים, ונסיעות בכל הארץ",
    "area_label": "אזור פעילות",
    "brand_sub": "וילונות · ריהוט לפי מידה · חיפויי קירות",
    "nav": [("metiers", "התחומים"), ("process", "איך זה עובד"), ("contact", "יצירת קשר")],
    "nav_aria": "ניווט ראשי",
    "skip": "דלג לתוכן",
    "cta_short": "וואטסאפ",
    "cta": "לכתוב בוואטסאפ",
    "wa_text": "שלום אילן, ראיתי את האתר. אשמח להצעת מחיר עבור: ",
    "hero_eyebrow": "עבודה לפי מידה",
    "hero_h1": "וילונות, ריהוט בהתאמה אישית וחיפויי קירות",
    "hero_lead": "שלושה תחומים, בעל מקצוע אחד. מודדים אצלכם בבית, בוחרים יחד את החומרים, ומתקינים. כותבים בוואטסאפ, וקובעים ביקור.",
    "hero_alt": "וילונות בהתאמה אישית לפני חלון",
    "hero_secondary": "שלושת התחומים",
    "hero_note": "הצעת מחיר אחרי ביקור. בלי התחייבות.",
    "metiers_eyebrow": "מה אני עושה",
    "metiers_h2": "שלושה תחומים, אותה הקפדה",
    "metiers_lead": "כל פרויקט מתחיל מהחלל עצמו: המידות, האור, ומה שרוצים לעשות בו.",
    "cards": [
        {"icon": "curtain", "title": "וילונות",
         "text": "וילונות תפורים למידות של החלונות שלכם: בד שנבחר יחד, נפילה מדויקת, התקנה נקייה.",
         "items": ["מדידה בבית הלקוח", "בחירת בד וגימורים", "תפירה והתקנה"]},
        {"icon": "furniture", "title": "ריהוט בהתאמה אישית",
         "text": "רהיט שמתאים לחדר, ולא ההפך. מתוכנן למידות שלכם, לקיר, לפינה או לגומחה.",
         "items": ["תכנון ומידות במקום", "ייצור לפי מידות החלל", "אספקה והתקנה"]},
        {"icon": "wall", "title": "חיפויי קיר פנימיים",
         "text": "חיפוי קירות פנימי: החומר, הגוון וההתקנה, מהדוגמה הראשונה ועד החיבור האחרון.",
         "items": ["בחירת חומר וגוונים", "הכנת הקיר", "התקנה מדויקת"]},
    ],
    "process_eyebrow": "שלב אחר שלב",
    "process_h2": "איך זה עובד",
    "process_lead": "ארבעה שלבים, בלי הפתעות.",
    "steps": [
        {"n": "1", "title": "כותבים בוואטסאפ",
         "text": "תמונה של החלל, מידות משוערות אם יש, ומה הייתם רוצים."},
        {"n": "2", "title": "ביקור ומדידה",
         "text": "מגיעים אליכם, מודדים ורושמים את כל מה שצריך."},
        {"n": "3", "title": "חומרים והצעת מחיר",
         "text": "בוחרים בדים, חומרים וגימורים, ומקבלים הצעת מחיר ברורה."},
        {"n": "4", "title": "ייצור והתקנה",
         "text": "מייצרים, מספקים ומתקינים."},
    ],
    "contact_eyebrow": "יצירת קשר",
    "contact_h2": "נדבר על הפרויקט שלכם",
    "contact_lead": "הכי פשוט בוואטסאפ: שולחים תמונה ושתי שורות, ומקבלים תשובה.",
    "contact_name": "אילן אטלני",
    "contact_phone_label": "טלפון ווואטסאפ",
    "pending_title": "להשלמה",
    "pending_lead": "הפרטים האלה עוד לא באתר. כל אחד מהם מתווסף בשורה אחת ברגע שהוא מאושר.",
    "pending": ["שעות פעילות", "כתובת מדויקת, אם צריך להציג", "תמונות עבודות"],
    "pending_tag": "להשלמה",
    "footer_note": "האתר בהשלמה: שעות פעילות, כתובת מדויקת ותמונות עבודות יתווספו בהמשך.",
    "footer_rights": "כל הזכויות שמורות.",
    "lang_aria": "שפה",
    "call": "להתקשר",
}

ICONS = {
    "curtain": """<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h24"/><path d="M7 5v22c3.2 0 5.2-2.4 5.2-6.6V5"/><path d="M25 5v22c-3.2 0-5.2-2.4-5.2-6.6V5"/><path d="M7 11.5c2 .6 3.6.6 5.2 0"/><path d="M25 11.5c-2 .6-3.6.6-5.2 0"/></svg>""",
    "furniture": """<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 6h22v20H5z"/><path d="M5 12.7h22"/><path d="M5 19.3h22"/><path d="M13 6v6.7"/><path d="M21 12.7v6.6"/><path d="M11 19.3v6.7"/></svg>""",
    "wall": """<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6h9v20H4z"/><path d="M15.5 6h9v20h-9z"/><path d="M27 6h1v20h-1"/><path d="M4 16h9"/><path d="M15.5 11h9"/></svg>""",
}

WA_ICON = """<svg class="wa-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.54 2 2.08 6.46 2.08 11.96c0 1.76.46 3.45 1.33 4.94L2 22l5.25-1.38a9.9 9.9 0 0 0 4.79 1.22h.01c5.5 0 9.96-4.46 9.96-9.96S17.54 2 12.04 2Zm5.8 14.16c-.24.68-1.4 1.3-1.94 1.35-.54.05-1.03.24-3.5-.73-2.98-1.17-4.86-4.24-5.01-4.44-.15-.2-1.2-1.6-1.2-3.05s.76-2.16 1.03-2.46c.27-.3.59-.37.78-.37.19 0 .39 0 .56.01.18.01.42-.07.66.5.24.58.83 2.02.9 2.17.07.15.12.32.02.51-.1.2-.15.32-.29.49-.15.17-.31.38-.44.51-.15.15-.3.31-.13.61.17.3.76 1.25 1.63 2.03 1.12 1 2.06 1.31 2.36 1.46.3.15.47.12.65-.07.18-.2.75-.87.95-1.17.2-.3.4-.25.66-.15.27.1 1.7.8 1.99.95.29.15.48.22.55.34.07.12.07.71-.17 1.39Z"/></svg>"""

HERO_ART = """<div class="hero-art" aria-hidden="true">
  <svg class="curtain-art" viewBox="0 0 480 600" preserveAspectRatio="xMidYMid slice" role="img">
    <defs>
      <linearGradient id="foldL" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stop-color="#7d5b3a"/><stop offset=".08" stop-color="#a98459"/>
        <stop offset=".17" stop-color="#dcc3a0"/><stop offset=".26" stop-color="#a9835a"/>
        <stop offset=".35" stop-color="#cdac83"/><stop offset=".46" stop-color="#8a6642"/>
        <stop offset=".57" stop-color="#c8a87e"/><stop offset=".69" stop-color="#a37d54"/>
        <stop offset=".80" stop-color="#d8bb95"/><stop offset=".90" stop-color="#9c7750"/>
        <stop offset="1" stop-color="#7d5b3a"/>
      </linearGradient>
      <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#f6f0e3"/><stop offset=".6" stop-color="#efe6d5"/><stop offset="1" stop-color="#e3d6bf"/>
      </linearGradient>
      <linearGradient id="glass" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#fbf7ee"/><stop offset=".45" stop-color="#eae0cd"/><stop offset="1" stop-color="#d6c6a9"/>
      </linearGradient>
      <linearGradient id="shade" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#ffffff" stop-opacity=".26"/>
        <stop offset=".42" stop-color="#ffffff" stop-opacity="0"/>
        <stop offset="1" stop-color="#3a2a19" stop-opacity=".26"/>
      </linearGradient>
    </defs>
    <rect width="480" height="600" fill="url(#wall)"/>
    <rect x="112" y="74" width="256" height="442" rx="3" fill="url(#glass)" stroke="#c9b696" stroke-width="2.5"/>
    <rect x="238" y="74" width="2.5" height="442" fill="#c9b696"/>
    <rect x="112" y="292" width="256" height="2.5" fill="#c9b696"/>
    <rect x="104" y="516" width="272" height="9" rx="3" fill="#cbb08a"/>
    <rect y="548" width="480" height="52" fill="#d8c2a0" opacity=".55"/>
    <path d="M32 44h416" stroke="#6d5335" stroke-width="7" stroke-linecap="round"/>
    <circle cx="32" cy="44" r="10" fill="#6d5335"/><circle cx="448" cy="44" r="10" fill="#6d5335"/>
    <g fill="#6d5335" opacity=".85">
      <rect x="76" y="40" width="4" height="12" rx="2"/><rect x="112" y="40" width="4" height="12" rx="2"/>
      <rect x="148" y="40" width="4" height="12" rx="2"/><rect x="328" y="40" width="4" height="12" rx="2"/>
      <rect x="364" y="40" width="4" height="12" rx="2"/><rect x="400" y="40" width="4" height="12" rx="2"/>
    </g>
    <path d="M46 46h150c-5 88-3 176 4 254 7 84 5 176-2 246H54c6-70 8-162 2-246-7-78-7-166-2-254Z" fill="url(#foldL)"/>
    <path d="M434 46H284c5 88 3 176-4 254-7 84-5 176 2 246h144c-6-70-8-162-2-246 7-78 7-166 2-254Z" fill="url(#foldL)"/>
    <path d="M46 46h150c-5 88-3 176 4 254 7 84 5 176-2 246H54c6-70 8-162 2-246-7-78-7-166-2-254Z" fill="url(#shade)"/>
    <path d="M434 46H284c5 88 3 176-4 254-7 84-5 176 2 246h144c-6-70-8-162-2-246 7-78 7-166 2-254Z" fill="url(#shade)"/>
    <path d="M46 46h150c-5 88-3 176 4 254 7 84 5 176-2 246H54c6-70 8-162 2-246-7-78-7-166-2-254Z" fill="none" stroke="#6f5334" stroke-opacity=".22" stroke-width="1.5"/>
    <path d="M434 46H284c5 88 3 176-4 254-7 84-5 176 2 246h144c-6-70-8-162-2-246 7-78 7-166 2-254Z" fill="none" stroke="#6f5334" stroke-opacity=".22" stroke-width="1.5"/>
  </svg>
</div>"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
<rect width="32" height="32" rx="6" fill="#1c1a17"/>
<path d="M6 8h20" stroke="#e7d3b4" stroke-width="2" stroke-linecap="round"/>
<path d="M9 8v17c2.8 0 4.4-2.2 4.4-6V8" fill="none" stroke="#e7d3b4" stroke-width="2" stroke-linejoin="round"/>
<path d="M23 8v17c-2.8 0-4.4-2.2-4.4-6V8" fill="none" stroke="#e7d3b4" stroke-width="2" stroke-linejoin="round"/>
</svg>
"""


def wa_link(t, extra=""):
    from urllib.parse import quote
    return "https://wa.me/%s?text=%s" % (WA, quote(t["wa_text"] + extra, safe=""))


def lang_switch(t):
    parts = []
    for code in ("fr", "en", "he"):
        o = L[code]
        cur = ' aria-current="page"' if o["code"] == t["code"] else ""
        parts.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (o["file"], o["code"], o["code"], cur, o["label"]))
    return '<div class="langs" role="group" aria-label="%s">%s</div>' % (t["lang_aria"], "".join(parts))


def page(t):
    nav = "".join('<li><a href="#%s">%s</a></li>' % (i, label) for i, label in t["nav"])
    cards = ""
    for c in t["cards"]:
        items = "".join("<li>%s</li>" % html.escape(i) for i in c["items"])
        cards += """
        <article class="card">
          <span class="card-icon">%s</span>
          <h3>%s</h3>
          <p>%s</p>
          <ul class="ticks">%s</ul>
        </article>""" % (ICONS[c["icon"]], html.escape(c["title"]), html.escape(c["text"]), items)

    steps = ""
    for s in t["steps"]:
        steps += """
        <li class="step">
          <span class="step-n">%s</span>
          <h3>%s</h3>
          <p>%s</p>
        </li>""" % (s["n"], html.escape(s["title"]), html.escape(s["text"]))

    pending = "".join('<li><span>%s</span><em class="tag">%s</em></li>' % (html.escape(p), t["pending_tag"]) for p in t["pending"])

    jsonld = {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "name": t["brand"],
        "description": t["desc"],
        "url": SITE + ("" if t["file"] == "index.html" else t["file"]),
        "telephone": "+972586781896",
        "areaServed": [{"@type": "City", "name": "Jerusalem"}, {"@type": "Country", "name": "Israel"}],
        "knowsLanguage": ["fr", "he", "en"],
        "makesOffer": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": c["title"]}} for c in t["cards"]
        ],
    }

    return """<!doctype html>
<html lang="%(code)s" dir="%(dir)s">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>%(title)s</title>
  <meta name="description" content="%(desc)s">
  <link rel="canonical" href="%(canonical)s">
  <link rel="alternate" hreflang="fr" href="%(site)s">
  <link rel="alternate" hreflang="en" href="%(site)sen.html">
  <link rel="alternate" hreflang="he" href="%(site)she.html">
  <link rel="alternate" hreflang="x-default" href="%(site)s">
  <meta name="theme-color" content="#f8f5ef">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Ilan Atlani">
  <meta property="og:locale" content="%(oglocale)s">
  <meta property="og:title" content="%(title)s">
  <meta property="og:description" content="%(desc)s">
  <meta property="og:url" content="%(canonical)s">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="%(title)s">
  <meta name="twitter:description" content="%(desc)s">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/style.css">
  <script type="application/ld+json">%(jsonld)s</script>
</head>
<body>
  <a class="skip-link" href="#main">%(skip)s</a>

  <header class="site-header" id="top">
    <div class="wrap header-inner">
      <a class="brand" href="%(file)s#top">
        <span class="brand-mark" aria-hidden="true"></span>
        <span class="brand-text"><strong>%(brand)s</strong><small>%(brand_sub)s</small></span>
      </a>
      <nav class="main-nav" id="mainNav" aria-label="%(nav_aria)s">
        <ul>%(nav)s</ul>
      </nav>
      <div class="header-actions">
        %(langs)s
        <a class="btn btn-primary btn-cta" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta_short)s</span></a>
        <button class="burger" type="button" aria-expanded="false" aria-controls="mainNav" aria-label="Menu" data-burger>
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>
  </header>

  <main id="main">
    <section class="hero" id="accueil">
      <div class="wrap hero-inner">
        <div class="hero-text">
          <p class="eyebrow">%(hero_eyebrow)s</p>
          <h1>%(hero_h1)s</h1>
          <p class="lead">%(hero_lead)s</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta)s</span></a>
            <a class="btn btn-ghost" href="#metiers">%(hero_secondary)s</a>
          </div>
          <p class="hero-note">%(hero_note)s</p>
        </div>
        %(heroart)s
      </div>
    </section>

    <section class="section" id="metiers">
      <div class="wrap">
        <p class="eyebrow">%(metiers_eyebrow)s</p>
        <h2>%(metiers_h2)s</h2>
        <p class="section-lead">%(metiers_lead)s</p>
        <div class="cards">%(cards)s
        </div>
      </div>
    </section>

    <section class="section section-alt" id="process">
      <div class="wrap">
        <p class="eyebrow">%(process_eyebrow)s</p>
        <h2>%(process_h2)s</h2>
        <p class="section-lead">%(process_lead)s</p>
        <ol class="steps">%(steps)s
        </ol>
      </div>
    </section>

    <section class="section" id="contact">
      <div class="wrap contact-grid">
        <div>
          <p class="eyebrow">%(contact_eyebrow)s</p>
          <h2>%(contact_h2)s</h2>
          <p class="section-lead">%(contact_lead)s</p>
          <div class="contact-actions">
            <a class="btn btn-primary btn-lg" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta)s</span></a>
            <a class="btn btn-ghost" href="tel:+972586781896"><bdi>%(call)s %(phone)s</bdi></a>
          </div>
          <p class="contact-name"><strong>%(contact_name)s</strong> · %(contact_phone_label)s : <a href="tel:+972586781896"><bdi>%(phone)s</bdi></a></p>
          <p class="contact-area"><span class="area-label">%(area_label)s</span> %(area)s</p>
        </div>
        <aside class="pending">
          <h3>%(pending_title)s</h3>
          <p>%(pending_lead)s</p>
          <ul>%(pending)s</ul>
        </aside>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap footer-inner">
      <div class="footer-brand">
        <strong>%(brand)s</strong>
        <span>%(brand_sub)s</span>
      </div>
      <p class="footer-note">%(footer_note)s</p>
      <div class="footer-langs">%(langs)s</div>
      <p class="footer-copy">© 2026 %(brand)s · %(footer_rights)s</p>
    </div>
  </footer>

  <a class="mobile-bar" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta)s</span></a>

  <script src="assets/site.js" defer></script>
</body>
</html>
""" % {
        "code": t["code"], "dir": t["dir"], "title": html.escape(t["title"]), "desc": html.escape(t["desc"]),
        "canonical": SITE + ("" if t["file"] == "index.html" else t["file"]),
        "site": SITE, "file": t["file"],
        "oglocale": {"fr": "fr_FR", "en": "en_US", "he": "he_IL"}[t["code"]],
        "jsonld": json.dumps(jsonld, ensure_ascii=False),
        "skip": t["skip"], "brand_sub": html.escape(t["brand_sub"]), "nav_aria": t["nav_aria"], "nav": nav,
        "langs": lang_switch(t), "wa": wa_link(t), "waicon": WA_ICON, "cta_short": t["cta_short"],
        "hero_eyebrow": t["hero_eyebrow"], "hero_h1": html.escape(t["hero_h1"]), "hero_lead": html.escape(t["hero_lead"]),
        "hero_actions": "", "cta": t["cta"], "hero_secondary": t["hero_secondary"], "hero_note": t["hero_note"],
        "heroart": HERO_ART,
        "metiers_eyebrow": t["metiers_eyebrow"], "metiers_h2": html.escape(t["metiers_h2"]),
        "metiers_lead": html.escape(t["metiers_lead"]), "cards": cards,
        "process_eyebrow": t["process_eyebrow"], "process_h2": html.escape(t["process_h2"]),
        "process_lead": html.escape(t["process_lead"]), "steps": steps,
        "contact_eyebrow": t["contact_eyebrow"], "contact_h2": html.escape(t["contact_h2"]),
        "contact_lead": html.escape(t["contact_lead"]), "contact_name": html.escape(t["contact_name"]),
        "contact_phone_label": html.escape(t["contact_phone_label"]), "phone": WA_DISPLAY,
        "pending_title": html.escape(t["pending_title"]), "pending_lead": html.escape(t["pending_lead"]),
        "pending": pending, "footer_note": html.escape(t["footer_note"]), "footer_rights": t["footer_rights"],
        "call": t["call"], "brand": html.escape(t["brand"]), "area": html.escape(t["area"]), "area_label": html.escape(t["area_label"]),
    }


def main():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    for code, t in L.items():
        with open(os.path.join(OUT, t["file"]), "w", encoding="utf-8") as f:
            f.write(page(t))
    with open(os.path.join(OUT, "assets", "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(FAVICON)
    print("generated:", ", ".join(t["file"] for t in L.values()))


if __name__ == "__main__":
    main()
