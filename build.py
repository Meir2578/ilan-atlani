#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""JLM Design — génère les trois pages du site (FR / EN / HE) depuis un seul jeu de contenus.

Ajouter une réalisation : déposer la photo et son fichier .json dans content/projects/<domaine>/
puis relancer `python3 build.py`.
"""
import os, json, html, glob
from urllib.parse import quote

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://meir2578.github.io/ilan-atlani/"
WA = "972586781896"
PHONE_DISPLAY = "058 678 1896"
PLACEHOLDERS_PER_GALLERY = 3

# domaines : dossier de contenu -> identifiant d'ancre
TRADE_ORDER = ["rideaux", "meubles", "murs"]

T = {
    "rideaux": {
        "dir": "rideaux", "icon": "curtain",
        "fr": {"title": "Rideaux",
               "text": "Des rideaux faits à la mesure de vos fenêtres : le tissu choisi avec vous, un tombé franc, une pose nette.",
               "items": ["Prise de mesures à domicile", "Choix du tissu et des finitions", "Confection sur mesure", "Pose et réglages"],
               "gallery": "Réalisations — rideaux", "cta": "Un devis pour des rideaux", "wa": "des rideaux"},
        "en": {"title": "Curtains",
               "text": "Curtains made to your windows: the fabric chosen with you, a clean fall, a neat fit.",
               "items": ["Measured at your home", "Fabric and finish chosen together", "Made to measure", "Fitted and adjusted"],
               "gallery": "Projects — curtains", "cta": "A quote for curtains", "wa": "curtains"},
        "he": {"title": "וילונות",
               "text": "וילונות תפורים למידות של החלונות שלכם: בד שנבחר יחד, נפילה מדויקת, התקנה נקייה.",
               "items": ["מדידה בבית הלקוח", "בחירת בד וגימורים", "תפירה לפי מידה", "התקנה וכיוונים"],
               "gallery": "עבודות — וילונות", "cta": "הצעת מחיר לווילונות", "wa": "וילונות"},
    },
    "meubles": {
        "dir": "meubles", "icon": "furniture",
        "fr": {"title": "Meubles sur mesure",
               "text": "Du meuble qui s'adapte à la pièce, pas l'inverse. Dessiné à vos dimensions, pour un mur, un angle ou un renfoncement.",
               "items": ["Plan et dimensions relevés sur place", "Fabrication aux mesures de la pièce", "Finitions choisies ensemble", "Livraison et installation"],
               "gallery": "Réalisations — meubles", "cta": "Un devis pour un meuble", "wa": "un meuble sur mesure"},
        "en": {"title": "Custom furniture",
               "text": "Furniture built to the room, not the other way round. Designed to your dimensions, for a wall, a corner or an alcove.",
               "items": ["Planned and measured on site", "Built to the room's dimensions", "Finishes chosen together", "Delivered and installed"],
               "gallery": "Projects — furniture", "cta": "A quote for furniture", "wa": "custom furniture"},
        "he": {"title": "ריהוט בהתאמה אישית",
               "text": "רהיט שמתאים לחדר, ולא ההפך. מתוכנן למידות שלכם, לקיר, לפינה או לגומחה.",
               "items": ["תכנון ומידות במקום", "ייצור לפי מידות החלל", "גימורים שנבחרים יחד", "אספקה והתקנה"],
               "gallery": "עבודות — ריהוט", "cta": "הצעת מחיר לריהוט", "wa": "רהיט בהתאמה אישית"},
    },
    "murs": {
        "dir": "murs", "icon": "wall",
        "fr": {"title": "Revêtements muraux intérieurs",
               "text": "L'habillage des murs intérieurs : la matière, la couleur et la pose, du premier échantillon au dernier raccord.",
               "items": ["Choix de la matière et des teintes", "Préparation du mur", "Pose soignée", "Raccords nets"],
               "gallery": "Réalisations — revêtements muraux", "cta": "Un devis pour un revêtement mural", "wa": "un revêtement mural"},
        "en": {"title": "Interior wall coverings",
               "text": "Interior walls, covered: the material, the shade and the fitting, from the first sample to the last seam.",
               "items": ["Material and shades chosen together", "Wall prepared", "Careful fitting", "Clean seams"],
               "gallery": "Projects — wall coverings", "cta": "A quote for wall coverings", "wa": "wall coverings"},
        "he": {"title": "חיפויי קיר פנימיים",
               "text": "חיפוי קירות פנימי: החומר, הגוון וההתקנה, מהדוגמה הראשונה ועד החיבור האחרון.",
               "items": ["בחירת חומר וגוונים", "הכנת הקיר", "התקנה מדויקת", "חיבורים נקיים"],
               "gallery": "עבודות — חיפויי קיר", "cta": "הצעת מחיר לחיפוי קיר", "wa": "חיפוי קיר"},
    },
}

L = {}

L["fr"] = {
    "code": "fr", "dir": "ltr", "file": "index.html", "label": "FR",
    "title": "JLM Design — Rideaux, meubles sur mesure et revêtements muraux",
    "desc": "JLM Design : rideaux sur mesure, meubles sur mesure et revêtements muraux intérieurs. Basé à Jérusalem, déplacements dans tout Israël. WhatsApp : 058 678 1896.",
    "brand": "JLM Design",
    "brand_sub": "Rideaux · Meubles · Revêtements",
    "nav_aria": "Navigation principale",
    "skip": "Aller au contenu",
    "nav": [("rideaux", "Rideaux"), ("meubles", "Meubles"), ("murs", "Revêtements"), ("process", "Déroulé"), ("contact", "Contact")],
    "cta_short": "WhatsApp",
    "cta": "Écrire sur WhatsApp",
    "wa_text": "Bonjour Ilan, j'ai vu le site JLM Design. J'aimerais un devis pour : ",
    "hero_eyebrow": "JLM Design · Jérusalem",
    "hero_h1": "Rideaux, meubles sur mesure et revêtements muraux",
    "hero_lead": "Rideaux, meubles sur mesure et revêtements muraux : trois domaines, un seul artisan. On prend les mesures chez vous, on choisit les matières ensemble, et on pose.",
    "slogan": "Toute cette beauté peut être chez vous.",
    "reassurance": "Finitions soignées · Travail israélien",
    "tagline": "Un seul appel et c'est fait.",
    "signature": "Tailor made furniture & curtains",
    "hero_alt": "Salon lumineux : grands rideaux voiliers blancs, canapé beige et parquet à chevrons",
    "domain": "jerusalem-design.co.il",
    "hero_cta": "Écrire sur WhatsApp",
    "hero_second": "Voir les réalisations",
    "hero_area": "Jérusalem, et déplacements dans tout Israël",
    "utility_note": "Devis après visite, sans engagement",
    "gallery_empty_line": "Emplacement prêt pour une photo de réalisation",
    "area_label": "Zone d'intervention",
    "index_label": "Les trois domaines",
    "section_kicker": "Domaine",
    "gallery_kicker": "Galerie",
    "photo_pending": "Photo à venir",
    "gallery_note": "Les photos des projets arrivent au fur et à mesure. Cet emplacement est prêt à les recevoir.",
    "process_kicker": "Déroulé",
    "process_h2": "Comment ça se passe",
    "process_lead": "Quatre étapes, sans surprise.",
    "steps": [
        {"n": "1", "title": "Vous écrivez sur WhatsApp", "text": "Une photo de la pièce, les dimensions approximatives si vous les avez, et ce que vous aimeriez."},
        {"n": "2", "title": "Visite et prise de mesures", "text": "On passe voir sur place et on relève tout ce qu'il faut."},
        {"n": "3", "title": "Matières et devis", "text": "Vous choisissez les tissus, les matières et les finitions, avec un devis clair."},
        {"n": "4", "title": "Fabrication et pose", "text": "On fabrique, on livre et on pose."},
    ],
    "contact_kicker": "Contact",
    "contact_h2": "Parlons de votre projet",
    "contact_lead": "Le plus simple, c'est WhatsApp : vous envoyez une photo et deux lignes, et vous avez une réponse.",
    "contact_name": "Ilan Atlani",
    "contact_phone_label": "Téléphone et WhatsApp",
    "pending_title": "À compléter",
    "pending_lead": "Ces informations ne sont pas encore sur le site. Elles s'ajoutent en une ligne dès qu'elles sont confirmées.",
    "pending": ["Horaires d'ouverture", "Adresse exacte, si elle doit figurer"],
    "pending_tag": "à confirmer",
    "footer_note": "Site en cours de finalisation : horaires, adresse exacte et photos de réalisations à venir.",
    "footer_rights": "Tous droits réservés.",
    "lang_aria": "Langue",
    "call": "Appeler",
}

L["en"] = {
    "code": "en", "dir": "ltr", "file": "en.html", "label": "EN",
    "title": "JLM Design — Curtains, custom furniture and wall coverings",
    "desc": "JLM Design: made-to-measure curtains, custom furniture and interior wall coverings. Based in Jerusalem, working throughout Israel. WhatsApp: 058 678 1896.",
    "brand": "JLM Design",
    "brand_sub": "Curtains · Furniture · Wall coverings",
    "nav_aria": "Main navigation",
    "skip": "Skip to content",
    "nav": [("rideaux", "Curtains"), ("meubles", "Furniture"), ("murs", "Wall coverings"), ("process", "Process"), ("contact", "Contact")],
    "cta_short": "WhatsApp",
    "cta": "Message on WhatsApp",
    "wa_text": "Hello Ilan, I saw the JLM Design website. I'd like a quote for: ",
    "hero_eyebrow": "JLM Design · Jerusalem",
    "hero_h1": "Curtains, custom furniture and wall coverings",
    "hero_lead": "Curtains, custom furniture and wall coverings: three trades, one craftsman. We measure at your home, choose the materials together, and fit them.",
    "slogan": "All this beauty can be yours.",
    "reassurance": "Refined finishing · Israeli workmanship",
    "tagline": "One call and it's done.",
    "signature": "Tailor made furniture & curtains",
    "hero_alt": "Bright living room: floor-to-ceiling white sheer curtains, beige sofa and chevron parquet",
    "domain": "jerusalem-design.co.il",
    "hero_cta": "Message on WhatsApp",
    "hero_second": "See the projects",
    "hero_area": "Jerusalem, and anywhere in Israel",
    "utility_note": "Quote after the visit, no obligation",
    "gallery_empty_line": "Ready for a photo of a finished project",
    "area_label": "Service area",
    "index_label": "The three trades",
    "section_kicker": "Trade",
    "gallery_kicker": "Gallery",
    "photo_pending": "Photo to come",
    "gallery_note": "Project photos are added as they come. This space is ready to hold them.",
    "process_kicker": "Step by step",
    "process_h2": "How it works",
    "process_lead": "Four steps, no surprises.",
    "steps": [
        {"n": "1", "title": "Message on WhatsApp", "text": "A photo of the room, approximate dimensions if you have them, and what you have in mind."},
        {"n": "2", "title": "Visit and measurements", "text": "We come and see the space, and take everything down properly."},
        {"n": "3", "title": "Materials and quote", "text": "You choose the fabrics, materials and finishes, with a clear quote."},
        {"n": "4", "title": "Making and fitting", "text": "We make it, deliver it and fit it."},
    ],
    "contact_kicker": "Contact",
    "contact_h2": "Let's talk about your project",
    "contact_lead": "WhatsApp is easiest: send a photo and two lines, and you get an answer.",
    "contact_name": "Ilan Atlani",
    "contact_phone_label": "Phone and WhatsApp",
    "pending_title": "Still to add",
    "pending_lead": "These details are not on the site yet. Each one takes a single line once it is confirmed.",
    "pending": ["Opening hours", "Exact address, if it should appear"],
    "pending_tag": "to confirm",
    "footer_note": "Site being finished: opening hours, exact address and project photos still to come.",
    "footer_rights": "All rights reserved.",
    "lang_aria": "Language",
    "call": "Call",
}

L["he"] = {
    "code": "he", "dir": "rtl", "file": "he.html", "label": "עב",
    "title": "JLM Design — וילונות, ריהוט בהתאמה אישית וחיפויי קירות",
    "desc": "JLM Design: וילונות בהתאמה אישית, ריהוט לפי מידה וחיפויי קיר פנימיים. מבוסס בירושלים, עם נסיעות בכל הארץ. וואטסאפ: 058-678-1896.",
    "brand": "JLM Design",
    "brand_sub": "וילונות · ריהוט · חיפויי קיר",
    "nav_aria": "ניווט ראשי",
    "skip": "דלג לתוכן",
    "nav": [("rideaux", "וילונות"), ("meubles", "ריהוט"), ("murs", "חיפויי קיר"), ("process", "איך זה עובד"), ("contact", "יצירת קשר")],
    "cta_short": "וואטסאפ",
    "cta": "לכתוב בוואטסאפ",
    "wa_text": "שלום אילן, ראיתי את האתר של JLM Design. אשמח להצעת מחיר עבור: ",
    "hero_eyebrow": "JLM Design · ירושלים",
    "hero_h1": "וילונות, ריהוט בהתאמה אישית וחיפויי קירות",
    "hero_lead": "וילונות, ריהוט בהתאמה אישית וחיפויי קיר: שלושה תחומים, בעל מקצוע אחד. מודדים אצלכם בבית, בוחרים יחד את החומרים, ומתקינים.",
    "slogan": "כל היופי הזה יכול להיות אצלכם!",
    "reassurance": "רמת גימור מוקפדת · עבודה ישראלית",
    "tagline": "שיחה אחת וזה קורה.",
    "signature": "Tailor made furniture & curtains",
    "hero_alt": "סלון מואר: וילונות וואל לבנים מהרצפה עד התקרה, ספה בז' ופרקט בדוגמת שברון",
    "domain": "jerusalem-design.co.il",
    "hero_cta": "לכתוב בוואטסאפ",
    "hero_second": "לעבודות",
    "hero_area": "ירושלים, ונסיעות בכל הארץ",
    "utility_note": "הצעת מחיר אחרי ביקור, בלי התחייבות",
    "gallery_empty_line": "מקום פנוי לתמונת עבודה",
    "area_label": "אזור פעילות",
    "index_label": "שלושת התחומים",
    "section_kicker": "תחום",
    "gallery_kicker": "גלריה",
    "photo_pending": "תמונה בקרוב",
    "gallery_note": "תמונות העבודות יתווספו בהדרגה. המקום הזה מוכן לקלוט אותן.",
    "process_kicker": "שלב אחר שלב",
    "process_h2": "איך זה עובד",
    "process_lead": "ארבעה שלבים, בלי הפתעות.",
    "steps": [
        {"n": "1", "title": "כותבים בוואטסאפ", "text": "תמונה של החלל, מידות משוערות אם יש, ומה הייתם רוצים."},
        {"n": "2", "title": "ביקור ומדידה", "text": "מגיעים אליכם, מודדים ורושמים את כל מה שצריך."},
        {"n": "3", "title": "חומרים והצעת מחיר", "text": "בוחרים בדים, חומרים וגימורים, ומקבלים הצעת מחיר ברורה."},
        {"n": "4", "title": "ייצור והתקנה", "text": "מייצרים, מספקים ומתקינים."},
    ],
    "contact_kicker": "יצירת קשר",
    "contact_h2": "נדבר על הפרויקט שלכם",
    "contact_lead": "הכי פשוט בוואטסאפ: שולחים תמונה ושתי שורות, ומקבלים תשובה.",
    "contact_name": "אילן אטלני",
    "contact_phone_label": "טלפון ווואטסאפ",
    "pending_title": "להשלמה",
    "pending_lead": "הפרטים האלה עוד לא באתר. כל אחד מהם מתווסף בשורה אחת ברגע שהוא מאושר.",
    "pending": ["שעות פעילות", "כתובת מדויקת, אם צריך להציג"],
    "pending_tag": "להשלמה",
    "footer_note": "האתר בהשלמה: שעות פעילות, כתובת מדויקת ותמונות עבודות יתווספו בהמשך.",
    "footer_rights": "כל הזכויות שמורות.",
    "lang_aria": "שפה",
    "call": "להתקשר",
}

ICONS = {
    "curtain": """<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h24"/><path d="M7 5v22c3.2 0 5.2-2.4 5.2-6.6V5"/><path d="M25 5v22c-3.2 0-5.2-2.4-5.2-6.6V5"/><path d="M7 11.5c2 .6 3.6.6 5.2 0"/><path d="M25 11.5c-2 .6-3.6.6-5.2 0"/></svg>""",
    "furniture": """<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 6h22v20H5z"/><path d="M5 12.7h22"/><path d="M5 19.3h22"/><path d="M13 6v6.7"/><path d="M21 12.7v6.6"/><path d="M11 19.3v6.7"/></svg>""",
    "wall": """<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6h9v20H4z"/><path d="M15.5 6h9v20h-9z"/><path d="M27 6h1v20h-1"/><path d="M4 16h9"/><path d="M15.5 11h9"/></svg>""",
    "camera": """<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 10.5h5l2-3h10l2 3h5V25H4z"/><circle cx="16" cy="17.5" r="4.5"/></svg>""",
    "check": """<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 10.5l4 4 8-9"/></svg>""",
    "pin": """<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 18s6-5.1 6-9.4A6 6 0 0 0 4 8.6C4 12.9 10 18 10 18Z"/><circle cx="10" cy="8.4" r="2.2"/></svg>""",
}

