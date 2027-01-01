#!/usr/bin/env python3
# OBSOLÈTE : le Parcours postural (déc. 2026) est terminé. /parcours-postural/ redirige vers l’offre en cours (voir landing.py). Ne pas relancer.
"""Page de l'offre « Parcours postural » (FR + EN).

Usage, depuis la racine du dépôt :  python3 _build/promo.py
Écrit /parcours-postural/ et /en/postural-program/, puis met à jour le sitemap.
"""
raise SystemExit("promo.py est obsolète : ne pas relancer (le Parcours postural redirige vers /offre-nouvel-an/).")
import os
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages as P  # noqa: E402

P.URL["promo"] = {"fr": "/parcours-postural/", "en": "/en/postural-program/"}

PRICE, FULL, SAVE = 395, 435, 40

CSS = '''<style>
/* VOICE: the poster's calm luxury, made bookable.
   IDEA: a four-part journey sold as one object, the mandala as its seal.
   PICTURE: the poster mandala on its own paper colour, then real session photos.
   COLOUR and TYPE: paper #faf8f3, ink, logo blue; Saira + Figtree as on the site.
   LAYOUT: hero with price, journey, value, voices, booking hub, gift, FAQ; sticky book bar on phones. */
.paper{background:#faf8f3}
.phero{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(28px,5vw,72px);align-items:center;padding-top:clamp(20px,3vw,40px);padding-bottom:clamp(56px,7vw,96px)}
.phero h1{font-size:clamp(40px,5vw,70px);margin-bottom:18px}
.phero h1 em{font-style:normal;color:var(--blue)}
.mandala{width:100%;height:auto;max-width:500px;justify-self:center;animation:turn 120s linear infinite}
@keyframes turn{to{transform:rotate(360deg)}}
.price{display:flex;align-items:center;gap:14px 18px;flex-wrap:wrap;margin:26px 0 28px;padding:18px 22px;background:#fff;border:1px solid var(--line);border-radius:4px;width:max-content;max-width:100%}
.price b{font:500 clamp(46px,5vw,60px)/1 Saira,sans-serif;letter-spacing:-.02em}
.price .tx{font-size:16px}
.price .was{color:var(--mute);font-size:15px}
.price .save{background:var(--blue);color:#fff;border-radius:999px;padding:7px 14px;font-size:14px;font-weight:600;white-space:nowrap}
.deadline{margin:-14px 0 26px;font-size:14px;color:var(--mute);max-width:46ch}
.trust{display:flex;flex-wrap:wrap;gap:8px 22px;margin-top:22px;font-size:14px;color:var(--mute)}
.trust b{color:var(--ink)}
.journey{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;position:relative}
.journey::before{content:"";position:absolute;top:21px;left:22px;right:calc(25% - 22px);height:2px;background:linear-gradient(90deg,var(--blue),var(--ink))}
.journey li{display:flex;flex-direction:column}
.journey .node{position:relative;z-index:1;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;font:600 18px Saira,sans-serif;background:var(--ink);color:#fff;box-shadow:0 0 0 6px #fff;margin-bottom:20px}
.journey li:first-child .node{background:var(--blue)}
.jcard{background:var(--wall);border-radius:4px;overflow:hidden;flex:1;display:flex;flex-direction:column}
.jcard img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}
.jcard .jb{padding:20px 22px 24px}
.jcard .jb span{font-size:13px;font-weight:600;color:var(--blue)}
.jcard h3{font-size:22px;margin:6px 0 8px;font-weight:600}
.jcard p{margin:0;color:var(--mute);font-size:15px;line-height:1.5}
.value{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:start}
.vtable{width:100%;border-collapse:collapse;font-size:16px}
.vtable td{padding:14px 0;border-bottom:1px solid var(--line)}
.vtable td:last-child{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.vtable tr.tot td{font-weight:600}
.vtable tr.pack td{font:600 24px Saira,sans-serif;color:var(--blue);border-bottom:0;padding-top:18px}
.who{display:grid;gap:12px}
.who div{display:grid;grid-template-columns:40px 1fr;gap:14px;align-items:start;background:#fff;border-radius:4px;padding:18px 20px}
.who b{display:block;margin-bottom:2px}
.who span{color:var(--mute);font-size:15px}
.voices{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.voices figure{border-top:1px solid var(--ink);padding-top:22px}
.voices blockquote{margin:10px 0 14px;font:400 clamp(21px,2vw,26px)/1.35 Saira,sans-serif}
.voices figcaption{color:var(--mute);font-size:15px}
.book{background:var(--ink);color:#fff}
.book .head p{color:var(--muteD)}
.ways{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:16px}
.way{background:var(--ink2);border:1px solid var(--lineD);border-radius:4px;padding:26px;display:flex;flex-direction:column;gap:10px;text-decoration:none;color:#fff;transition:border-color .25s,background .25s}
.way:hover{border-color:var(--blue2)}
.way.main{background:var(--blue);border-color:var(--blue)}
.way.main:hover{background:#0a55d6}
.way .ic{width:44px;height:44px;padding:10px;border-radius:50%;background:rgba(255,255,255,.14);color:#fff}
.way h3{font-size:24px;font-weight:600}
.way p{margin:0;color:rgba(255,255,255,.78);font-size:15px;line-height:1.5}
.way .go{margin-top:auto;padding-top:10px;font-weight:600}
.steps3{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:26px;color:var(--muteD);font-size:15px}
.steps3 b{color:#fff}
.gift{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:24px;align-items:center;background:#faf8f3;border-radius:4px;padding:clamp(28px,4vw,48px)}
.gift .ic{width:64px;height:64px;padding:16px;background:#fff;color:var(--blue);border-radius:50%}
.bar{display:none}
@media(max-width:860px){
 .phero,.value,.voices{grid-template-columns:minmax(0,1fr)}
 .mandala{max-width:220px;order:-1}
 .journey{grid-template-columns:minmax(0,1fr)}
 .journey::before{top:22px;bottom:22px;left:21px;right:auto;width:2px;height:auto;background:linear-gradient(180deg,var(--blue),var(--ink))}
 .journey li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:16px}.journey .node{margin:0}
 .ways{grid-template-columns:minmax(0,1fr)}
 .gift{grid-template-columns:minmax(0,1fr)}
 .bar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:30;gap:10px;padding:10px 14px calc(10px + env(safe-area-inset-bottom));background:rgba(255,255,255,.96);backdrop-filter:blur(10px);border-top:1px solid var(--line)}
 .bar .btn{flex:1;min-height:48px;padding:0 12px}
 .bar .btn.ghost{flex:0 0 auto}
 footer{padding-bottom:96px}
}
@media(prefers-reduced-motion:reduce){.mandala{animation:none}}
</style>
'''

