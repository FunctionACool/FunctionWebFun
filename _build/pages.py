#!/usr/bin/env python3
"""Génère les pages de services, le blog et le sitemap (FR + EN).

Usage, depuis la racine du dépôt :  python3 _build/pages.py
Les dossiers qui commencent par « _ » ne sont pas publiés par GitHub Pages.
"""
import json
import os
from html import escape as esc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.functionalbodymethod.com"
BK = "https://andresromeromtl.setmore.com/"
BKP = ("https://andresromeromtl.setmore.com/functional?step=time-slot&amp;products=ae071813-7721-48e3-a676-77eee9c08a48"
       "&amp;type=service&amp;staff=5fbf9d15-8b77-48ee-878e-b87bf0342685&amp;staffSelected=false")
WA = "https://wa.me/15142337525"
GA = """<!-- Google Analytics (GA4) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-4Q7RK64GFE"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', 'G-4Q7RK64GFE');
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
  var h = a.getAttribute('href') || '';
  if (h.indexOf('setmore.com') > -1) gtag('event', 'clic_reservation', {link_url: h});
  else if (h.indexOf('wa.me') > -1) gtag('event', 'clic_whatsapp', {link_url: h});
  else if (h.indexOf('tel:') === 0) gtag('event', 'clic_telephone', {link_url: h});
  else if (/\\.pdf($|\\?)/.test(h)) gtag('event', 'telechargement_guide', {link_url: h});
  else if (h.indexOf('writereview') > -1) gtag('event', 'clic_avis_google', {link_url: h});
  else if (h.indexOf('mailto:') === 0) gtag('event', 'clic_courriel', {link_url: h});
});
</script>
"""  # Google Analytics, inséré dans chaque page
TODAY = "2026-12-31"
ASSET_V = "20261230a"  # changer à chaque modification de site.css / site.js (vide le cache des téléphones)

# url de chaque page, par langue
URL = {
    "home": {"fr": "/", "en": "/en/"},
    "massage": {"fr": "/massotherapie-sportive/", "en": "/en/sports-massage/"},
    "posture": {"fr": "/posturologie/", "en": "/en/posturology/"},
    "training": {"fr": "/entrainement-personnel/", "en": "/en/personal-training/"},
    "blog": {"fr": "/blog/", "en": "/en/blog/"},
    "neck": {"fr": "/blog/douleur-cou-ordinateur/", "en": "/en/blog/neck-pain-computer/"},
    "recus": {"fr": "/blog/recus-massotherapie-assurances/", "en": "/en/blog/massage-receipts-insurance/"},
    "promo": {"fr": "/offre-nouvel-an/", "en": "/en/new-year-offer/"},
    "alliances": {"fr": "/alliances/", "en": "/en/partnerships/"},
    "dancers": {"fr": "/danseurs/", "en": "/en/dancers/"},
    "desk": {"fr": "/douleur-travail-bureau/", "en": "/en/desk-work-pain/"},
    "runners": {"fr": "/coureurs/", "en": "/en/runners/"},
    "corporate": {"fr": "/entreprises/", "en": "/en/corporate-wellness/"},
    "plateau": {"fr": "/plateau-mont-royal/", "en": "/en/plateau-mont-royal/"},
    "mileex": {"fr": "/mile-ex/", "en": "/en/mile-ex/"},
    "downtown": {"fr": "/centre-ville/", "en": "/en/downtown/"},
    "guide": {"fr": "/guide-dos-bureau/", "en": "/en/desk-back-guide/"},
    "reviews": {"fr": "/avis/", "en": "/en/reviews/"},
    "backpain": {"fr": "/mal-de-dos/", "en": "/en/back-pain/"},
    "neckpain": {"fr": "/douleur-cou-epaules/", "en": "/en/neck-shoulder-pain/"},
    "headaches": {"fr": "/maux-de-tete-tension/", "en": "/en/tension-headaches/"},
}

SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
 <symbol id="body" viewBox="0 0 60 100"><g fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="30" cy="9" r="6.5"/><path d="M30 16v38M17 22h26M17 22l-4 20-2 14M43 22l4 20 2 14M23 54h14M24 54l-1 22-1 20M36 54l1 22 1 20"/></g></symbol>
 <symbol id="i-hand" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" d="M8 12V5.5a1.5 1.5 0 0 1 3 0V11m0-6.5a1.5 1.5 0 0 1 3 0V11m0-5a1.5 1.5 0 0 1 3 0V12m0-3a1.5 1.5 0 0 1 3 0v5c0 4-3 7-7 7h-1.5c-2.5 0-4-1.3-5.2-3.3L3.6 14.5A1.5 1.5 0 0 1 6.2 13L8 15"/></symbol>
 <symbol id="i-scan" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4M12 7v9"/><path fill="currentColor" d="M10 16h4l-2 3z"/></symbol>
 <symbol id="i-receipt" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" d="M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6M9 16h3"/></symbol>
 <symbol id="i-dumbbell" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" d="M6.5 8v8M3.5 10v4M17.5 8v8M20.5 10v4M6.5 12h11"/></symbol>
 <symbol id="i-home" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" d="M4 11l8-7 8 7M6 9.5V20h12V9.5M10 20v-5h4v5"/></symbol>
 <symbol id="i-plan" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="5" width="16" height="15" rx="1.5"/><path d="M4 10h16M9 3v4M15 3v4M9.5 15l2 2 3.5-3.5"/></g></symbol>
 <symbol id="i-run" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="14" cy="4.5" r="1.8"/><path d="M7 21l3.5-5 3 2V13l-3-3-3 2M13.5 13l3 2.5 3-1M10.5 10l4-1"/></g></symbol>
 <symbol id="i-target" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="1" fill="currentColor"/></g></symbol>
 <symbol id="i-heal" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10zM9 11h6M12 8v6"/></symbol>
</svg>'''

T = {  # textes communs
    "fr": dict(services="Services", method="La méthode", blog="Blog", contact="Contact", book="Réserver",
               open_menu="Ouvrir le menu", home="Accueil", note="Chaque service est offert en studio ou à domicile.",
               d_massage="Douleur, tensions, récupération", d_posture="Évaluation de la posture et du mouvement",
               d_training="Callisthénie, haltérophilie, force", n_massage="Massothérapie sportive",
               n_posture="Posturologie", n_training="Entraînement personnel",
               f_tag="Massothérapie sportive, posturologie et entraînement à Montréal.",
               f_res="Ressources", faq="Questions fréquentes", final_h="Prêt à régler la cause ?",
               final_p="Choisissez un créneau en ligne, du lundi au samedi.", final_b="Réserver ma séance",
               studio="En studio", domicile="À domicile", where_h="En studio ou à domicile ?",
               where_p="Le même traitement, là où ça vous convient.", price="Tarif",
               from_studio="en studio, à partir de, + taxes", from_home="à domicile, à partir de, + taxes",
               avail="Voir les disponibilités", studios_h="Deux studios à Montréal",
               s1="3863, boul. Saint-Laurent, studio 201, H2W 1K4", s2="6666, rue Saint-Urbain, H2S 3H1",
               equip_b="Tout l’équipement sur place", equip="Table de traitement, espace d’entraînement et d’évaluation.",
               home_h="Je viens chez vous", home_where="À la maison ou au bureau.",
               home_ideal_b="Idéal si", home_ideal="vous manquez de temps, récupérez d’une blessure ou préférez rester chez vous.",
               home_ask="Demander une séance à domicile", read_also="À lire aussi", all_posts="Tous les articles",
               read="Lecture de", pain_h="Pour quelles situations ?", session_h="Comment se passe une séance",
               step="Étape", google="avis Google", lang_label="Langue"),
    "en": dict(services="Services", method="The method", blog="Blog", contact="Contact", book="Book",
               open_menu="Open menu", home="Home", note="Every service is offered in studio or at home.",
               d_massage="Pain, tension, recovery", d_posture="Posture and movement assessment",
               d_training="Calisthenics, weightlifting, strength", n_massage="Sports massage",
               n_posture="Posturology", n_training="Personal training",
               f_tag="Sports massage, posturology and training in Montreal.",
               f_res="Resources", faq="Common questions", final_h="Ready to fix the cause?",
               final_p="Pick a time online, Monday to Saturday.", final_b="Book my session",
               studio="In studio", domicile="At home", where_h="In studio or at home?",
               where_p="The same treatment, wherever suits you.", price="Price",
               from_studio="in studio, starting at, + tax", from_home="at home, starting at, + tax",
               avail="See availability", studios_h="Two Montreal studios",
               s1="3863 Saint-Laurent Blvd, Studio 201, H2W 1K4", s2="6666 Saint-Urbain Street, H2S 3H1",
               equip_b="Full equipment on site", equip="Treatment table, training and assessment space.",
               home_h="I come to you", home_where="At home or at the office.",
               home_ideal_b="Ideal if", home_ideal="you are short on time, recovering from an injury or prefer to stay home.",
               home_ask="Request an at-home session", read_also="Read next", all_posts="All articles",
               read="Reading time:", pain_h="Which situations?", session_h="How a session works",
               step="Step", google="Google review", lang_label="Language"),
}


def fig(spots):
    s = "".join(f'<circle class="halo" cx="{x}" cy="{y}" r="8"/><circle class="dot" cx="{x}" cy="{y}" r="3.2"/>' for x, y in spots)
    return f'<svg class="fig" viewBox="0 0 60 100" aria-hidden="true"><use href="#body"/>{s}</svg>'


def head(lang, key, title, desc, extra_ld):
    other = "en" if lang == "fr" else "fr"
    url = SITE + URL[key][lang]
    ld = json.dumps(extra_ld, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="fr-CA" href="{SITE + URL[key]['fr']}">
<link rel="alternate" hreflang="en-CA" href="{SITE + URL[key]['en']}">
<link rel="alternate" hreflang="x-default" href="{SITE + URL[key]['fr']}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="{'article' if key in ARTICLES else 'website'}">
<meta property="og:site_name" content="Functional Body Method">
<meta property="og:locale" content="{'fr_CA' if lang == 'fr' else 'en_CA'}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}/img/og-functional-body-method.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#090b18">
<link rel="icon" type="image/png" href="/logo-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Saira:wght@400;500;600&family=Figtree:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={ASSET_V}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
{SPRITE}
{header(lang, key)}
<main>
'''