WA_ICON = """<svg class="wa-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.54 2 2.08 6.46 2.08 11.96c0 1.76.46 3.45 1.33 4.94L2 22l5.25-1.38a9.9 9.9 0 0 0 4.79 1.22h.01c5.5 0 9.96-4.46 9.96-9.96S17.54 2 12.04 2Zm5.8 14.16c-.24.68-1.4 1.3-1.94 1.35-.54.05-1.03.24-3.5-.73-2.98-1.17-4.86-4.24-5.01-4.44-.15-.2-1.2-1.6-1.2-3.05s.76-2.16 1.03-2.46c.27-.3.59-.37.78-.37.19 0 .39 0 .56.01.18.01.42-.07.66.5.24.58.83 2.02.9 2.17.07.15.12.32.02.51-.1.2-.15.32-.29.49-.15.17-.31.38-.44.51-.15.15-.3.31-.13.61.17.3.76 1.25 1.63 2.03 1.12 1 2.06 1.31 2.36 1.46.3.15.47.12.65-.07.18-.2.75-.87.95-1.17.2-.3.4-.25.66-.15.27.1 1.7.8 1.99.95.29.15.48.22.55.34.07.12.07.71-.17 1.39Z"/></svg>"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
<rect width="32" height="32" rx="7" fill="#054080"/>
<path d="M7 8.5h18" stroke="#ffffff" stroke-width="1.9" stroke-linecap="round"/>
<path d="M10 8.5v16c2.6 0 4.1-2 4.1-5.4V8.5" fill="none" stroke="#ffffff" stroke-width="1.9" stroke-linejoin="round"/>
<path d="M22 8.5v16c-2.6 0-4.1-2-4.1-5.4V8.5" fill="none" stroke="#ffffff" stroke-width="1.9" stroke-linejoin="round"/>
</svg>
"""


