#!/usr/bin/env python3
"""Pages d’atterrissage : alliances, pages par public, pages de quartier, guide gratuit, avis.

Usage, depuis la racine du dépôt :  python3 _build/landing.py
Les URL sont déclarées dans pages.py (dict URL) pour que le sitemap les inclue.
"""
import json
import os
import re
import sys
from html import escape as esc
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages as P  # noqa: E402

SITE, BK, WA = P.SITE, P.BK, P.WA
REVIEW = "https://search.google.com/local/writereview?placeid=ChIJl4IOWyelQKIRXbgi0iYUI5A"
MAPS = "https://www.google.com/maps/search/?api=1&query=Functional%20Body%20Method%20Andr%C3%A9s%20Romero&query_place_id=ChIJl4IOWyelQKIRXbgi0iYUI5A"

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons_extra.svg"), encoding="utf-8") as f:
    _promo = f.read()
EXTRA = "".join(re.findall(r'<symbol id="i-(?:cal|chat|phone2|desk|gift)".*?</symbol>', _promo, re.S))

STYLE = """<style>
.ways{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:16px}
.way{background:var(--ink2);border:1px solid var(--lineD);border-radius:4px;padding:26px;display:flex;flex-direction:column;gap:10px;text-decoration:none;color:#fff}
.way.main{background:var(--blue);border-color:var(--blue)}
.way .ic{width:44px;height:44px;padding:10px;border-radius:50%;background:rgba(255,255,255,.14);color:#fff}
.way h3{font-size:24px;font-weight:600}.way p{margin:0;color:rgba(255,255,255,.78);font-size:15px;line-height:1.5}
.way .go{margin-top:auto;padding-top:10px;font-weight:600}
.book{background:var(--ink);color:#fff}.book .head p{color:var(--muteD)}
.formats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.formats div{background:#fff;border-radius:4px;padding:24px}
.formats .ic{width:40px;height:40px;color:var(--blue);margin-bottom:10px}
.formats h3{font-size:20px;font-weight:600;margin-bottom:6px}.formats p{margin:0;color:var(--mute);font-size:15px;line-height:1.5}
.quote2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.quote2 figure{border-top:1px solid var(--ink);padding-top:22px;margin:0}
.quote2 blockquote{margin:10px 0 14px;font:400 clamp(19px,1.8vw,23px)/1.4 Saira,sans-serif}
.quote2 figcaption{color:var(--mute);font-size:15px}
.links3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.links3 a{display:flex;flex-direction:column;gap:8px;background:var(--wall);border-radius:4px;padding:24px;text-decoration:none;color:var(--ink)}
.links3 .ic{width:40px;height:40px;color:var(--blue)}
.links3 h3{font-size:21px;font-weight:600}.links3 p{margin:0;color:var(--mute);font-size:15px;line-height:1.5}
.links3 .go{margin-top:auto;padding-top:6px;font-weight:600;color:var(--blue)}
.info{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:start}
.info dl{margin:0;display:grid;gap:14px}
.info dt{font-weight:600}.info dd{margin:2px 0 0;color:var(--mute)}
.map{display:block;background:var(--wall);border-radius:4px;padding:26px;text-decoration:none;color:var(--ink)}
.map b{display:block;font:600 22px Saira,sans-serif;margin-bottom:6px}.map span{color:var(--blue);font-weight:600}
.guide{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.8fr);gap:clamp(24px,4vw,56px);align-items:center}
.ex{list-style:none;margin:0;padding:0;display:grid;gap:10px;counter-reset:e}
.ex li{counter-increment:e;display:grid;grid-template-columns:40px 1fr;gap:14px;background:#fff;border-radius:4px;padding:16px 18px}
.ex li::before{content:counter(e);width:40px;height:40px;border-radius:50%;display:grid;place-items:center;font:600 17px Saira,sans-serif;background:var(--ink);color:#fff}
.ex li:first-child::before{background:var(--blue)}
.ex b{display:block}.ex span{color:var(--mute);font-size:15px}
.cover{background:var(--ink);color:#fff;border-radius:4px;padding:34px;aspect-ratio:3/4;display:flex;flex-direction:column;justify-content:space-between;max-width:360px;justify-self:center;width:100%}
.cover small{color:#8fb0ff;font-weight:600}.cover strong{font:500 34px/1.1 Saira,sans-serif}
.codebox{display:flex;align-items:center;gap:14px 18px;flex-wrap:wrap;margin:6px 0 12px;padding:16px 20px;background:rgba(255,255,255,.06);border:1px dashed #8fb0ff;border-radius:4px;width:max-content;max-width:100%}
.codebox small{display:block;color:#c9cfe0;font-size:13px;margin-bottom:2px}
.codebox b{font:600 clamp(30px,3.6vw,42px)/1 Saira,sans-serif;letter-spacing:.04em;color:#fff}
.codebox button{font:600 14px Figtree,sans-serif;background:var(--blue);color:#fff;border:0;border-radius:999px;padding:9px 16px;cursor:pointer}
.ptable{width:100%;border-collapse:collapse;font-size:16px;background:#fff;border-radius:4px}
.ptable th,.ptable td{padding:14px 18px;border-bottom:1px solid var(--line);text-align:left}
.ptable td:not(:first-child),.ptable th:not(:first-child){text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.ptable s{color:var(--mute)}.ptable b{color:var(--blue);font-weight:600}
.revqr{display:grid;grid-template-columns:auto minmax(0,1fr);gap:28px;align-items:center;background:#fff;border-radius:4px;padding:28px}
.revqr img{width:180px;height:180px}
.codebox{display:flex;align-items:center;gap:14px 18px;flex-wrap:wrap;margin:0 0 12px;padding:18px 22px;background:#fff;border:1px dashed var(--blue);border-radius:4px;width:max-content;max-width:100%;color:var(--ink)}
.codebox small{display:block;color:var(--mute);font-size:13px;margin-bottom:2px}
.codebox b{display:block;font:600 clamp(32px,4vw,44px)/1 Saira,sans-serif;letter-spacing:.04em;color:var(--ink)!important;opacity:1!important;visibility:visible!important}
.codebox button{font:600 14px Figtree,sans-serif;background:var(--blue);color:#fff;border:0;border-radius:999px;padding:9px 16px;cursor:pointer}
.offerg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:start}
.vtable{width:100%;border-collapse:collapse;font-size:16px}
.vtable th{text-align:left;font-size:13px;color:var(--mute);font-weight:600;padding:0 0 10px}
.vtable td{padding:14px 0;border-bottom:1px solid var(--line)}
.vtable td:not(:first-child),.vtable th:not(:first-child){padding-left:14px;text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.vtable td:last-child{color:var(--blue);font-weight:600}
.vtable s{color:var(--mute)}
@media(max-width:860px){.offerg,.ways,.formats,.quote2,.links3,.info,.guide,.revqr{grid-template-columns:minmax(0,1fr)}.revqr img{width:150px;height:150px}}
</style>"""

L = {
    "fr": dict(book="Réserver une séance", ask="Écrire sur WhatsApp", faq="Questions fréquentes", home="Accueil",
               ways_h="Réservez en une minute", ways_p="Choisissez la façon qui vous convient.",
               w1h="Réserver en ligne", w1p="Choisissez un créneau, du lundi au samedi.", w1g="Voir les disponibilités →",
               w2h="WhatsApp", w2p="Un message, et je vous propose des créneaux.", w2g="Écrire à Andrés →",
               w3h="Appeler", w3p="(514) 233-7525", w3g="Appeler →",
               svc_h="Les trois services", more="Découvrir →",
               m_h="Massothérapie sportive", m_p="Libérer en profondeur ce qui tire. Reçus RMPQ.",
               p_h="Posturologie", p_p="Trouver ce qui compense et pourquoi la douleur revient.",
               t_h="Entraînement personnel", t_p="Renforcer pour que le résultat tienne.",
               step="Étape", rev="Avis Google"),
    "en": dict(book="Book a session", ask="Message on WhatsApp", faq="FAQ", home="Home",
               ways_h="Book in one minute", ways_p="Pick whatever works for you.",
               w1h="Book online", w1p="Pick a time slot, Monday to Saturday.", w1g="See availability →",
               w2h="WhatsApp", w2p="Send a message and I’ll suggest times.", w2g="Message Andrés →",
               w3h="Call", w3p="(514) 233-7525", w3g="Call →",
               svc_h="The three services", more="Learn more →",
               m_h="Sports massage", m_p="Release what’s pulling, in depth. RMPQ receipts.",
               p_h="Posturology", p_p="Find what compensates and why the pain comes back.",
               t_h="Personal training", t_p="Get stronger so the result lasts.",
               step="Step", rev="Google review"),
}

# Avis Google réels (fiche Functional Body Method : Andrés Romero)
Q_RUN = "I run a lot, and his deep tissue work keeps my legs fresh, aligned, and injury-free. He pinpoints tight spots instantly."
Q_BACK = "Andrés was warm, patient, and effective at understanding and alleviating my back pain. He got me back in the gym pain-free and with better range of motion."
Q_ATH = "Andres really knows his anatomy, he easily found all my trigger points and patiently worked through each one to release the built-up pain."
Q_LONG = "He has endless patience and will encourage you to keep pushing forward. The combination of personal trainer and massage therapist is a good one but he is exceptional."
Q_DESK = "Je n’ai plus cette douleur lancinante en tapant au clavier."


