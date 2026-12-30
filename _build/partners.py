#!/usr/bin/env python3
"""Pages partenaires : une page courte par lieu partenaire (ex. /pista/), avec son code promo.

Usage, depuis la racine du dépôt :  python3 _build/partners.py
Pour ajouter un partenaire : ajouter une ligne dans PARTNERS, relancer le script, publier.
Les pages sont en noindex (elles servent au suivi, pas au référencement).
Le passage par la page est visible dans GA4 : rapport Pages (chemin /pista/ etc.)
et événement « visite_partenaire » (paramètre partenaire).
"""
import os
import re
import sys
from html import escape as esc
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages as P  # noqa: E402  (header, footer, GA, SPRITE, BK, WA)

ROOT = P.ROOT
VALID = "30 juin 2027"

# Slugs des partenaires qui ont DIT OUI. Une page n’est publiée que si son slug est ici.
# Exemple : ACTIVE = {"pista", "equilibre"}
ACTIVE = set()

# slug, nom affiché, code, type ("cafe", "studio", "danse", "clinique", "bureau", "campus", "gym")
PARTNERS = [
    ("pista", "Café Pista", "PISTA15", "cafe"),
    ("lakafe", "Lakafe", "LAKAFE15", "cafe"),
    ("petitdep", "Le Petit Dep", "PETITDEP15", "cafe"),
    ("cafesl", "Café Saint-Laurent", "CAFESL15", "cafe"),
    ("graine", "La Graine Brûlée", "GRAINE15", "cafe"),
    ("vert", "Le Café Vert", "VERT15", "cafe"),
    ("hola", "Holà café", "HOLA15", "cafe"),
    ("equilibre", "Studio Équilibre", "EQUILIBRE15", "studio"),
    ("innocere", "Innocere Yoga", "INNOCERE15", "studio"),
    ("salty", "Salty le Studio", "SALTY15", "studio"),
    ("encore", "EN-CORE Pilates", "ENCORE15", "studio"),
    ("mtlpilates", "MTLPILATES", "MTLP15", "studio"),
    ("joie", "Studio Joie", "JOIE15", "studio"),
    ("mysore", "Mysore Montréal", "MYSORE15", "studio"),
    ("danse", "l’Édifice Wilder", "DANSE15", "danse"),
    ("kinatex", "Kinatex", "KINATEX15", "clinique"),
    ("bureau", "votre espace de travail", "BUREAU15", "bureau"),
    ("uqam", "l’UQAM", "UQAM15", "campus"),
    ("xfit", "X-Fit Saint-Laurent", "XFIT15", "gym"),
]

# accroche selon le type de lieu
WHO = {
    "cafe": ("Bienvenue, clientèle de {n}", "Des heures devant l’écran ? Nuque, épaules et dos qui tirent en fin de journée ? On trouve la cause et on la règle."),
    "studio": ("Bienvenue, membres de {n}", "Votre pratique vous a appris à écouter votre corps. Quand une douleur ou une raideur s’installe, je prends le relais pour que vous reveniez sur le tapis."),
    "danse": ("Bienvenue, danseuses et danseurs de {n}", "Massothérapie sportive et posturologie pour récupérer entre les répétitions et prévenir les blessures."),
    "clinique": ("Patients de {n}", "Vos traitements sont terminés ? Je prends le relais pour le renforcement, afin d’éviter les rechutes."),
    "bureau": ("Bienvenue, gens de bureau", "Assis toute la journée ? Une évaluation posturale et un massage ciblé changent la fin de vos journées."),
    "campus": ("Communauté de {n}", "Étudiants et personnel : massothérapie sportive, posturologie et entraînement, à deux pas du campus."),
    "gym": ("Membres de {n}", "Vous vous entraînez déjà ici. Ajoutez un massage sportif ou une évaluation posturale pour progresser sans douleur."),
}

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons_extra.svg"), encoding="utf-8") as f:
    _promo = f.read()
EXTRA_ICONS = "".join(re.findall(r'<symbol id="i-(?:cal|chat|phone2|desk)".*?</symbol>', _promo, re.S))
SPRITE = P.SPRITE.replace("</svg>", EXTRA_ICONS + "</svg>", 1) if EXTRA_ICONS else P.SPRITE

