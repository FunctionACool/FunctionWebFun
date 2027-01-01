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

LPV = "20261231a"
STYLE = ""

L = {
    "fr": dict(book="Réserver une séance", ask="Écrire sur WhatsApp", faq="Questions fréquentes", home="Accueil",
               ways_h="Prêt à vous sentir mieux ?", ways_p="Réservez en une minute, en ligne, sur WhatsApp ou par téléphone.",
               w1h="Réserver en ligne", w1p="Choisissez un créneau, du lundi au samedi.", w1g="Voir les disponibilités →",
               w2h="WhatsApp", w2p="Un message, et je vous propose des créneaux.", w2g="Écrire à Andrés →",
               w3h="Appeler", w3p="(514) 233-7525", w3g="Appeler →",
               svc_h="Trois façons de vous aider", svc_p="Soulager d’abord, renforcer ensuite. Ou les deux.", more="Découvrir →",
               m_h="Massothérapie sportive", m_p="Libérer en profondeur ce qui tire. Reçus RMPQ.",
               p_h="Posturologie", p_p="Trouver ce qui compense et pourquoi la douleur revient.",
               t_h="Entraînement personnel", t_p="Renforcer pour que le résultat tienne.",
               step="Étape", rev="Avis Google", q_h="Ce qu’en disent mes clients", faq_p="Les réponses aux questions qu’on me pose le plus.",
               sp_k="Avec qui vous travaillez", sp_h="Un seul thérapeute, <em>du début à la fin.</em>",
               sp_p="Andrés Romero est massothérapeute sportif, posturologue et entraîneur. Il évalue, traite et vous renforce : pas de relais entre trois professionnels, une seule méthode.",
               sp_l=["Évaluation posturale à chaque première séance", "Massothérapie sportive en profondeur, reçus RMPQ", "Exercices simples pour que le résultat tienne", "Français, anglais et espagnol"],
               st=[("5,0 ★", "sur Google"), ("3", "services"), ("2", "studios + domicile")], proof=["<b>5,0</b> sur Google", "Reçus <b>RMPQ</b>", "Plateau-Mont-Royal ou à domicile", "Du lundi au samedi"]),
    "en": dict(book="Book a session", ask="Message on WhatsApp", faq="FAQ", home="Home",
               ways_h="Ready to feel better?", ways_p="Book in one minute, online, on WhatsApp or by phone.",
               w1h="Book online", w1p="Pick a time slot, Monday to Saturday.", w1g="See availability →",
               w2h="WhatsApp", w2p="Send a message and I’ll suggest times.", w2g="Message Andrés →",
               w3h="Call", w3p="(514) 233-7525", w3g="Call →",
               svc_h="Three ways to help", svc_p="Relieve first, strengthen next. Or both.", more="Learn more →",
               m_h="Sports massage", m_p="Release what’s pulling, in depth. RMPQ receipts.",
               p_h="Posturology", p_p="Find what compensates and why the pain comes back.",
               t_h="Personal training", t_p="Get stronger so the result lasts.",
               step="Step", rev="Google review", q_h="What my clients say", faq_p="Answers to the questions I get most.",
               sp_k="Who you work with", sp_h="One therapist, <em>from start to finish.</em>",
               sp_p="Andrés Romero is a sports massage therapist, posturologist and personal trainer. He assesses, treats and strengthens you: no hand-offs between three professionals, one method.",
               sp_l=["Postural assessment at every first session", "In-depth sports massage, RMPQ receipts", "Simple exercises so the result lasts", "French, English and Spanish"],
               st=[("5.0 ★", "on Google"), ("3", "services"), ("2", "studios + home")], proof=["<b>5.0</b> on Google", "<b>RMPQ</b> receipts", "Plateau-Mont-Royal or at home", "Monday to Saturday"]),
}

# Avis Google réels (fiche Functional Body Method : Andrés Romero)
Q_RUN = "I run a lot, and his deep tissue work keeps my legs fresh, aligned, and injury-free. He pinpoints tight spots instantly."
Q_BACK = "Andrés was warm, patient, and effective at understanding and alleviating my back pain. He got me back in the gym pain-free and with better range of motion."
Q_ATH = "Andres really knows his anatomy, he easily found all my trigger points and patiently worked through each one to release the built-up pain."
Q_LONG = "He has endless patience and will encourage you to keep pushing forward. The combination of personal trainer and massage therapist is a good one but he is exceptional."
Q_DESK = "Je n’ai plus cette douleur lancinante en tapant au clavier."



GLOW = ('<svg class="glow" viewBox="0 0 800 900" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">'
        '<path d="M820,110 H660 V250 H540 V400 H690 V560 H570 V720 H430"/><circle cx="430" cy="720" r="6"/></svg>')

REVEAL = """<script>(()=>{if(!('IntersectionObserver'in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
const els=[...document.querySelectorAll('.lhead,.gcard,.lcard,.lsteps li,.lquotes figure,.lprice,.lsvc a,.lex li,.lsplit figure,.lsplit .txt,.lseo>div,.lcode,.lway,.lfaq details,.linfo>*,.lrev,.lcover')];
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
els.forEach(el=>{const sib=[...el.parentElement.children].indexOf(el);el.classList.add('rv');el.style.transitionDelay=(Math.min(sib,5)*80)+'ms';io.observe(el)})})();</script>"""


def head2(h, p, kick=None):
    k = f'<div class="kick2">{kick}</div>' if kick else ""
    pp = f'<p class="lede">{p}</p>' if p else "<div></div>"
    return f'<div class="lhead">{k}<h2>{h}</h2>{pp}</div>'


def ways(lang, wa_text=None):
    t = L[lang]
    wa = WA + (f"?text={quote(wa_text)}" if wa_text else "")
    return f'''<section class="band lfinal" id="reserver">
 <div class="wrap">
  <div class="top"><h2>{t["ways_h"]}</h2><p>{t["ways_p"]}</p></div>
  <div class="lways">
   <a class="lway main" href="{BK}"><svg class="ic" aria-hidden="true"><use href="#i-cal"/></svg><h3>{t["w1h"]}</h3><p>{t["w1p"]}</p><span class="go">{t["w1g"]}</span></a>
   <a class="lway" href="{wa}"><svg class="ic" aria-hidden="true"><use href="#i-chat"/></svg><h3>{t["w2h"]}</h3><p>{t["w2p"]}</p><span class="go">{t["w2g"]}</span></a>
   <a class="lway" href="tel:+15142337525"><svg class="ic" aria-hidden="true"><use href="#i-phone2"/></svg><h3>{t["w3h"]}</h3><p>{t["w3p"]}</p><span class="go">{t["w3g"]}</span></a>
  </div>
 </div>
</section>'''


def services(lang):
    t = L[lang]
    U = P.URL
    cards = [(U["massage"][lang], "/img/sm-dos.webp", t["m_h"], t["m_p"]), (U["posture"][lang], "/img/m-mur.webp", t["p_h"], t["p_p"]),
             (U["training"][lang], "/img/t-poulie.webp", t["t_h"], t["t_p"])]
    cc = "".join(f'<a href="{u}"><img src="{im}" width="1400" height="933" loading="lazy" alt="{esc(h)}"><div><h3>{h}</h3><p>{p}</p><span class="go">{t["more"]}</span></div></a>' for u, im, h, p in cards)
    return f'<section class="band ldark"><div class="wrap">{head2(t["svc_h"], t["svc_p"])}<div class="lsvc">{cc}</div></div></section>'


