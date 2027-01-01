"""Génère /en/index.html à partir de index.html. Usage : python3 _build/home_en.py (depuis la racine)."""
import os
s=open('index.html').read()
R=[('<html lang="fr">','<html lang="en">'),
('<title>Massothérapie sportive et posturologie à Montréal | Functional Body Method</title>','<title>Sports Massage & Posturology in Montreal | Functional Body Method</title>'),
('content="Massothérapie sportive, posturologie et entraînement de performance avec Andrés Romero, Plateau-Mont-Royal. Reçus RMPQ, service à domicile. Réservez en ligne."','content="Sports massage, posturology and performance training with Andrés Romero in Montreal. RMPQ insurance receipts, two studios and at-home service. Book online."'),
('<link rel="canonical" href="https://www.functionalbodymethod.com/">','<link rel="canonical" href="https://www.functionalbodymethod.com/en/">'),
('<meta property="og:locale" content="fr_CA">\n<meta property="og:locale:alternate" content="en_CA">','<meta property="og:locale" content="en_CA">\n<meta property="og:locale:alternate" content="fr_CA">'),
('<meta property="og:url" content="https://www.functionalbodymethod.com/">','<meta property="og:url" content="https://www.functionalbodymethod.com/en/">'),
('<meta property="og:title" content="Massothérapie sportive et posturologie à Montréal | Functional Body Method">','<meta property="og:title" content="Sports Massage & Posturology in Montreal | Functional Body Method">'),
('<meta property="og:description" content="Traiter la cause de la douleur, puis vous rendre plus fort. Andrés Romero, Plateau-Mont-Royal. Reçus RMPQ.">','<meta property="og:description" content="Treat the cause of pain, then get stronger than before. Andrés Romero, Montreal. RMPQ receipts.">'),
('<a href="/" hreflang="fr" aria-current="page">FR</a><a href="/en/" hreflang="en">EN</a>','<a href="/" hreflang="fr">FR</a><a href="/en/" hreflang="en" aria-current="page">EN</a>')]
for a,b in R:
    assert a in s,a[:60]; s=s.replace(a,b)
for a,b in [('href="/massotherapie-sportive/"','href="/en/sports-massage/"'),('href="/posturologie/"','href="/en/posturology/"'),('href="/entrainement-personnel/"','href="/en/personal-training/"'),('href="/blog/"','href="/en/blog/"'),('href="/offre-nouvel-an/"','href="/en/new-year-offer/"'),('href="/douleur-travail-bureau/"','href="/en/desk-work-pain/"'),('href="/coureurs/"','href="/en/runners/"'),('href="/danseurs/"','href="/en/dancers/"'),('href="/entreprises/"','href="/en/corporate-wellness/"'),('href="/alliances/"','href="/en/partnerships/"'),('href="/guide-dos-bureau/"','href="/en/desk-back-guide/"'),('href="/offre-nouvel-an/"','href="/en/new-year-offer/"'),('href="/plateau-mont-royal/"','href="/en/plateau-mont-royal/"'),('href="/mile-ex/"','href="/en/mile-ex/"'),('href="/centre-ville/"','href="/en/downtown/"'),('href="/mal-de-dos/"','href="/en/back-pain/"'),('href="/douleur-cou-epaules/"','href="/en/neck-shoulder-pain/"'),('href="/maux-de-tete-tension/"','href="/en/tension-headaches/"')]:
    s=s.replace(a,b)
s=s.replace('aria-label="Photo précédente"','aria-label="Previous photo"').replace('aria-label="Photo suivante"','aria-label="Next photo"').replace('aria-label="Photos du studio"','aria-label="Studio photos"')
s=s.replace('src="img/','src="../img/').replace('href="img/','href="../img/').replace('"logo-mark','"../logo-mark')
s=s.replace('alt="Andrés Romero, massothérapeute sportif, mobilise la hanche et le bas du dos d’un client sur la table de traitement au studio X-Fit à Montréal"','alt="Andrés Romero, sports massage therapist, mobilises a client’s hip and lower back on the treatment table at the X-Fit studio in Montreal"')
os.makedirs('en',exist_ok=True); open('en/index.html','w').write(s); print('en ok')