def ways(lang, wa_text=None):
    t = L[lang]
    wa = WA + (f"?text={quote(wa_text)}" if wa_text else "")
    return f'''<section class="band book" id="reserver">
 <div class="wrap">
  <div class="head"><h2>{t["ways_h"]}</h2><p class="lede">{t["ways_p"]}</p></div>
  <div class="ways">
   <a class="way main" href="{BK}"><svg class="ic" aria-hidden="true"><use href="#i-cal"/></svg><h3>{t["w1h"]}</h3><p>{t["w1p"]}</p><span class="go">{t["w1g"]}</span></a>
   <a class="way" href="{wa}"><svg class="ic" aria-hidden="true"><use href="#i-chat"/></svg><h3>{t["w2h"]}</h3><p>{t["w2p"]}</p><span class="go">{t["w2g"]}</span></a>
   <a class="way" href="tel:+15142337525"><svg class="ic" aria-hidden="true"><use href="#i-phone2"/></svg><h3>{t["w3h"]}</h3><p>{t["w3p"]}</p><span class="go">{t["w3g"]}</span></a>
  </div>
 </div>
</section>'''


def services(lang):
    t = L[lang]
    U = P.URL
    return f'''<section class="band wallband">
 <div class="wrap">
  <div class="head"><h2>{t["svc_h"]}</h2></div>
  <div class="links3">
   <a href="{U["massage"][lang]}"><svg class="ic"><use href="#i-hand"/></svg><h3>{t["m_h"]}</h3><p>{t["m_p"]}</p><span class="go">{t["more"]}</span></a>
   <a href="{U["posture"][lang]}"><svg class="ic"><use href="#i-scan"/></svg><h3>{t["p_h"]}</h3><p>{t["p_p"]}</p><span class="go">{t["more"]}</span></a>
   <a href="{U["training"][lang]}"><svg class="ic"><use href="#i-dumbbell"/></svg><h3>{t["t_h"]}</h3><p>{t["t_p"]}</p><span class="go">{t["more"]}</span></a>
  </div>
 </div>
</section>'''


def page(lang, key, d):
    t = L[lang]
    url = SITE + P.URL[key][lang]
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t["home"], "item": SITE + P.URL["home"][lang]},
        {"@type": "ListItem", "position": 2, "name": d["crumb"], "item": url}]}
    graph = [crumbs, {"@type": "WebPage", "@id": url, "url": url, "name": d["title"], "description": d["desc"],
                      "inLanguage": "fr-CA" if lang == "fr" else "en-CA", "about": {"@id": SITE + "/#business"}}]
    if d.get("faq"):
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]})
    if d.get("service"):
        graph.append({"@type": "Service", "name": d["service"], "serviceType": d["service"], "description": d["desc"],
                      "provider": {"@id": SITE + "/#business"}, "areaServed": d.get("area", ["Montréal"]),
                      "audience": {"@type": "Audience", "audienceType": d.get("audience", d["crumb"])}})
    ld = {"@context": "https://schema.org", "@graph": graph}
    h = P.head(lang, key, d["title"], d["desc"], ld)
    if d.get("noindex"):
        h = h.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex, follow">')
    h = h.replace("</head>", STYLE + "\n</head>", 1)
    if EXTRA:
        h = h.replace("</symbol>\n</svg>", "</symbol>" + EXTRA + "\n</svg>", 1)
    facts = "".join(f"<span>{f}</span>" for f in d.get("facts", []))
    fig = (f'<figure class="hfig"><img src="{d["img"]}" width="1000" height="1000" alt="{esc(d["alt"])}" fetchpriority="high"></figure>'
           if d.get("img") else d.get("visual", ""))
    cta2 = d.get("cta2", (t["ask"], WA))
    body = f'''<section class="sband">
 <div class="wrap">
 <nav class="crumbs" aria-label="Fil d’Ariane"><a href="{P.URL["home"][lang]}">{t["home"]}</a> › {d["crumb"]}</nav>
 <div class="shero">
  <div>
   <div class="kicker">{d["kicker"]}</div>
   <h1>{d["h1"].replace(" ?", "\u00a0?").replace(" !", "\u00a0!") if lang == "fr" else d["h1"]}</h1>
   <p class="lede">{d["lede"]}</p>
   <div class="facts">{facts}</div>
   <div class="cta"><a class="btn main" href="{d.get("cta_href", BK)}">{d.get("cta", t["book"])}</a><a class="btn ghost" href="{cta2[1]}">{cta2[0]}</a></div>
  </div>
  {fig}
 </div>
 </div>
</section>
'''
    for sec in d["sections"]:
        body += sec + "\n"
    if d.get("quotes"):
        qs = "".join(f'<figure><div class="stars" aria-label="5/5">★★★★★</div><blockquote>« {esc(q)} »</blockquote><figcaption>{t["rev"]}</figcaption></figure>' if lang == "fr"
                     else f'<figure><div class="stars" aria-label="5/5">★★★★★</div><blockquote>“{esc(q)}”</blockquote><figcaption>{t["rev"]}</figcaption></figure>' for q in d["quotes"])
        body += f'<section class="band"><div class="wrap"><div class="head"><h2>{d.get("quotes_h", "Ils en parlent" if lang == "fr" else "What clients say")}</h2></div><div class="quote2">{qs}</div></div></section>\n'
    if d.get("faq"):
        faqs = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in d["faq"])
        body += f'<section class="band wallband" id="faq-s"><div class="wrap faqw"><h2>{t["faq"]}</h2><div>{faqs}</div></div></section>\n'
    if not d.get("no_ways"):
        body += ways(lang, d.get("wa")) + "\n"
    if not d.get("no_services"):
        body += services(lang) + "\n"
    return h + body + P.footer(lang)


def tiles(h, p, items, wall=True):
    tl = "".join(f'<div class="tile"><svg class="ic" aria-hidden="true"><use href="#{ic}"/></svg><div><h3>{a}</h3><p>{b}</p></div></div>' for ic, a, b in items)
    return f'''<section class="band{' wallband' if wall else ''}">
 <div class="wrap">
  <div class="head"><h2>{h}</h2><p class="lede">{p}</p></div>
  <div class="tiles objs" data-swipe>{tl}</div>
 </div>
</section>'''


def steps(h, items, lang):
    st = "".join(f'<li><span class="n">{L[lang]["step"]} {i}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(items, 1))
    return f'<section class="band"><div class="wrap"><div class="head"><h2>{h}</h2></div><ol class="sess">{st}</ol></div></section>'


def formats(h, p, items):
    fm = "".join(f'<div><svg class="ic" aria-hidden="true"><use href="#{ic}"/></svg><h3>{a}</h3><p>{b}</p></div>' for ic, a, b in items)
    return f'<section class="band wallband"><div class="wrap"><div class="head"><h2>{h}</h2><p class="lede">{p}</p></div><div class="formats">{fm}</div></div></section>'


def info(h, rows, map_title, map_sub, map_go):
    dl = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows)
    return f'''<section class="band">
 <div class="wrap">
  <div class="head"><h2>{h}</h2></div>
  <div class="info"><dl>{dl}</dl><a class="map" href="{MAPS}"><b>{map_title}</b><p>{map_sub}</p><span>{map_go}</span></a></div>
 </div>
</section>'''


# ------------------------------------------------------------------ contenus
PAGES = {}