def header(lang, key):
    t = T[lang]
    other = "en" if lang == "fr" else "fr"
    home = URL["home"][lang]
    lang_sw = (f'<div class="lang" aria-label="{t["lang_label"]}">'
               f'<a href="{URL[key]["fr"]}" hreflang="fr"{" aria-current=\"page\"" if lang == "fr" else ""}>FR</a>'
               f'<a href="{URL[key]["en"]}" hreflang="en"{" aria-current=\"page\"" if lang == "en" else ""}>EN</a></div>')
    items = [("massage", "i-hand"), ("posture", "i-scan"), ("training", "i-dumbbell")]
    menu = "".join(f'<a href="{URL[k][lang]}"{" aria-current=\"page\"" if k == key else ""}><svg class="ic"><use href="#{ic}"/></svg><span><b>{t["n_" + k]}</b><small>{t["d_" + k]}</small></span></a>' for k, ic in items)
    msub = "".join(f'<a class="sub" href="{URL[k][lang]}">{t["n_" + k]}</a>' for k, _ in items)
    blog_cur = ' aria-current="page"' if key == "blog" or key in ARTICLES else ""
    promo_cur = ' aria-current="page"' if key == "promo" else ""
    return f'''<header id="hdr">
 <div class="wrap nav">
  <a class="logo" href="{home}" aria-label="Functional Body Method"><img src="/logo-mark.png" alt="" width="38" height="34"><span><span class="b">Functional</span> Body <span class="b">Method</span></span></a>
  <nav class="links" aria-label="Menu">
   <div class="dd"><button type="button" aria-expanded="false" aria-controls="svcmenu">{t["services"]}</button>
    <div class="menu" id="svcmenu">{menu}<p class="mfoot"><svg class="ic"><use href="#i-home"/></svg>{t["note"]}</p></div>
   </div>
   <a href="{home}#methode">{t["method"]}</a>
   <a href="{URL["blog"][lang]}"{blog_cur}>{t["blog"]}</a>
   <a class="promo" href="{URL["promo"][lang]}"{promo_cur}>Promotion</a>
   <a href="{home}#infos">{t["contact"]}</a>
   {lang_sw}
  </nav>
  <a class="btn main" href="{BK}">{t["book"]}</a>
  <button class="burger" type="button" aria-label="{t["open_menu"]}" aria-expanded="false"><span></span><span></span><span></span></button>
 </div>
 <nav class="mnav" aria-label="Menu mobile">
  <details class="msvc"><summary>{t["services"]}</summary>{msub}</details>
  <a href="{home}#methode">{t["method"]}</a>
  <a href="{URL["blog"][lang]}">{t["blog"]}</a>
  <a class="promo" href="{URL["promo"][lang]}">Promotion</a>
  <a href="{home}#infos">{t["contact"]}</a>
  {lang_sw}
  <a class="btn main" href="{BK}">{t["book"]}</a>
 </nav>
</header>'''


