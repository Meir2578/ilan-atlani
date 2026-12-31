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
PLACEHOLDERS_PER_GALLERY = 4

# domaines : dossier de contenu -> identifiant d'ancre
TRADE_ORDER = ["rideaux", "meubles", "rembourrage"]

T = {
    "rideaux": {
        "dir": "rideaux", "icon": "curtain",
        "fr": {"title": "Rideaux", "short": "Rideaux", "line": "Le tissu tombe droit.",
               "text": "Vos fenêtres ont leur lumière, leurs angles, leurs problèmes. On prend les mesures chez vous, on choisit le tissu ensemble, on coud et on pose. Le rideau tombe droit, la pièce change.",
               "items": ["Mesures prises chez vous", "Tissu et finitions choisis ensemble", "Confection à l'atelier", "Pose et derniers réglages"],
               "gallery": "Réalisations — rideaux", "cta": "Un devis pour des rideaux", "wa": "des rideaux"},
        "en": {"title": "Curtains", "short": "Curtains", "line": "The fabric falls straight.",
               "text": "Your windows have their own light, their own awkward corners. We measure at your place, pick the fabric with you, sew it and hang it. The curtain falls straight and the room changes.",
               "items": ["Measured in your home", "Fabric and finishes chosen together", "Sewn in the workshop", "Hung and adjusted"],
               "gallery": "Projects — curtains", "cta": "A quote for curtains", "wa": "curtains"},
        "he": {"title": "וילונות", "short": "וילונות", "line": "הבד נופל ישר.",
               "text": "וילונות תפורים למידות של החלונות שלכם: בד שנבחר יחד, נפילה מדויקת, התקנה נקייה.",
               "items": ["מדידה בבית הלקוח", "בחירת בד וגימורים", "תפירה לפי מידה", "התקנה וכיוונים"],
               "gallery": "עבודות — וילונות", "cta": "הצעת מחיר לווילונות", "wa": "וילונות"},
    },
    "meubles": {
        "dir": "meubles", "icon": "furniture",
        "fr": {"title": "Meubles sur mesure", "short": "Meubles", "line": "Un meuble pour ce mur.",
               "text": "Un mur trop long, un angle perdu, un renfoncement qui ne sert à rien : on dessine le meuble pour cet endroit précis, à vos centimètres, dans la finition que vous voulez.",
               "items": ["Dimensions relevées sur place", "Plan dessiné pour la pièce", "Fabrication aux mesures", "Livraison et installation"],
               "gallery": "Réalisations — meubles", "cta": "Un devis pour un meuble", "wa": "un meuble sur mesure"},
        "en": {"title": "Custom furniture", "short": "Furniture", "line": "Built for that wall.",
               "text": "A wall too long, a corner going to waste, an alcove that holds nothing: we draw the piece for that exact spot, down to your centimetres, in the finish you want.",
               "items": ["Measured on site", "Drawn for the room", "Built to measure", "Delivered and installed"],
               "gallery": "Projects — furniture", "cta": "A quote for furniture", "wa": "custom furniture"},
        "he": {"title": "ריהוט בהתאמה אישית", "short": "ריהוט", "line": "רהיט לקיר הזה.",
               "text": "רהיט שמתאים לחדר, ולא ההפך. מתוכנן למידות שלכם, לקיר, לפינה או לגומחה.",
               "items": ["תכנון ומידות במקום", "ייצור לפי מידות החלל", "גימורים שנבחרים יחד", "אספקה והתקנה"],
               "gallery": "עבודות — ריהוט", "cta": "הצעת מחיר לריהוט", "wa": "רהיט בהתאמה אישית"},
    },
    "rembourrage": {
        "dir": "rembourrage", "icon": "upholstery",
        "fr": {"title": "Rembourrage", "short": "Rembourrage", "line": "Du neuf sur du vieux.",
               "text": "Le fauteuil de famille, la banquette du salon : on les démonte, on refait le garnissage, on les rhabille dans un tissu neuf. Ils repartent pour des années.",
               "items": ["Le meuble examiné, le garnissage ausculté", "Tissu choisi ensemble", "Rembourrage et couture à l'atelier", "Meuble repris et rapporté"],
               "gallery": "Réalisations — rembourrage", "cta": "Un devis pour un rembourrage", "wa": "un rembourrage"},
        "en": {"title": "Upholstery", "short": "Upholstery", "line": "New cloth, old frame.",
               "text": "The chair that came from your grandparents, the bench that has gone soft: we strip it down, rebuild the padding, cover it in new fabric. It goes back into the room for years.",
               "items": ["Piece checked, padding opened up", "Fabric chosen together", "Upholstered and sewn in the workshop", "Brought back and put in place"],
               "gallery": "Projects — upholstery", "cta": "A quote for upholstery", "wa": "upholstery"},
        "he": {"title": "ריפוד", "short": "ריפוד", "line": "בד חדש, רהיט ותיק.",
               "text": "כיסא שעבר הרבה, ספסל שהתרכך: מפרקים את הרהיט, מחדשים את הריפוד ומלבישים אותו בבד חדש.",
               "items": ["בדיקת הרהיט והריפוד", "בחירת בד יחד", "ריפוד ותפירה בבית המלאכה", "החזרת הרהיט"],
               "gallery": "עבודות — ריפוד", "cta": "הצעת מחיר לריפוד", "wa": "ריפוד"},
    },
}