PAGES["alliances"] = {
    "fr": dict(crumb="Alliances", title="Alliances : studios, cafés, cliniques et entreprises | Functional Body Method",
               desc="Studios de yoga, pilates et danse, cafés, cliniques et entreprises de Montréal : offrez à vos membres un accès privilégié à la massothérapie sportive et à la posturologie d’Andrés Romero.",
               kicker="Alliances", h1="Vos membres ont mal ? <em>Travaillons ensemble.</em>",
               lede="Je m’associe aux studios, cafés, cliniques et entreprises de Montréal pour offrir à leur communauté un accès simple à la massothérapie sportive, à la posturologie et à l’entraînement.",
               facts=["Sans frais", "Essai de 3 mois", "Suivi chaque mois"], img="/img/sm-hanche-sourire.webp",
               alt="Andrés Romero discute avec une cliente pendant une séance", cta="Proposer une alliance",
               cta_href=WA + "?text=" + quote("Bonjour Andrés, j’aimerais discuter d’une alliance avec mon établissement."),
               cta2=("Écrire un courriel", "mailto:contact@functionalbodymethod.com?subject=Alliance"),
               wa="Bonjour Andrés, j’aimerais discuter d’une alliance avec mon établissement.", no_services=True,
               sections=[
                   formats("Six façons de travailler ensemble", "On choisit ce qui convient à votre communauté. On peut commencer petit.", [
                       ("i-target", "Offre membres", "15 % sur la première séance pour vos membres ou clients, avec un code et une page à votre nom."),
                       ("i-plan", "Atelier conjoint", "« Posture et pilates », « Épaules et hanches libres », « Prévenir les blessures du danseur ». Chez vous, 45 à 60 min."),
                       ("i-hand", "Récupération sur place", "Quelques heures par mois de massages courts (15 à 20 min) pour vos membres, dans votre espace."),
                       ("i-heal", "Références croisées", "Pour les cliniques : je prends le relais pour le renforcement, et je vous réfère ce qui relève de votre expertise."),
                       ("i-desk", "Pause posture en entreprise", "30 min au bureau : trois exercices pour les gens assis toute la journée. La première est offerte."),
                       ("i-run", "Visibilité locale", "Je présente votre établissement à mes clients et sur Instagram. Vous présentez mes services aux vôtres.")]),
                   steps("Comment ça se passe", [
                       ("On se rencontre 15 minutes", "Chez vous ou en appel. Je comprends votre communauté et ce qui l’aiderait."),
                       ("On choisit un format", "On écrit l’entente en quelques lignes : ce que chacun offre, le code, la durée (essai de 3 mois)."),
                       ("On fait le bilan chaque mois", "Je vous dis combien de vos membres sont venus et ce qui a marché. On ajuste ou on arrête, sans engagement.")], "fr"),
                   tiles("Ce que j’apporte", "Un professionnel qui complète votre offre, sans la concurrencer.", [
                       ("i-receipt", "Reçus RMPQ", "Les massages donnent droit à des reçus pour les assurances."),
                       ("i-scan", "Une méthode", "Évaluation posturale, thérapie manuelle et exercices : on traite la cause."),
                       ("i-chat", "Français, anglais, espagnol", "Pour toute votre communauté.")])],
               quotes=[Q_ATH, Q_LONG], quotes_h="Ce qu’en disent mes clients",
               faq=[("Combien ça coûte à mon établissement ?", "Rien. C’est un échange : vos membres obtiennent un avantage, et je me fais connaître auprès d’eux."),
                    ("Êtes-vous en concurrence avec mon studio ou ma clinique ?", "Non. Je ne donne pas de cours de yoga ou de pilates, et je réfère à un professionnel de la santé ce qui relève de son expertise. Mon rôle commence quand une douleur ou une raideur freine votre client."),
                    ("Comment savoir si l’alliance fonctionne ?", "Chaque partenaire a son propre code et sa propre page. Je vous envoie chaque mois le nombre de personnes venues grâce à vous."),
                    ("Faut-il s’engager longtemps ?", "Non. On commence par un essai de trois mois, et chacun peut arrêter quand il veut.")]),
    "en": dict(crumb="Partnerships", title="Partnerships: studios, cafés, clinics and companies | Functional Body Method",
               desc="Yoga, pilates and dance studios, cafés, clinics and companies in Montreal: give your members privileged access to Andrés Romero’s sports massage and posturology.",
               kicker="Partnerships", h1="Your members are in pain? <em>Let’s work together.</em>",
               lede="I partner with Montreal studios, cafés, clinics and companies to give their community easy access to sports massage, posturology and training.",
               facts=["No cost", "3-month trial", "Monthly report"], img="/img/sm-hanche-sourire.webp",
               alt="Andrés Romero talking with a client during a session", cta="Propose a partnership",
               cta_href=WA + "?text=" + quote("Hi Andrés, I’d like to discuss a partnership with my business."),
               cta2=("Send an email", "mailto:contact@functionalbodymethod.com?subject=Partnership"),
               wa="Hi Andrés, I’d like to discuss a partnership with my business.", no_services=True,
               sections=[
                   formats("Six ways to work together", "We pick what suits your community. We can start small.", [
                       ("i-target", "Member offer", "15% off the first session for your members or customers, with a code and a page in your name."),
                       ("i-plan", "Joint workshop", "“Posture and pilates”, “Free shoulders and hips”, “Injury prevention for dancers”. At your place, 45 to 60 min."),
                       ("i-hand", "On-site recovery", "A few hours a month of short massages (15 to 20 min) for your members, in your space."),
                       ("i-heal", "Cross-referrals", "For clinics: I take over for strengthening, and I refer back what falls within your expertise."),
                       ("i-desk", "Workplace posture break", "30 min at the office: three exercises for people who sit all day. The first one is free."),
                       ("i-run", "Local visibility", "I introduce your business to my clients and on Instagram. You introduce my services to yours.")]),
                   steps("How it works", [
                       ("We meet for 15 minutes", "At your place or on a call. I learn about your community and what would help it."),
                       ("We pick a format", "We write the agreement in a few lines: what each side offers, the code, the length (3-month trial)."),
                       ("We review every month", "I tell you how many of your members came and what worked. We adjust or stop, no strings attached.")], "en"),
                   tiles("What I bring", "A professional who complements your offer without competing with it.", [
                       ("i-receipt", "RMPQ receipts", "Massages come with receipts for insurance."),
                       ("i-scan", "A method", "Postural assessment, manual therapy and exercise: we treat the cause."),
                       ("i-chat", "French, English, Spanish", "For your whole community.")])],
               quotes=[Q_ATH, Q_LONG], quotes_h="What my clients say",
               faq=[("What does it cost my business?", "Nothing. It’s an exchange: your members get a perk, and I get to meet them."),
                    ("Do you compete with my studio or clinic?", "No. I don’t teach yoga or pilates, and I refer anything that falls within a health professional’s expertise. My role starts when pain or stiffness holds your client back."),
                    ("How do we know it’s working?", "Each partner has its own code and page. Every month I send you how many people came through you."),
                    ("Is there a long commitment?", "No. We start with a three-month trial, and either side can stop any time.")]),
}

PAGES["dancers"] = {
    "fr": dict(crumb="Danseurs", title="Massothérapie sportive pour danseurs à Montréal | Functional Body Method",
               desc="Massothérapie sportive et posturologie pour danseuses et danseurs à Montréal : récupération entre les répétitions, hanches, chevilles, dos. Reçus RMPQ. Plateau-Mont-Royal ou à domicile.",
               service="Massothérapie sportive pour danseurs", audience="Danseurs",
               kicker="Pour les danseuses et danseurs", h1="Récupérer entre les répétitions. <em>Danser sans douleur.</em>",
               lede="Hanches qui bloquent, chevilles fatiguées, bas du dos qui tire après les sauts : je traite la cause et je vous donne de quoi tenir toute la saison.",
               facts=["Reçus RMPQ", "Studio ou domicile", "Français · English · Español"], img="/img/sm-etirement.webp",
               alt="Étirement assisté pendant une séance de massothérapie sportive",
               sections=[tiles("Ce que je vois le plus chez les danseurs", "Le corps d’un danseur compense beaucoup. On cherche où.", [
                   ("i-target", "Hanches et psoas", "Raideur à l’avant de la hanche, rotation limitée, claquements."),
                   ("i-run", "Chevilles et mollets", "Fatigue des sauts et des demi-pointes, tendons sensibles."),
                   ("i-heal", "Bas du dos", "Tension après les cambrés et les portés.")]),
                   steps("Une séance type", [
                       ("Évaluation rapide", "Posture, amplitude de hanche et de cheville, ce qui compense."),
                       ("Massothérapie ciblée", "Tissus profonds, fascias, mobilisations adaptées à votre discipline."),
                       ("Routine de saison", "Quelques exercices pour récupérer entre les répétitions et prévenir la blessure.")], "fr")],
               quotes=[Q_ATH, Q_BACK],
               faq=[("Pouvez-vous venir au studio de danse ?", "Oui, pour une compagnie ou une école : massages de récupération sur place ou atelier de prévention. Écrivez-moi."),
                    ("Avant ou après un spectacle ?", "Un massage profond se fait idéalement deux à trois jours avant une représentation, ou après. La veille, je fais une séance plus légère."),
                    ("Avez-vous un tarif pour les artistes ?", "Écrivez-moi : on peut prévoir un forfait pour la saison, surtout pour une compagnie ou un groupe."),
                    ("Les séances sont-elles remboursées ?", "Je remets des reçus RMPQ pour la massothérapie. Vérifiez votre couverture auprès de votre assureur.")]),
    "en": dict(crumb="Dancers", title="Sports massage for dancers in Montreal | Functional Body Method",
               desc="Sports massage and posturology for dancers in Montreal: recovery between rehearsals, hips, ankles, lower back. RMPQ receipts. Plateau-Mont-Royal or at home.",
               service="Sports massage for dancers", audience="Dancers",
               kicker="For dancers", h1="Recover between rehearsals. <em>Dance without pain.</em>",
               lede="Stuck hips, tired ankles, a lower back that pulls after jumps: I treat the cause and give you what you need to last the whole season.",
               facts=["RMPQ receipts", "Studio or at home", "Français · English · Español"], img="/img/sm-etirement.webp",
               alt="Assisted stretch during a sports massage session",
               sections=[tiles("What I see most in dancers", "A dancer’s body compensates a lot. We find where.", [
                   ("i-target", "Hips and psoas", "Tight front of the hip, limited rotation, snapping."),
                   ("i-run", "Ankles and calves", "Fatigue from jumps and relevés, sensitive tendons."),
                   ("i-heal", "Lower back", "Tension after backbends and lifts.")]),
                   steps("A typical session", [
                       ("Quick assessment", "Posture, hip and ankle range, what compensates."),
                       ("Targeted massage", "Deep tissue, fascia, mobilisations suited to your style."),
                       ("Season routine", "A few exercises to recover between rehearsals and prevent injury.")], "en")],
               quotes=[Q_ATH, Q_BACK],
               faq=[("Can you come to the dance studio?", "Yes, for a company or a school: on-site recovery massages or an injury-prevention workshop. Message me."),
                    ("Before or after a show?", "Deep massage is best two or three days before a performance, or after. The day before, I do a lighter session."),
                    ("Do you have a rate for artists?", "Message me: we can plan a season package, especially for a company or a group."),
                    ("Are sessions covered by insurance?", "I provide RMPQ receipts for massage therapy. Check your coverage with your insurer.")]),
}