def footer(lang):
    t = T[lang]
    home = URL["home"][lang]
    return f'''</main>
<section class="band final">
 <div class="wrap">
  <div><h2>{t["final_h"]}</h2><p>{t["final_p"]}</p></div>
  <a class="btn" href="{BK}">{t["final_b"]}</a>
 </div>
</section>
<footer>
 <div class="wrap fgrid">
  <div><div class="flogo"><img src="/logo-mark-white.png" alt=""><span>Functional Body Method®</span></div><p>{t["f_tag"]}</p></div>
  <div><b>{t["services"]}</b><a href="{URL["massage"][lang]}">{t["n_massage"]}</a><a href="{URL["posture"][lang]}">{t["n_posture"]}</a><a href="{URL["training"][lang]}">{t["n_training"]}</a></div>
  <div><b>{"Pour qui" if lang == "fr" else "Who it’s for"}</b><a href="{URL["backpain"][lang]}">{"Mal de dos" if lang == "fr" else "Back pain"}</a><a href="{URL["neckpain"][lang]}">{"Cou et épaules" if lang == "fr" else "Neck and shoulders"}</a><a href="{URL["headaches"][lang]}">{"Maux de tête" if lang == "fr" else "Headaches"}</a><a href="{URL["desk"][lang]}">{"Travail de bureau" if lang == "fr" else "Desk work"}</a><a href="{URL["runners"][lang]}">{"Coureurs" if lang == "fr" else "Runners"}</a><a href="{URL["dancers"][lang]}">{"Danseurs" if lang == "fr" else "Dancers"}</a><a href="{URL["corporate"][lang]}">{"Entreprises" if lang == "fr" else "Corporate"}</a><a href="{URL["alliances"][lang]}">{"Alliances" if lang == "fr" else "Partnerships"}</a></div>
  <div><b>{t["f_res"]}</b><a href="{URL["promo"][lang]}">{"Promotion du Nouvel An" if lang == "fr" else "New Year offer"}</a><a href="{URL["guide"][lang]}">{"Guide gratuit" if lang == "fr" else "Free guide"}</a><a href="{URL["blog"][lang]}">{t["blog"]}</a><a href="{home}#methode">{t["method"]}</a><a href="{home}#faq">{t["faq"]}</a></div>
  <div><b>{t["contact"]}</b><a href="tel:+15142337525">(514) 233-7525</a><a href="{WA}">WhatsApp</a><a href="https://www.instagram.com/functionalbodymethod">Instagram</a><a href="{URL["plateau"][lang]}">Plateau-Mont-Royal</a><a href="{URL["mileex"][lang]}">Mile-Ex</a><a href="{URL["downtown"][lang]}">{"Centre-ville" if lang == "fr" else "Downtown"}</a></div>
 </div>
</footer>
<script src="/assets/site.js?v={ASSET_V}" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- articles
POSTS = {
    "fr": [dict(key="recus", tag="Assurances", mins="4 min", img="/img/m-table.webp",
                title="Reçus de massothérapie et assurances : comment ça marche"),
           dict(key="neck", tag="Douleur au travail", mins="5 min", img="/img/m-mur.webp",
                title="Douleur au cou après une journée devant l’ordinateur : causes et solutions")],
    "en": [dict(key="recus", tag="Insurance", mins="4 min", img="/img/m-table.webp",
                title="Massage therapy receipts and insurance: how it works"),
           dict(key="neck", tag="Pain at work", mins="5 min", img="/img/m-mur.webp",
                title="Neck pain after a day at the computer: causes and fixes")],
}


def cards(lang, limit=None):
    out = ""
    for p in POSTS[lang][:limit]:
        out += (f'<a class="acard" href="{URL[p["key"]][lang]}"><div class="thumb"><img src="{p["img"]}" alt="" loading="lazy" width="1000" height="667"></div>'
                f'<div class="ab"><span class="tag">{p["tag"]}</span><h3>{p["title"]}</h3><span class="meta">{T[lang]["read"]} {p["mins"]}</span></div></a>')
    return out


# ---------------------------------------------------------------- services
# photos de séance (variété), par service
PHOTOS = {
    "massage": [("/img/m-hanche.webp", 1100, 733, "Mobilisation de la hanche", "Hip mobilisation"),
                ("/img/sm-hanche-sourire.webp", 1400, 933, "Mobilisation de la hanche en décubitus latéral", "Side-lying hip mobilisation"),
                ("/img/s-mollet.webp", 1400, 933, "Massage sportif du mollet", "Sports massage of the calf"),
                ("/img/sm-hanche.webp", 1400, 933, "Travail profond de la hanche", "Deep hip work"),
                ("/img/sm-etirement.webp", 1400, 933, "Étirement de la jambe sur la table", "Leg stretch on the table"),
                ("/img/s-epaule-v.webp", 933, 1400, "Mobilisation de l’épaule en décubitus latéral", "Side-lying shoulder mobilisation"),
                ("/img/sm-dos.webp", 1400, 933, "Massage du dos au studio X-Fit", "Back massage at the X-Fit studio"),
                ("/img/s-fente.webp", 1400, 933, "Travail profond des ischio-jambiers", "Deep work on the hamstrings")],
    "posture": [("/img/s-genou-flex.webp", 1400, 933, "Évaluation de la flexion du genou", "Knee flexion assessment"),
                ("/img/s-visage.webp", 933, 1400, "Andrés pendant un traitement", "Andrés during a treatment"),
                ("/img/s-traction.webp", 1400, 933, "Traction de l’épaule sur la table", "Shoulder traction on the table")],
    "training": [("/img/t-traineau.webp", 1400, 933, "Poussée de traîneau avec correction de posture", "Sled push with posture coaching"),
                 ("/img/t-banc.webp", 1400, 933, "Développé aux haltères sur banc incliné", "Incline dumbbell press"),
                 ("/img/t-poulie.webp", 1400, 933, "Exercice à la poulie dans la bonne humeur", "Cable exercise, all smiles"),
                 ("/img/t-demo.webp", 1400, 933, "Andrés démontre un mouvement à la poulie", "Andrés demonstrates a cable movement")],
}


def strip(lang, key):
    ph = PHOTOS.get(key)
    if not ph:
        return ""
    imgs = "".join(f'<img src="{src}" width="{w}" height="{h}" loading="lazy" alt="{fr if lang == "fr" else en}">'
                   for src, w, h, fr, en in ph)
    prev, nxt = ("Photo précédente", "Photo suivante") if lang == "fr" else ("Previous photo", "Next photo")
    arrow = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
    return (f'\n<section class="band pstrip"><div class="wrap"><div class="carousel">'
            f'<div class="ctrack" tabindex="0">{imgs}</div>'
            f'<div class="cnav"><button type="button" class="cbtn" data-dir="-1" aria-label="{prev}">{arrow("M15 5l-7 7 7 7")}</button>'
            f'<button type="button" class="cbtn" data-dir="1" aria-label="{nxt}">{arrow("M9 5l7 7-7 7")}</button></div>'
            f'</div></div></section>')


# ---------------------------------------------------------------- Setmore : durées et liens directs
SM_STAFF = "5fbf9d15-8b77-48ee-878e-b87bf0342685"
def smlink(pid):
    return f"https://andresromeromtl.setmore.com/book?step=time-slot&products={pid}&type=service&staff={SM_STAFF}&staffSelected=true"
OPTS = {
    "massage": {"studio": [[30, 75, smlink("9f33d481-5aa7-464c-b193-2851ae66b0db")], [60, 120, smlink("ae071813-7721-48e3-a676-77eee9c08a48")], [90, 150, smlink("a1599880-67da-4d90-90f0-d0def1c4abc1")]],
                "home": [[60, 150, smlink("37ae0ed8-fe8b-4c0f-873b-02f02517d172")]], "def": 1},
    "posture": {"studio": [[90, 120, smlink("4cdeb222-bbb6-4423-9992-c5dd377d7a13")]],
                "home": [[90, 120, smlink("4cdeb222-bbb6-4423-9992-c5dd377d7a13")]], "def": 0},
    "training": {"studio": [[60, 75, smlink("798ca9e8-7fd1-4ecd-b51b-6ad927df31b7")], [90, 110, smlink("2c61b5b8-a797-4b4c-9e92-3fffa6523c3c")]],
                 "home": [[60, 85, smlink("d28c595f-c280-44ab-9c7c-dbdc0e403127")]], "def": 0},
}


def posture_section(lang):
    import re
    src = open(os.path.join(os.path.dirname(__file__), "posture3d_section.html")).read()
    src = re.sub(r'<span lang="fr">(.*?)</span><span lang="en">(.*?)</span>', lambda m: m.group(1) if lang == "fr" else m.group(2), src)
    lab = "Réserver une évaluation" if lang == "fr" else "Book an assessment"
    src = re.sub(r'<div class="pcta"><a href="[^"]*">[^<]*</a>', f'<div class="pcta"><a href="{esc(OPTS["posture"]["studio"][0][2])}">{lab}</a>', src)
    return src + f'\n<script type="module" src="/assets/posture3d.js?v=20261220b"></script>\n'


GOOGLE_REVIEWS = "https://share.google/nDDtc9L9DSdjVKrZt"
REVIEW_POOL = {
    "benoit": ("“His deep tissue work keeps my legs fresh, aligned, and injury-free. He pinpoints tight spots instantly.”", "Benoît G.", "Course à pied", "Running"),
    "luis": ("« Je n’ai plus cette douleur lancinante en tapant au clavier ou en faisant un revers au tennis. »", "Luis L.", "Coude et épaule", "Elbow and shoulder"),
    "sam": ("“I could feel the difference even after the first visit. […] He truly cared about my long-term success.”", "Sam A.", "Épaule gelée", "Frozen shoulder"),
    "hyrox": ("« Ses compétences en massage thérapeutique combinées à son expertise en coaching sportif font vraiment toute la différence. »", "Avis Google", "Préparation Hyrox", "Hyrox preparation"),
    "aida": ("“Our private strength training sessions have helped me build muscle, lose fat, and stay consistent.”", "Aida N.", "Entraînement privé", "Private training"),
}
REVIEW_PICKS = {"massage": ["benoit", "luis", "sam"], "posture": ["sam", "luis", "benoit"], "training": ["aida", "hyrox", "benoit"]}


def reviews(lang, key, d):
    fr = lang == "fr"
    cards_ = ""
    for k in REVIEW_PICKS[key]:
        txt, who, tfr, ten = REVIEW_POOL[k]
        cards_ += (f'<figure class="rcard"><div class="stars" aria-label="5/5">★★★★★</div><p class="rtag">{tfr if fr else ten}</p>'
                   f'<blockquote>{txt}</blockquote><figcaption>{who}</figcaption></figure>')
    h2 = "Ce qu’en disent les clients" if fr else "What clients say"
    score = "25 avis Google" if fr else "25 Google reviews"
    more = "Lire tous les avis" if fr else "Read all reviews"
    return (f'<section class="band revs"><div class="wrap"><div class="head"><h2>{h2}</h2>'
            f'<a class="rscore" href="{GOOGLE_REVIEWS}"><strong>5,0</strong><span class="stars" aria-hidden="true">★★★★★</span><span>{score}</span></a></div>'
            f'<div class="rcards" data-swipe>{cards_}</div>'
            f'<a class="more2" href="{GOOGLE_REVIEWS}">{more}</a></div></section>')


def posture_hero(lang, price, badge):
    fr = lang == "fr"
    L = (lambda a, b: a if fr else b)
    return (f'<figure class="hfig hanim"><div class="pview" data-posture3d>'
            f'<canvas aria-label="{L("Animation 3D : posture avant et après correction", "3D animation: posture before and after correction")}"></canvas>'
            f'<div class="v-off"><img src="/img/evaluer.webp" width="1000" height="667" alt="{L("Évaluation posturale contre le mur", "Postural assessment against the wall")}"></div></div>'
            f'<figcaption class="badge"><b>{price}</b>{badge}</figcaption>'
            f'<div class="pctl"><span>{L("Avant", "Before")}</span><input class="pslider" type="range" min="0" max="100" value="0" aria-label="{L("Avant ou après la correction", "Before or after correction")}"><span>{L("Après", "After")}</span>'
            f'<button type="button" class="pplay" aria-pressed="true" aria-label="{L("Lecture automatique", "Autoplay")}"><svg class="ic-play" viewBox="0 0 16 16"><path d="M4 2l10 6-10 6z"/></svg><svg class="ic-pause" viewBox="0 0 16 16"><path d="M3 2h4v12H3zM9 2h4v12H9z"/></svg></button></div>'
            f'</figure><script type="module" src="/assets/posture3d.js?v=20261221a"></script>')


def service(lang, key, d):
    t = T[lang]
    crumbs_ld = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["home"], "item": SITE + URL["home"][lang]},
        {"@type": "ListItem", "position": 2, "name": d["name"], "item": SITE + URL[key][lang]}]}
    svc_ld = {"@type": "Service", "name": d["name"], "serviceType": d["name"], "description": d["desc"],
              "provider": {"@id": SITE + "/#business"}, "areaServed": ["Montréal", "Laval", "Blainville"],
              "offers": [{"@type": "Offer", "name": t["studio"], "price": d["p_studio"], "priceCurrency": "CAD"},
                         {"@type": "Offer", "name": t["domicile"], "price": d["p_home"], "priceCurrency": "CAD"}]}
    faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}
    ld = {"@context": "https://schema.org", "@graph": [svc_ld, crumbs_ld, faq_ld]}
    h = head(lang, key, d["title"], d["desc"], ld)
    ps, ph = d["p_studio"], d["p_home"]
    dollars = (lambda v: f"{v} $") if lang == "fr" else (lambda v: f"${v}")
    facts = "".join(f"<span>{f}</span>" for f in d["facts"])
    tiles = ""
    for tile in d["tiles"]:
        visual = fig(tile["spots"]) if "spots" in tile else f'<svg class="ic" aria-hidden="true"><use href="#{tile["icon"]}"/></svg>'
        tiles += f'<div class="tile">{visual}<div><h3>{tile["h"]}</h3><p>{tile["p"]}</p></div></div>'
    steps = "".join(f'<li><span class="n">{t["step"]} {i}</span><h3>{h_}</h3><p>{p_}</p></li>' for i, (h_, p_) in enumerate(d["steps"], 1))
    perks = "".join(f'<li><svg class="ic"><use href="#{ic}"/></svg>{txt}</li>' for ic, txt in d["perks"])
    faqs = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in d["faq"])
    q = d["quote"]
    revs = reviews(lang, key, d)
    if key == "posture":
        visual = posture_hero(lang, dollars(ps), d["badge"])
    else:
        visual = f'<figure class="hfig"><img src="{d["img"]}" width="1000" height="1000" alt="{esc(d["alt"])}" fetchpriority="high"><figcaption class="badge"><b>{dollars(ps)}</b>{d["badge"]}</figcaption></figure>'
    body = f'''<section class="sband">
 <div class="wrap">
 <nav class="crumbs" aria-label="Fil d’Ariane"><a href="{URL["home"][lang]}">{t["home"]}</a> › {t["services"]} › {d["name"]}</nav>
 <div class="shero">
  <div>
   <div class="kicker">{d["kicker"]}</div>
   <h1>{d["h1"]}</h1>
   <p class="lede">{d["lede"]}</p>
   <div class="facts">{facts}</div>
   <div class="cta"><a class="btn main" href="{d["book"]}">{d["cta"]}</a><a class="btn ghost" href="#lieu">{t["price"]}</a></div>
  </div>
  {visual}
 </div>
 </div>