L = {}

L["fr"] = {
    "code": "fr", "dir": "ltr", "file": "index.html", "label": "FR",
    "title": "JLM Design — Rideaux, meubles sur mesure et rembourrage",
    "desc": "JLM Design : rideaux sur mesure, meubles dessinés pour votre pièce, rembourrage de meubles anciens. Jérusalem et tout Israël. WhatsApp : 058 678 1896.",
    "brand": "JLM Design",
    "brand_sub": "Rideaux · Meubles · Rembourrage",
    "nav_aria": "Navigation principale",
    "skip": "Aller au contenu",
    "nav": [("metiers", "Métiers"), ("process", "Déroulé"), ("contact", "Contact")],
    "cta_short": "WhatsApp",
    "cta": "Écrire sur WhatsApp",
    "wa_text": "Bonjour Ilan, j'ai vu le site JLM Design. J'aimerais un devis pour : ",
    "hero_eyebrow": "JLM Design · Jérusalem",
    "hero_h1": "Rideaux, meubles sur mesure et rembourrage",
    "hero_lead": "Rideaux, meubles sur mesure, rembourrage : trois métiers, un seul artisan. On vient chez vous, on mesure, on choisit le tissu ensemble, et on pose. Du premier croquis au dernier clou.",
    "slogan": "Toute cette beauté peut être chez vous.",
    "reassurance": "Finitions à la main · Travail israélien",
    "tagline": "Un seul appel et c'est fait.",
    "signature": "Tailor made furniture & curtains",
    "hero_alt": "Salon lumineux : grands rideaux voiliers blancs, canapé beige et parquet à chevrons",
    "domain": "jerusalem-design.co.il",
    "hero_cta": "Écrire sur WhatsApp",
    "hero_second": "Voir les réalisations",
    "hero_area": "Jérusalem, et déplacements dans tout Israël",
    "utility_note": "Devis après visite, sans engagement",
    "gallery_empty_line": "Emplacement provisoire pour une photo de réalisation",
    "area_label": "Zone d'intervention",
    "index_label": "Les trois métiers",
    "section_kicker": "Métier",
    "gallery_kicker": "Galerie",
    "photo_pending": "Photo à venir",
    "gallery_note": "Les photos arrivent au fur et à mesure. Cet emplacement provisoire est prêt à les recevoir.",
    "process_kicker": "Déroulé",
    "process_h2": "Comment ça se passe",
    "process_lead": "Quatre étapes, du message à la pose.",
    "steps": [
        {"n": "1", "title": "Vous écrivez sur WhatsApp", "text": "Une photo de la pièce, les dimensions si vous les avez, et ce que vous avez en tête. Ça suffit pour commencer."},
        {"n": "2", "title": "Je viens voir", "text": "Visite chez vous, mesures relevées au centimètre, tissus et matières regardés ensemble."},
        {"n": "3", "title": "Un devis clair", "text": "Le prix, ce qu'il comprend, le délai. Vous décidez tranquillement."},
        {"n": "4", "title": "Fabrication et pose", "text": "Atelier, livraison, installation. On repart quand c'est droit."},
    ],
    "contact_kicker": "Contact",
    "contact_h2": "Dites-moi ce que vous avez en tête",
    "contact_lead": "Le plus simple, c'est WhatsApp : une photo, deux lignes, et je réponds.",
    "contact_name": "Ilan Atlani",
    "contact_phone_label": "Téléphone et WhatsApp",
    "pending_title": "À compléter",
    "pending_lead": "Ces informations ne sont pas encore sur le site. Elles s'ajoutent en une ligne dès qu'elles sont confirmées.",
    "pending": ["Horaires d'ouverture", "Adresse exacte, si elle doit figurer"],
    "pending_tag": "à confirmer",
    "footer_note": "Site en cours de finition : horaires, adresse exacte et photos de réalisations à venir.",
    "footer_rights": "Tous droits réservés.",
    "lang_aria": "Langue",
    "call": "Appeler",
}