def wa_link(t, what=""):
    return "https://wa.me/%s?text=%s" % (WA, quote(t["wa_text"] + what, safe=""))


def load_projects(directory):
    """Un fichier .json par projet ; la photo porte le même nom, avec une extension image."""
    folder = os.path.join(OUT, "content", "projects", directory)
    items = []
    if not os.path.isdir(folder):
        return items
    for path in sorted(glob.glob(os.path.join(folder, "*.json"))):
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except (ValueError, OSError) as exc:
            print("  ! projet ignoré (%s): %s" % (os.path.basename(path), exc))
            continue
        base = os.path.splitext(path)[0]
        image = None
        for ext in (".jpg", ".jpeg", ".png", ".webp", ".avif", ".JPG", ".JPEG", ".PNG"):
            if os.path.isfile(base + ext):
                image = os.path.relpath(base + ext, OUT).replace(os.sep, "/")
                break
        items.append({"image": image, "caption": data.get("caption", {})})
    return items


def lang_switch(t):
    out = []
    for code in ("fr", "en", "he"):
        o = L[code]
        cur = ' aria-current="page"' if o["code"] == t["code"] else ""
        out.append('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (o["file"], o["code"], o["code"], cur, o["label"]))
    return '<div class="langs" role="group" aria-label="%s">%s</div>' % (t["lang_aria"], "".join(out))


def trade_section(idx, key, t):
    tr = T[key][t["code"]]
    num = "%02d" % (idx + 1)

    specs = "".join('<li><span>%s</span></li>' % html.escape(i) for i in tr["items"])

    projects = load_projects(T[key]["dir"])
    tiles = []
    if projects:
        for p in projects:
            caption = html.escape((p["caption"] or {}).get(t["code"], "") or "")
            if p["image"]:
                tiles.append(
                    '<figure class="tile"><img src="%s" alt="%s" loading="lazy" width="800" height="800">'
                    '<figcaption>%s</figcaption></figure>' % (html.escape(p["image"]), caption, caption))
            else:
                tiles.append('<div class="tile tile-empty"><span class="tile-label">%s</span></div>'
                             % t["photo_pending"])
        gallery_note = ""
    else:
        for _ in range(PLACEHOLDERS_PER_GALLERY):
            tiles.append('<div class="tile tile-empty"><span class="tile-label">%s</span></div>'
                         % t["photo_pending"])
        gallery_note = '<p class="gallery-note">%s</p>' % html.escape(t["gallery_note"])

    alt_class = " section-alt" if idx % 2 == 1 else ""
    return """
    <section class="section trade%(alt)s" id="%(key)s">
      <div class="wrap">
        <header class="trade-head">
          <p class="kicker"><span class="kicker-num">%(num)s</span>%(kicker)s</p>
          <h2>%(title)s</h2>
        </header>
        <div class="trade-grid">
          <div class="trade-intro">
            <p class="trade-text">%(text)s</p>
            <ul class="specs">%(specs)s</ul>
            <a class="link-cta" href="%(wa)s" target="_blank" rel="noopener"><span>%(cta)s</span><span class="arrow" aria-hidden="true">&#8594;</span></a>
          </div>
          <div class="gallery-block">
            <div class="gallery">%(tiles)s</div>
            %(gallery_note)s
          </div>
        </div>
      </div>
    </section>""" % {
        "alt": alt_class, "key": T[key]["dir"], "num": num, "kicker": html.escape(t["section_kicker"]),
        "title": html.escape(tr["title"]), "text": html.escape(tr["text"]), "specs": specs,
        "wa": wa_link(t, tr["wa"]), "cta": html.escape(tr["cta"]),
        "tiles": "".join(tiles), "gallery_note": gallery_note,
    }


def page(t):
    nav = "".join('<li><a href="#%s">%s</a></li>' % (T[k]["dir"] if k in T else k, html.escape(label))
                  for k, label in t["nav"])

    index_rows = ""
    for i, key in enumerate(TRADE_ORDER):
        tr = T[key][t["code"]]
        index_rows += """
          <li><a href="#%(dir)s"><span class="d-num">%(num)s</span><span class="d-title">%(title)s</span><span class="d-arrow" aria-hidden="true">&#8594;</span></a></li>""" % {
            "dir": T[key]["dir"], "num": "%02d" % (i + 1), "title": html.escape(tr["title"])}

    steps = ""
    for s_ in t["steps"]:
        steps += """
        <li class="step"><span class="step-n">%s</span><h3>%s</h3><p>%s</p></li>""" % (
            ("%02d" % int(s_["n"])) if str(s_["n"]).isdigit() else s_["n"],
            html.escape(s_["title"]), html.escape(s_["text"]))

    pending = "".join('<li><span>%s</span><em class="tag">%s</em></li>' % (html.escape(p), t["pending_tag"])
                      for p in t["pending"])

    trades_html = "".join(trade_section(i, key, t) for i, key in enumerate(TRADE_ORDER))

    jsonld = {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "name": t["brand"],
        "description": t["desc"],
        "url": SITE + ("" if t["file"] == "index.html" else t["file"]),
        "telephone": "+972586781896",
        "areaServed": [{"@type": "City", "name": "Jerusalem"}, {"@type": "Country", "name": "Israel"}],
        "knowsLanguage": ["fr", "he", "en"],
        "slogan": t["slogan"],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": T[k][t["code"]]["title"]}}
                       for k in TRADE_ORDER],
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
  <meta name="theme-color" content="#ffffff">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="JLM Design">
  <meta property="og:locale" content="%(oglocale)s">
  <meta property="og:title" content="%(title)s">
  <meta property="og:description" content="%(desc)s">
  <meta property="og:url" content="%(canonical)s">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="%(title)s">
  <meta name="twitter:description" content="%(desc)s">
  <link rel="icon" href="assets/favicon.png" sizes="64x64" type="image/png">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Assistant:wght@300;400;600&family=Cormorant+Garamond:wght@300;400;500&family=Frank+Ruhl+Libre:wght@300;400;500&family=Jost:wght@300;400;500&display=swap">
  <link rel="stylesheet" href="assets/style.css">
  <script type="application/ld+json">%(jsonld)s</script>
</head>
<body>
  <a class="skip-link" href="#main">%(skip)s</a>

  <div class="utility">
    <div class="wrap utility-inner">
      %(langs)s
      <p class="utility-note">%(utility_note)s</p>
      <a class="utility-phone" href="tel:+972586781896"><bdi>%(phone)s</bdi></a>
    </div>
  </div>

  <header class="site-header" id="top">
    <div class="wrap header-inner">
      <a class="brand" href="%(file)s#top">
        <img class="brand-mark" src="assets/logo-mark.png" alt="JLM Design" width="44" height="44">
        <span class="brand-type" aria-hidden="true"><span class="brand-name">JLM</span><span class="brand-sub">Design</span></span>
      </a>
      <nav class="main-nav" id="mainNav" aria-label="%(nav_aria)s">
        <ul>%(nav)s</ul>
      </nav>
      <div class="header-actions">
        <a class="btn btn-primary btn-cta" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta_short)s</span></a>
        <button class="burger" type="button" aria-expanded="false" aria-controls="mainNav" aria-label="Menu" data-burger>
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>
  </header>

  <main id="main">
    <section class="hero-photo">
      <img class="hero-img" src="assets/hero-interieur.jpg" alt="%(hero_alt)s" width="1134" height="1512" fetchpriority="high">
      <div class="hero-shade"></div>
      <div class="wrap hero-inner">
        <p class="kicker hero-kicker">%(hero_eyebrow)s</p>
        <h1>%(slogan)s</h1>
        <p class="hero-lead">%(hero_lead)s</p>
        <div class="hero-actions">
          <a class="btn btn-invert" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(hero_cta)s</span></a>
          <a class="btn btn-light-line" href="#%(first)s">%(hero_second)s</a>
        </div>
        <p class="hero-reassure">%(reassurance)s</p>
      </div>
    </section>

    <div class="wrap">
      <ul class="domain-index">%(index_rows)s
      </ul>
    </div>