SPRITE_EXTRA = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
 <symbol id="i-chat" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" d="M4 5h16v11H9l-5 4z"/></symbol>
 <symbol id="i-phone2" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" d="M6 3h3l1.5 4.5L8.5 9a11 11 0 0 0 6.5 6.5l1.5-2L21 15v3a2 2 0 0 1-2 2A16 16 0 0 1 4 5a2 2 0 0 1 2-2z"/></symbol>
 <symbol id="i-gift" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><rect x="4" y="9" width="16" height="11" rx="1"/><path d="M3 9h18v3H3zM12 9v11M12 9c-2-4-6-4-6-1.5S10 9 12 9zm0 0c2-4 6-4 6-1.5S14 9 12 9z"/></g></symbol>
 <symbol id="i-desk" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><rect x="5" y="4" width="14" height="9" rx="1"/><path d="M9 17h6M12 13v4M4 20h16"/></g></symbol>
 <symbol id="i-cal" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="5" width="16" height="15" rx="1.5"/><path d="M4 10h16M9 3v4M15 3v4"/></g></symbol>
</svg>'''

T = {
    "fr": dict(
        title="Parcours postural à Montréal : 395 $ | Functional Body Method",
        desc="Le Parcours postural : évaluation posturale, deux massages sportifs et une séance d’exercices correctifs, 395 $ + taxes au lieu de 435 $. Montréal.",
        kicker="Parcours postural", h1a="Votre corps,", h1b="votre première collection.",
        lede="Quatre séances pour trouver la cause de votre douleur, la traiter et apprendre à la garder loin.",
        tx="+ taxes", was_txt="à la séance", save=f"Économisez {SAVE} $", money=lambda v: f"{v} $",
        dl="Offre valable jusqu’au 21 décembre 2026. Séances à compléter d’ici le 31 janvier 2027.",
        cta="Réserver mon parcours", gift_cta="Offrir en cadeau",
        trust=[("5,0 ★", "25 avis Google"), ("Reçus", "RMPQ pour les massages"), ("2 studios", "ou à domicile")],
        j_h="Le parcours, en quatre séances", j_p="À votre rythme, avec le même thérapeute du début à la fin.",
        j=[("evaluer.webp", "Évaluation posturale au mur", "Séance 1", "Évaluation posturale", "On observe votre posture et votre mouvement pour trouver ce qui compense."),
           ("retablir.webp", "Massage sportif de l’épaule", "Séance 2", "Massage sportif", "On libère en profondeur les tissus en cause."),
           ("m-hanche.webp", "Mobilisation de la hanche", "Séance 3", "Massage sportif", "On consolide le travail et on mesure le progrès."),
           ("renforcer.webp", "Séance d’exercices supervisée", "Séance 4", "Exercices correctifs", "Vous repartez avec une routine pour que le résultat tienne.")],
        v_h="Ce que vous économisez",
        v=[("Évaluation posturale", 120), ("2 massages sportifs", 240), ("1 séance d’exercices correctifs", 75)],
        v_tot="À la séance", v_pack="Parcours postural", v_note="Taxes en sus. Tarifs en studio.",
        who_h="Pour qui ?",
        who=[("i-desk", "Les journées d’écran", "Nuque, épaules et dos qui tirent en fin de journée."),
             ("i-run", "Les sportifs", "Une douleur qui revient à chaque reprise de l’entraînement."),
             ("i-receipt", "Les assurés", "Les massages donnent droit à des reçus RMPQ.")],
        voices_h="Ils l’ont vécu",
        voices=[("« J’avais essayé des massages réguliers et des étirements, mais ce n’était qu’un soulagement temporaire. […] Je n’ai plus cette douleur lancinante en tapant au clavier. »", "Luis L., avis Google"),
                ("“What I loved most was that it wasn’t just about short-term relief. […] He truly cared about my long-term success.”", "Sam A., avis Google")],
        b_h="Réservez en une minute", b_p="Choisissez la façon qui vous convient. On planifie ensuite les quatre séances ensemble.",
        b_online=("Réserver en ligne", "Choisissez un créneau pour votre évaluation, la séance 1 du parcours.", "Voir les disponibilités →"),
        b_wa=("WhatsApp", "Un message, et je vous propose des créneaux.", "Écrire à Andrés →"),
        b_call=("Appeler", "(514) 233-7525, du lundi au samedi.", "Appeler →"),
        wa_text="Bonjour Andrés, j’aimerais réserver le Parcours postural.",
        b_how=[("1.", "Vous réservez l’évaluation"), ("2.", "On fixe les trois autres séances"), ("3.", "Vous payez le parcours, 395 $ + taxes")],
        g_h="Offrez le parcours en cadeau", g_p="Pour quelqu’un qui passe ses journées devant un écran ou qui s’entraîne tout l’hiver. Écrivez-moi et je prépare la carte-cadeau.",
        g_cta="Demander une carte-cadeau", g_text="Bonjour Andrés, j’aimerais offrir le Parcours postural en cadeau.",
        faq_h="Questions fréquentes",
        faq=[("Est-ce remboursé par les assurances ?", "Je remets des reçus RMPQ pour les massages. Vérifiez votre couverture annuelle auprès de votre assureur."),
             ("Jusqu’à quand est valable l’offre ?", "Réservez avant le 21 décembre 2026. Les quatre séances se font ensuite d’ici le 31 janvier 2027. Je suis absent du 22 au 30 décembre : on reprend dès le 31."),
             ("En combien de temps se fait le parcours ?", "À votre rythme, sur quelques semaines. On planifie les quatre séances ensemble après l’évaluation."),
             ("Où se passent les séances ?", "Chez X-Fit Saint-Laurent (3863, boul. Saint-Laurent, studio 201) ou au 6666, rue Saint-Urbain. Pour le parcours à domicile, écrivez-moi."),
             ("Puis-je l’offrir en cadeau ?", "Oui. Écrivez-moi sur WhatsApp et je prépare la carte-cadeau.")],
        bar_book="Réserver mon parcours", crumb="Parcours postural"),
    "en": dict(
        title="Postural Program in Montreal: $395 | Functional Body Method",
        desc="The Postural Program: posture assessment, two sports massages and one corrective exercise session, $395 + tax instead of $435. Montreal.",
        kicker="Postural Program", h1a="Your body,", h1b="your first collection.",
        lede="Four sessions to find the cause of your pain, treat it and learn to keep it away.",
        tx="+ tax", was_txt="per session", save=f"Save ${SAVE}", money=lambda v: f"${v}",
        dl="Offer valid until December 21, 2026. Sessions to be completed by January 31, 2027.",
        cta="Book my program", gift_cta="Give it as a gift",
        trust=[("5.0 ★", "25 Google reviews"), ("RMPQ", "receipts for massages"), ("2 studios", "or at home")],
        j_h="The program, in four sessions", j_p="At your own pace, with the same therapist from start to finish.",
        j=[("evaluer.webp", "Posture assessment against the wall", "Session 1", "Posture assessment", "We look at your posture and movement to find what is compensating."),
           ("retablir.webp", "Sports massage of the shoulder", "Session 2", "Sports massage", "We release the tissue involved, in depth."),
           ("m-hanche.webp", "Hip mobilization", "Session 3", "Sports massage", "We build on the work and measure progress."),
           ("renforcer.webp", "Supervised exercise session", "Session 4", "Corrective exercises", "You leave with a routine so the result lasts.")],
        v_h="What you save",
        v=[("Posture assessment", 120), ("2 sports massages", 240), ("1 corrective exercise session", 75)],
        v_tot="Per session", v_pack="Postural Program", v_note="Plus tax. In-studio prices.",
        who_h="Who is it for?",
        who=[("i-desk", "Screen-heavy days", "Neck, shoulders and back that pull by the end of the day."),
             ("i-run", "Athletes", "Pain that comes back every time training picks up."),
             ("i-receipt", "The insured", "Massages come with RMPQ receipts.")],
        voices_h="In their words",
        voices=[("« J’avais essayé des massages réguliers et des étirements, mais ce n’était qu’un soulagement temporaire. […] Je n’ai plus cette douleur lancinante en tapant au clavier. »", "Luis L., Google review"),
                ("“What I loved most was that it wasn’t just about short-term relief. […] He truly cared about my long-term success.”", "Sam A., Google review")],
        b_h="Book in one minute", b_p="Pick whatever suits you. We then schedule the four sessions together.",
        b_online=("Book online", "Pick a time for your assessment, session 1 of the program.", "See availability →"),
        b_wa=("WhatsApp", "Send a message and I will suggest times.", "Message Andrés →"),
        b_call=("Call", "(514) 233-7525, Monday to Saturday.", "Call →"),
        wa_text="Hi Andrés, I would like to book the Postural Program.",
        b_how=[("1.", "You book the assessment"), ("2.", "We set the other three sessions"), ("3.", "You pay for the program, $395 + tax")],
        g_h="Give the program as a gift", g_p="For someone who spends their days at a screen or trains all winter. Message me and I will prepare the gift card.",
        g_cta="Request a gift card", g_text="Hi Andrés, I would like to give the Postural Program as a gift.",
        faq_h="Common questions",
        faq=[("Is it covered by insurance?", "I provide RMPQ receipts for the massages. Check your yearly coverage with your insurer."),
             ("How long is the offer valid?", "Book before December 21, 2026. The four sessions are then completed by January 31, 2027. I’m away December 22 to 30 and back on the 31st."),
             ("How long does the program take?", "At your own pace, over a few weeks. We schedule the four sessions together after the assessment."),
             ("Where do sessions take place?", "At X-Fit Saint-Laurent (3863 Saint-Laurent Blvd, Studio 201) or at 6666 Saint-Urbain Street. For the program at home, message me."),
             ("Can I give it as a gift?", "Yes. Message me on WhatsApp and I will prepare the gift card.")],
        bar_book="Book my program", crumb="Postural Program"),
}


def page(lang):
    t = T[lang]
    m = t["money"]
    url = P.SITE + P.URL["promo"][lang]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": t["kicker"], "description": t["desc"], "provider": {"@id": P.SITE + "/#business"},
         "areaServed": ["Montréal", "Laval", "Blainville"],
         "offers": {"@type": "Offer", "price": PRICE, "priceCurrency": "CAD", "url": url, "availability": "https://schema.org/InStock", "validThrough": "2026-12-21"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": P.T[lang]["home"], "item": P.SITE + P.URL["home"][lang]},
            {"@type": "ListItem", "position": 2, "name": t["crumb"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}]}
    h = P.head(lang, "promo", t["title"], t["desc"], ld).replace("</head>", CSS + "</head>").replace("<body>\n", "<body>\n" + SPRITE_EXTRA + "\n", 1)
    wa = f'{P.WA}?text={quote(t["wa_text"])}'
    gw = f'{P.WA}?text={quote(t["g_text"])}'
    trust = "".join(f"<span><b>{a}</b> {b}</span>" for a, b in t["trust"])
    journey = "".join(f'<li><div class="node" aria-hidden="true">{i}</div><div class="jcard"><img src="/img/{img}" width="1200" height="800" loading="lazy" alt="{alt}"><div class="jb"><span>{s}</span><h3>{h3}</h3><p>{p}</p></div></div></li>'
                      for i, (img, alt, s, h3, p) in enumerate(t["j"], 1))
    rows = "".join(f"<tr><td>{a}</td><td>{m(b)}</td></tr>" for a, b in t["v"])
    who = "".join(f'<div><svg class="ic" aria-hidden="true"><use href="#{ic}"/></svg><span><b>{b}</b>{s}</span></div>' for ic, b, s in t["who"])
    voices = "".join(f'<figure><div class="stars" aria-label="5/5">★★★★★</div><blockquote>{q}</blockquote><figcaption>{w}</figcaption></figure>' for q, w in t["voices"])
    faqs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    how = "".join(f"<span><b>{n}</b> {s}</span>" for n, s in t["b_how"])
    o, w_, c = t["b_online"], t["b_wa"], t["b_call"]
    body = f'''<section class="paper">
 <div class="wrap">
  <nav class="crumbs" aria-label="Fil d’Ariane"><a href="{P.URL["home"][lang]}">{P.T[lang]["home"]}</a> › {t["crumb"]}</nav>
  <div class="phero">
   <div>
    <div class="kicker">{t["kicker"]}</div>
    <h1>{t["h1a"]} <em>{t["h1b"]}</em></h1>
    <p class="lede">{t["lede"]}</p>
    <div class="price"><b>{m(PRICE)}</b><span class="tx">{t["tx"]}</span><span class="was"><s>{m(FULL)}</s> {t["was_txt"]}</span><span class="save">{t["save"]}</span></div>
    <p class="deadline">{t["dl"]}</p>
    <div class="cta"><a class="btn main" href="#reserver">{t["cta"]}</a><a class="btn ghost" href="#cadeau">{t["gift_cta"]}</a></div>
    <div class="trust">{trust}</div>
   </div>
   <img class="mandala" src="/img/parcours-mandala.webp" width="800" height="800" alt="" fetchpriority="high">
  </div>
 </div>