L["en"] = {
    "code": "en", "dir": "ltr", "file": "en.html", "label": "EN",
    "title": "JLM Design — Curtains, custom furniture and upholstery",
    "desc": "JLM Design: made-to-measure curtains, furniture drawn for your room, and upholstery for old pieces. Jerusalem and all of Israel. WhatsApp: 058 678 1896.",
    "brand": "JLM Design",
    "brand_sub": "Curtains · Furniture · Upholstery",
    "nav_aria": "Main navigation",
    "skip": "Skip to content",
    "nav": [("metiers", "Trades"), ("process", "Process"), ("contact", "Contact")],
    "cta_short": "WhatsApp",
    "cta": "Message on WhatsApp",
    "wa_text": "Hello Ilan, I saw the JLM Design website. I'd like a quote for: ",
    "hero_eyebrow": "JLM Design · Jerusalem",
    "hero_h1": "Curtains, custom furniture and upholstery",
    "hero_lead": "Curtains, custom furniture, upholstery: three trades, one craftsman. We come to you, measure, choose the fabric together, and fit it. From first sketch to last nail.",
    "slogan": "All this beauty can be yours.",
    "reassurance": "Hand-finished · Israeli workmanship",
    "tagline": "One call and it's done.",
    "signature": "Tailor made furniture & curtains",
    "hero_alt": "Bright living room: floor-to-ceiling white sheer curtains, beige sofa and chevron parquet",
    "domain": "jerusalem-design.co.il",
    "hero_cta": "Message on WhatsApp",
    "hero_second": "See the projects",
    "hero_area": "Jerusalem, and anywhere in Israel",
    "utility_note": "Quote after the visit, no obligation",
    "gallery_empty_line": "Placeholder for a project photo",
    "area_label": "Service area",
    "index_label": "The three trades",
    "section_kicker": "Trade",
    "gallery_kicker": "Gallery",
    "photo_pending": "Photo to come",
    "gallery_note": "Photos are added as they come. This placeholder is ready to hold them.",
    "process_kicker": "Step by step",
    "process_h2": "How it works",
    "process_lead": "Four steps, from message to fitting.",
    "steps": [
        {"n": "1", "title": "Message on WhatsApp", "text": "A photo of the room, the dimensions if you have them, and what you have in mind. That is enough to start."},
        {"n": "2", "title": "I come and see", "text": "A visit, measurements taken to the centimetre, fabrics and materials looked at together."},
        {"n": "3", "title": "A clear quote", "text": "The price, what it covers, the timeline. You decide without pressure."},
        {"n": "4", "title": "Made and fitted", "text": "Workshop, delivery, installation. We leave when it sits straight."},
    ],
    "contact_kicker": "Contact",
    "contact_h2": "Tell me what you have in mind",
    "contact_lead": "WhatsApp is easiest: a photo, two lines, and I answer.",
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
    "title": "JLM Design — וילונות, ריהוט בהתאמה אישית וריפוד",
    "desc": "JLM Design: וילונות בהתאמה אישית, ריהוט לפי מידה וריפוד. מבוסס בירושלים, עם נסיעות בכל הארץ. וואטסאפ: 058-678-1896.",
    "brand": "JLM Design",
    "brand_sub": "וילונות · ריהוט · ריפוד",
    "nav_aria": "ניווט ראשי",
    "skip": "דלג לתוכן",
    "nav": [("metiers", "תחומים"), ("process", "איך זה עובד"), ("contact", "יצירת קשר")],
    "cta_short": "וואטסאפ",
    "cta": "לכתוב בוואטסאפ",
    "wa_text": "שלום אילן, ראיתי את האתר של JLM Design. אשמח להצעת מחיר עבור: ",
    "hero_eyebrow": "JLM Design · ירושלים",
    "hero_h1": "וילונות, ריהוט בהתאמה אישית וריפוד",
    "hero_lead": "וילונות, ריהוט בהתאמה אישית וריפוד: שלושה תחומים, בעל מקצוע אחד. מודדים אצלכם בבית, בוחרים יחד את החומרים, ומתקינים.",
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
    "upholstery": """<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 20v-6.5A3.5 3.5 0 0 1 8.5 10h15A3.5 3.5 0 0 1 27 13.5V20"/><path d="M3 20h26v5H3z"/><path d="M8 25v3"/><path d="M24 25v3"/><path d="M13 6.5l2.5 3.5"/><circle cx="16.6" cy="4.6" r="1.6"/></svg>""",
    "wall": """<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6h9v20H4z"/><path d="M15.5 6h9v20h-9z"/><path d="M27 6h1v20h-1"/><path d="M4 16h9"/><path d="M15.5 11h9"/></svg>""",
    "camera": """<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 10.5h5l2-3h10l2 3h5V25H4z"/><circle cx="16" cy="17.5" r="4.5"/></svg>""",
    "check": """<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 10.5l4 4 8-9"/></svg>""",
    "pin": """<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 18s6-5.1 6-9.4A6 6 0 0 0 4 8.6C4 12.9 10 18 10 18Z"/><circle cx="10" cy="8.4" r="2.2"/></svg>""",
}