PAGES["desk"] = {
    "fr": dict(crumb="Travail de bureau", title="Douleur au cou et au dos au travail de bureau, Montréal | Functional Body Method",
               desc="Douleur au cou, aux épaules ou au dos après des heures à l’ordinateur ? Posturologie et massothérapie sportive à Montréal pour traiter la cause. Reçus RMPQ, studio ou à domicile.",
               service="Posturologie et massothérapie pour le travail de bureau", audience="Travailleurs de bureau et télétravailleurs",
               kicker="Travail de bureau et télétravail", h1="Huit heures assis. <em>Zéro douleur en fin de journée.</em>",
               lede="La nuque qui tire, les épaules qui montent, le bas du dos qui raidit : ce n’est pas votre chaise, c’est la façon dont votre corps compense. On la trouve et on la corrige.",
               facts=["Reçus RMPQ", "Studio ou domicile", "5,0 ★ Google"], img="/img/m-mur.webp",
               alt="Évaluation posturale contre le mur",
               sections=[tiles("Ça vous parle ?", "Les douleurs les plus fréquentes chez les gens assis toute la journée.", [
                   ("i-desk", "Nuque et épaules", "Tension qui monte au fil de la journée, maux de tête en fin d’après-midi."),
                   ("i-heal", "Bas du dos", "Raideur en se levant de la chaise, douleur le soir."),
                   ("i-hand", "Poignets et avant-bras", "Fatigue au clavier et à la souris.")]),
                   steps("Le parcours", [
                       ("Évaluation posturale", "On observe votre posture et votre mouvement pour trouver ce qui compense."),
                       ("Massothérapie ciblée", "On libère les tissus en cause, en profondeur."),
                       ("Trois exercices", "Une routine courte à faire au bureau pour que le résultat tienne.")], "fr")],
               quotes=[Q_DESK, Q_BACK],
               faq=[("Est-ce que je dois changer de chaise ?", "Souvent, non. L’ergonomie aide, mais la douleur vient surtout de la façon dont votre corps compense. C’est ce qu’on corrige."),
                    ("Combien de séances faut-il ?", "Souvent deux à quatre, selon l’ancienneté de la douleur. On fait le point après l’évaluation."),
                    ("Venez-vous au bureau ?", "Oui. Pour une équipe, voyez la page Entreprises. Pour vous seul, je me déplace aussi à domicile."),
                    ("Avez-vous un guide gratuit ?", "Oui : le guide « 5 exercices pour le dos et la nuque au bureau », à télécharger gratuitement.")]),
    "en": dict(crumb="Desk work", title="Neck and back pain from desk work, Montreal | Functional Body Method",
               desc="Neck, shoulder or back pain after hours at the computer? Posturology and sports massage in Montreal to treat the cause. RMPQ receipts, studio or at home.",
               service="Posturology and massage for desk workers", audience="Office and remote workers",
               kicker="Desk work and remote work", h1="Eight hours sitting. <em>Zero pain at the end of the day.</em>",
               lede="A pulling neck, rising shoulders, a stiff lower back: it isn’t your chair, it’s how your body compensates. We find it and fix it.",
               facts=["RMPQ receipts", "Studio or at home", "5.0 ★ Google"], img="/img/m-mur.webp",
               alt="Postural assessment against the wall",
               sections=[tiles("Sound familiar?", "The most common pain in people who sit all day.", [
                   ("i-desk", "Neck and shoulders", "Tension that builds during the day, headaches late in the afternoon."),
                   ("i-heal", "Lower back", "Stiff when you get up from the chair, sore in the evening."),
                   ("i-hand", "Wrists and forearms", "Fatigue at the keyboard and mouse.")]),
                   steps("The program", [
                       ("Postural assessment", "We look at your posture and movement to find what compensates."),
                       ("Targeted massage", "We release the tissues involved, in depth."),
                       ("Three exercises", "A short routine for the office so the result lasts.")], "en")],
               quotes=[Q_BACK, Q_ATH],
               faq=[("Do I need a new chair?", "Often not. Ergonomics helps, but pain mostly comes from how your body compensates. That’s what we fix."),
                    ("How many sessions?", "Often two to four, depending on how long you’ve had the pain. We review after the assessment."),
                    ("Do you come to the office?", "Yes. For a team, see the Corporate page. For just you, I also do home visits."),
                    ("Do you have a free guide?", "Yes: the “5 exercises for your back and neck at the desk” guide, free to download.")]),
}

PAGES["runners"] = {
    "fr": dict(crumb="Coureurs", title="Massothérapie sportive pour coureurs à Montréal | Functional Body Method",
               desc="Massothérapie sportive pour coureurs à Montréal : récupération, mollets, ischio-jambiers, bandelette, prévention des blessures pendant la préparation. Reçus RMPQ.",
               service="Massothérapie sportive pour coureurs", audience="Coureurs",
               kicker="Pour les coureurs", h1="Plus de kilomètres. <em>Moins de blessures.</em>",
               lede="Que vous prépariez un 10 km ou un marathon, je garde vos jambes fraîches et je trouve ce qui compense avant que ça devienne une blessure.",
               facts=["Reçus RMPQ", "Studio ou domicile", "5,0 ★ Google"], img="/img/s-mollet.webp",
               alt="Massothérapie du mollet d’un coureur",
               sections=[tiles("Les zones que je traite le plus", "Le volume de course charge toujours les mêmes endroits.", [
                   ("i-run", "Mollets et tendon d’Achille", "Raideur le matin, sensibilité en montée."),
                   ("i-target", "Ischio-jambiers et fessiers", "Tension qui limite la foulée."),
                   ("i-heal", "Genou et bandelette", "Douleur sur le côté du genou après les sorties longues.")]),
                   steps("Pendant votre préparation", [
                       ("Évaluation", "Posture, mobilité de la cheville et de la hanche, ce qui compense dans la foulée."),
                       ("Massage de récupération", "Toutes les deux à quatre semaines selon votre volume."),
                       ("Renforcement", "Quelques exercices ciblés pour que les jambes encaissent la charge.")], "fr")],
               quotes=[Q_RUN, Q_ATH],
               faq=[("Quand faire un massage avant une course ?", "Un massage profond au plus tard trois à cinq jours avant. Après la course, attendez 48 heures."),
                    ("À quelle fréquence ?", "En préparation, toutes les deux à quatre semaines selon votre volume d’entraînement."),
                    ("Je cours déjà avec une douleur, que faire ?", "Réservez une évaluation. Si la douleur relève d’un professionnel de la santé, je vous le dirai et je vous référerai."),
                    ("Les séances sont-elles remboursées ?", "Je remets des reçus RMPQ pour la massothérapie. Vérifiez votre couverture auprès de votre assureur.")]),
    "en": dict(crumb="Runners", title="Sports massage for runners in Montreal | Functional Body Method",
               desc="Sports massage for runners in Montreal: recovery, calves, hamstrings, IT band, injury prevention during your training block. RMPQ receipts.",
               service="Sports massage for runners", audience="Runners",
               kicker="For runners", h1="More kilometres. <em>Fewer injuries.</em>",
               lede="Whether you’re training for a 10K or a marathon, I keep your legs fresh and find what compensates before it becomes an injury.",
               facts=["RMPQ receipts", "Studio or at home", "5.0 ★ Google"], img="/img/s-mollet.webp",
               alt="Calf massage for a runner",
               sections=[tiles("Areas I treat most", "Running volume always loads the same spots.", [
                   ("i-run", "Calves and Achilles", "Stiff in the morning, sensitive on hills."),
                   ("i-target", "Hamstrings and glutes", "Tension that shortens your stride."),
                   ("i-heal", "Knee and IT band", "Pain on the side of the knee after long runs.")]),
                   steps("During your training block", [
                       ("Assessment", "Posture, ankle and hip mobility, what compensates in your stride."),
                       ("Recovery massage", "Every two to four weeks depending on your volume."),
                       ("Strengthening", "A few targeted exercises so your legs can take the load.")], "en")],
               quotes=[Q_RUN, Q_ATH],
               faq=[("When should I get a massage before a race?", "Deep massage no later than three to five days before. After the race, wait 48 hours."),
                    ("How often?", "During a training block, every two to four weeks depending on your volume."),
                    ("I’m already running with pain, what should I do?", "Book an assessment. If the pain is a matter for a health professional, I’ll tell you and refer you."),
                    ("Are sessions covered by insurance?", "I provide RMPQ receipts for massage therapy. Check your coverage with your insurer.")]),
}