</section>
<section class="band">
 <div class="wrap">
  <div class="head"><h2>{t["j_h"]}</h2><p class="lede">{t["j_p"]}</p></div>
  <ol class="journey">{journey}</ol>
 </div>
</section>
<section class="band wallband">
 <div class="wrap value">
  <div>
   <h2 style="margin-bottom:22px">{t["v_h"]}</h2>
   <table class="vtable">{rows}<tr class="tot"><td>{t["v_tot"]}</td><td>{m(FULL)}</td></tr><tr class="pack"><td>{t["v_pack"]}</td><td>{m(PRICE)}</td></tr></table>
   <p style="margin-top:12px;font-size:14px;color:var(--mute)">{t["v_note"]}</p>
  </div>
  <div class="who"><h3 style="margin-bottom:6px">{t["who_h"]}</h3>{who}</div>
 </div>
</section>
<section class="band">
 <div class="wrap">
  <div class="head"><h2>{t["voices_h"]}</h2></div>
  <div class="voices">{voices}</div>
 </div>
</section>
<section class="band book" id="reserver">
 <div class="wrap">
  <div class="head"><h2>{t["b_h"]}</h2><p class="lede">{t["b_p"]}</p></div>
  <div class="ways">
   <a class="way main" href="{P.BK}"><svg class="ic" aria-hidden="true"><use href="#i-cal"/></svg><h3>{o[0]}</h3><p>{o[1]}</p><span class="go">{o[2]}</span></a>
   <a class="way" href="{wa}"><svg class="ic" aria-hidden="true"><use href="#i-chat"/></svg><h3>{w_[0]}</h3><p>{w_[1]}</p><span class="go">{w_[2]}</span></a>
   <a class="way" href="tel:+15142337525"><svg class="ic" aria-hidden="true"><use href="#i-phone2"/></svg><h3>{c[0]}</h3><p>{c[1]}</p><span class="go">{c[2]}</span></a>
  </div>
  <div class="steps3">{how}</div>
 </div>
</section>
<section class="band" id="cadeau">
 <div class="wrap">
  <div class="gift">
   <div><h2 style="margin-bottom:12px">{t["g_h"]}</h2><p class="lede" style="margin:0 0 22px">{t["g_p"]}</p><a class="btn main" href="{gw}">{t["g_cta"]}</a></div>
   <svg class="ic" aria-hidden="true"><use href="#i-gift"/></svg>
  </div>
 </div>
</section>
<section class="band wallband" id="faq-s">
 <div class="wrap faqw">
  <h2>{t["faq_h"]}</h2>
  <div>{faqs}</div>
 </div>
</section>
<div class="bar"><a class="btn main" href="#reserver">{t["bar_book"]}</a><a class="btn ghost" href="{wa}" aria-label="WhatsApp" style="background:#fff">WhatsApp</a></div>
'''
    return h + body + P.footer(lang)


if __name__ == "__main__":
    for lang in ("fr", "en"):
        P.write(P.URL["promo"][lang], page(lang))
    P.sitemap()
    print("ok")