</section>{strip(lang, key)}
{revs}
<section class="band wallband">
 <div class="wrap">
  <div class="head"><h2>{d.get("tiles_h", t["pain_h"])}</h2><p class="lede">{d["tiles_p"]}</p></div>
  <div class="tiles{' objs' if 'icon' in d['tiles'][0] else ''}" data-swipe>{tiles}</div>
 </div>
</section>
<section class="band">
 <div class="wrap">
  <div class="head"><h2>{t["session_h"]}</h2></div>
  <ol class="sess">{steps}</ol>
 </div>
</section>
<section class="band wallband" id="lieu">
 <div class="wrap">
  <div class="head"><h2>{t["where_h"]}</h2><p class="lede">{t["where_p"]}</p></div>
  <div class="seg" role="tablist" aria-label="{t["where_h"]}">
   <button type="button" role="tab" id="t-studio" aria-selected="true" aria-controls="p-studio" data-price="{dollars(ps)}" data-note="{t["from_studio"]}"><svg class="ic"><use href="#i-hand"/></svg>{t["studio"]}</button>
   <button type="button" role="tab" id="t-home" aria-selected="false" aria-controls="p-home" data-price="{dollars(ph)}" data-note="{t["from_home"]}"><svg class="ic"><use href="#i-home"/></svg>{t["domicile"]}</button>
  </div>
  <div class="panel">
   <div class="pbox" data-opts="{esc(json.dumps(OPTS[key]))}">
    <div class="kicker" style="color:var(--blue2)">{t["price"]}</div>
    <div class="big" id="pbig">{dollars(ps)}</div>
    <p id="pnote">{t["from_studio"]}</p>
    <ul>{perks}</ul>
    <div class="pdur" role="group" aria-label="{"Durée" if lang == "fr" else "Length"}"></div>
    <a class="btn main pbook" href="{d["book"]}">{t["avail"]}</a>
   </div>
   <div class="where" id="p-studio" role="tabpanel" aria-labelledby="t-studio">
    <h3>{t["studios_h"]}</h3>
    <div><b>X-Fit Saint-Laurent</b><span>{t["s1"]}</span></div>
    <div><b>Studio Saint-Urbain</b><span>{t["s2"]}</span></div>
    <div><b>{t["equip_b"]}</b><span>{t["equip"]}</span></div>
   </div>
   <div class="where" id="p-home" role="tabpanel" aria-labelledby="t-home" hidden>
    <h3>{t["home_h"]}</h3>
    <div><b>Montréal, Laval, Blainville</b><span>{t["home_where"]}</span></div>
    <div><b>{t["home_ideal_b"]}</b><span>{t["home_ideal"]}</span></div>
    <div><b>{t["price"]}</b><span>{d["home_price_line"]}</span></div>
    <a class="btn ghost" href="{WA}">{t["home_ask"]}</a>
   </div>
  </div>
 </div>
</section>
<section class="band" id="faq-s">
 <div class="wrap faqw">
  <h2>{t["faq"]}</h2>
  <div>{faqs}</div>
 </div>
</section>
<section class="band wallband">
 <div class="wrap">
  <div class="head"><h2>{t["read_also"]}</h2><a class="btn ghost" href="{URL["blog"][lang]}">{t["all_posts"]}</a></div>
  <div class="acards" data-swipe>{cards(lang, 3)}</div>
 </div>