PAGES["corporate"] = {
    "fr": dict(crumb="Entreprises", title="Pause posture et massage en entreprise à Montréal | Functional Body Method",
               desc="Bien-être au travail à Montréal : pause posture de 30 minutes, massage sur place et tarif préférentiel pour vos employés. Andrés Romero, massothérapeute sportif et posturologue.",
               service="Bien-être en entreprise : posture et massage", audience="Entreprises", area=["Montréal", "Laval"],
               kicker="Pour les entreprises", h1="Une équipe qui a moins mal <em>travaille mieux.</em>",
               lede="Une demi-heure au bureau pour apprendre à vos employés à soulager la nuque et le dos, et des massages sur place pour ceux qui en ont besoin.",
               facts=["Première pause posture offerte", "Français · English", "Montréal et Laval"], img="/img/evaluer.webp",
               alt="Évaluation de la posture debout", cta="Demander une pause posture",
               cta_href=WA + "?text=" + quote("Bonjour Andrés, j’aimerais organiser une pause posture pour mon équipe."),
               cta2=("Écrire un courriel", "mailto:contact@functionalbodymethod.com?subject=Pause%20posture%20en%20entreprise"),
               wa="Bonjour Andrés, j’aimerais organiser une pause posture pour mon équipe.",
               sections=[formats("Trois formules", "On peut commencer par la pause posture, sans frais la première fois.", [
                   ("i-desk", "Pause posture (30 min)", "Pour 5 à 25 personnes. Pourquoi on a mal assis, et trois exercices à faire au bureau. La première est offerte."),
                   ("i-hand", "Massage sur place", "Une demi-journée par mois. Séances de 15 minutes par employé, dans une salle de réunion."),
                   ("i-receipt", "Tarif employés", "Un code pour vos employés sur les séances en studio ou à domicile. Reçus RMPQ pour les assurances.")]),
                   steps("Comment ça se passe", [
                       ("Un appel de 15 minutes", "Taille de l’équipe, horaires, ce qui revient le plus : nuque, dos, poignets."),
                       ("La première pause posture", "Je viens avec le matériel. Vos employés repartent avec une routine simple."),
                       ("La suite si ça plaît", "Massage sur place chaque mois, tarif employés, ou les deux.")], "fr")],
               quotes=[Q_DESK, Q_BACK],
               faq=[("Combien ça coûte ?", "La première pause posture est offerte. Pour le massage sur place et les forfaits, je vous envoie une soumission selon la taille de l’équipe."),
                    ("De quoi avez-vous besoin sur place ?", "Une salle de réunion. J’apporte le matériel."),
                    ("Les employés peuvent-ils se faire rembourser ?", "Pour les séances individuelles de massothérapie, je remets des reçus RMPQ."),
                    ("Travaillez-vous en anglais ?", "Oui, en français, en anglais et en espagnol.")]),
    "en": dict(crumb="Corporate", title="Workplace posture breaks and massage in Montreal | Functional Body Method",
               desc="Workplace wellness in Montreal: 30-minute posture breaks, on-site massage and a preferred rate for your employees. Andrés Romero, sports massage therapist and posturologist.",
               service="Corporate wellness: posture and massage", audience="Companies", area=["Montréal", "Laval"],
               kicker="For companies", h1="A team in less pain <em>works better.</em>",
               lede="Half an hour at the office to teach your employees how to relieve their neck and back, plus on-site massage for those who need it.",
               facts=["First posture break free", "Français · English", "Montreal and Laval"], img="/img/evaluer.webp",
               alt="Standing posture assessment", cta="Request a posture break",
               cta_href=WA + "?text=" + quote("Hi Andrés, I’d like to organise a posture break for my team."),
               cta2=("Send an email", "mailto:contact@functionalbodymethod.com?subject=Workplace%20posture%20break"),
               wa="Hi Andrés, I’d like to organise a posture break for my team.",
               sections=[formats("Three formats", "We can start with the posture break, free the first time.", [
                   ("i-desk", "Posture break (30 min)", "For 5 to 25 people. Why sitting hurts, and three exercises for the office. The first one is free."),
                   ("i-hand", "On-site massage", "Half a day a month. 15-minute sessions per employee, in a meeting room."),
                   ("i-receipt", "Employee rate", "A code for your employees on studio or home sessions. RMPQ receipts for insurance.")]),
                   steps("How it works", [
                       ("A 15-minute call", "Team size, schedule, what comes up most: neck, back, wrists."),
                       ("The first posture break", "I bring the equipment. Your employees leave with a simple routine."),
                       ("What’s next if they like it", "Monthly on-site massage, employee rate, or both.")], "en")],
               quotes=[Q_BACK, Q_LONG],
               faq=[("How much does it cost?", "The first posture break is free. For on-site massage and packages, I send a quote based on team size."),
                    ("What do you need on site?", "A meeting room. I bring the equipment."),
                    ("Can employees claim insurance?", "For individual massage therapy sessions, I provide RMPQ receipts."),
                    ("Do you work in French?", "Yes, in French, English and Spanish.")]),
}

PAGES["plateau"] = {
    "fr": dict(crumb="Plateau-Mont-Royal", title="Massothérapie sportive et posturologie au Plateau-Mont-Royal | Functional Body Method",
               desc="Massothérapie sportive, posturologie et entraînement au Plateau-Mont-Royal, chez X-Fit Saint-Laurent (3863, boul. Saint-Laurent, studio 201). Reçus RMPQ. Réservez en ligne.",
               service="Massothérapie sportive et posturologie au Plateau-Mont-Royal", area=["Plateau-Mont-Royal", "Mile End", "Milton-Parc", "Montréal"],
               kicker="Plateau-Mont-Royal", h1="Votre thérapeute <em>sur le boulevard Saint-Laurent.</em>",
               lede="Je reçois au studio X-Fit Saint-Laurent, au cœur du Plateau. Massothérapie sportive, posturologie et entraînement, avec le même thérapeute du début à la fin.",
               facts=["3863, boul. Saint-Laurent", "Reçus RMPQ", "5,0 ★ Google"], img="/img/hero-xfit.webp",
               alt="Le studio X-Fit Saint-Laurent au Plateau-Mont-Royal",
               sections=[info("Venir au studio", [
                   ("Adresse", "X-Fit Saint-Laurent, 3863, boul. Saint-Laurent, studio 201, Montréal H2W 1K4. Bâtiment avec ascenseur."),
                   ("En transport", "Bus 55 Saint-Laurent, qui s’arrête tout près. Métro Mont-Royal ou Sherbrooke, puis 15 minutes à pied."),
                   ("Horaires", "Du lundi au samedi, sur rendez-vous. Voyez les créneaux en ligne."),
                   ("Quartiers voisins", "Mile End, Milton-Parc, Quartier latin, centre-ville.")],
                   "Functional Body Method : Andrés Romero", "Ouvrir la fiche dans Google Maps", "Itinéraire →")],
               quotes=[Q_ATH, Q_BACK],
               faq=[("Y a-t-il du stationnement ?", "Stationnement dans les rues voisines, avec parcomètres sur le boulevard. Le transport en commun est souvent plus simple."),
                    ("Recevez-vous ailleurs qu’au Plateau ?", "Oui, aussi au 6666, rue Saint-Urbain (Mile-Ex), ou à domicile à Montréal, Laval et Blainville.")]),
    "en": dict(crumb="Plateau-Mont-Royal", title="Sports massage and posturology in the Plateau-Mont-Royal | Functional Body Method",
               desc="Sports massage, posturology and training in the Plateau-Mont-Royal, at X-Fit Saint-Laurent (3863 Saint-Laurent Blvd, Studio 201). RMPQ receipts. Book online.",
               service="Sports massage and posturology in the Plateau-Mont-Royal", area=["Plateau-Mont-Royal", "Mile End", "Milton-Parc", "Montréal"],
               kicker="Plateau-Mont-Royal", h1="Your therapist <em>on Saint-Laurent Boulevard.</em>",
               lede="I see clients at the X-Fit Saint-Laurent studio, in the heart of the Plateau. Sports massage, posturology and training, with the same therapist from start to finish.",
               facts=["3863 Saint-Laurent Blvd", "RMPQ receipts", "5.0 ★ Google"], img="/img/hero-xfit.webp",
               alt="The X-Fit Saint-Laurent studio in the Plateau-Mont-Royal",
               sections=[info("Getting to the studio", [
                   ("Address", "X-Fit Saint-Laurent, 3863 Saint-Laurent Blvd, Studio 201, Montreal H2W 1K4. Building with elevator."),
                   ("By transit", "Bus 55 Saint-Laurent stops close by. Mont-Royal or Sherbrooke metro, then a 15-minute walk."),
                   ("Hours", "Monday to Saturday, by appointment. See time slots online."),
                   ("Nearby", "Mile End, Milton-Parc, Latin Quarter, downtown.")],
                   "Functional Body Method: Andrés Romero", "Open the listing in Google Maps", "Directions →")],
               quotes=[Q_ATH, Q_BACK],
               faq=[("Is there parking?", "Street parking nearby, with meters on the boulevard. Transit is often easier."),
                    ("Do you see clients outside the Plateau?", "Yes, also at 6666 Saint-Urbain Street (Mile-Ex), or at home in Montreal, Laval and Blainville.")]),
}