def split(lang, img, alt):
    t = L[lang]
    st = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in t["st"])
    li = "".join(f"<li>{x}</li>" for x in t["sp_l"])
    return f'''<section class="band ldark lsplit">
 <div class="wrap">
  <figure><img src="{img}" width="1000" height="1250" loading="lazy" alt="{esc(alt)}"></figure>
  <div class="txt">
   <div class="kick2" style="color:var(--blue2);margin-bottom:18px">{t["sp_k"]}</div>
   <h2>{t["sp_h"].replace("<em>", '<em style="font-style:normal;color:var(--blue2)">')}</h2>
   <p class="lede" style="margin-top:20px">{t["sp_p"]}</p>
   <div class="stats">{st}</div>
   <ul>{li}</ul>
   <div class="cta"><a class="btn main" href="{BK}">{t["book"]}</a></div>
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
                      "inLanguage": "fr-CA" if lang == "fr" else "en-CA", "about": {"@id": SITE + "/#business"},
                      "primaryImageOfPage": SITE + d["img"], "keywords": ", ".join(d.get("kw", []))}]
    if d.get("faq"):
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]})
    if d.get("service"):
        graph.append({"@type": "Service", "name": d["service"], "serviceType": d["service"], "description": d["desc"],
                      "provider": {"@id": SITE + "/#business"}, "areaServed": d.get("area", ["Montréal"]),
                      "audience": {"@type": "Audience", "audienceType": d.get("audience", d["crumb"])},
                      **({"offers": d["offers"]} if d.get("offers") else {})})
    graph.extend(d.get("ld_extra", []))
    ld = {"@context": "https://schema.org", "@graph": graph}
    h = P.head(lang, key, d["title"], d["desc"], ld)
    if d.get("noindex"):
        h = h.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex, follow">')
    h = h.replace(f'{SITE}/img/og-functional-body-method.jpg', SITE + d.get("og", "/img/og-functional-body-method.jpg"))
    h = h.replace("</head>", f'<link rel="stylesheet" href="/assets/lp.css?v={LPV}">\n<link rel="preload" as="image" href="{d["img"]}">\n</head>', 1)
    h = h.replace("<body>", '<body class="lp">', 1)
    if EXTRA:
        h = h.replace("</symbol>\n</svg>", "</symbol>" + EXTRA + "\n</svg>", 1)
    h1 = d["h1"].replace(" ?", "\u00a0?").replace(" !", "\u00a0!") if lang == "fr" else d["h1"]
    proof = "".join(f"<span>{x}</span>" for x in d.get("proof", t["proof"]))
    badge = f'<div class="lbadge{" long" if len(d["badge"][0]) > 4 else ""}" aria-hidden="true"><div><b>{d["badge"][0]}</b><span>{d["badge"][1]}</span></div></div>' if d.get("badge") else ""
    cta2 = d.get("cta2", (t["ask"], WA))
    body = f'''<section class="lh">
 <img class="bg" src="{d["img"]}" width="1400" height="933" fetchpriority="high" alt="{esc(d["alt"])}">
 <img class="walls" src="/assets/hero-walls.svg" width="1600" height="900" alt="" aria-hidden="true">
 {GLOW}
 {badge}
 <div class="wrap lin">
  <nav class="crumbs" aria-label="Fil d’Ariane"><a href="{P.URL["home"][lang]}">{t["home"]}</a> › {d["crumb"]}</nav>
  <div class="kick">{d["kicker"]}</div>
  <h1>{h1}</h1>
  <p class="lede">{d["lede"]}</p>
  <div class="cta"><a class="btn main" href="{d.get("cta_href", BK)}">{d.get("cta", t["book"])}</a><a class="btn ghost" href="{cta2[1]}">{cta2[0]}</a></div>
 </div>
 <div class="wrap" style="width:100%"><div class="proof">{proof}</div></div>
</section>
'''
    for sec in d["sections"]:
        body += sec + "\n"
    if not d.get("no_split"):
        body += split(lang, d.get("img2", "/img/andres-v.webp"), "Andrés Romero, massothérapeute sportif et posturologue à Montréal" if lang == "fr" else "Andrés Romero, sports massage therapist and posturologist in Montreal") + "\n"
    if d.get("quotes"):
        o, c = ("« ", " »") if lang == "fr" else ("“", "”")
        qs = "".join(f'<figure><div class="stars" aria-label="5/5">★★★★★</div><blockquote>{o}{esc(q)}{c}</blockquote><figcaption>{t["rev"]} · 5,0 ★</figcaption></figure>' for q in d["quotes"])
        body += f'<section class="band lwall"><div class="wrap">{head2(d.get("quotes_h", t["q_h"]), None)}<div class="lquotes">{qs}</div></div></section>\n'
    if d.get("faq"):
        faqs = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in d["faq"])
        body += f'<section class="band lpaper lfaq" id="faq-s"><div class="wrap"><div><h2>{t["faq"]}</h2><p class="lede" style="margin-top:16px">{t["faq_p"]}</p></div><div>{faqs}</div></div></section>\n'
    if not d.get("no_services"):
        body += services(lang) + "\n"
    if not d.get("no_ways"):
        body += ways(lang, d.get("wa")) + "\n"
    foot = re.sub(r'<section class="band final">.*?</section>\s*', '', P.footer(lang), count=1, flags=re.S)
    return h + body + REVEAL + foot


def tiles(h, p, items, wall=True, kick=None):
    tl = "".join(f'<div class="gcard"><svg class="ic" aria-hidden="true"><use href="#{ic}"/></svg><h3>{a}</h3><p>{b}</p></div>' for ic, a, b in items)
    return f'<section class="band ldark"><div class="wrap">{head2(h, p, kick)}<div class="gcards">{tl}</div></div></section>'


def steps(h, items, lang, p=None):
    st = "".join(f'<li><span class="num">{i}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(items, 1))
    return f'<section class="band lpaper"><div class="wrap">{head2(h, p)}<ol class="lsteps">{st}</ol></div></section>'


def formats(h, p, items):
    fm = "".join(f'<div class="lcard"><span class="n">0{i}</span><svg class="ic" aria-hidden="true"><use href="#{ic}"/></svg><h3>{a}</h3><p>{b}</p></div>' for i, (ic, a, b) in enumerate(items, 1))
    return f'<section class="band lwall"><div class="wrap">{head2(h, p)}<div class="lcards">{fm}</div></div></section>'


def info(h, rows, map_title, map_sub, map_go):
    dl = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows)
    return f'''<section class="band lpaper">
 <div class="wrap">
  {head2(h, None)}
  <div class="linfo"><dl>{dl}</dl><a class="lmap" href="{MAPS}"><b>{map_title}</b><p>{map_sub}</p><span>{map_go}</span></a></div>
 </div>