</section>
'''
    return h + body + footer(lang)


SERVICES = {
    "massage": {
        "fr": dict(name="Massothérapie sportive", title="Massothérapie sportive à Montréal | Functional Body Method",
                   desc="Massothérapie sportive à Montréal avec Andrés Romero : douleur, tensions et récupération. En studio : 75 $ (30 min), 120 $ (60 min) ou 150 $ (90 min). 150 $ à domicile. Reçus RMPQ.",
                   kicker="Massothérapie sportive à Montréal", h1="Moins de douleur. Plus d’amplitude.",
                   lede="On trouve la cause, puis on la traite en profondeur.",
                   facts=["Reçus RMPQ", "Studio ou domicile", "5,0 ★ Google"],
                   cta="Réserver une séance", book=BK, img="/img/sm-ischios.webp", badge="dès, + taxes",
                   alt="Andrés Romero étire les ischio-jambiers d’un client pendant un massage sportif",
                   tiles_p="Les situations que je traite le plus souvent.",
                   tiles=[dict(spots=[(30, 21)], h="Nuque et épaules", p="Tensions liées au travail assis et au stress."),
                          dict(spots=[(30, 42)], h="Dos et lombaires", p="Raideur au lever, douleur après l’effort."),
                          dict(spots=[(23, 84), (37, 84)], h="Jambes de coureur", p="Récupération, volume élevé, prévention.")],
                   steps=[("On cherche la cause", "Questions sur votre douleur, puis observation de la posture et du mouvement."),
                          ("On traite en profondeur", "Thérapie manuelle ciblée : tissus profonds, fascias, massage sportif."),
                          ("Vous repartez avec un plan", "Des conseils et exercices simples pour que le résultat tienne.")],
                   perks=[("i-receipt", "Reçus RMPQ pour vos assurances"), ("i-scan", "La première séance commence par une évaluation")],
                   p_studio=75, p_home=150, home_price_line="150 $ + taxes à domicile. Écrivez-moi pour confirmer l’adresse et le créneau.",
                   quote=dict(text="“His deep tissue work keeps my legs fresh, aligned, and injury-free. He pinpoints tight spots instantly.”", who="Benoît G., coureur"),
                   faq=[("Est-ce remboursé par mes assurances ?", "Je remets des reçus RMPQ. La plupart des assurances collectives couvrent la massothérapie ; vérifiez votre montant annuel auprès de votre assureur."),
                        ("Quelle différence avec un massage de détente ?", "L’objectif n’est pas seulement de relaxer : on cherche la cause de la douleur, on cible les tissus concernés et vous repartez avec des conseils."),
                        ("Faut-il être sportif ?", "Non. Je vois autant de personnes qui travaillent assises toute la journée que de coureurs ou d’athlètes."),
                        ("Combien de séances faut-il ?", "Ça dépend de la situation. On fait le point à la fin de la première séance et je vous propose un plan.")]),
        "en": dict(name="Sports massage", title="Sports Massage in Montreal | Functional Body Method",
                   desc="Sports massage in Montreal with Andrés Romero: pain, tension and recovery. In studio: $75 (30 min), $120 (60 min) or $150 (90 min). $150 at home. RMPQ insurance receipts.",
                   kicker="Sports massage in Montreal", h1="Less pain. More range.",
                   lede="We find the cause, then treat it in depth.",
                   facts=["RMPQ receipts", "Studio or home", "5.0 ★ Google"],
                   cta="Book a session", book=BK, img="/img/sm-ischios.webp", badge="from, + tax",
                   alt="Andrés Romero stretches a client’s hamstrings during a sports massage",
                   tiles_p="The situations I treat most often.",
                   tiles=[dict(spots=[(30, 21)], h="Neck and shoulders", p="Tension from desk work and stress."),
                          dict(spots=[(30, 42)], h="Back and lower back", p="Morning stiffness, pain after effort."),
                          dict(spots=[(23, 84), (37, 84)], h="Runner’s legs", p="Recovery, high volume, prevention.")],
                   steps=[("We look for the cause", "Questions about your pain, then a look at posture and movement."),
                          ("We treat in depth", "Targeted manual therapy: deep tissue, fascia, sports massage."),
                          ("You leave with a plan", "Simple advice and exercises so the result lasts.")],
                   perks=[("i-receipt", "RMPQ receipts for your insurance"), ("i-scan", "The first session starts with an assessment")],
                   p_studio=75, p_home=150, home_price_line="$150 + tax at home. Message me to confirm the address and time.",
                   quote=dict(text="“His deep tissue work keeps my legs fresh, aligned, and injury-free. He pinpoints tight spots instantly.”", who="Benoît G., runner"),
                   faq=[("Is it covered by my insurance?", "I provide RMPQ receipts. Most group insurance plans cover massage therapy; check your yearly amount with your insurer."),
                        ("How is it different from a relaxation massage?", "The goal is not only to relax: we look for the cause of the pain, target the tissue involved and you leave with advice."),
                        ("Do I need to be athletic?", "No. I see as many people who sit all day as runners and athletes."),
                        ("How many sessions will I need?", "It depends on the situation. We review at the end of the first session and I suggest a plan.")]),
    },
    "posture": {
        "fr": dict(name="Posturologie", title="Posturologie et évaluation posturale à Montréal | Functional Body Method",
                   desc="Posturologie à Montréal : évaluation de la posture et du mouvement pour trouver la cause de la douleur. Séance de 90 min, 120 $ en studio ou à domicile.",
                   kicker="Posturologie à Montréal", h1="Réglez la douleur à la source.",
                   lede="On lit votre posture, on trouve ce qui compense, on corrige.",
                   facts=["Évaluation complète", "Exercices ciblés", "5,0 ★ Google"],
                   cta="Réserver une évaluation", book=BK, img="/img/evaluer.webp", badge="studio ou domicile, + taxes",
                   alt="Évaluation posturale contre le mur avec Andrés Romero",
                   tiles_p="Quand la douleur revient toujours au même endroit.",
                   tiles=[dict(spots=[(30, 16)], h="Tête en avant", p="Nuque tendue, maux de tête de fin de journée."),
                          dict(spots=[(30, 42)], h="Dos qui compense", p="Raideur, épaules arrondies, bassin bloqué."),
                          dict(spots=[(24, 58), (37, 77)], h="Hanches et genoux", p="Douleur au squat, à la course ou dans les escaliers.")],
                   steps=[("Observation", "Votre posture debout, vos appuis et l’alignement du corps."),
                          ("Tests de mouvement", "Quelques mouvements simples pour voir où ça bloque et ce qui compense."),
                          ("Plan de correction", "Thérapie manuelle sur les zones en cause et exercices pour corriger durablement.")],
                   perks=[("i-scan", "Évaluation de la posture et du mouvement"), ("i-plan", "Un plan clair à la fin de la séance")],
                   p_studio=120, p_home=120, home_price_line="Le même tarif qu’en studio : 120 $ + taxes. Écrivez-moi pour confirmer l’adresse et le créneau.",
                   quote=dict(text="« Nous commençons par 30 minutes d’entraînement fonctionnel pour voir comment mon corps bouge et où se situe le problème. »", who="Luis L."),
                   faq=[("C’est quoi, la posturologie ?", "C’est l’étude de la façon dont votre corps se tient et bouge. On cherche les compensations qui créent la douleur, plutôt que de traiter seulement l’endroit qui fait mal."),
                        ("Que dois-je porter ?", "Des vêtements confortables qui permettent de bouger librement."),
                        ("Est-ce couvert par les assurances ?", "Je remets des reçus RMPQ pour la massothérapie. Vérifiez avec votre assureur ce que couvre votre contrat."),
                        ("Combien coûte une évaluation à domicile ?", "Le même prix qu’en studio : 120 $ + taxes.")]),
        "en": dict(name="Posturology", title="Posturology and Posture Assessment in Montreal | Functional Body Method",
                   desc="Posturology in Montreal: posture and movement assessment to find the cause of pain. 90-min session, $120 in studio or at home.",
                   kicker="Posturology in Montreal", h1="Fix pain at the source.",
                   lede="We read your posture, find what compensates, and correct it.",
                   facts=["Full assessment", "Targeted exercises", "5.0 ★ Google"],
                   cta="Book an assessment", book=BK, img="/img/evaluer.webp", badge="studio or home, + tax",
                   alt="Posture assessment against the wall with Andrés Romero",
                   tiles_p="When pain keeps coming back to the same place.",
                   tiles=[dict(spots=[(30, 16)], h="Forward head", p="Tight neck, end-of-day headaches."),
                          dict(spots=[(30, 42)], h="Compensating back", p="Stiffness, rounded shoulders, locked pelvis."),
                          dict(spots=[(24, 58), (37, 77)], h="Hips and knees", p="Pain when squatting, running or on stairs.")],
                   steps=[("Observation", "Your standing posture, footing and body alignment."),
                          ("Movement tests", "A few simple movements to see where it locks and what compensates."),
                          ("Correction plan", "Manual therapy on the areas involved and exercises for a lasting fix.")],
                   perks=[("i-scan", "Posture and movement assessment"), ("i-plan", "A clear plan at the end of the session")],
                   p_studio=120, p_home=120, home_price_line="Same price as in studio: $120 + tax. Message me to confirm the address and time.",
                   quote=dict(text="“I could feel the difference even after the first visit. […] What I loved most was that it wasn’t just about short-term relief.”", who="Sam A."),
                   faq=[("What is posturology?", "It is the study of how your body stands and moves. We look for the compensations that create pain, rather than only treating the spot that hurts."),
                        ("What should I wear?", "Comfortable clothes you can move freely in."),
                        ("Is it covered by insurance?", "I provide RMPQ receipts for massage therapy. Check with your insurer what your plan covers."),
                        ("How much is an at-home assessment?", "The same price as in studio: $120 + tax.")]),
    },
    "training": {
        "fr": dict(name="Entraînement personnel", title="Entraînement personnel à Montréal | Functional Body Method",
                   desc="Entraînement personnel à Montréal : callisthénie, haltérophilie et force fonctionnelle. En studio : 75 $ (60 min) ou 110 $ (90 min). 85 $ à domicile.",
                   kicker="Entraînement personnel à Montréal", h1="Plus fort, sans vous blesser.",
                   lede="Un programme sur mesure : callisthénie, haltérophilie et force fonctionnelle.",
                   facts=["Tous niveaux", "Studio ou domicile", "5,0 ★ Google"],
                   cta="Réserver un entraînement", book=BKP, img="/img/performance.webp", badge="dès, + taxes",
                   alt="Andrés corrige la position d’un soulevé de terre",
                   tiles_h="Pour quels objectifs ?", tiles_p="Du premier push-up à la préparation d’une compétition.",
                   tiles=[dict(icon="i-dumbbell", h="Gagner en force", p="Construire du muscle et de la puissance, en sécurité."),
                          dict(icon="i-target", h="Préparer un défi", p="Hyrox, test physique, course : un plan vers la date."),
                          dict(icon="i-heal", h="Revenir après une blessure", p="Un programme adapté à vos contraintes physiques.")],
                   steps=[("Évaluation du mouvement", "On regarde comment vous bougez et ce que vous voulez atteindre."),
                          ("Programme sur mesure", "Callisthénie, haltérophilie, mobilité : selon vos objectifs."),
                          ("Progression à chaque séance", "On ajuste le programme au fur et à mesure de vos progrès.")],
                   perks=[("i-plan", "Programme ajusté à chaque séance"), ("i-run", "Programmation à distance possible")],
                   p_studio=75, p_home=85, home_price_line="85 $ + taxes à domicile. Écrivez-moi pour confirmer l’adresse et le créneau.",
                   quote=dict(text="« Ses compétences en massage thérapeutique combinées à son expertise en coaching sportif font vraiment toute la différence. »", who="Préparation au Hyrox"),
                   faq=[("Faut-il être en forme pour commencer ?", "Non. On part de votre niveau actuel, que vous débutiez ou que vous prépariez une compétition."),
                        ("Peut-on combiner entraînement et massothérapie ?", "Oui, c’est la force de la méthode : on traite ce qui bloque, puis on renforce."),
                        ("Faites-vous de la programmation à distance ?", "Oui, un coaching numérique est possible, où que vous soyez."),
                        ("Combien coûte une séance à domicile ?", "85 $ + taxes, contre 75 $ + taxes en studio.")]),
        "en": dict(name="Personal training", title="Personal Training in Montreal | Functional Body Method",
                   desc="Personal training in Montreal: calisthenics, Olympic weightlifting and functional strength. In studio: $75 (60 min) or $110 (90 min). $85 at home.",
                   kicker="Personal training in Montreal", h1="Stronger, without injury.",
                   lede="A custom plan: calisthenics, weightlifting and functional strength.",
                   facts=["All levels", "Studio or home", "5.0 ★ Google"],
                   cta="Book a training", book=BKP, img="/img/performance.webp", badge="from, + tax",
                   alt="Andrés correcting a deadlift position",
                   tiles_h="Which goals?", tiles_p="From your first push-up to competition prep.",
                   tiles=[dict(icon="i-dumbbell", h="Build strength", p="Muscle and power, built safely."),
                          dict(icon="i-target", h="Train for a challenge", p="Hyrox, a fitness test, a race: a plan toward the date."),
                          dict(icon="i-heal", h="Come back from injury", p="A program adapted to your physical limits.")],
                   steps=[("Movement assessment", "We look at how you move and what you want to achieve."),
                          ("Custom program", "Calisthenics, weightlifting, mobility: based on your goals."),
                          ("Progress every session", "We adjust the program as you improve.")],
                   perks=[("i-plan", "Program adjusted every session"), ("i-run", "Remote programming available")],
                   p_studio=75, p_home=85, home_price_line="$85 + tax at home. Message me to confirm the address and time.",
                   quote=dict(text="“Our private strength training sessions have helped me build muscle, lose fat, and stay consistent.”", who="Aida N."),
                   faq=[("Do I need to be fit to start?", "No. We start from where you are, whether you are a beginner or preparing for a competition."),
                        ("Can I combine training and massage therapy?", "Yes, that is the strength of the method: we treat what is blocking, then build strength."),
                        ("Do you offer remote programming?", "Yes, digital coaching is available wherever you are."),
                        ("How much is an at-home session?", "$85 + tax, versus $75 + tax in studio.")]),
    },
}


# ---------------------------------------------------------------- blog
def blog_index(lang):
    t = T[lang]
    fr = lang == "fr"
    title = "Blog : conseils douleur, posture et récupération | Functional Body Method" if fr else "Blog: pain, posture and recovery advice | Functional Body Method"
    desc = ("Des réponses claires sur la douleur au travail, la posture et la récupération sportive, par Andrés Romero, Montréal."
            if fr else "Clear answers on desk pain, posture and sports recovery, by Andrés Romero, Montreal.")
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Functional Body Method Blog", "url": SITE + URL["blog"][lang],
          "publisher": {"@id": SITE + "/#business"}}
    h = head(lang, "blog", title, desc, ld).replace("<body>", '<body class="live">', 1)
    body = f'''<div class="wrap">