MARK = """<svg class="brand-mark" viewBox="0 0 32 32" aria-hidden="true" focusable="false"><rect width="32" height="32" rx="6" fill="#054080"/><path d="M7 8.5h18" stroke="#fff" stroke-width="1.9" stroke-linecap="round"/><path d="M10 8.5v16c2.6 0 4.1-2 4.1-5.4V8.5" fill="none" stroke="#fff" stroke-width="1.9" stroke-linejoin="round"/><path d="M22 8.5v16c-2.6 0-4.1-2-4.1-5.4V8.5" fill="none" stroke="#fff" stroke-width="1.9" stroke-linejoin="round"/></svg>"""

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

# ------------------------------------------------------------------ rendu

X = {
    "fr": {"menu": "Menu", "scroll": "Défiler"},
    "en": {"menu": "Menu", "scroll": "Scroll"},
    "he": {"menu": "תפריט", "scroll": "גלילה"},
}

ARW = '<span class="arw" aria-hidden="true">&#8594;</span>'


def wordmask(text, base=140, step=75):
    """Découpe un titre en mots masqués, révélés l'un après l'autre."""
    out = []
    for i, w in enumerate(html.escape(text).split(" ")):
        out.append('<span class="w"><span style="--d:%dms">%s</span></span>' % (base + i * step, w))
    return " ".join(out)


def kicker(num, label):
    n = '<span class="kicker-n">%s</span>' % num if num else ""
    return '<p class="kicker" data-rv>%s<span class="kicker-t">%s</span></p>' % (n, html.escape(label))