</section>'''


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
    return f'''<section class="band lwall" id="guide">
 <div class="wrap">
  {head2("Les 5 exercices du guide" if fr else "The 5 exercises in the guide", "Cinq minutes, sans matériel, à faire une fois le matin et une fois en fin d’après-midi." if fr else "Five minutes, no equipment, once in the morning and once late in the afternoon.")}
  <div class="lguide">
   <div>
    <ol class="lex">{items}</ol>
    <div class="cta"><a class="btn main" href="{pdf}" download>{"Télécharger le guide gratuit (PDF)" if fr else "Download the free guide (PDF)"}</a><a class="btn ghost" href="{BK}">{"Réserver une évaluation" if fr else "Book an assessment"}</a></div>
    <p style="font-size:14px;color:var(--mute);margin-top:16px">{"Arrêtez un exercice s’il provoque une douleur. Si la douleur persiste, consultez un professionnel." if fr else "Stop any exercise that causes pain. If pain persists, see a professional."}</p>
   </div>
   <a class="lcover" href="{pdf}" download><img src="/img/t-demo.webp" width="1400" height="933" loading="lazy" alt=""><em>PDF</em><small>Functional Body Method</small><strong>{"5 exercices pour le dos et la nuque au bureau" if fr else "5 exercises for your back and neck at the desk"}</strong><span>{"Guide gratuit · 2 pages · 5 minutes par jour" if fr else "Free guide · 2 pages · 5 minutes a day"}</span></a>
  </div>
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
    return f'''<section class="band lwall">
 <div class="wrap">
  <div class="lrev"><img src="/img/qr-avis.png" width="600" height="600" alt="{"Code QR vers la page d’avis Google" if fr else "QR code to the Google review page"}">
   <div><h2 style="margin-bottom:12px">{"Deux minutes, et ça change tout" if fr else "Two minutes, and it makes a real difference"}</h2>
   <p class="lede" style="margin:0 0 24px">{"Votre avis aide d’autres personnes qui ont mal à trouver de l’aide près de chez elles. Scannez le code avec votre téléphone ou cliquez sur le bouton." if fr else "Your review helps other people in pain find help near them. Scan the code with your phone or click the button."}</p>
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

CODE_NY = "NEW2027"
NY_END = {"fr": "31 janvier 2027", "en": "January 31, 2027"}


def offer_section(lang):
    fr = lang == "fr"
    rows = [("Massothérapie sportive · 60 min" if fr else "Sports massage · 60 min", 120),
            ("Évaluation posturale · 90 min" if fr else "Postural assessment · 90 min", 120),
            ("Massothérapie sportive · 90 min" if fr else "Sports massage · 90 min", 150),
            ("Entraînement personnel · 60 min" if fr else "Personal training · 60 min", 75)]

    def m(v):
        return (f"{v:.2f}".replace(".", ",").replace(",00", "") + " $") if fr else ("$" + f"{v:.2f}".replace(".00", ""))
    save = "Vous économisez" if fr else "You save"
    cards = "".join(f'<div class="lprice"><h3>{a}</h3><s>{m(v)}</s><b>{m(round(v * 0.85, 2))}</b><small>{save} {m(round(v * 0.15, 2))}</small></div>' for a, v in rows)
    copied = "Copié ✓" if fr else "Copied ✓"
    return f'''<section class="band ldark" id="code">
 <div class="wrap">
  {head2("15 % de moins sur votre première séance" if fr else "15% off your first session", "Tarifs en studio, taxes en sus. À domicile : 15 % sur le tarif à domicile." if fr else "Studio rates, taxes extra. At home: 15% off the home rate.", "Massage, posturologie ou entraînement" if fr else "Massage, posturology or training")}
  <div class="lprices">{cards}</div>
  <div class="lcode">
   <div><small>{"Votre code promo" if fr else "Your promo code"}</small><div class="c">{CODE_NY}</div>
   <p>{"Inscrivez-le dans le champ « Code promo » en réservant en ligne, ou mentionnez-le sur WhatsApp. Réservez d’ici le 31 janvier 2027." if fr else "Enter it in the “Code promo” field when booking online, or mention it on WhatsApp. Book by January 31, 2027."}</p></div>
   <button type="button" onclick="try{{navigator.clipboard.writeText('{CODE_NY}');this.textContent='{copied}'}}catch(e){{}}">{"Copier le code" if fr else "Copy the code"}</button>
  </div>
 </div>