PAGES["mileex"] = {
    "fr": dict(crumb="Mile-Ex", title="Massothérapie sportive dans le Mile-Ex, rue Saint-Urbain | Functional Body Method",
               desc="Massothérapie sportive, posturologie et entraînement dans le Mile-Ex, au 6666, rue Saint-Urbain. Pour le Mile End, la Petite-Patrie et Rosemont. Reçus RMPQ.",
               service="Massothérapie sportive dans le Mile-Ex", area=["Mile-Ex", "Mile End", "La Petite-Patrie", "Montréal"],
               kicker="Mile-Ex · Mile End · Petite-Patrie", h1="Un deuxième studio <em>rue Saint-Urbain.</em>",
               lede="Pour celles et ceux qui vivent ou travaillent dans le Mile-Ex, le Mile End ou la Petite-Patrie : les mêmes séances, plus près de chez vous.",
               facts=["6666, rue Saint-Urbain", "Reçus RMPQ", "Sur rendez-vous"], img="/img/m-table.webp",
               alt="Table de massothérapie au studio",
               sections=[info("Venir au studio", [
                   ("Adresse", "6666, rue Saint-Urbain, Montréal H2S 3H1."),
                   ("Pour qui", "Les gens du Mile-Ex, du Mile End, de la Petite-Patrie et de Rosemont, et les nombreux bureaux du secteur."),
                   ("Horaires", "Sur rendez-vous. Écrivez-moi pour connaître les créneaux à ce studio."),
                   ("Autre studio", "X-Fit Saint-Laurent, 3863, boul. Saint-Laurent, au Plateau.")],
                   "Functional Body Method : Andrés Romero", "Voir sur Google Maps", "Ouvrir →")],
               wa="Bonjour Andrés, j’aimerais réserver au studio Saint-Urbain.",
               quotes=[Q_RUN, Q_LONG],
               faq=[("Comment réserver au studio Saint-Urbain ?", "Écrivez-moi sur WhatsApp ou réservez en ligne et précisez « Saint-Urbain » : je confirme le lieu."),
                    ("Les tarifs sont-ils les mêmes ?", "Oui, les mêmes qu’au Plateau.")]),
    "en": dict(crumb="Mile-Ex", title="Sports massage in Mile-Ex, Saint-Urbain Street | Functional Body Method",
               desc="Sports massage, posturology and training in Mile-Ex, at 6666 Saint-Urbain Street. For Mile End, Little Italy, Petite-Patrie and Rosemont. RMPQ receipts.",
               service="Sports massage in Mile-Ex", area=["Mile-Ex", "Mile End", "La Petite-Patrie", "Montréal"],
               kicker="Mile-Ex · Mile End · Petite-Patrie", h1="A second studio <em>on Saint-Urbain.</em>",
               lede="For people who live or work in Mile-Ex, Mile End or Petite-Patrie: the same sessions, closer to home.",
               facts=["6666 Saint-Urbain St", "RMPQ receipts", "By appointment"], img="/img/m-table.webp",
               alt="Massage table at the studio",
               sections=[info("Getting to the studio", [
                   ("Address", "6666 Saint-Urbain Street, Montreal H2S 3H1."),
                   ("Who it’s for", "People in Mile-Ex, Mile End, Petite-Patrie and Rosemont, and the many offices in the area."),
                   ("Hours", "By appointment. Message me for time slots at this studio."),
                   ("Other studio", "X-Fit Saint-Laurent, 3863 Saint-Laurent Blvd, in the Plateau.")],
                   "Functional Body Method: Andrés Romero", "See on Google Maps", "Open →")],
               wa="Hi Andrés, I’d like to book at the Saint-Urbain studio.",
               quotes=[Q_RUN, Q_LONG],
               faq=[("How do I book at the Saint-Urbain studio?", "Message me on WhatsApp, or book online and mention “Saint-Urbain”: I’ll confirm the location."),
                    ("Are prices the same?", "Yes, the same as in the Plateau.")]),
}

PAGES["downtown"] = {
    "fr": dict(crumb="Centre-ville", title="Massothérapie sportive à domicile et au bureau, centre-ville de Montréal | Functional Body Method",
               desc="Massothérapie sportive et posturologie au centre-ville de Montréal : à domicile, à l’hôtel ou au bureau, Quartier des Spectacles, Vieux-Montréal, Quartier latin. Ou au studio du Plateau, à 10 minutes.",
               service="Massothérapie sportive à domicile au centre-ville", area=["Centre-ville de Montréal", "Quartier des Spectacles", "Vieux-Montréal", "Quartier latin"],
               kicker="Centre-ville · Quartier des Spectacles · Vieux-Montréal", h1="Je viens à vous, <em>au centre-ville.</em>",
               lede="Au bureau, à la maison ou à l’hôtel : j’apporte la table et le matériel. Ou passez au studio du Plateau, à dix minutes en bus.",
               facts=["À domicile et au bureau", "Reçus RMPQ", "Français · English · Español"], img="/img/hero-seance.webp",
               alt="Séance de massothérapie sportive", cta2=("Demander une visite", WA + "?text=" + quote("Bonjour Andrés, j’aimerais une séance à domicile au centre-ville.")),
               wa="Bonjour Andrés, j’aimerais une séance à domicile au centre-ville.",
               sections=[tiles("Trois façons de me voir", "Choisissez ce qui convient à votre journée.", [
                   ("i-home", "À domicile ou à l’hôtel", "J’apporte la table, les draps et le matériel. Idéal après une longue journée ou un voyage."),
                   ("i-desk", "Au bureau", "Pour vous ou votre équipe : voyez la page Entreprises."),
                   ("i-hand", "Au studio du Plateau", "X-Fit Saint-Laurent, 3863, boul. Saint-Laurent, à environ 10 minutes en bus 55.")])],
               quotes=[Q_BACK, Q_ATH],
               faq=[("Quels secteurs couvrez-vous ?", "Tout le centre-ville : Quartier des Spectacles, Quartier latin, Vieux-Montréal, Griffintown, et plus largement Montréal, Laval et Blainville."),
                    ("Combien coûte une séance à domicile ?", "Le tarif à domicile est indiqué sur chaque page de service. Écrivez-moi pour confirmer selon le secteur.")]),
    "en": dict(crumb="Downtown", title="Mobile sports massage downtown Montreal, home and office | Functional Body Method",
               desc="Sports massage and posturology in downtown Montreal: at home, at your hotel or at the office, Quartier des Spectacles, Old Montreal, Latin Quarter. Or at the Plateau studio, 10 minutes away.",
               service="Mobile sports massage downtown Montreal", area=["Downtown Montreal", "Quartier des Spectacles", "Old Montreal", "Latin Quarter"],
               kicker="Downtown · Quartier des Spectacles · Old Montreal", h1="I come to you, <em>downtown.</em>",
               lede="At the office, at home or at your hotel: I bring the table and equipment. Or drop by the Plateau studio, ten minutes away by bus.",
               facts=["Home and office visits", "RMPQ receipts", "Français · English · Español"], img="/img/hero-seance.webp",
               alt="Sports massage session", cta2=("Request a visit", WA + "?text=" + quote("Hi Andrés, I’d like a home session downtown.")),
               wa="Hi Andrés, I’d like a home session downtown.",
               sections=[tiles("Three ways to see me", "Pick what fits your day.", [
                   ("i-home", "At home or at your hotel", "I bring the table, linens and equipment. Ideal after a long day or a trip."),
                   ("i-desk", "At the office", "For you or your team: see the Corporate page."),
                   ("i-hand", "At the Plateau studio", "X-Fit Saint-Laurent, 3863 Saint-Laurent Blvd, about 10 minutes on bus 55.")])],
               quotes=[Q_BACK, Q_ATH],
               faq=[("Which areas do you cover?", "All of downtown: Quartier des Spectacles, Latin Quarter, Old Montreal, Griffintown, and more broadly Montreal, Laval and Blainville."),
                    ("How much is a home session?", "The home rate is shown on each service page. Message me to confirm for your area.")]),
}

EX = {
    "fr": [("Rentrer le menton", "Assis, dos droit : reculez la tête comme pour faire un double menton. 10 fois, 3 secondes."),
           ("Ouvrir la poitrine au cadre de porte", "Avant-bras sur le cadre, avancez doucement. 30 secondes de chaque côté."),
           ("Extension du haut du dos sur la chaise", "Mains derrière la tête, penchez-vous en arrière sur le dossier. 8 fois."),
           ("Étirement de l’avant de la hanche", "Un genou au sol, avancez le bassin. 30 secondes de chaque côté."),
           ("Pont fessier", "Couché sur le dos, poussez les hanches vers le plafond. 12 fois, 2 séries.")],
    "en": [("Chin tuck", "Sitting tall, draw your head back as if making a double chin. 10 times, 3 seconds."),
           ("Doorway chest opener", "Forearm on the door frame, step forward gently. 30 seconds each side."),
           ("Upper-back extension on the chair", "Hands behind your head, lean back over the backrest. 8 times."),
           ("Front-of-hip stretch", "One knee on the floor, shift your hips forward. 30 seconds each side."),
           ("Glute bridge", "Lying on your back, push your hips toward the ceiling. 12 times, 2 sets.")],
}


def guide_section(lang):
    fr = lang == "fr"
    items = "".join(f"<li><span><b>{a}</b><span>{b}</span></span></li>" for a, b in EX[lang])
    pdf = "/guide/guide-dos-bureau.pdf" if fr else "/guide/desk-back-guide.pdf"
    return f'''<section class="band wallband" id="guide">
 <div class="wrap guide">
  <div>
   <h2 style="margin-bottom:18px">{"Les 5 exercices" if fr else "The 5 exercises"}</h2>
   <ol class="ex">{items}</ol>
   <div class="cta" style="margin-top:24px"><a class="btn main" href="{pdf}" download>{"Télécharger le guide (PDF)" if fr else "Download the guide (PDF)"}</a></div>
   <p style="font-size:14px;color:var(--mute);margin-top:14px">{"Arrêtez un exercice s’il provoque une douleur. Si la douleur persiste, consultez un professionnel." if fr else "Stop any exercise that causes pain. If pain persists, see a professional."}</p>
  </div>
  <div class="cover"><small>Functional Body Method</small><strong>{"5 exercices pour le dos et la nuque au bureau" if fr else "5 exercises for your back and neck at the desk"}</strong><span>{"Guide gratuit · 5 minutes par jour" if fr else "Free guide · 5 minutes a day"}</span></div>
 </div>
</section>'''