def empty_tile(i, t):
    return ('<figure class="tile tile--empty t%d" data-rv style="--d:%dms">'
            '<span class="tile-i">%02d</span>'
            '<span class="tile-cam">%s</span>'
            '<span class="tile-l">%s</span>'
            '</figure>' % (i + 1, 120 + i * 90, i + 1, ICONS["camera"], html.escape(t["photo_pending"])))


def gallery(key, t):
    projects = load_projects(T[key]["dir"])
    out = []
    if projects:
        for i, p in enumerate(projects[:3]):
            cap = html.escape((p["caption"] or {}).get(t["code"], "") or "")
            if p["image"]:
                out.append('<figure class="tile t%d" data-rv style="--d:%dms">'
                           '<img src="%s" alt="%s" loading="lazy" decoding="async" width="900" height="1125">'
                           '<figcaption>%s</figcaption></figure>'
                           % (i + 1, 120 + i * 90, html.escape(p["image"]), cap, cap))
            else:
                out.append(empty_tile(i, t))
        note = ""
    else:
        out = [empty_tile(i, t) for i in range(PLACEHOLDERS_PER_GALLERY)]
        note = '<p class="gal-note" data-rv>%s</p>' % html.escape(t["gallery_note"])
    return "".join(out), note


def trade_panel(i, key, t):
    """Un ecran par metier : fond plein, mot geant derriere, cartes qui defilent devant."""
    tr = T[key][t["code"]]
    d = T[key]["dir"]
    num = "%02d" % (i + 1)
    hidden = "" if i == 0 else " hidden"

    projects = load_projects(d)
    cards = []
    total = max(PLACEHOLDERS_PER_GALLERY, len(projects))
    for j in range(total):
        if j < len(projects) and projects[j]["image"]:
            cap = html.escape((projects[j]["caption"] or {}).get(t["code"], "") or "")
            cards.append('<article class="card"><img src="%s" alt="%s" loading="lazy" decoding="async" width="900" height="1125"><p class="card-cap">%s</p></article>'
                         % (html.escape(projects[j]["image"]), cap, cap))
        else:
            cards.append('<article class="card card--empty"><span class="card-n">%02d</span><span class="card-cam">%s</span><span class="card-l">%s</span></article>'
                         % (j + 1, ICONS["camera"], html.escape(t["photo_pending"])))

    specs = "".join(
        '<li data-rv style="--d:%dms"><span class="sp-n">%02d</span><span class="sp-t">%s</span></li>'
        % (80 + j * 70, j + 1, html.escape(s)) for j, s in enumerate(tr["items"]))
    dots = "".join('<button class="dot-b" type="button" aria-label="%02d" data-dot="%d"></button>' % (j + 1, j)
                   for j in range(total))

    return """
    <div class="panel panel--%(key)s" id="panel-%(dir)s" role="tabpanel" aria-labelledby="tab-%(dir)s" data-panel="%(dir)s"%(hidden)s>
      <span class="panel-word" aria-hidden="true">%(title)s</span>
      <div class="wrap panel-in">
        <div class="panel-head">
          %(kicker)s
          <h2 class="panel-line" data-rv>%(line)s</h2>
          <p class="panel-text" data-rv style="--d:120ms">%(text)s</p>
        </div>
        <div class="cards-wrap" data-cards>
          <div class="cards">%(cards)s</div>
          <div class="dots" data-dots>%(dots)s</div>
        </div>
        <div class="panel-foot">
          <ul class="specs">%(specs)s</ul>
          <p class="trade-cta" data-rv><a class="link-cta" href="%(wa)s" target="_blank" rel="noopener">%(cta)s%(arw)s</a></p>
        </div>
      </div>
    </div>""" % {
        "key": key, "dir": d, "hidden": hidden, "kicker": kicker(num, t["section_kicker"]),
        "title": html.escape(tr["title"]), "line": html.escape(tr["line"]),
        "text": html.escape(tr["text"]), "cards": "".join(cards), "dots": dots, "specs": specs,
        "wa": wa_link(t, tr["wa"]), "cta": html.escape(tr["cta"]), "arw": ARW,
    }