STYLE = """<style>
.paper{background:#faf8f3}
.phero{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(28px,5vw,72px);align-items:center;padding-top:clamp(20px,3vw,40px);padding-bottom:clamp(48px,6vw,88px)}
.phero h1{font-size:clamp(40px,5vw,68px);margin-bottom:18px}
.phero h1 em{font-style:normal;color:var(--blue)}
.codebox{display:flex;align-items:center;gap:14px 18px;flex-wrap:wrap;margin:26px 0 12px;padding:18px 22px;background:#fff;border:1px dashed var(--blue);border-radius:4px;width:max-content;max-width:100%}
.codebox small{display:block;color:var(--mute);font-size:13px;margin-bottom:2px}
.codebox b{font:600 clamp(34px,4vw,46px)/1 Saira,sans-serif;letter-spacing:.04em;color:var(--ink)}
.codebox button{font:600 14px Figtree,sans-serif;background:var(--blue);color:#fff;border:0;border-radius:999px;padding:9px 16px;cursor:pointer}
.cond{font-size:14px;color:var(--mute);max-width:52ch;margin:0 0 24px}
.trust{display:flex;flex-wrap:wrap;gap:8px 22px;margin-top:22px;font-size:14px;color:var(--mute)}
.trust b{color:var(--ink)}
.howto{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.howto li{display:grid;grid-template-columns:44px 1fr;gap:14px;align-items:start;background:#fff;border-radius:4px;padding:18px 20px}
.howto .n{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;font:600 18px Saira,sans-serif;background:var(--ink);color:#fff}
.howto li:first-child .n{background:var(--blue)}
.howto b{display:block;margin-bottom:2px}.howto span{color:var(--mute);font-size:15px}
.svc3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.svc3 a{display:flex;flex-direction:column;gap:8px;background:var(--wall);border-radius:4px;padding:24px;text-decoration:none;color:var(--ink)}
.svc3 .ic{width:40px;height:40px;color:var(--blue)}
.svc3 h3{font-size:22px;font-weight:600}.svc3 p{margin:0;color:var(--mute);font-size:15px;line-height:1.5}
.svc3 .go{margin-top:auto;padding-top:6px;font-weight:600;color:var(--blue)}
.book{background:var(--ink);color:#fff}
.book .head p{color:var(--muteD)}
.ways{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:16px}
.way{background:var(--ink2);border:1px solid var(--lineD);border-radius:4px;padding:26px;display:flex;flex-direction:column;gap:10px;text-decoration:none;color:#fff}
.way.main{background:var(--blue);border-color:var(--blue)}
.way .ic{width:44px;height:44px;padding:10px;border-radius:50%;background:rgba(255,255,255,.14);color:#fff}
.way h3{font-size:24px;font-weight:600}
.way p{margin:0;color:rgba(255,255,255,.78);font-size:15px;line-height:1.5}
.way .go{margin-top:auto;padding-top:10px;font-weight:600}
.en{font-size:15px;color:var(--mute);margin-top:18px}
@media(max-width:860px){
 .phero,.svc3,.ways{grid-template-columns:minmax(0,1fr)}
}
</style>"""