%(trades)s

    <section class="section section-alt" id="process">
      <div class="wrap">
        <p class="kicker">%(process_kicker)s</p>
        <h2>%(process_h2)s</h2>
        <p class="section-lead">%(process_lead)s</p>
        <ol class="steps">%(steps)s
        </ol>
      </div>
    </section>

    <section class="section" id="contact">
      <div class="wrap contact-grid">
        <div>
          <p class="kicker">%(contact_kicker)s</p>
          <h2>%(contact_h2)s</h2>
          <p class="section-lead">%(contact_lead)s</p>
          <div class="contact-actions">
            <a class="btn btn-primary" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta)s</span></a>
            <a class="btn btn-quiet" href="tel:+972586781896"><bdi>%(call)s %(phone)s</bdi></a>
          </div>
          <p class="contact-name"><strong>%(contact_name)s</strong> — %(contact_phone_label)s <a href="tel:+972586781896"><bdi>%(phone)s</bdi></a></p>
          <p class="contact-area">%(pin)s<span><strong>%(area_label)s</strong> %(hero_area)s</span></p>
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
        <a class="brand brand-footer" href="%(file)s#top">
          <img class="brand-mark" src="assets/logo-mark.png" alt="JLM Design" width="40" height="40">
          <span class="brand-type" aria-hidden="true"><span class="brand-name">JLM</span><span class="brand-sub">Design</span></span>
        </a>
        <p class="footer-tagline">%(tagline)s</p>
        <p class="footer-signature">%(signature)s</p>
        <p class="footer-area">%(hero_area)s</p>
      </div>
      <div class="footer-col">
        <h3>%(footer_trades)s</h3>
        <ul>%(footer_trade_links)s</ul>
      </div>
      <div class="footer-col">
        <h3>%(footer_contact)s</h3>
        <ul>
          <li><a href="%(wa)s" target="_blank" rel="noopener">WhatsApp</a></li>
          <li><a href="tel:+972586781896"><bdi>%(phone)s</bdi></a></li>
          <li class="footer-domain">%(domain)s</li>
        </ul>
      </div>
      <div class="footer-col">
        <h3>%(lang_aria)s</h3>
        %(langs)s
      </div>
      <p class="footer-note">%(footer_note)s</p>
      <p class="footer-copy">© 2026 %(brand)s — %(footer_rights)s</p>
    </div>
  </footer>

  <a class="mobile-bar" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta)s</span></a>

  <script src="assets/site.js" defer></script>