</div><div class="livebg" aria-hidden="true"><i></i><i></i><i></i><b></b><b></b></div><section class="lhero"><div class="wrap">
 <nav class="crumbs" aria-label="Fil d’Ariane"><a href="{URL["home"][lang]}">{t["home"]}</a> › Blog</nav>
 <div class="ahead">
  <div class="kicker">Blog</div>
  <h1>{"Comprendre votre douleur pour mieux la régler" if fr else "Understand your pain to fix it for good"}</h1>
  <p class="lede">{"Des réponses claires aux questions que mes clients me posent le plus souvent." if fr else "Clear answers to the questions my clients ask most often."}</p>
 </div>
</div></section><div class="wrap">
 <div class="acards glass" style="padding:clamp(8px,2vw,24px) 0 clamp(64px,8vw,120px)">{cards(lang)}</div>
</div>
'''
    return h + body + footer(lang)


ARTICLE = {
    "fr": dict(
        title="Douleur au cou après une journée devant l’ordinateur : causes et solutions",
        seo="Douleur au cou et ordinateur : causes et solutions | Functional Body Method",
        desc="Pourquoi le cou fait mal après une journée d’écran, trois réglages du poste et quatre exercices de 2 minutes. Par Andrés Romero, Montréal.",
        tag="Douleur au travail", crumb="Douleur au cou et ordinateur", mins="5 min",
        img="/img/m-mur.webp", w=1000, h=667, alt="Évaluation posturale contre le mur", role="thérapeute manuel et coach de performance",
        toc_h="Dans cet article", toc=["Pourquoi le cou fait mal", "Trois réglages du poste", "Quatre exercices de 2 minutes", "Quand consulter"],
        aside=("Massothérapie sportive", "La douleur revient toujours ?", "Une séance commence par trouver la cause, puis on la traite. Reçus RMPQ.", "Réserver une séance"),
        author="Thérapeute manuel clinique et coach de performance à Montréal. Il traite surtout des professionnels qui passent leurs journées devant un écran et des sportifs d’endurance.",
        body='''<div class="tldr"><b>En bref</b>La douleur au cou des journées d’écran vient surtout d’une tête qui avance et d’un haut du dos qui s’arrondit, pendant des heures. Régler la hauteur de l’écran, bouger souvent et renforcer le haut du dos règle une bonne partie du problème.</div>