def page(slug, name, code, kind):
    key = "p_" + slug
    path = f"/{slug}/"
    P.URL[key] = {"fr": path, "en": "/en/"}
    kick, lede = WHO[kind]
    kick = kick.format(n=name)
    title = f"15 % sur votre première séance – {name} | Functional Body Method"
    wa_txt = quote(f"Bonjour Andrés, j’aimerais réserver ma première séance avec le code {code}.")
    wa = f"{P.WA}?text={wa_txt}"
    track = (f"<script>if(window.gtag)gtag('event','visite_partenaire',{{partenaire:'{slug}',code:'{code}'}});"
             "function cp(b){try{navigator.clipboard.writeText(b.dataset.c);b.textContent='Copié ✓'}catch(e){}}</script>")
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
{P.GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(f'Offre partenaire {name} : 15 % sur votre première séance de massothérapie sportive, posturologie ou entraînement avec Andrés Romero, Montréal.')}">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{P.SITE}{path}">
<meta name="theme-color" content="#090b18">
<link rel="icon" type="image/png" href="/logo-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Saira:wght@400;500;600&family=Figtree:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={P.ASSET_V}">
{STYLE}
{track}
</head>
<body>
{SPRITE}
{P.header("fr", key)}
<main>
<section class="paper">
 <div class="wrap">
  <div class="phero">
   <div>
    <div class="kicker">{esc(kick)}</div>
    <h1>15 % sur votre <em>première séance.</em></h1>
    <p class="lede">{esc(lede)}</p>
    <div class="codebox"><div><small>Votre code</small><b>{code}</b></div><button type="button" data-c="{code}" onclick="cp(this)">Copier</button></div>
    <p class="cond">Inscrivez ce code dans le champ « Code promo » en réservant. Valable sur la première séance des nouveaux clients, non cumulable avec les forfaits, jusqu’au {VALID}.</p>
    <div class="cta"><a class="btn main" href="{P.BK}">Réserver avec mon code</a><a class="btn ghost" href="{wa}">WhatsApp</a></div>
    <div class="trust"><span><b>5,0 ★</b> avis Google</span><span><b>Reçus</b> RMPQ pour les massages</span><span><b>X-Fit Saint-Laurent</b> ou à domicile</span></div>
    <p class="en">English? Same offer: book online and enter <b>{code}</b> in the promo code field.</p>
   </div>
   <ol class="howto">
    <li><span class="n">1</span><span><b>Choisissez un créneau</b>Massage sportif, évaluation posturale ou entraînement, du lundi au samedi.</span></li>
    <li><span class="n">2</span><span><b>Inscrivez {code}</b>Dans le champ « Code promo » du formulaire de réservation.</span></li>
    <li><span class="n">3</span><span><b>Payez 15 % de moins</b>Le rabais est appliqué au paiement de votre première séance.</span></li>
   </ol>
  </div>
 </div>
</section>
<section class="band">
 <div class="wrap">
  <div class="head"><h2>Choisissez votre séance</h2><p class="lede">Moins de douleur, plus de vie. Pas un gym bro : un guide pour votre corps.</p></div>
  <div class="svc3">
   <a href="{P.URL["massage"]["fr"]}"><svg class="ic"><use href="#i-hand"/></svg><h3>Massothérapie sportive</h3><p>On libère en profondeur les tissus qui tirent. Reçus RMPQ.</p><span class="go">Découvrir →</span></a>
   <a href="{P.URL["posture"]["fr"]}"><svg class="ic"><use href="#i-scan"/></svg><h3>Posturologie</h3><p>On trouve ce qui compense dans votre posture et pourquoi la douleur revient.</p><span class="go">Découvrir →</span></a>
   <a href="{P.URL["training"]["fr"]}"><svg class="ic"><use href="#i-dumbbell"/></svg><h3>Entraînement personnel</h3><p>Des exercices correctifs pour que le résultat tienne.</p><span class="go">Découvrir →</span></a>
  </div>
 </div>
</section>
<section class="band book" id="reserver">
 <div class="wrap">
  <div class="head"><h2>Réservez en une minute</h2><p class="lede">N’oubliez pas votre code : {code}</p></div>
  <div class="ways">
   <a class="way main" href="{P.BK}"><svg class="ic" aria-hidden="true"><use href="#i-cal"/></svg><h3>Réserver en ligne</h3><p>Inscrivez {code} dans « Code promo ».</p><span class="go">Voir les disponibilités →</span></a>
   <a class="way" href="{wa}"><svg class="ic" aria-hidden="true"><use href="#i-chat"/></svg><h3>WhatsApp</h3><p>Le message contient déjà votre code.</p><span class="go">Écrire à Andrés →</span></a>
   <a class="way" href="tel:+15142337525"><svg class="ic" aria-hidden="true"><use href="#i-phone2"/></svg><h3>Appeler</h3><p>(514) 233-7525. Mentionnez {code}.</p><span class="go">Appeler →</span></a>
  </div>
 </div>
</section>
{P.footer("fr")}'''


if __name__ == "__main__":
    import shutil
    n = 0
    for slug, name, code, kind in PARTNERS:
        d = os.path.join(ROOT, slug)
        if slug in ACTIVE:
            P.write(f"/{slug}/", page(slug, name, code, kind)); n += 1
        elif os.path.isfile(os.path.join(d, "index.html")) and len(os.listdir(d)) == 1:
            shutil.rmtree(d)  # page d’un partenaire pas encore confirmé : retirée
    print(n, "pages partenaires publiées")