PAGES["guide"] = {
    "fr": dict(crumb="Guide gratuit", title="Guide gratuit : 5 exercices pour le dos et la nuque au bureau | Functional Body Method",
               desc="Téléchargez gratuitement le guide « 5 exercices pour le dos et la nuque au bureau » d’Andrés Romero, massothérapeute sportif et posturologue à Montréal. 5 minutes par jour.",
               kicker="Guide gratuit", h1="5 minutes par jour <em>pour un dos qui tient.</em>",
               lede="Cinq exercices simples à faire au bureau ou à la maison, choisis pour les gens assis toute la journée. Sans inscription.",
               facts=["PDF gratuit", "5 minutes par jour", "Sans matériel"], img="/img/t-demo.webp",
               alt="Démonstration d’un exercice correctif", cta="Télécharger le guide", cta_href="/guide/guide-dos-bureau.pdf",
               cta2=("Réserver une évaluation", BK),
               sections=[guide_section("fr")]),
    "en": dict(crumb="Free guide", title="Free guide: 5 exercises for your back and neck at the desk | Functional Body Method",
               desc="Download Andrés Romero’s free guide “5 exercises for your back and neck at the desk”. Sports massage therapist and posturologist in Montreal. 5 minutes a day.",
               kicker="Free guide", h1="5 minutes a day <em>for a back that holds up.</em>",
               lede="Five simple exercises for the office or home, chosen for people who sit all day. No sign-up.",
               facts=["Free PDF", "5 minutes a day", "No equipment"], img="/img/t-demo.webp",
               alt="Corrective exercise demonstration", cta="Download the guide", cta_href="/guide/desk-back-guide.pdf",
               cta2=("Book an assessment", BK),
               sections=[guide_section("en")]),
}


def review_section(lang):
    fr = lang == "fr"
    return f'''<section class="band">
 <div class="wrap">
  <div class="revqr"><img src="/img/qr-avis.png" width="600" height="600" alt="{"Code QR vers la page d’avis Google" if fr else "QR code to the Google review page"}">
   <div><h2 style="margin-bottom:10px">{"Deux minutes, et ça change tout" if fr else "Two minutes, and it makes a real difference"}</h2>
   <p class="lede" style="margin:0 0 20px">{"Votre avis aide d’autres personnes qui ont mal à trouver de l’aide près de chez elles." if fr else "Your review helps other people in pain find help near them."}</p>
   <a class="btn main" href="{REVIEW}">{"Laisser un avis sur Google" if fr else "Leave a Google review"}</a></div>
  </div>
 </div>
</section>'''


PAGES["reviews"] = {
    "fr": dict(crumb="Laisser un avis", title="Laisser un avis | Functional Body Method", noindex=True,
               desc="Merci de prendre deux minutes pour laisser un avis Google sur votre séance avec Andrés Romero.",
               kicker="Merci !", h1="Votre séance vous a aidé ? <em>Dites-le en deux minutes.</em>",
               lede="Un avis Google m’aide énormément à me faire connaître à Montréal. Quelques mots suffisent : ce qui vous amenait, et comment vous vous sentez maintenant.",
               facts=["2 minutes", "Compte Google requis"], img="/img/sm-hanche-sourire.webp",
               alt="Cliente souriante pendant une séance", cta="Laisser un avis", cta_href=REVIEW,
               cta2=("Réserver ma prochaine séance", BK), no_ways=True, no_services=True,
               sections=[review_section("fr")]),
    "en": dict(crumb="Leave a review", title="Leave a review | Functional Body Method", noindex=True,
               desc="Thank you for taking two minutes to leave a Google review about your session with Andrés Romero.",
               kicker="Thank you!", h1="Did your session help? <em>Say it in two minutes.</em>",
               lede="A Google review helps me a lot to be found in Montreal. A few words are enough: what brought you in, and how you feel now.",
               facts=["2 minutes", "Google account needed"], img="/img/sm-hanche-sourire.webp",
               alt="Smiling client during a session", cta="Leave a review", cta_href=REVIEW,
               cta2=("Book my next session", BK), no_ways=True, no_services=True,
               sections=[review_section("en")]),
}

CODE = "NOUVELAN15"
END = {"fr": "31 janvier 2027", "en": "January 31, 2027"}


def price_rows(lang):
    fr = lang == "fr"
    rows = [("Massothérapie sportive, 60 min" if fr else "Sports massage, 60 min", 120),
            ("Massothérapie sportive, 90 min" if fr else "Sports massage, 90 min", 150),
            ("Évaluation posturale, 90 min" if fr else "Postural assessment, 90 min", 120),
            ("Entraînement personnel, 60 min" if fr else "Personal training, 60 min", 75)]
    def m(v):
        txt = f"{v:,.2f}".replace(".00", "")
        return (txt.replace(".", ",") + " $") if fr else ("$" + txt)
    tr = "".join(f"<tr><td>{a}</td><td><s>{m(v)}</s></td><td><b>{m(round(v * .85, 2))}</b></td></tr>" for a, v in rows)
    hd = f'<tr><th>{"Séance" if fr else "Session"}</th><th>{"Prix" if fr else "Price"}</th><th>{"Avec le code" if fr else "With the code"}</th></tr>'
    note = "Tarifs en studio, taxes en sus. Le rabais s’applique aussi à domicile." if fr else "Studio rates, plus tax. The discount also applies to home visits."
    return f'''<section class="band wallband">
 <div class="wrap">
  <div class="head"><h2>{"Ce que vous payez" if fr else "What you pay"}</h2><p class="lede">{"15 % de moins sur votre première séance, quel que soit le service." if fr else "15% off your first session, whatever the service."}</p></div>
  <table class="ptable">{hd}{tr}</table>
  <p style="margin-top:12px;font-size:14px;color:var(--mute)">{note}</p>
 </div>
</section>'''


def codebox(lang):
    fr = lang == "fr"
    return (f'<div class="codebox"><div><small>{"Votre code" if fr else "Your code"}</small><b>{CODE}</b></div>'
            f'<button type="button" onclick="try{{navigator.clipboard.writeText(\'{CODE}\');this.textContent=\'{"Copié ✓" if fr else "Copied ✓"}\'}}catch(e){{}}">{"Copier" if fr else "Copy"}</button></div>')


PAGES["promo"] = {
    "fr": dict(crumb="Offre du Nouvel An", title="Offre du Nouvel An : 15 % sur votre première séance | Functional Body Method",
               desc="Nouvel An 2027 : 15 % sur votre première séance de massothérapie sportive, de posturologie ou d’entraînement avec Andrés Romero à Montréal. Code NOUVELAN15, jusqu’au 31 janvier 2027.",
               kicker="Offre du Nouvel An", h1="2027, l’année où la douleur <em>ne décide plus.</em>",
               lede="Pour bien commencer l’année : 15 % sur votre première séance, en massothérapie sportive, en posturologie ou en entraînement.",
               facts=["-15 % première séance", "Jusqu’au 31 janvier 2027", "Reçus RMPQ"], img="/img/hero-seance.webp",
               alt="Séance de massothérapie sportive au studio", cta="Réserver avec le code",
               cta2=("WhatsApp", WA + "?text=" + quote(f"Bonjour Andrés, j’aimerais réserver ma première séance avec le code {CODE}.")),
               wa=f"Bonjour Andrés, j’aimerais réserver ma première séance avec le code {CODE}.",
               sections=[f'''<section class="band book"><div class="wrap"><div class="head"><h2>Votre code</h2><p class="lede">Inscrivez-le dans le champ « Code promo » en réservant.</p></div>{codebox("fr")}<p style="color:var(--muteD);font-size:14px;margin:8px 0 0">Valable pour les nouveaux clients, sur la première séance, jusqu’au {END["fr"]}. Non cumulable avec les forfaits ni avec un autre code.</p></div></section>''',
                         price_rows("fr"),
                         steps("En trois étapes", [("Choisissez un créneau", "En ligne, du lundi au samedi, au studio ou à domicile."),
                                                   (f"Inscrivez {CODE}", "Dans le champ « Code promo » du formulaire de réservation."),
                                                   ("Payez 15 % de moins", "Le rabais est appliqué au paiement de votre première séance.")], "fr")],
               quotes=[Q_BACK, Q_ATH],
               faq=[("Qui peut profiter de l’offre ?", "Toute personne qui n’a jamais eu de séance avec moi."),
                    ("Jusqu’à quand ?", "Réservez avec le code jusqu’au 31 janvier 2027. La séance peut avoir lieu un peu plus tard : écrivez-moi."),
                    ("Est-ce valable à domicile ?", "Oui, le rabais s’applique aussi au tarif à domicile."),
                    ("Puis-je l’offrir en cadeau ?", "Oui : écrivez-moi sur WhatsApp et je prépare une carte-cadeau avec le rabais."),
                    ("Les séances sont-elles remboursées ?", "Je remets des reçus RMPQ pour la massothérapie. Vérifiez votre couverture auprès de votre assureur.")]),
    "en": dict(crumb="New Year offer", title="New Year offer: 15% off your first session | Functional Body Method",
               desc="New Year 2027: 15% off your first sports massage, posturology or training session with Andrés Romero in Montreal. Code NOUVELAN15, until January 31, 2027.",
               kicker="New Year offer", h1="2027, the year pain <em>stops calling the shots.</em>",
               lede="Start the year right: 15% off your first session, in sports massage, posturology or training.",
               facts=["15% off first session", "Until January 31, 2027", "RMPQ receipts"], img="/img/hero-seance.webp",
               alt="Sports massage session at the studio", cta="Book with the code",
               cta2=("WhatsApp", WA + "?text=" + quote(f"Hi Andrés, I’d like to book my first session with the code {CODE}.")),
               wa=f"Hi Andrés, I’d like to book my first session with the code {CODE}.",
               sections=[f'''<section class="band book"><div class="wrap"><div class="head"><h2>Your code</h2><p class="lede">Enter it in the “Promo code” field when booking.</p></div>{codebox("en")}<p style="color:var(--muteD);font-size:14px;margin:8px 0 0">Valid for new clients, on the first session, until {END["en"]}. Not combinable with packages or another code.</p></div></section>''',
                         price_rows("en"),
                         steps("In three steps", [("Pick a time slot", "Online, Monday to Saturday, at the studio or at home."),
                                                  (f"Enter {CODE}", "In the “Promo code” field of the booking form."),
                                                  ("Pay 15% less", "The discount is applied when you pay for your first session.")], "en")],
               quotes=[Q_BACK, Q_ATH],
               faq=[("Who can use the offer?", "Anyone who has never had a session with me."),
                    ("Until when?", "Book with the code until January 31, 2027. The session itself can be a bit later: message me."),
                    ("Does it apply to home visits?", "Yes, the discount also applies to the home rate."),
                    ("Can I give it as a gift?", "Yes: message me on WhatsApp and I’ll prepare a gift card with the discount."),
                    ("Are sessions covered by insurance?", "I provide RMPQ receipts for massage therapy. Check your coverage with your insurer.")]),
}


