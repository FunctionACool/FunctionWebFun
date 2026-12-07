#!/usr/bin/env python3
"""Redirections des anciennes adresses Squarespace vers le nouveau site, et page 404.

Usage, depuis la racine du dépôt :  python3 _build/redirects.py

GitHub Pages ne permet pas de vraies redirections 301. Chaque ancienne adresse
reçoit donc une petite page qui redirige tout de suite (meta refresh à 0 seconde,
que Google traite comme une redirection permanente) et qui pointe vers la
nouvelle page avec une balise canonical. Ces pages ne vont pas dans le sitemap.

Pour ajouter une redirection : ajouter une ligne dans REDIRECTS, puis relancer.
"""
import json
import os
from html import escape as esc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.functionalbodymethod.com"

# ancienne adresse (sans / final)  ->  nouvelle adresse
REDIRECTS = {
    "/services": "/massotherapie-sportive/",
    "/ourservices": "/massotherapie-sportive/",
    "/strategic-manual-therapy": "/massotherapie-sportive/",
    "/strategic-personal-training": "/entrainement-personnel/",
    "/thefunctionalmethod": "/parcours-postural/",
    "/insidethefunctionalmethod": "/blog/",
    "/insidethefunctionalmethod/posturologie-montral-valuation-et-traitement-fbm": "/posturologie/",
    "/insidethefunctionalmethod/posturologie-montreal": "/posturologie/",
    "/insidethefunctionalmethod/desk-pain-sports-massage-montreal": "/blog/douleur-cou-ordinateur/",
    "/insidethefunctionalmethod/calisthenics-coaching-community-montreal": "/entrainement-personnel/",
    "/insidethefunctionalmethod/functional-strength-vs-aesthetics-montreal": "/entrainement-personnel/",
}

STUB = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Page déplacée | Functional Body Method</title>
<link rel="canonical" href="{abs}">
<meta http-equiv="refresh" content="0; url={new}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>location.replace({js});</script>
</head>
<body>
<p>Cette page a déménagé : <a href="{new}">{abs}</a></p>
</body>
</html>
"""

PAGE_404 = """<!DOCTYPE html>
<html lang="fr">
<head>
<!-- Google Analytics (GA4) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-4Q7RK64GFE"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-4Q7RK64GFE');
document.addEventListener('click', function (e) {{
  var a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
  var h = a.getAttribute('href') || '';
  if (h.indexOf('setmore.com') > -1) gtag('event', 'clic_reservation', {{link_url: h}});
  else if (h.indexOf('wa.me') > -1) gtag('event', 'clic_whatsapp', {{link_url: h}});
  else if (h.indexOf('tel:') === 0) gtag('event', 'clic_telephone', {{link_url: h}});
}});
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page introuvable | Functional Body Method</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/png" href="/logo-mark.png">
<script>
// Anciennes adresses écrites autrement (majuscules, / final, paramètres) : on redirige quand même.
(function () {{
  var map = {map};
  var p = location.pathname.toLowerCase().replace(/\\/+$/, "");
  if (map[p]) {{ location.replace(map[p]); return; }}
  if (p.indexOf("/insidethefunctionalmethod/") === 0) {{ location.replace("/blog/"); }}
}})();
</script>
<style>
 body{{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;background:#090b18;color:#fff;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;text-align:center;padding:24px}}
 h1{{font-size:clamp(28px,6vw,44px);margin:0 0 12px}} p{{color:#b4bed0;margin:0 0 28px;line-height:1.5}}
 .b{{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}}
 a{{color:#fff;text-decoration:none;border:1px solid rgba(255,255,255,.35);padding:12px 18px;border-radius:8px}}
 a.p{{background:#2f6bff;border-color:#2f6bff}} img{{width:72px;margin-bottom:20px}}
</style>
</head>
<body>
<main>
 <img src="/logo-mark-white.png" alt="Functional Body Method">
 <h1>Cette page n'existe plus.</h1>
 <p>Trouvons la sortie : choisissez une page ci-dessous.<br>This page no longer exists.</p>
 <div class="b">
  <a class="p" href="/">Accueil</a>
  <a href="/massotherapie-sportive/">Massothérapie sportive</a>
  <a href="/posturologie/">Posturologie</a>
  <a href="/entrainement-personnel/">Entraînement</a>
  <a href="/blog/">Blog</a>
  <a href="/en/">English</a>
 </div>
</main>
</body>
</html>
"""


def main():
    for old, new in REDIRECTS.items():
        folder = os.path.join(ROOT, old.strip("/"))
        index = os.path.join(folder, "index.html")
        if os.path.exists(index) and "Page déplacée" not in open(index, encoding="utf-8").read():
            raise SystemExit(f"Refus : {old} est une vraie page du site, pas une redirection.")
        os.makedirs(folder, exist_ok=True)
        with open(index, "w", encoding="utf-8") as f:
            f.write(STUB.format(abs=esc(SITE + new), new=esc(new), js=json.dumps(new)))
        print(f"{old} -> {new}")
    lower = {k.lower(): v for k, v in REDIRECTS.items()}
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
        f.write(PAGE_404.format(map=json.dumps(lower, ensure_ascii=False)))
    print("404.html ok")


if __name__ == "__main__":
    main()