</body>
</html>
""" % {
        "code": t["code"], "dir": t["dir"], "title": html.escape(t["title"]), "desc": html.escape(t["desc"]),
        "canonical": SITE + ("" if t["file"] == "index.html" else t["file"]), "site": SITE, "file": t["file"],
        "oglocale": {"fr": "fr_FR", "en": "en_US", "he": "he_IL"}[t["code"]],
        "jsonld": json.dumps(jsonld, ensure_ascii=False),
        "skip": t["skip"], "brand": html.escape(t["brand"]), "brand_sub": html.escape(t["brand_sub"]),
        "nav_aria": t["nav_aria"], "nav": nav, "langs": lang_switch(t), "wa": wa_link(t), "waicon": WA_ICON,
        "cta_short": t["cta_short"], "hero_eyebrow": html.escape(t["hero_eyebrow"]),
        "hero_lead": html.escape(t["hero_lead"]), "slogan": html.escape(t["slogan"]),
        "reassurance": html.escape(t["reassurance"]), "tagline": html.escape(t["tagline"]),
        "signature": html.escape(t["signature"]), "hero_alt": html.escape(t["hero_alt"]),
        "domain": html.escape(t["domain"]),
        "hero_cta": html.escape(t["hero_cta"]), "hero_second": html.escape(t["hero_second"]),
        "hero_area": html.escape(t["hero_area"]), "pin": ICONS["pin"], "first": T[TRADE_ORDER[0]]["dir"],
        "utility_note": html.escape(t["utility_note"]), "phone": PHONE_DISPLAY,
        "index_rows": index_rows, "trades": trades_html,
        "process_kicker": html.escape(t["process_kicker"]), "process_h2": html.escape(t["process_h2"]),
        "process_lead": html.escape(t["process_lead"]), "steps": steps,
        "contact_kicker": html.escape(t["contact_kicker"]), "contact_h2": html.escape(t["contact_h2"]),
        "contact_lead": html.escape(t["contact_lead"]), "cta": html.escape(t["cta"]),
        "call": html.escape(t["call"]),
        "contact_name": html.escape(t["contact_name"]), "contact_phone_label": html.escape(t["contact_phone_label"]),
        "area_label": html.escape(t["area_label"]),
        "pending_title": html.escape(t["pending_title"]), "pending_lead": html.escape(t["pending_lead"]),
        "pending": pending, "footer_note": html.escape(t["footer_note"]), "footer_rights": t["footer_rights"],
        "footer_trades": html.escape(t["index_label"]), "footer_contact": html.escape(t["contact_kicker"]),
        "footer_trade_links": "".join('<li><a href="#%s">%s</a></li>' % (T[k]["dir"], html.escape(T[k][t["code"]]["title"]))
                                      for k in TRADE_ORDER),
        "lang_aria": html.escape(t["lang_aria"]),
    }


def main():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "content", "projects"), exist_ok=True)
    for key in TRADE_ORDER:
        os.makedirs(os.path.join(OUT, "content", "projects", T[key]["dir"]), exist_ok=True)
    for code, t in L.items():
        with open(os.path.join(OUT, t["file"]), "w", encoding="utf-8") as f:
            f.write(page(t))
    print("generated:", ", ".join(t["file"] for t in L.values()))


if __name__ == "__main__":
    main()