</section>'''




def ny_seo(lang):
    fr = lang == "fr"
    U = P.URL
    if fr:
        blocks = [("Massage sportif en promotion à Montréal",
                   f"Les Fêtes laissent des traces : des heures assis en voiture ou en avion, moins de mouvement, plus de stress. Janvier est le bon moment pour une <a href=\"{U['massage']['fr']}\">massothérapie sportive</a> à prix réduit qui relâche en profondeur la nuque, le dos et les hanches, au studio du Plateau-Mont-Royal ou à domicile."),
                  ("Une douleur récente au dos, au cou ou aux épaules ?",
                   f"Un torticolis au réveil, un bas du dos qui bloque après avoir pelleté, des épaules qui montent devant l’ordinateur : on commence par une <a href=\"{U['posture']['fr']}\">évaluation posturale</a> pour trouver ce qui compense, puis on traite. Si la douleur relève d’un médecin ou d’un physiothérapeute, je vous le dis et je vous réfère."),
                  ("Entraînement personnel du Nouvel An, sans blessure",
                   f"Bonne résolution : se remettre en forme. Pour qu’elle tienne plus de trois semaines, on reprend progressivement, avec un <a href=\"{U['training']['fr']}\">entraînement personnel</a> adapté à votre corps, lui aussi à 15 % de rabais pour la première séance. Pas un gym bro : un guide pour votre corps."),
                  ("Bureau, course, danse, entreprises",
                   f"Je traite surtout les douleurs liées au <a href=\"{U['desk']['fr']}\">travail de bureau</a>, à la <a href=\"{U['runners']['fr']}\">course</a> et à la <a href=\"{U['dancers']['fr']}\">danse</a>. Pour une équipe, voyez l’offre <a href=\"{U['corporate']['fr']}\">entreprises</a>. Reçus RMPQ pour les assurances.")]
        h, p = "Pourquoi commencer en janvier", "Ce que les gens cherchent en début d’année, et comment je peux aider."
    else:
        blocks = [("Discounted sports massage in Montreal",
                   f"The holidays leave a mark: hours sitting in the car or on a plane, less movement, more stress. January is the right time for a discounted <a href=\"{U['massage']['en']}\">sports massage</a> that releases your neck, back and hips in depth, at the Plateau-Mont-Royal studio or at home."),
                  ("Recent back, neck or shoulder pain?",
                   f"A stiff neck when you wake up, a lower back that locks after shovelling snow, shoulders creeping up at the computer: we start with a <a href=\"{U['posture']['en']}\">postural assessment</a> to find what compensates, then we treat it. If the pain is a matter for a doctor or physiotherapist, I’ll tell you and refer you."),
                  ("New Year personal training, without injury",
                   f"New Year’s resolution: get back in shape. To make it last more than three weeks, we restart gradually, with <a href=\"{U['training']['en']}\">personal training</a> adapted to your body, also 15% off for the first session. Not a gym bro: a guide for your body."),
                  ("Desk work, running, dance, companies",
                   f"I mostly treat pain linked to <a href=\"{U['desk']['en']}\">desk work</a>, <a href=\"{U['runners']['en']}\">running</a> and <a href=\"{U['dancers']['en']}\">dance</a>. For a team, see the <a href=\"{U['corporate']['en']}\">corporate</a> offer. RMPQ receipts for insurance.")]
        h, p = "Why start in January", "What people look for at the start of the year, and how I can help."
    items = "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in blocks)
    return f'<section class="band lpaper"><div class="wrap">{head2(h, p)}<div class="lseo">{items}</div></div></section>'



def ny_offers(lang):
    rows = [("Massothérapie sportive 60 min" if lang == "fr" else "Sports massage 60 min", 120),
            ("Évaluation posturale 90 min" if lang == "fr" else "Postural assessment 90 min", 120),
            ("Massothérapie sportive 90 min" if lang == "fr" else "Sports massage 90 min", 150),
            ("Entraînement personnel 60 min" if lang == "fr" else "Personal training 60 min", 75)]
    return [{"@type": "Offer", "name": f"{a} (-15 %)", "price": f"{round(v * .85, 2):.2f}", "priceCurrency": "CAD",
             "validFrom": "2026-12-30", "validThrough": "2027-01-31", "url": SITE + P.URL["promo"][lang],
                          "availability": "https://schema.org/InStock"} for a, v in rows]


PAGES["promo"] = {
    "fr": dict(crumb="Offre du Nouvel An", title="Promotion massage Montréal : -15 % pour le Nouvel An 2027 | Functional Body Method",
               desc="Promotion du Nouvel An à Montréal : 15 % sur votre premier massage sportif, évaluation posturale ou entraînement. Douleur au dos, au cou ou aux épaules ? Plateau-Mont-Royal ou à domicile. Code NEW2027.",
               service="Massothérapie sportive à Montréal : promotion du Nouvel An", area=["Montréal", "Plateau-Mont-Royal", "Mile End", "Centre-ville"], audience="Nouveaux clients", offers=ny_offers("fr"),
               kicker="Promotion massage Montréal · Nouvel An 2027", h1="Nouvelle année. <em>Nouveau départ pour votre corps.</em>",
               lede="Commencez 2027 sans cette douleur au dos, au cou ou aux épaules : 15 % sur votre première séance de massothérapie sportive, de posturologie ou d’entraînement à Montréal.",
               facts=["-15 % · code NEW2027", "Réservez d’ici le 31 janvier 2027", "Nouveaux clients"], img="/img/sm-hanche-sourire.webp",
               alt="Séance de massothérapie sportive au studio", cta="Réserver avec NEW2027", cta2=("Voir le code", "#code"),
               wa="Bonjour Andrés, j’aimerais réserver ma première séance avec le code NEW2027.",
               sections=[offer_section("fr"), ny_seo("fr")], quotes=[Q_BACK, Q_ATH],
               faq=[("Où trouver un bon massage sportif à Montréal en janvier ?", "Chez Functional Body Method, au studio X-Fit Saint-Laurent (3863, boul. Saint-Laurent, Plateau-Mont-Royal), au 6666, rue Saint-Urbain, ou à domicile. 5,0 ★ sur Google et 15 % de rabais sur la première séance jusqu’au 31 janvier 2027."),
                    ("Un massage aide-t-il pour une douleur récente ?", "Pour une tension ou une raideur récente (torticolis, bas du dos bloqué, épaules tendues), oui, souvent. Pour une blessure aiguë, une chute ou une douleur avec engourdissements, consultez d’abord un médecin : je vous référerai au besoin."),
                    ("Qui peut profiter de l’offre ?", "Les nouveaux clients, sur leur première séance : massothérapie sportive, évaluation posturale ou entraînement personnel."),
                    ("Jusqu’à quand ?", "Réservez d’ici le 31 janvier 2027. La séance peut avoir lieu jusqu’au 28 février 2027."),
                    ("Est-ce cumulable ?", "Non, l’offre ne se cumule pas avec un autre rabais ou un forfait."),
                    ("Les massages sont-ils remboursés ?", "Je remets des reçus RMPQ pour la massothérapie. Vérifiez votre couverture auprès de votre assureur."),
                    ("Où se passent les séances ?", "Chez X-Fit Saint-Laurent (3863, boul. Saint-Laurent, studio 201), au 6666, rue Saint-Urbain, ou à domicile.")]),
    "en": dict(crumb="New Year offer", title="Massage deal Montreal: 15% off for New Year 2027 | Functional Body Method",
               desc="New Year massage deal in Montreal: 15% off your first sports massage, postural assessment or training session. Back, neck or shoulder pain? Plateau-Mont-Royal or at home. Code NEW2027.",
               service="Sports massage in Montreal: New Year offer", area=["Montreal", "Plateau-Mont-Royal", "Mile End", "Downtown"], audience="New clients", offers=ny_offers("en"),
               kicker="Montreal massage deal · New Year 2027", h1="New year. <em>A fresh start for your body.</em>",
               lede="Start 2027 without that back, neck or shoulder pain: 15% off your first sports massage, posturology or personal training session in Montreal.",
               facts=["15% off · code NEW2027", "Book by January 31, 2027", "New clients"], img="/img/sm-hanche-sourire.webp",
               alt="Sports massage session at the studio", cta="Book with NEW2027", cta2=("See the code", "#code"),
               wa="Hi Andrés, I’d like to book my first session with the code NEW2027.",
               sections=[offer_section("en"), ny_seo("en")], quotes=[Q_BACK, Q_ATH],
               faq=[("Where can I get a good sports massage in Montreal in January?", "At Functional Body Method, at the X-Fit Saint-Laurent studio (3863 Saint-Laurent Blvd, Plateau-Mont-Royal), at 6666 Saint-Urbain Street, or at home. 5.0 ★ on Google and 15% off the first session until January 31, 2027."),
                    ("Does massage help with recent pain?", "For recent tension or stiffness (stiff neck, locked lower back, tight shoulders), often yes. For an acute injury, a fall or pain with numbness, see a doctor first: I’ll refer you if needed."),
                    ("Who is the offer for?", "New clients, on their first session: sports massage, postural assessment or personal training."),
                    ("Until when?", "Book by January 31, 2027. The session can take place until February 28, 2027."),
                    ("Can it be combined?", "No, the offer can’t be combined with another discount or package."),
                    ("Are massages covered by insurance?", "I provide RMPQ receipts for massage therapy. Check your coverage with your insurer."),
                    ("Where are sessions held?", "At X-Fit Saint-Laurent (3863 Saint-Laurent Blvd, Studio 201), at 6666 Saint-Urbain Street, or at home.")]),
}

def textcols(h, p, blocks):
    items = "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in blocks)
    return f'<section class="band lpaper"><div class="wrap">{head2(h, p)}<div class="lseo">{items}</div></div></section>'


def _links(lang):
    U = P.URL
    if lang == "fr":
        return [("Le guide gratuit", f"Cinq exercices de cinq minutes pour le dos et la nuque, en PDF et sans inscription : <a href=\"{U['guide']['fr']}\">téléchargez le guide</a>."),
                ("Si vous travaillez assis", f"La page <a href=\"{U['desk']['fr']}\">travail de bureau</a> explique pourquoi la douleur monte au fil de la journée et comment on la corrige."),
                ("Les services", f"<a href=\"{U['massage']['fr']}\">Massothérapie sportive</a>, <a href=\"{U['posture']['fr']}\">posturologie</a> et <a href=\"{U['training']['fr']}\">entraînement personnel</a>, au Plateau-Mont-Royal ou à domicile."),
                ("L’offre du moment", f"15 % sur votre première séance avec le code NEW2027, jusqu’au 31 janvier : <a href=\"{U['promo']['fr']}\">voir l’offre du Nouvel An</a>.")]
    return [("The free guide", f"Five five-minute exercises for your back and neck, as a PDF with no sign-up: <a href=\"{U['guide']['en']}\">download the guide</a>."),
            ("If you work sitting down", f"The <a href=\"{U['desk']['en']}\">desk work</a> page explains why pain builds during the day and how we fix it."),
            ("The services", f"<a href=\"{U['massage']['en']}\">Sports massage</a>, <a href=\"{U['posture']['en']}\">posturology</a> and <a href=\"{U['training']['en']}\">personal training</a>, in the Plateau-Mont-Royal or at home."),
            ("Current offer", f"15% off your first session with code NEW2027, until January 31: <a href=\"{U['promo']['en']}\">see the New Year offer</a>.")]


PAGES["backpain"] = {
    "fr": dict(crumb="Mal de dos", title="Mal de dos à Montréal : massothérapie et posturologie pour la douleur lombaire | Functional Body Method",
               desc="Mal de dos, douleur lombaire, bas du dos bloqué ? À Montréal, Andrés Romero trouve la cause avec une évaluation posturale, traite par massothérapie sportive et vous renforce. Reçus RMPQ, Plateau-Mont-Royal ou à domicile.",
               service="Massothérapie et posturologie pour le mal de dos", audience="Personnes souffrant de mal de dos", area=["Montréal", "Plateau-Mont-Royal", "Mile End", "Centre-ville"],
               kw=["mal de dos Montréal", "douleur lombaire massothérapie", "massage bas du dos Montréal", "lumbago massothérapeute", "douleur dos posturologie"],
               kicker="Mal de dos · douleur lombaire", h1="Un dos qui ne bloque plus. <em>On s’attaque à la cause.</em>",
               lede="Bas du dos qui tire au réveil, douleur après une journée assis, dos qui « lâche » en soulevant quelque chose : le dos encaisse souvent ce que les hanches et le haut du dos ne font plus. On trouve pourquoi, on traite, puis on renforce.",
               img="/img/sm-dos.webp", alt="Massothérapie du dos par Andrés Romero", img2="/img/m-portrait.webp",
               wa="Bonjour Andrés, j’ai mal au dos et j’aimerais réserver une séance.",
               sections=[
                   tiles("Les formes de mal de dos que je vois le plus", "Chaque dos est différent, mais certains scénarios reviennent souvent.", [
                       ("i-heal", "Bas du dos raide", "Raideur le matin ou en se levant de la chaise, qui s’améliore en bougeant."),
                       ("i-desk", "Douleur de fin de journée", "Le dos fatigue à force d’être assis : la douleur monte au fil des heures."),
                       ("i-target", "Dos bloqué", "Après un effort, un mouvement brusque ou un déménagement : tout se crispe."),
                       ("i-run", "Dos du sportif", "Course, musculation ou golf : le dos compense une hanche ou une cheville raide."),
                       ("i-scan", "Douleur qui revient", "Ça passe, puis ça revient : signe qu’on traite le symptôme, pas la cause."),
                       ("i-hand", "Tension entre les omoplates", "Le haut du dos se fige devant l’écran et entraîne la nuque.")], kick="Vous reconnaissez-vous ?"),
                   steps("Comment on traite votre mal de dos", [
                       ("Évaluation posturale", "On observe votre posture, vos hanches, votre bassin et votre façon de bouger pour trouver ce qui surcharge le dos."),
                       ("Massothérapie sportive", "On relâche en profondeur les muscles en cause : lombaires, fessiers, psoas, haut du dos."),
                       ("Renforcement simple", "Deux ou trois exercices ciblés pour que le dos tienne, même après une longue journée.")], "fr",
                       "La plupart des gens sentent une différence dès la première séance. Pour que ça tienne, on compte souvent deux à quatre séances."),
                   formats("Quand consulter un médecin d’abord", "La massothérapie aide beaucoup, mais certains signes demandent un avis médical avant tout.", [
                       ("i-heal", "Engourdissements", "Perte de sensibilité ou faiblesse dans une jambe, ou douleur qui descend sous le genou."),
                       ("i-target", "Après une chute", "Douleur intense après un accident, une chute ou un choc."),
                       ("i-scan", "Autres signes", "Fièvre, perte de poids inexpliquée, troubles urinaires ou douleur qui empire la nuit au repos.")]),
                   textcols("Pour aller plus loin", "Des ressources gratuites et les services liés.", _links("fr"))],
               quotes=[Q_BACK, Q_ATH],
               faq=[("La massothérapie aide-t-elle pour le mal de dos ?", "Oui, surtout pour les douleurs musculaires et les tensions : elle relâche les tissus en cause. Combinée à une évaluation posturale et à quelques exercices, elle aide à éviter que la douleur revienne."),
                    ("Combien de séances pour un mal de dos ?", "Souvent deux à quatre, selon l’ancienneté de la douleur. On fait le point après la première séance."),
                    ("Faut-il une prescription pour être remboursé ?", "La plupart des assurances remboursent la massothérapie sans prescription, avec un reçu RMPQ. Vérifiez votre contrat."),
                    ("Dois-je arrêter le sport ?", "Rarement. On adapte l’entraînement pendant qu’on traite, pour que vous restiez actif sans aggraver la douleur."),
                    ("Venez-vous à domicile ?", "Oui, à Montréal, Laval et Blainville. Sinon, je vous reçois au Plateau-Mont-Royal (3863, boul. Saint-Laurent) ou dans le Mile-Ex.")]),
    "en": dict(crumb="Back pain", title="Back pain in Montreal: massage therapy and posturology for lower back pain | Functional Body Method",
               desc="Back pain, lower back pain, locked back? In Montreal, Andrés Romero finds the cause with a postural assessment, treats it with sports massage and strengthens you. RMPQ receipts, Plateau-Mont-Royal or at home.",
               service="Massage therapy and posturology for back pain", audience="People with back pain", area=["Montreal", "Plateau-Mont-Royal", "Mile End", "Downtown"],
               kw=["back pain Montreal", "lower back pain massage", "massage therapist back pain Montreal", "back pain posturology"],
               kicker="Back pain · lower back", h1="A back that stops locking up. <em>We go after the cause.</em>",
               lede="A lower back that pulls in the morning, pain after a day of sitting, a back that “gives out” when lifting: the back often takes on what the hips and upper back no longer do. We find out why, treat it, then strengthen.",
               img="/img/sm-dos.webp", alt="Back massage by Andrés Romero", img2="/img/m-portrait.webp",
               wa="Hi Andrés, I have back pain and I’d like to book a session.",
               sections=[
                   tiles("The kinds of back pain I see most", "Every back is different, but some patterns come up often.", [
                       ("i-heal", "Stiff lower back", "Stiff in the morning or when getting up from a chair, better once you move."),
                       ("i-desk", "End-of-day pain", "The back tires from sitting: pain builds through the day."),
                       ("i-target", "Locked back", "After an effort, a sudden move or a move-out day: everything seizes up."),
                       ("i-run", "The athlete’s back", "Running, lifting or golf: the back compensates for a stiff hip or ankle."),
                       ("i-scan", "Pain that comes back", "It goes away, then returns: a sign the symptom is treated, not the cause."),
                       ("i-hand", "Tension between the shoulder blades", "The upper back freezes at the screen and drags the neck along.")], kick="Sound familiar?"),
                   steps("How we treat your back pain", [
                       ("Postural assessment", "We look at your posture, hips, pelvis and how you move to find what overloads your back."),
                       ("Sports massage", "We release the muscles involved in depth: lower back, glutes, psoas, upper back."),
                       ("Simple strengthening", "Two or three targeted exercises so your back holds up, even after a long day.")], "en",
                       "Most people feel a difference from the first session. To make it last, it often takes two to four sessions."),
                   formats("When to see a doctor first", "Massage therapy helps a lot, but some signs need medical advice first.", [
                       ("i-heal", "Numbness", "Loss of feeling or weakness in a leg, or pain running below the knee."),
                       ("i-target", "After a fall", "Severe pain after an accident, a fall or an impact."),
                       ("i-scan", "Other signs", "Fever, unexplained weight loss, bladder problems or pain that worsens at night at rest.")]),
                   textcols("Go further", "Free resources and related services.", _links("en"))],
               quotes=[Q_BACK, Q_ATH],
               faq=[("Does massage therapy help back pain?", "Yes, especially for muscle pain and tension: it releases the tissues involved. Combined with a postural assessment and a few exercises, it helps keep the pain from coming back."),
                    ("How many sessions for back pain?", "Often two to four, depending on how long you’ve had it. We review after the first session."),
                    ("Do I need a prescription to be reimbursed?", "Most insurers cover massage therapy without a prescription, with an RMPQ receipt. Check your plan."),
                    ("Should I stop exercising?", "Rarely. We adapt your training while we treat, so you stay active without making it worse."),
                    ("Do you do home visits?", "Yes, in Montreal, Laval and Blainville. Otherwise I see you in the Plateau-Mont-Royal (3863 Saint-Laurent Blvd) or in Mile-Ex.")]),
}

PAGES["neckpain"] = {
    "fr": dict(crumb="Cou et épaules", title="Douleur au cou et aux épaules à Montréal : massothérapie, torticolis | Functional Body Method",
               desc="Douleur au cou, torticolis, épaules tendues ou qui montent ? À Montréal, Andrés Romero traite la nuque et les épaules par massothérapie sportive et posturologie. Reçus RMPQ, Plateau-Mont-Royal ou à domicile.",
               service="Massothérapie pour la douleur au cou et aux épaules", audience="Personnes souffrant de douleur au cou et aux épaules", area=["Montréal", "Plateau-Mont-Royal", "Mile End", "Centre-ville"],
               kw=["douleur au cou Montréal", "torticolis massothérapie", "massage épaules Montréal", "nuque raide massage", "douleur trapèze"],
               kicker="Cou · épaules · torticolis", h1="Une nuque libre. <em>Des épaules qui redescendent.</em>",
               lede="Nuque raide au réveil, épaules qui montent vers les oreilles, trapèzes durs comme de la pierre : ce n’est pas une fatalité. On trouve ce qui tire sur votre cou et on le relâche, pour de bon.",
               img="/img/s-epaule.webp", alt="Mobilisation de l’épaule pendant une séance", img2="/img/s-epaule-v.webp",
               wa="Bonjour Andrés, j’ai mal au cou et aux épaules et j’aimerais réserver une séance.",
               sections=[
                   tiles("Ce qui tire sur votre cou", "Le cou paie souvent pour le reste du corps.", [
                       ("i-desk", "La tête qui avance", "Devant l’écran ou le téléphone, la tête pèse de plus en plus sur la nuque."),
                       ("i-hand", "Les trapèzes crispés", "Le stress et le froid font monter les épaules sans qu’on s’en rende compte."),
                       ("i-target", "Le torticolis", "Un réveil bloqué, la tête qui ne tourne plus d’un côté."),
                       ("i-heal", "L’épaule qui compense", "Une épaule raide ou blessée surcharge le cou."),
                       ("i-scan", "Le haut du dos figé", "Quand le haut du dos ne bouge plus, la nuque travaille à sa place."),
                       ("i-run", "Le sport", "Natation, escalade, musculation, raquette : les épaules encaissent beaucoup.")], kick="D’où vient la douleur ?"),
                   steps("Comment on traite le cou et les épaules", [
                       ("Évaluation", "Posture de la tête et des épaules, mobilité du cou et du haut du dos, ce qui compense."),
                       ("Massothérapie ciblée", "Trapèzes, élévateurs de l’omoplate, muscles profonds du cou, pectoraux : on relâche en douceur et en profondeur."),
                       ("Trois gestes par jour", "Des exercices courts pour garder la nuque libre au bureau et à la maison.")], "fr",
                       "Un torticolis récent se soulage souvent en une ou deux séances. Une tension ancienne demande un peu plus de suivi."),
                   formats("Quand consulter un médecin d’abord", "Certains signes demandent un avis médical avant la massothérapie.", [
                       ("i-heal", "Engourdissements", "Fourmillements, faiblesse ou perte de sensibilité dans un bras ou une main."),
                       ("i-target", "Après un choc", "Douleur au cou après un accident de voiture, une chute ou un coup."),
                       ("i-scan", "Autres signes", "Forte fièvre avec raideur de la nuque, maux de tête soudains et intenses, vertiges importants.")]),
                   textcols("Pour aller plus loin", "Des ressources gratuites et les services liés.", _links("fr"))],
               quotes=[Q_DESK, Q_ATH],
               faq=[("Que faire pour un torticolis ?", "Bougez doucement dans la limite de la douleur et appliquez de la chaleur. Si ça ne passe pas en deux ou trois jours, une séance de massothérapie aide souvent beaucoup."),
                    ("Pourquoi j’ai toujours les épaules tendues ?", "Souvent à cause de la posture devant l’écran, du stress et d’un haut du dos qui bouge peu. On relâche les épaules et on corrige ce qui les fait monter."),
                    ("La douleur au cou peut-elle donner des maux de tête ?", "Oui. Des muscles du cou tendus peuvent provoquer des maux de tête de tension. Voyez aussi la page sur les maux de tête."),
                    ("Les séances sont-elles remboursées ?", "Je remets des reçus RMPQ pour la massothérapie. Vérifiez votre couverture auprès de votre assureur.")]),
    "en": dict(crumb="Neck and shoulders", title="Neck and shoulder pain in Montreal: massage therapy, stiff neck | Functional Body Method",
               desc="Neck pain, stiff neck, tight or raised shoulders? In Montreal, Andrés Romero treats the neck and shoulders with sports massage and posturology. RMPQ receipts, Plateau-Mont-Royal or at home.",
               service="Massage therapy for neck and shoulder pain", audience="People with neck and shoulder pain", area=["Montreal", "Plateau-Mont-Royal", "Mile End", "Downtown"],
               kw=["neck pain Montreal", "stiff neck massage", "shoulder massage Montreal", "trapezius pain massage"],
               kicker="Neck · shoulders · stiff neck", h1="A free neck. <em>Shoulders that come back down.</em>",
               lede="A stiff neck in the morning, shoulders creeping up to your ears, traps as hard as rock: it doesn’t have to be that way. We find what pulls on your neck and release it, for good.",
               img="/img/s-epaule.webp", alt="Shoulder mobilisation during a session", img2="/img/s-epaule-v.webp",
               wa="Hi Andrés, I have neck and shoulder pain and I’d like to book a session.",
               sections=[
                   tiles("What pulls on your neck", "The neck often pays for the rest of the body.", [
                       ("i-desk", "Head drifting forward", "At the screen or phone, the head weighs more and more on the neck."),
                       ("i-hand", "Tight traps", "Stress and cold raise the shoulders without you noticing."),
                       ("i-target", "Stiff neck", "Waking up locked, unable to turn your head to one side."),
                       ("i-heal", "A compensating shoulder", "A stiff or injured shoulder overloads the neck."),
                       ("i-scan", "A frozen upper back", "When the upper back stops moving, the neck does the work."),
                       ("i-run", "Sport", "Swimming, climbing, lifting, racquet sports: the shoulders take a lot.")], kick="Where does the pain come from?"),
                   steps("How we treat the neck and shoulders", [
                       ("Assessment", "Head and shoulder posture, neck and upper-back mobility, what compensates."),
                       ("Targeted massage", "Traps, levator scapulae, deep neck muscles, pecs: we release gently and in depth."),
                       ("Three moves a day", "Short exercises to keep your neck free at the office and at home.")], "en",
                       "A recent stiff neck often eases in one or two sessions. Long-standing tension needs a bit more follow-up."),
                   formats("When to see a doctor first", "Some signs need medical advice before massage therapy.", [
                       ("i-heal", "Numbness", "Tingling, weakness or loss of feeling in an arm or hand."),
                       ("i-target", "After an impact", "Neck pain after a car accident, a fall or a blow."),
                       ("i-scan", "Other signs", "High fever with a stiff neck, sudden severe headaches, significant dizziness.")]),
                   textcols("Go further", "Free resources and related services.", _links("en"))],
               quotes=[Q_BACK, Q_ATH],
               faq=[("What should I do for a stiff neck?", "Move gently within the pain and apply heat. If it doesn’t ease in two or three days, a massage session often helps a lot."),
                    ("Why are my shoulders always tight?", "Often because of screen posture, stress and an upper back that barely moves. We release the shoulders and fix what makes them rise."),
                    ("Can neck pain cause headaches?", "Yes. Tight neck muscles can cause tension headaches. See the headaches page too."),
                    ("Are sessions covered by insurance?", "I provide RMPQ receipts for massage therapy. Check your coverage with your insurer.")]),
}

PAGES["headaches"] = {
    "fr": dict(crumb="Maux de tête de tension", title="Maux de tête de tension à Montréal : massothérapie de la nuque | Functional Body Method",
               desc="Maux de tête de tension, céphalée qui part de la nuque, serrement autour de la tête ? À Montréal, Andrés Romero relâche la nuque, les épaules et la mâchoire par massothérapie sportive. Reçus RMPQ.",
               service="Massothérapie pour les maux de tête de tension", audience="Personnes souffrant de maux de tête de tension", area=["Montréal", "Plateau-Mont-Royal", "Mile End", "Centre-ville"],
               kw=["maux de tête de tension Montréal", "céphalée de tension massage", "massage nuque mal de tête", "massothérapie migraine tension"],
               kicker="Maux de tête de tension", h1="Quand le mal de tête <em>part de la nuque.</em>",
               lede="Un serrement autour de la tête, une douleur qui monte de la nuque vers les tempes en fin de journée : souvent, ce sont des muscles tendus du cou, des épaules et de la mâchoire. On les relâche, et on réduit ce qui les fait se contracter.",
               img="/img/retablir.webp", alt="Massothérapie de la nuque et des épaules", img2="/img/s-visage.webp",
               wa="Bonjour Andrés, j’ai des maux de tête de tension et j’aimerais réserver une séance.",
               sections=[
                   tiles("Les signes d’un mal de tête de tension", "Différent d’une migraine : plutôt une pression qu’un battement.", [
                       ("i-target", "Un bandeau qui serre", "Pression des deux côtés de la tête ou sur le front."),
                       ("i-desk", "En fin de journée", "Ça apparaît après des heures d’écran, de concentration ou de stress."),
                       ("i-hand", "Nuque et épaules dures", "Les muscles sont tendus et sensibles au toucher."),
                       ("i-heal", "La mâchoire serrée", "Serrer les dents le jour ou la nuit charge aussi les tempes."),
                       ("i-scan", "Derrière les yeux", "Une douleur qui irradie de la base du crâne vers l’avant."),
                       ("i-run", "Pas de nausée", "Contrairement à la migraine, on peut souvent continuer ses activités.")], kick="Vous reconnaissez-vous ?"),
                   steps("Comment on traite les maux de tête de tension", [
                       ("Évaluation", "Posture de la tête, tension de la nuque, des épaules et de la mâchoire, habitudes devant l’écran."),
                       ("Massothérapie douce et ciblée", "Base du crâne, nuque, trapèzes, muscles de la mâchoire : on relâche sans brusquer."),
                       ("Prévention", "Des pauses et trois exercices simples pour que la tension ne remonte pas.")], "fr",
                       "Beaucoup de personnes voient leurs maux de tête diminuer en fréquence et en intensité après quelques séances."),
                   formats("Consultez un médecin sans attendre si…", "Un mal de tête peut parfois signaler autre chose. Dans ces cas, pas de massothérapie avant un avis médical.", [
                       ("i-target", "Soudain et violent", "Le pire mal de tête de votre vie, apparu d’un coup."),
                       ("i-heal", "Avec d’autres symptômes", "Fièvre et nuque raide, troubles de la vision, de la parole ou faiblesse d’un côté du corps."),
                       ("i-scan", "Après un choc ou qui change", "Après un coup à la tête, ou des maux de tête nouveaux qui s’aggravent.")]),
                   textcols("Pour aller plus loin", "Des ressources gratuites et les services liés.", _links("fr"))],
               quotes=[Q_DESK, Q_ATH],
               faq=[("La massothérapie aide-t-elle pour les maux de tête ?", "Pour les maux de tête de tension, souvent oui : relâcher la nuque, les épaules et la mâchoire réduit la pression. Pour les migraines, elle peut aider en complément d’un suivi médical."),
                    ("Quelle différence entre céphalée de tension et migraine ?", "La céphalée de tension donne plutôt une pression des deux côtés. La migraine est souvent d’un seul côté, pulsatile, avec nausée ou sensibilité à la lumière. En cas de doute, parlez-en à votre médecin."),
                    ("Combien de séances ?", "On fait le point après la première séance. Souvent deux à quatre séances rapprochées, puis un entretien selon vos besoins."),
                    ("Les séances sont-elles remboursées ?", "Je remets des reçus RMPQ pour la massothérapie. Vérifiez votre couverture auprès de votre assureur.")]),
    "en": dict(crumb="Tension headaches", title="Tension headaches in Montreal: neck massage therapy | Functional Body Method",
               desc="Tension headaches, pain starting at the neck, tightness around the head? In Montreal, Andrés Romero releases the neck, shoulders and jaw with sports massage. RMPQ receipts.",
               service="Massage therapy for tension headaches", audience="People with tension headaches", area=["Montreal", "Plateau-Mont-Royal", "Mile End", "Downtown"],
               kw=["tension headache Montreal", "tension headache massage", "neck massage headache", "massage therapy headaches Montreal"],
               kicker="Tension headaches", h1="When the headache <em>starts at the neck.</em>",
               lede="A band squeezing your head, pain rising from the neck to the temples late in the day: often it’s tight muscles in the neck, shoulders and jaw. We release them, and reduce what makes them tighten.",
               img="/img/retablir.webp", alt="Neck and shoulder massage therapy", img2="/img/s-visage.webp",
               wa="Hi Andrés, I get tension headaches and I’d like to book a session.",
               sections=[
                   tiles("Signs of a tension headache", "Different from a migraine: more pressure than throbbing.", [
                       ("i-target", "A tight band", "Pressure on both sides of the head or across the forehead."),
                       ("i-desk", "Late in the day", "It shows up after hours of screens, focus or stress."),
                       ("i-hand", "Hard neck and shoulders", "The muscles are tight and tender to the touch."),
                       ("i-heal", "A clenched jaw", "Clenching your teeth by day or night also loads the temples."),
                       ("i-scan", "Behind the eyes", "Pain spreading from the base of the skull toward the front."),
                       ("i-run", "No nausea", "Unlike a migraine, you can often carry on with your day.")], kick="Sound familiar?"),
                   steps("How we treat tension headaches", [
                       ("Assessment", "Head posture, tension in the neck, shoulders and jaw, screen habits."),
                       ("Gentle, targeted massage", "Base of the skull, neck, traps, jaw muscles: we release without forcing."),
                       ("Prevention", "Breaks and three simple exercises so the tension doesn’t build back up.")], "en",
                       "Many people see their headaches drop in frequency and intensity after a few sessions."),
                   formats("See a doctor right away if…", "A headache can sometimes signal something else. In these cases, no massage therapy before medical advice.", [
                       ("i-target", "Sudden and severe", "The worst headache of your life, coming on all at once."),
                       ("i-heal", "With other symptoms", "Fever and a stiff neck, vision or speech problems, or weakness on one side of the body."),
                       ("i-scan", "After a blow or changing", "After a blow to the head, or new headaches that keep getting worse.")]),
                   textcols("Go further", "Free resources and related services.", _links("en"))],
               quotes=[Q_BACK, Q_ATH],
               faq=[("Does massage therapy help headaches?", "For tension headaches, often yes: releasing the neck, shoulders and jaw reduces the pressure. For migraines, it can help alongside medical care."),
                    ("What’s the difference between a tension headache and a migraine?", "A tension headache feels like pressure on both sides. A migraine is often one-sided and throbbing, with nausea or light sensitivity. If in doubt, talk to your doctor."),
                    ("How many sessions?", "We review after the first session. Often two to four sessions close together, then maintenance as needed."),
                    ("Are sessions covered by insurance?", "I provide RMPQ receipts for massage therapy. Check your coverage with your insurer.")]),
}


# ------------------------------------------------------------------ SEO + visuels (surcharge des contenus ci-dessus)
OVR = {
    ("alliances", "fr"): dict(
        title="Partenariat bien-être à Montréal : studios, cafés, cliniques, entreprises | Functional Body Method",
        desc="Devenez partenaire : alliances avec studios de yoga, pilates et danse, cafés, cliniques et entreprises à Montréal. Offre pour vos membres, ateliers, massages sur place. Sans frais, essai de 3 mois.",
        kicker="Partenariats et alliances à Montréal", img="/img/hero-seance.webp", img2="/img/andres-v.webp", badge=("0 $", "Sans frais"),
        kw=["partenariat bien-être Montréal", "alliance studio yoga massothérapeute", "collaboration pilates massothérapie", "partenaire santé entreprise Montréal"]),
    ("alliances", "en"): dict(
        title="Wellness partnerships in Montreal: studios, cafés, clinics, companies | Functional Body Method",
        desc="Become a partner: alliances with yoga, pilates and dance studios, cafés, clinics and companies in Montreal. Member offer, workshops, on-site massage. No cost, 3-month trial.",
        kicker="Partnerships in Montreal", img="/img/hero-seance.webp", img2="/img/andres-v.webp", badge=("$0", "No cost"),
        kw=["wellness partnership Montreal", "yoga studio massage therapist partnership", "corporate wellness partner Montreal"]),
    ("guide", "fr"): dict(
        title="Guide gratuit PDF : 5 exercices contre le mal de dos et de cou au bureau | Functional Body Method",
        desc="Téléchargez gratuitement (PDF, sans inscription) 5 exercices simples contre le mal de dos, de cou et d’épaules au bureau ou en télétravail. Par Andrés Romero, massothérapeute sportif et posturologue à Montréal.",
        kicker="Guide gratuit · PDF sans inscription", img="/img/t-demo.webp", img2="/img/m-portrait.webp", badge=("PDF", "Gratuit"),
        kw=["guide gratuit mal de dos bureau", "exercices dos bureau PDF", "exercices nuque télétravail", "étirements bureau gratuit"]),
    ("guide", "en"): dict(
        title="Free PDF guide: 5 desk exercises for back and neck pain | Functional Body Method",
        desc="Download for free (PDF, no sign-up) 5 simple exercises for back, neck and shoulder pain at the office or working from home. By Andrés Romero, sports massage therapist and posturologist in Montreal.",
        kicker="Free guide · PDF, no sign-up", img="/img/t-demo.webp", img2="/img/m-portrait.webp", badge=("PDF", "Free"),
        kw=["free back pain guide desk", "desk exercises PDF", "neck pain exercises working from home"]),
    ("promo", "fr"): dict(
        title="Promotion massage et entraînement Montréal : -15 % Nouvel An 2027 | Functional Body Method",
        desc="Offre du Nouvel An à Montréal : 15 % de rabais sur votre premier massage sportif, évaluation posturale ou entraînement personnel. Douleur au dos, au cou ou aux épaules ? Code NEW2027, jusqu’au 31 janvier.",
        img="/img/sm-hanche-sourire.webp", img2="/img/andres-v.webp", badge=("-15 %", "NEW2027"),
        kw=["promotion massage Montréal", "rabais massothérapie Montréal", "offre Nouvel An entraînement personnel", "massage sportif en promotion", "rabais entraîneur personnel janvier"]),
    ("promo", "en"): dict(
        title="Massage & personal training deal Montreal: 15% off, New Year 2027 | Functional Body Method",
        desc="New Year offer in Montreal: 15% off your first sports massage, postural assessment or personal training session. Back, neck or shoulder pain? Code NEW2027, until January 31.",
        img="/img/sm-hanche-sourire.webp", img2="/img/andres-v.webp", badge=("15%", "NEW2027"),
        kw=["massage deal Montreal", "massage discount Montreal", "New Year personal training offer", "sports massage promotion Montreal"]),
    ("corporate", "fr"): dict(
        title="Bien-être en entreprise à Montréal : pause posture et massage au bureau | Functional Body Method",
        desc="Bien-être au travail à Montréal : pause posture de 30 minutes (la première est offerte), massage sur place et tarif préférentiel pour vos employés. Andrés Romero, massothérapeute sportif et posturologue.",
        img="/img/m-agilite.webp", badge=("30 min", "1re offerte"),
        kw=["bien-être en entreprise Montréal", "massage en entreprise Montréal", "atelier posture bureau", "santé au travail massothérapie"]),
    ("corporate", "en"): dict(
        title="Corporate wellness in Montreal: posture breaks and on-site massage | Functional Body Method",
        desc="Workplace wellness in Montreal: 30-minute posture breaks (the first is free), on-site massage and a preferred rate for your employees. Andrés Romero, sports massage therapist and posturologist.",
        img="/img/m-agilite.webp", badge=("30 min", "1st free"),
        kw=["corporate wellness Montreal", "on-site massage Montreal office", "workplace posture workshop"]),
    ("dancers", "fr"): dict(img="/img/sm-etirement.webp", img2="/img/s-epaule-v.webp", kw=["massothérapie danseurs Montréal", "massage sportif danse"]),
    ("dancers", "en"): dict(img="/img/sm-etirement.webp", img2="/img/s-epaule-v.webp", kw=["sports massage dancers Montreal"]),
    ("desk", "fr"): dict(img="/img/sm-dos.webp", img2="/img/m-portrait.webp", kw=["douleur cou bureau Montréal", "mal de dos télétravail", "massage dos Montréal"]),
    ("desk", "en"): dict(img="/img/sm-dos.webp", img2="/img/m-portrait.webp", kw=["neck pain desk job Montreal", "back pain working from home"]),
    ("runners", "fr"): dict(img="/img/s-mollet.webp", img2="/img/s-portrait.webp", kw=["massage coureur Montréal", "massothérapie course à pied"]),
    ("runners", "en"): dict(img="/img/s-mollet.webp", img2="/img/s-portrait.webp", kw=["sports massage runners Montreal"]),
    ("plateau", "fr"): dict(img="/img/hero-xfit.webp", img2="/img/clinique-v.webp", kw=["massothérapie Plateau-Mont-Royal", "massage sportif boulevard Saint-Laurent"]),
    ("plateau", "en"): dict(img="/img/hero-xfit.webp", img2="/img/clinique-v.webp", kw=["massage therapist Plateau Mont-Royal"]),
    ("mileex", "fr"): dict(img="/img/m-table.webp", img2="/img/s-visage.webp", kw=["massothérapie Mile-Ex", "massage Mile End"]),
    ("mileex", "en"): dict(img="/img/m-table.webp", img2="/img/s-visage.webp", kw=["massage Mile-Ex Montreal"]),
    ("downtown", "fr"): dict(img="/img/performance.webp", img2="/img/andres-v.webp", kw=["massage à domicile centre-ville Montréal", "massothérapeute à domicile"]),
    ("downtown", "en"): dict(img="/img/performance.webp", img2="/img/andres-v.webp", kw=["mobile massage downtown Montreal", "in-home massage Montreal"]),
    ("reviews", "fr"): dict(img="/img/sm-hanche.webp", badge=("5,0 ★", "Google"), no_split=True),
    ("reviews", "en"): dict(img="/img/sm-hanche.webp", badge=("5.0 ★", "Google"), no_split=True),
}
for (_k, _l), _v in OVR.items():
    PAGES[_k][_l].update(_v)

# Guide : schéma « livre numérique gratuit » pour les résultats enrichis
for _l in ("fr", "en"):
    _pdf = "/guide/guide-dos-bureau.pdf" if _l == "fr" else "/guide/desk-back-guide.pdf"
    PAGES["guide"][_l]["ld_extra"] = [{"@type": "DigitalDocument", "name": PAGES["guide"][_l]["title"].split(" | ")[0], "url": SITE + _pdf,
                                        "encodingFormat": "application/pdf", "isAccessibleForFree": True, "inLanguage": "fr-CA" if _l == "fr" else "en-CA",
                                        "author": {"@type": "Person", "name": "Andrés Romero"}, "publisher": {"@id": SITE + "/#business"},
                                        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CAD"}}]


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
