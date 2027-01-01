# Articles du blog (un fichier par article)

Chaque fichier `AAAA-MM-JJ-sujet.json` ajoute un article en français et en anglais.
`_build/pages.py` les lit tous : l’article apparaît sur /blog/ et /en/blog/ (les plus récents en premier),
dans « À lire aussi » des pages de services (les 3 plus récents) et dans le sitemap.

## Champs

- `key` : identifiant court et unique, en minuscules sans espaces (ex. `doms`).
- `date` : AAAA-MM-JJ, date de publication.
- `url` : `{"fr": "/blog/slug-fr/", "en": "/en/blog/slug-en/"}`. Slugs courts, en minuscules, avec des tirets.
- `img`, `w`, `h` : une photo existante de `/img/` (vérifier la taille réelle), ex. `/img/s-fente.webp`, 1400, 933.
- `svc` : le service vers lequel mène l’encadré : `massage`, `posture` ou `training`.
- `fr` et `en`, chacun avec :
  `title`, `seo` (titre de page, finit par « | Functional Body Method »), `desc` (environ 150 caractères),
  `tag` (catégorie courte), `crumb` (titre court), `mins` (ex. « 4 min »), `alt` (description de la photo),
  `toc_h` (« Dans cet article » / « In this article »), `toc` (titres des h2, dans l’ordre),
  `aside` : [catégorie, titre, phrase, texte du bouton],
  `body` : HTML. Commence par `<div class="tldr"><b>En bref</b>…</div>`, puis des `<h2 id="a1">`…`<h2 id="aN">`
  (un par entrée de `toc`), `<p>`, `<h3>`, `<ul><li>`, un `<div class="warn">` si utile, et une phrase finale d’invitation.

## Règles de contenu

- Sujets : techniques, entraînement, philosophie d’entraînement, récupération, posture, curiosités du fitness.
  Toujours utile pour les clients d’Andrés (massothérapie sportive, posturologie, entraînement personnel à Montréal).
- Exact et prudent : pas de chiffres inventés, pas de promesse de guérison, pas de diagnostic.
  Ajouter un avertissement quand un symptôme mérite une consultation.
- Ton : direct, vouvoiement en français, phrases courtes, 600 à 900 mots par langue.
- Ne jamais réutiliser un sujet ou un slug déjà présent (voir la liste des fichiers et `ARTICLES` dans pages.py).

## SEO local (Montréal / Québec), obligatoire

- `seo` et `desc` contiennent « Montréal » (EN : « Montreal ») et le métier : massothérapeute sportif, entraîneur personnel ou posturologie.
- Une section `h2` avec un angle local : climat et saisons (hiver, glace, retour du printemps), sports d’ici (hockey, ski, patin,
  course sur le mont Royal ou le canal de Lachine, vélo, marathon de Montréal), vie de bureau au centre-ville, télétravail.
- Le dernier paragraphe rappelle les lieux : studio X-Fit sur le boulevard Saint-Laurent, rue St-Urbain (Plateau-Mont-Royal),
  et à domicile à Montréal, Laval et Blainville. Mentionner le reçu RMPQ quand il s’agit de massothérapie.
- Le français s’adresse d’abord à une clientèle québécoise : termes d’ici (courriel, fin de semaine), pas d’expressions de France.
- Rester naturel : pas de bourrage de mots-clés, deux ou trois mentions locales bien placées suffisent.

## Publier

```
python3 _build/pages.py && python3 _build/landing.py && python3 _build/home_en.py

(Ne jamais lancer `_build/promo.py` : obsolète, il remplacerait la redirection /parcours-postural/ → /offre-nouvel-an/.)
git add -A && git commit -m "Blog : …" && git push origin main
```