def trades_tabs(t):
    """Les trois métiers en onglets : une barre de boutons, un panneau visible à la fois."""
    tabs, panels = [], []
    for i, key in enumerate(TRADE_ORDER):
        d = T[key]["dir"]
        tr = T[key][t["code"]]
        tabs.append(
            '<button class="tab" type="button" role="tab" id="tab-%s" aria-controls="panel-%s"'
            ' aria-selected="%s" tabindex="%s" data-tab="%s">'
            '<span class="tab-n">%02d</span><span class="tab-t">%s</span></button>'
            % (d, d, "true" if i == 0 else "false", "0" if i == 0 else "-1", d, i + 1,
               html.escape(tr["short"])))
        panels.append(trade_panel(i, key, t))
    return """
    <section class="trades" id="metiers">
      <div class="trades-top">
        <div class="wrap">
          %s
          <div class="tabs" role="tablist" aria-label="%s">%s</div>
        </div>
      </div>
      <div class="panels">%s</div>
    </section>""" % (kicker("", t["index_label"]), html.escape(t["index_label"]), "".join(tabs), "".join(panels))


def page(t):
    x = X[t["code"]]
    nav = "".join('<li><a href="#%s">%s</a></li>' % (T[k]["dir"] if k in T else k, html.escape(label))
                  for k, label in t["nav"])


    steps = "".join(
        '<li class="step" data-rv style="--d:%dms"><span class="step-n">%s</span>'
        '<h3>%s</h3><p>%s</p></li>'
        % (60 + i * 90,
           ("%02d" % int(s_["n"])) if str(s_["n"]).isdigit() else s_["n"],
           html.escape(s_["title"]), html.escape(s_["text"]))
        for i, s_ in enumerate(t["steps"]))

    pending = "".join('<li><span>%s</span><em>%s</em></li>' % (html.escape(p), html.escape(t["pending_tag"]))
                      for p in t["pending"])

    ticker_group = "".join('<span>%s</span><i class="sep" aria-hidden="true"></i>'
                           % html.escape(T[k][t["code"]]["title"]) for k in TRADE_ORDER)
    ticker = ticker_group * 3

    trades = trades_tabs(t)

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
  <meta name="theme-color" content="#05070b">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="JLM Design">
  <meta property="og:locale" content="%(oglocale)s">
  <meta property="og:title" content="%(title)s">
  <meta property="og:description" content="%(desc)s">
  <meta property="og:url" content="%(canonical)s">
  <meta property="og:image" content="%(site)sassets/hero-wide.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="%(title)s">
  <meta name="twitter:description" content="%(desc)s">
  <link rel="icon" href="assets/favicon.png" sizes="64x64" type="image/png">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&amp;family=Assistant:wght@300;400;700;800&amp;family=Jost:wght@300;400&amp;display=swap">
  <link rel="stylesheet" href="assets/style.css">
  <script>document.documentElement.classList.add("js");</script>
  <script type="application/ld+json">%(jsonld)s</script>