<h2 id="a1">Pourquoi le cou fait mal</h2>
<p>Devant un écran, la tête a tendance à glisser vers l’avant. Plus elle avance, plus les muscles de la nuque et du haut des épaules doivent travailler pour la retenir. Sur une heure, ce n’est rien. Sur huit heures par jour, cinq jours par semaine, ces muscles finissent tendus et douloureux.</p>
<p>Le haut du dos s’arrondit en même temps et devient raide. Le cou compense alors en faisant le travail que le dos ne fait plus. C’est pour ça que masser seulement la nuque soulage, mais que la douleur revient souvent : la cause est aussi plus bas.</p>
<h2 id="a2">Trois réglages du poste qui changent tout</h2>
<ul><li><b>Le haut de l’écran à hauteur des yeux.</b> Sur un portable, un support et un clavier séparé font une grande différence.</li>
<li><b>L’écran à une longueur de bras.</b> Trop près, on avance la tête pour lire.</li>
<li><b>Les coudes près du corps</b>, avant-bras appuyés : les épaules n’ont plus à soutenir les bras.</li></ul>
<h2 id="a3">Quatre exercices de 2 minutes</h2>
<p>À faire une ou deux fois par jour, sans douleur. Si un mouvement fait mal, arrêtez-le.</p>
<h3>1. Rentrer le menton</h3><p>Assis droit, reculez doucement la tête comme pour faire un double menton, sans pencher la tête. Tenez 5 secondes, 10 fois.</p>
<h3>2. Serrer les omoplates</h3><p>Rapprochez les omoplates vers l’arrière et vers le bas, tenez 5 secondes, 10 fois.</p>
<h3>3. Ouvrir le haut du dos</h3><p>Mains derrière la tête, penchez-vous doucement vers l’arrière au-dessus du dossier de la chaise. 8 répétitions lentes.</p>
<h3>4. Bouger toutes les 30 à 45 minutes</h3><p>Se lever, marcher jusqu’à la cuisine, rouler les épaules. La meilleure posture, c’est la suivante.</p>
<h2 id="a4">Quand consulter</h2>
<div class="warn">Consultez un médecin rapidement si la douleur s’accompagne d’engourdissements ou de picotements dans les bras, d’une perte de force, de maux de tête intenses, de fièvre, ou si elle suit une chute ou un accident.</div>
<p style="margin-top:20px">Si la douleur revient malgré ces réglages, une évaluation permet de voir ce qui compense chez vous en particulier. On traite ensuite les tissus tendus et on renforce ce qui manque, pour que le résultat tienne.</p>'''),
    "en": dict(
        title="Neck pain after a day at the computer: causes and fixes",
        seo="Neck Pain from Computer Work: Causes and Fixes | Functional Body Method",
        desc="Why your neck hurts after a day at the screen, three desk adjustments and four 2-minute exercises. By Andrés Romero, Montreal.",
        tag="Pain at work", crumb="Neck pain and computer work", mins="5 min",
        img="/img/m-mur.webp", w=1000, h=667, alt="Posture assessment against the wall", role="manual therapist and performance coach",
        toc_h="In this article", toc=["Why the neck hurts", "Three desk adjustments", "Four 2-minute exercises", "When to see a doctor"],
        aside=("Sports massage", "Does the pain keep coming back?", "A session starts by finding the cause, then we treat it. RMPQ receipts.", "Book a session"),
        author="Clinical manual therapist and performance coach in Montreal. He mostly treats professionals who spend their days at a screen and endurance athletes.",
        body='''<div class="tldr"><b>In short</b>Neck pain from screen days mostly comes from a head that drifts forward and an upper back that rounds, for hours. Raising the screen, moving often and strengthening the upper back solves a large part of the problem.</div>
<h2 id="a1">Why the neck hurts</h2>
<p>At a screen, the head tends to drift forward. The further it goes, the harder the muscles of the neck and upper shoulders work to hold it. For an hour, that is nothing. Eight hours a day, five days a week, those muscles end up tight and sore.</p>
<p>At the same time the upper back rounds and stiffens. The neck then compensates by doing the work the back no longer does. That is why massaging only the neck brings relief, but the pain often comes back: the cause is lower down too.</p>
<h2 id="a2">Three desk adjustments that change everything</h2>
<ul><li><b>Top of the screen at eye level.</b> On a laptop, a stand and a separate keyboard make a big difference.</li>
<li><b>Screen at arm’s length.</b> Too close and you push your head forward to read.</li>
<li><b>Elbows close to the body</b>, forearms supported: your shoulders no longer hold up your arms.</li></ul>
<h2 id="a3">Four 2-minute exercises</h2>
<p>Do them once or twice a day, pain-free. If a movement hurts, stop it.</p>
<h3>1. Chin tucks</h3><p>Sitting tall, gently draw your head back as if making a double chin, without tilting it. Hold 5 seconds, 10 times.</p>
<h3>2. Shoulder blade squeezes</h3><p>Draw your shoulder blades back and down, hold 5 seconds, 10 times.</p>
<h3>3. Open the upper back</h3><p>Hands behind your head, gently lean back over the top of your chair. 8 slow reps.</p>
<h3>4. Move every 30 to 45 minutes</h3><p>Stand up, walk to the kitchen, roll your shoulders. The best posture is the next one.</p>
<h2 id="a4">When to see a doctor</h2>
<div class="warn">See a doctor promptly if the pain comes with numbness or tingling in the arms, loss of strength, severe headaches, fever, or if it follows a fall or an accident.</div>
<p style="margin-top:20px">If the pain keeps coming back despite these changes, an assessment shows what is compensating in your body specifically. We then treat the tight tissue and strengthen what is missing, so the result lasts.</p>'''),
}


RECUS = {
    "fr": dict(
        title="Reçus de massothérapie et assurances : comment ça marche",
        seo="Reçus de massothérapie et assurances au Québec | Functional Body Method",
        desc="Ce que rembourse votre assurance, ce que doit contenir un reçu de massothérapie, s’il faut une prescription et comment réclamer. Par Andrés Romero, Montréal.",
        tag="Assurances", crumb="Reçus de massothérapie et assurances", role="thérapeute manuel et coach de performance", mins="4 min",
        img="/img/m-table.webp", w=1600, h=1067, alt="Séance de massothérapie sportive sur la table de traitement",
        toc_h="Dans cet article", toc=["Ce que l’assurance rembourse", "Ce que doit contenir le reçu", "Faut-il une prescription ?", "Réclamer en 3 étapes", "Et les impôts ?"],
        aside=("Massothérapie sportive", "Un massage qui compte vraiment", "Évaluation, traitement ciblé et reçu RMPQ après chaque séance.", "Réserver une séance"),
        author="Thérapeute manuel clinique et coach de performance à Montréal. Il traite surtout des professionnels qui passent leurs journées devant un écran et des sportifs d’endurance.",
        body='''<div class="tldr"><b>En bref</b>La plupart des assurances collectives remboursent une partie des séances de massothérapie, jusqu’à un maximum par année. Il faut un reçu officiel d’une association reconnue par votre assureur, avec le numéro de membre du massothérapeute. En général, aucune prescription n’est nécessaire, mais vérifiez votre régime.</div>
<h2 id="a1">Ce que l’assurance rembourse</h2>
<p>La massothérapie fait partie des « soins paramédicaux » de la plupart des régimes d’assurance collective, comme la physiothérapie ou la chiropratique. Votre régime rembourse un pourcentage de chaque séance (par exemple 80 %), jusqu’à un montant maximum par séance ou par année.</p>
<p>Les grands assureurs présents au Québec couvrent la massothérapie dans leurs régimes, mais chaque employeur choisit sa couverture. Le plus simple : ouvrez l’application de votre assureur, section soins paramédicaux, et regardez le pourcentage, le maximum annuel et ce qu’il vous reste pour l’année.</p>
<h2 id="a2">Ce que doit contenir le reçu</h2>
<p>Un reçu incomplet est la première cause de refus. Un bon reçu indique :</p>
<ul><li><b>le nom et l’adresse du massothérapeute</b> ;</li>
<li><b>son association et son numéro de membre</b> (par exemple le Réseau des massothérapeutes professionnels du Québec, RMPQ) ;</li>
<li><b>votre nom</b>, la personne qui a reçu le soin ;</li>
<li><b>la date et la durée de la séance</b>, et le type de soin ;</li>
<li><b>le montant payé</b>.</li></ul>
<p>Le reçu doit toujours correspondre exactement au soin reçu : même date, même service, même montant. Les assureurs vérifient, et un reçu modifié peut faire perdre la couverture.</p>
<h2 id="a3">Faut-il une prescription ?</h2>
<p>Dans la grande majorité des régimes, non : vous pouvez consulter directement un massothérapeute. Certains régimes l’exigent quand même, souvent après un certain nombre de séances. Si votre brochure d’assurance parle de « recommandation médicale », demandez-en une à votre médecin avant de réclamer.</p>
<h2 id="a4">Réclamer en 3 étapes</h2>
<h3>1. Gardez votre reçu</h3><p>Je vous le remets après chaque séance de massothérapie. Gardez-en une copie, votre assureur peut la demander plus tard.</p>
<h3>2. Prenez-le en photo dans l’application de l’assureur</h3><p>La plupart des assureurs acceptent les réclamations en ligne. Choisissez « massothérapie » comme type de soin.</p>
<h3>3. Surveillez le délai</h3><p>Chaque régime fixe un délai pour réclamer après la séance. Ne laissez pas dormir vos reçus jusqu’à la fin de l’année.</p>
<h2 id="a5">Et les impôts ?</h2>
<p>Au Québec, les frais de massothérapie ne sont pas admissibles au crédit d’impôt pour frais médicaux, avec ou sans prescription. Ce qui compte, c’est donc votre assurance.</p>
<div class="warn">L’entraînement personnel n’est presque jamais couvert par les assurances, même quand il sert à corriger une douleur. Les reçus d’assurance s’appliquent aux séances de massothérapie.</div>
<p style="margin-top:20px">Une question sur votre couverture avant de réserver ? Écrivez-moi : je vous dis exactement ce qui figurera sur votre reçu.</p>'''),
    "en": dict(
        title="Massage therapy receipts and insurance: how it works",
        seo="Massage Therapy Receipts and Insurance in Quebec | Functional Body Method",
        desc="What your insurance covers, what a massage therapy receipt must show, whether you need a prescription and how to claim. By Andrés Romero, Montreal.",
        tag="Insurance", crumb="Massage receipts and insurance", role="manual therapist and performance coach", mins="4 min",
        img="/img/m-table.webp", w=1600, h=1067, alt="Sports massage session on the treatment table",
        toc_h="In this article", toc=["What insurance covers", "What the receipt must show", "Do you need a prescription?", "Claim in 3 steps", "What about taxes?"],
        aside=("Sports massage", "A massage that actually counts", "Assessment, targeted treatment and an RMPQ receipt after every session.", "Book a session"),
        author="Clinical manual therapist and performance coach in Montreal. He mostly treats professionals who spend their days at a screen and endurance athletes.",
        body='''<div class="tldr"><b>In short</b>Most group insurance plans cover part of your massage therapy sessions, up to a yearly maximum. You need an official receipt from an association your insurer recognises, showing the therapist’s member number. Usually no prescription is needed, but check your plan.</div>