CODE_NY = "NOUVEL15"
NY_END = {"fr": "31 janvier 2027", "en": "January 31, 2027"}


def offer_section(lang):
    fr = lang == "fr"
    rows = [("Massothérapie sportive, 60 min" if fr else "Sports massage, 60 min", 120),
            ("Évaluation posturale, 90 min" if fr else "Postural assessment, 90 min", 120),
            ("Massothérapie sportive, 90 min" if fr else "Sports massage, 90 min", 150),
            ("Entraînement personnel, 60 min" if fr else "Personal training, 60 min", 75)]
    def m(v):
        return (f"{v:.2f}".replace(".", ",").replace(",00", "") + " $") if fr else ("$" + f"{v:.2f}".replace(".00", ""))
    tr = "".join(f"<tr><td>{a}</td><td><s>{m(v)}</s></td><td>{m(round(v * 0.85, 2))}</td></tr>" for a, v in rows)
    head = ("<tr><th>Séance</th><th>Prix</th><th>Avec NOUVEL15</th></tr>" if fr else "<tr><th>Session</th><th>Price</th><th>With NOUVEL15</th></tr>")
    return f'''<section class="band wallband" id="code">
 <div class="wrap offerg">
  <div>
   <h2 style="margin-bottom:18px">{"Votre code" if fr else "Your code"}</h2>
   <div class="codebox"><div><small>{"Code promo" if fr else "Promo code"}</small><b>{CODE_NY}</b></div><button type="button" data-c="{CODE_NY}" onclick="try{{navigator.clipboard.writeText(this.dataset.c);this.textContent=\'{"Copié ✓" if fr else "Copied ✓"}\'}}catch(e){{}}">{"Copier" if fr else "Copy"}</button></div>
   <p style="font-size:15px;color:var(--mute);max-width:52ch">{"Inscrivez ce code dans le champ « Code promo » en réservant en ligne, ou mentionnez-le sur WhatsApp. Le rabais est appliqué au paiement." if fr else "Enter this code in the “Promo code” field when booking online, or mention it on WhatsApp. The discount is applied at payment."}</p>
   <ol class="ex" style="margin-top:20px">
    <li><span><b>{"Choisissez votre séance" if fr else "Pick your session"}</b><span>{"Massage, évaluation posturale ou entraînement." if fr else "Massage, postural assessment or training."}</span></span></li>
    <li><span><b>{"Inscrivez " if fr else "Enter "}{CODE_NY}</b><span>{"Dans « Code promo » au moment de réserver." if fr else "In “Promo code” when you book."}</span></span></li>
    <li><span><b>{"Payez 15 % de moins" if fr else "Pay 15% less"}</b><span>{"Sur votre première séance." if fr else "On your first session."}</span></span></li>
   </ol>
  </div>
  <div>
   <h2 style="margin-bottom:18px">{"Ce que vous économisez" if fr else "What you save"}</h2>
   <table class="vtable">{head}{tr}</table>
   <p style="margin-top:12px;font-size:14px;color:var(--mute)">{"Tarifs en studio, taxes en sus. À domicile : 15 % sur le tarif à domicile." if fr else "Studio rates, taxes extra. At home: 15% off the home rate."}</p>
  </div>
 </div>
</section>'''


PAGES["promo"] = {
    "fr": dict(crumb="Offre du Nouvel An", title="Offre du Nouvel An : 15 % sur votre première séance | Functional Body Method",
               desc="Nouvelle année, nouveau départ : 15 % sur votre première séance de massothérapie sportive, posturologie ou entraînement avec Andrés Romero à Montréal. Code NOUVEL15, jusqu’au 31 janvier 2027.",
               kicker="Offre du Nouvel An 2027", h1="Nouvelle année. <em>Nouveau départ pour votre corps.</em>",
               lede="Commencez 2027 sans cette douleur qui traîne depuis des mois : 15 % sur votre première séance, massage, posturologie ou entraînement.",
               facts=["-15 % · code NOUVEL15", "Réservez d’ici le 31 janvier 2027", "Nouveaux clients"], img="/img/sm-hanche-sourire.webp",
               alt="Séance de massothérapie sportive au studio", cta="Réserver avec NOUVEL15", cta2=("Voir le code", "#code"),
               wa="Bonjour Andrés, j’aimerais réserver ma première séance avec le code NOUVEL15.",
               sections=[offer_section("fr")], quotes=[Q_BACK, Q_ATH],
               faq=[("Qui peut profiter de l’offre ?", "Les nouveaux clients, sur leur première séance : massothérapie sportive, évaluation posturale ou entraînement personnel."),
                    ("Jusqu’à quand ?", "Réservez d’ici le 31 janvier 2027. La séance peut avoir lieu jusqu’au 28 février 2027."),
                    ("Est-ce cumulable ?", "Non, l’offre ne se cumule pas avec un autre rabais ou un forfait."),
                    ("Les massages sont-ils remboursés ?", "Je remets des reçus RMPQ pour la massothérapie. Vérifiez votre couverture auprès de votre assureur."),
                    ("Où se passent les séances ?", "Chez X-Fit Saint-Laurent (3863, boul. Saint-Laurent, studio 201), au 6666, rue Saint-Urbain, ou à domicile.")]),
    "en": dict(crumb="New Year offer", title="New Year offer: 15% off your first session | Functional Body Method",
               desc="New year, fresh start: 15% off your first sports massage, posturology or training session with Andrés Romero in Montreal. Code NOUVEL15, until January 31, 2027.",
               kicker="New Year offer 2027", h1="New year. <em>A fresh start for your body.</em>",
               lede="Start 2027 without the pain that’s been dragging on for months: 15% off your first session, massage, posturology or training.",
               facts=["15% off · code NOUVEL15", "Book by January 31, 2027", "New clients"], img="/img/sm-hanche-sourire.webp",
               alt="Sports massage session at the studio", cta="Book with NOUVEL15", cta2=("See the code", "#code"),
               wa="Hi Andrés, I’d like to book my first session with the code NOUVEL15.",
               sections=[offer_section("en")], quotes=[Q_BACK, Q_ATH],
               faq=[("Who is the offer for?", "New clients, on their first session: sports massage, postural assessment or personal training."),
                    ("Until when?", "Book by January 31, 2027. The session can take place until February 28, 2027."),
                    ("Can it be combined?", "No, the offer can’t be combined with another discount or package."),
                    ("Are massages covered by insurance?", "I provide RMPQ receipts for massage therapy. Check your coverage with your insurer."),
                    ("Where are sessions held?", "At X-Fit Saint-Laurent (3863 Saint-Laurent Blvd, Studio 201), at 6666 Saint-Urbain Street, or at home.")]),
}

if __name__ == "__main__":
    n = 0
    for key, langs in PAGES.items():
        for lang, d in langs.items():
            P.write(P.URL[key][lang], page(lang, key, d)); n += 1
    # ancienne promotion (expirée) : redirection vers l’offre en cours
    for old, lang in (("/parcours-postural/", "fr"), ("/en/postural-program/", "en")):
        new = P.URL["promo"][lang]
        P.write(old, f'''<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>Functional Body Method</title>
<meta name="robots" content="noindex, follow"><link rel="canonical" href="{SITE}{new}">
<meta http-equiv="refresh" content="0; url={new}"></head><body><p><a href="{new}">{"Voir l’offre en cours" if lang == "fr" else "See the current offer"}</a></p></body></html>
''')
    print(n, "pages")