</head>
<body>
  <a class="skip" href="#main">%(skip)s</a>
  <div class="bar" aria-hidden="true"><i></i></div>

  <header class="hdr" data-hdr>
    <div class="hdr-in">
      <a class="brand" href="%(file)s" aria-label="%(brand)s">
        %(mark)s
        <span class="brand-txt"><b>JLM</b><i>Design</i></span>
      </a>
      <nav class="nav" id="nav" aria-label="%(nav_aria)s">
        <ul>%(nav)s</ul>
        <a class="nav-wa" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta)s</span></a>
      </nav>
      <div class="hdr-end">
        %(langs)s
        <a class="btn btn--wa hdr-wa" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta_short)s</span></a>
        <button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="%(menu)s" data-burger><i></i><i></i></button>
      </div>
    </div>
  </header>

  <main id="main">
    <section class="hero">
      <div class="hero-media" data-hero-media>
        <picture>
          <source media="(min-width: 760px)" srcset="assets/hero-wide.jpg">
          <img src="assets/hero-tall.jpg" alt="%(hero_alt)s" width="1134" height="734" fetchpriority="high" decoding="async">
        </picture>
      </div>
      <div class="hero-scrim" aria-hidden="true"></div>
      <div class="hero-grain" aria-hidden="true"></div>

      <div class="hero-in">
        <p class="eyebrow" data-rv><span class="dot" aria-hidden="true"></span>%(hero_eyebrow)s</p>
        <h1 class="hero-title">%(h1)s</h1>
        <p class="hero-lead" data-rv style="--d:520ms">%(hero_lead)s</p>
        <div class="hero-actions" data-rv style="--d:640ms">
          <a class="btn btn--primary" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(hero_cta)s</span></a>
          <a class="btn btn--ghost" href="#%(first)s"><span>%(hero_second)s</span>%(arw)s</a>
        </div>
        <ul class="hero-meta" data-rv style="--d:780ms">
          <li><span>%(area_label)s</span><b>%(hero_area)s</b></li>
          <li><span>%(utility_note)s</span></li>
        </ul>
      </div>

      <p class="hero-cue" aria-hidden="true"><span>%(scroll)s</span><i></i></p>
    </section>

    <div class="ticker" aria-hidden="true"><div class="ticker-track">%(ticker)s</div></div>

    %(trades)s

    <section class="band">
      <div class="wrap band-in">
        <p class="band-k" data-rv>%(reassurance)s</p>
        <p class="band-t">%(tagline)s</p>
        <a class="btn btn--ghost" data-rv style="--d:160ms" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta)s</span></a>
      </div>
    </section>

    <section class="process" id="process">
      <div class="wrap">
        %(process_kicker)s
        <h2 class="h2" data-rv>%(process_h2)s</h2>
        <p class="lead" data-rv style="--d:100ms">%(process_lead)s</p>
        <ol class="steps">%(steps)s</ol>
      </div>
    </section>

    <section class="contact" id="contact">
      <div class="wrap contact-grid">
        <div class="contact-main">
          %(contact_kicker)s
          <h2 class="h2" data-rv>%(contact_h2)s</h2>
          <p class="lead" data-rv style="--d:100ms">%(contact_lead)s</p>
          <div class="contact-actions" data-rv style="--d:180ms">
            <a class="btn btn--primary btn--lg" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta)s</span></a>
            <a class="btn btn--ghost" href="tel:+972586781896">%(call)s <bdi>%(phone)s</bdi></a>
          </div>
          <p class="contact-name"><b>%(contact_name)s</b><span>%(contact_phone_label)s <a href="tel:+972586781896"><bdi>%(phone)s</bdi></a></span></p>
          <p class="contact-area">%(pin)s<span><b>%(area_label)s</b> %(hero_area)s</span></p>
        </div>
        <aside class="pending" data-rv style="--d:120ms">
          <h3>%(pending_title)s</h3>
          <p>%(pending_lead)s</p>
          <ul>%(pending)s</ul>
        </aside>
      </div>
    </section>
  </main>

  <footer class="foot">
    <div class="wrap foot-in">
      <div class="foot-brand">
        <a class="brand" href="%(file)s">
          %(mark)s
          <span class="brand-txt"><b>JLM</b><i>Design</i></span>
        </a>
        <p class="foot-tagline">%(tagline)s</p>
        <p class="foot-sig">%(signature)s</p>
        <p class="foot-area">%(hero_area)s</p>
      </div>
      <div class="foot-col">
        <h4>%(index_label)s</h4>
        <ul>%(footer_trade_links)s</ul>
      </div>
      <div class="foot-col">
        <h4>%(contact_label)s</h4>
        <ul>
          <li><a href="%(wa)s" target="_blank" rel="noopener">WhatsApp</a></li>
          <li><a href="tel:+972586781896"><bdi>%(phone)s</bdi></a></li>
          <li class="foot-domain">%(domain)s</li>
        </ul>
      </div>
      <div class="foot-col">
        <h4>%(lang_aria)s</h4>
        %(langs)s
      </div>
      <p class="foot-note">%(footer_note)s</p>
      <p class="foot-copy">© 2026 %(brand)s — %(footer_rights)s</p>
    </div>
  </footer>

  <a class="mbar" href="%(wa)s" target="_blank" rel="noopener">%(waicon)s<span>%(cta)s</span></a>

  <script src="assets/site.js" defer></script>