<h2 id="a1">What insurance covers</h2>
<p>Massage therapy is part of the “paramedical care” in most group insurance plans, like physiotherapy or chiropractic. Your plan pays back a percentage of each session (for example 80%), up to a maximum per session or per year.</p>
<p>The major insurers in Quebec cover massage therapy, but each employer chooses its own coverage. The easiest way to check: open your insurer’s app, go to paramedical care, and look at the percentage, the yearly maximum and what you have left this year.</p>
<h2 id="a2">What the receipt must show</h2>
<p>An incomplete receipt is the most common reason for a refusal. A good receipt shows:</p>
<ul><li><b>the therapist’s name and address</b>;</li>
<li><b>their association and member number</b> (for example the Réseau des massothérapeutes professionnels du Québec, RMPQ);</li>
<li><b>your name</b>, as the person who received the treatment;</li>
<li><b>the date and length of the session</b>, and the type of treatment;</li>
<li><b>the amount paid</b>.</li></ul>
<p>The receipt must always match the treatment exactly: same date, same service, same amount. Insurers do check, and an altered receipt can cost you your coverage.</p>
<h2 id="a3">Do you need a prescription?</h2>
<p>In most plans, no: you can see a massage therapist directly. Some plans still require one, often after a certain number of sessions. If your benefits booklet mentions a “medical referral”, ask your doctor for one before you claim.</p>
<h2 id="a4">Claim in 3 steps</h2>
<h3>1. Keep your receipt</h3><p>I give it to you after every massage therapy session. Keep a copy: your insurer may ask for it later.</p>
<h3>2. Snap it in your insurer’s app</h3><p>Most insurers accept claims online. Choose “massage therapy” as the type of care.</p>
<h3>3. Watch the deadline</h3><p>Every plan sets a time limit to claim after the session. Don’t let your receipts pile up until the end of the year.</p>
<h2 id="a5">What about taxes?</h2>
<p>In Quebec, massage therapy fees do not qualify for the medical expense tax credit, with or without a prescription. So your insurance is what counts.</p>
<div class="warn">Personal training is almost never covered by insurance, even when it is used to fix pain. Insurance receipts apply to massage therapy sessions.</div>
<p style="margin-top:20px">Questions about your coverage before you book? Message me and I’ll tell you exactly what your receipt will show.</p>'''),
}

ARTICLES = {"neck": ARTICLE, "recus": RECUS}

# ---------------------------------------------------------------- articles en fichiers (_build/articles/*.json)
# Un fichier par article (FR + EN). Les plus récents s’affichent en premier sur le blog. Voir _build/articles/README.md.
def _load_articles():
    import glob, json
    files = sorted(glob.glob(os.path.join(os.path.dirname(__file__), "articles", "*.json")))
    items = [json.load(open(f, encoding="utf-8")) for f in files]
    items.sort(key=lambda d: d["date"])
    for d in items:
        k = d["key"]
        URL[k] = d["url"]
        ARTICLES[k] = {}
        for lang in ("fr", "en"):
            a = dict(d[lang])
            a.setdefault("role", "thérapeute manuel et coach de performance" if lang == "fr" else "manual therapist and performance coach")
            a.setdefault("author", ARTICLE[lang]["author"])
            a.update(img=d["img"], w=d["w"], h=d["h"], date=d["date"], svc=d.get("svc", "massage"))
            a["aside"] = tuple(a["aside"])
            ARTICLES[k][lang] = a
            POSTS[lang].insert(0, dict(key=k, tag=a["tag"], mins=a["mins"], img=d["img"], title=a["title"]))


_load_articles()


def article(lang, key="neck"):
    t = T[lang]
    a = ARTICLES[key][lang]
    url = SITE + URL[key][lang]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": a["title"], "description": a["desc"], "inLanguage": "fr-CA" if lang == "fr" else "en-CA",
         "image": SITE + a["img"], "datePublished": a.get("date", TODAY), "dateModified": a.get("date", TODAY), "mainEntityOfPage": url,
         "author": {"@type": "Person", "@id": SITE + "/#andres", "name": "Andrés Romero"},
         "publisher": {"@id": SITE + "/#business"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["home"], "item": SITE + URL["home"][lang]},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + URL["blog"][lang]},
            {"@type": "ListItem", "position": 3, "name": a["crumb"], "item": url}]}]}
    h = head(lang, key, a["seo"], a["desc"], ld).replace("<body>", '<body class="live">', 1)
    toc = "".join(f'<a href="#a{i}">{x}</a>' for i, x in enumerate(a["toc"], 1))
    k, ah, ap, ab = a["aside"]
    body = f'''<div class="wrap">
</div><div class="livebg" aria-hidden="true"><i></i><i></i><i></i><b></b><b></b></div><section class="lhero aband"><div class="wrap">
 <nav class="crumbs" aria-label="Fil d’Ariane"><a href="{URL["home"][lang]}">{t["home"]}</a> › <a href="{URL["blog"][lang]}">Blog</a> › {a["crumb"]}</nav>
 <div class="ahero">
  <span class="tag">{a["tag"]}</span>
  <h1>{a["title"]}</h1>
  <div class="byline"><img src="/img/andres-v.webp" alt="" width="44" height="44"><span><b>Andrés Romero</b>, {a["role"]}<br>{t["read"]} {a["mins"]}</span></div>
 </div>
</div></section><div class="wrap">
 <figure class="awide"><img src="{a["img"]}" width="{a["w"]}" height="{a["h"]}" alt="{a["alt"]}"></figure>
 <div class="alayout">
  <nav class="toc" aria-label="{a["toc_h"]}"><b>{a["toc_h"]}</b>{toc}</nav>
  <article class="prose">
{a["body"]}
   <div class="author"><img src="/img/andres-v.webp" alt="" width="72" height="72"><div><b>Andrés Romero</b><p>{a["author"]}</p></div></div>
  </article>
  <aside class="aside">
   <div class="kicker" style="color:var(--blue2);margin:0">{k}</div>
   <h3>{ah}</h3>
   <p>{ap}</p>
   <a class="btn main" href="{URL[a.get("svc", "massage")][lang]}">{ab}</a>
  </aside>
 </div>
</div>
'''
    return h + body + footer(lang)


def write(path, html):
    full = os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)


NOINDEX = {"reviews"}


def sitemap():
    keys = [k for k in URL if k not in NOINDEX]
    rows = []
    for k in keys:
        for lang in ("fr", "en"):
            alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}-CA" href="{SITE + URL[k][l]}"/>' for l in ("fr", "en"))
            rows.append(f"  <url>\n    <loc>{SITE + URL[k][lang]}</loc>\n    <lastmod>{TODAY}</lastmod>{alts}\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)


if __name__ == "__main__":
    for key, langs in SERVICES.items():
        for lang, d in langs.items():
            write(URL[key][lang], service(lang, key, d))
    for lang in ("fr", "en"):
        write(URL["blog"][lang], blog_index(lang))
        for k in ARTICLES:
            write(URL[k][lang], article(lang, k))
    sitemap()
    print("ok")
