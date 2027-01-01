# Aperçu privé (noindex) de l'accueil avec vidéo en fond du hero -> /apercu-video/
import re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(R, 'index.html')).read()
old = re.search(r'  <img src="img/hero-xfit.webp"[^>]*>\n', s).group(0)
vid = ('  <video class="hvid" autoplay muted loop playsinline preload="auto" poster="/img/hero-video-poster.webp" aria-hidden="true" data-d="/video/hero-loop.mp4" data-m="/video/hero-loop-v.mp4" data-pd="/img/hero-video-poster.webp" data-pm="/img/hero-video-poster-v.webp"></video>\n'
       '  <script>(function(){var v=document.querySelector(".hvid"),m=matchMedia("(max-width:600px)").matches;if(matchMedia("(prefers-reduced-motion:reduce)").matches){v.removeAttribute("autoplay")}v.poster=m?v.dataset.pm:v.dataset.pd;v.src=m?v.dataset.m:v.dataset.d;})();</script>\n')
s = s.replace(old, vid, 1)
css = ('.hero>video.hvid{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 40%;z-index:-2}\n'
       '.hero:has(.hvid)::before{background:linear-gradient(90deg,rgba(9,11,24,.88) 0%,rgba(9,11,24,.62) 38%,rgba(9,11,24,.22) 70%,rgba(9,11,24,.12) 100%),linear-gradient(0deg,rgba(9,11,24,.7) 0%,rgba(9,11,24,0) 40%)}\n'
       '@media(max-width:860px){.hero>video.hvid{position:relative;inset:auto;z-index:0;height:auto;aspect-ratio:4/3.3;-webkit-mask-image:linear-gradient(#000 72%,transparent);mask-image:linear-gradient(#000 72%,transparent)}}\n'
       '@media(max-width:600px){.hero>video.hvid{aspect-ratio:4/5;object-position:50% 40%;-webkit-mask-image:linear-gradient(#000 55%,transparent 98%);mask-image:linear-gradient(#000 55%,transparent 98%)}}\n')
s = s.replace('</style>', css + '</style>', 1)
s = re.sub(r'<meta name="robots"[^>]*>', '', s)
s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
s = re.sub(r'<link rel="alternate" hreflang[^>]*>\n?', '', s)
s = re.sub(r'(src|href|poster)="(?![/#]|https?:|mailto:|tel:|data:|javascript:)([^"]+)"', r'\1="/\2"', s)
s = re.sub(r'href="#(?!top")([a-z][^"]*)"', r'href="/#\1"', s)
os.makedirs(os.path.join(R, 'apercu-video'), exist_ok=True)
open(os.path.join(R, 'apercu-video', 'index.html'), 'w').write(s)
print('apercu-video ok')