</body>
</html>
""" % {
        "code": t["code"], "dir": t["dir"], "title": html.escape(t["title"]), "desc": html.escape(t["desc"]),
        "canonical": SITE + ("" if t["file"] == "index.html" else t["file"]), "site": SITE, "file": t["file"],
        "oglocale": {"fr": "fr_FR", "en": "en_US", "he": "he_IL"}[t["code"]],
        "jsonld": json.dumps(jsonld, ensure_ascii=False),
        "skip": html.escape(t["skip"]), "brand": html.escape(t["brand"]),
        "nav_aria": html.escape(t["nav_aria"]), "nav": nav, "langs": lang_switch(t), "wa": wa_link(t),
        "waicon": WA_ICON, "mark": MARK, "cta": html.escape(t["cta"]), "cta_short": html.escape(t["cta_short"]),
        "menu": html.escape(x["menu"]), "scroll": html.escape(x["scroll"]),
        "hero_eyebrow": html.escape(t["hero_eyebrow"]), "h1": wordmask(t["slogan"]),
        "hero_lead": html.escape(t["hero_lead"]), "hero_cta": html.escape(t["hero_cta"]),
        "hero_second": html.escape(t["hero_second"]), "arw": ARW,
        "area_label": html.escape(t["area_label"]), "hero_area": html.escape(t["hero_area"]),
        "utility_note": html.escape(t["utility_note"]), "hero_alt": html.escape(t["hero_alt"]),
        "first": "metiers", "ticker": ticker,
        "trades": trades,
        "reassurance": html.escape(t["reassurance"]), "tagline": html.escape(t["tagline"]),
        "process_kicker": kicker("04", t["process_kicker"]), "process_h2": html.escape(t["process_h2"]),
        "process_lead": html.escape(t["process_lead"]), "steps": steps,
        "contact_kicker": kicker("05", t["contact_kicker"]), "contact_label": html.escape(t["contact_kicker"]), "contact_h2": html.escape(t["contact_h2"]),
        "contact_lead": html.escape(t["contact_lead"]), "call": html.escape(t["call"]),
        "contact_name": html.escape(t["contact_name"]), "contact_phone_label": html.escape(t["contact_phone_label"]),
        "phone": PHONE_DISPLAY, "pin": ICONS["pin"],
        "pending_title": html.escape(t["pending_title"]), "pending_lead": html.escape(t["pending_lead"]),
        "pending": pending,
        "index_label": html.escape(t["index_label"]),
        "footer_trade_links": "".join('<li><a href="#metiers" data-goto="%s">%s</a></li>' % (T[k]["dir"], html.escape(T[k][t["code"]]["title"]))
                                      for k in TRADE_ORDER),
        "signature": html.escape(t["signature"]), "domain": html.escape(t["domain"]),
        "lang_aria": html.escape(t["lang_aria"]), "footer_note": html.escape(t["footer_note"]),
        "footer_rights": t["footer_rights"],
    }


def main():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    for key in TRADE_ORDER:
        os.makedirs(os.path.join(OUT, "content", "projects", T[key]["dir"]), exist_ok=True)
    for code, t in L.items():
        with open(os.path.join(OUT, t["file"]), "w", encoding="utf-8") as f:
            f.write(page(t))
    print("generated:", ", ".join(t["file"] for t in L.values()))


if __name__ == "__main__":
    main()
