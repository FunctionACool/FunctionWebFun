# v2 : la section 3D propose 3 services (massage avec durées 30/60/90, posturologie, entraînement).
# Remplace le bloc .stage3d et le CSS de la v1 dans index.html.
import re, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import body3d_section as V1

SETMORE = "https://andresromeromtl.setmore.com/"
ZN = [  # zone, service par défaut
 ("Nuque et épaules", "Neck and shoulders", "massage"),
 ("Dos et lombaires", "Back and lower back", "massage"),
 ("Coude et poignet", "Elbow and wrist", "massage"),
 ("Hanches et genoux", "Hips and knees", "posture"),
 ("Récupération sportive", "Sports recovery", "massage"),
 ("Force et performance", "Strength and performance", "training"),
]
L = V1.L

def durations(prices):
    out = []
    for m, fr, en in prices:
        pressed = "true" if m == 60 else "false"
        out.append(f'<button type="button" class="dur" data-min="{m}" data-fr="{fr}" data-en="{en}" data-href="{SETMORE}" aria-pressed="{pressed}">{m}&nbsp;min</button>')
    return "".join(out)

def section_html(prices):
    names = "".join(f'<span class="zname" data-i="{i}" data-svc="{z[2]}" hidden>{L("Zone : ", "Area: ")}<b>{L(z[0], z[1])}</b></span>' for i, z in enumerate(ZN))
    tabs = "".join(f'<button type="button" class="stab" role="tab" data-s="{k}" aria-selected="{str(k == "massage").lower()}">{L(fr, en)}</button>'
                   for k, fr, en in [("massage", "Massage sportif", "Sports massage"), ("posture", "Posturologie", "Posturology"), ("training", "Entraînement", "Training")])
    more = L("En savoir plus", "Learn more")
    book = L("Réserver", "Book")
    return f'''   <div class="stage3d">
    <div class="viewer" data-body3d>
     <canvas aria-label="Silhouette 3D : glissez pour tourner, touchez un point bleu"></canvas>
     <div class="hint">{L("Glissez pour tourner, touchez un point bleu", "Drag to turn, tap a blue dot")}</div>
     <div class="v-off">{L("Choisissez votre soin à droite.", "Choose your treatment on the right.")}</div>
    </div>
    <div class="zside">
     <div class="zcard" aria-live="polite">
      <p class="zlabel"><span class="zpick">{L("Touchez un point bleu sur le corps, puis choisissez votre soin.", "Tap a blue dot on the body, then choose your treatment.")}</span>{names}</p>
      <div class="stabs" role="tablist" aria-label="{'Soins'}">{tabs}</div>
      <div class="spanel" data-s="massage">
       <h3>{L("Massothérapie sportive", "Sports massage")}</h3>
       <p>{L("On trouve la cause, puis on la traite en profondeur. Reçus RMPQ.", "We find the cause, then treat it in depth. RMPQ receipts.")}</p>
       <p class="dlabel">{L("Durée", "Length")}</p>
       <div class="durs" role="group" aria-label="Durée">{durations(prices)}</div>
       <div class="zgo"><a class="dbook" href="{SETMORE}">{book}</a><span class="dprice"></span><a class="more" href="/massotherapie-sportive/">{more}</a></div>
      </div>
      <div class="spanel" data-s="posture" hidden>
       <h3>{L("Posturologie", "Posturology")}</h3>
       <p>{L("On lit votre posture, on trouve ce qui compense, puis on corrige avec la thérapie manuelle et des exercices ciblés.", "We read your posture, find what compensates, then correct it with manual therapy and targeted exercises.")}</p>
       <div class="zgo"><a href="{SETMORE}">{book}</a><span>{L("120 $, + taxes", "$120, + tax")}</span><a class="more" href="/posturologie/">{more}</a></div>
      </div>
      <div class="spanel" data-s="training" hidden>
       <h3>{L("Entraînement personnel", "Personal training")}</h3>
       <p>{L("Un programme sur mesure pour devenir plus fort et plus mobile, sans vous blesser.", "A custom plan to get stronger and more mobile, without injury.")}</p>
       <div class="zgo"><a href="{SETMORE}functional">{book}</a><span>{L("dès 75 $, + taxes", "from $75, + tax")}</span><a class="more" href="/entrainement-personnel/">{more}</a></div>
      </div>
     </div>
    </div>
   </div>
'''

CSS = '''
/* section 3D « Où avez-vous mal ? » (v2 : trois soins) */
.stage3d{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(16px,3vw,40px);align-items:stretch;margin-top:clamp(18px,3vw,34px)}
.viewer{position:relative;min-height:clamp(470px,52vw,640px);border-radius:6px;overflow:hidden;background:radial-gradient(55% 45% at 28% 28%,rgba(138,108,255,.17),transparent 70%),radial-gradient(50% 42% at 76% 72%,rgba(55,198,214,.17),transparent 70%),radial-gradient(70% 60% at 50% 45%,#fff,#eceef5)}
.viewer canvas{position:absolute;inset:0;width:100%;height:100%;display:block;touch-action:pan-y;cursor:grab;opacity:0;transition:opacity .8s}
.viewer.ready canvas{opacity:1}.viewer canvas:active{cursor:grabbing}
.viewer .hint{position:absolute;left:14px;bottom:14px;font-size:13px;color:var(--mute);background:rgba(255,255,255,.88);padding:7px 12px;border-radius:999px;pointer-events:none;transition:opacity .6s;opacity:0}
.viewer.ready .hint{opacity:1}
.viewer .v-off{position:absolute;inset:0;display:none;place-items:center;color:var(--mute);padding:24px;text-align:center}
.viewer.no3d .v-off{display:grid}
.zside{display:flex}
.zcard{flex:1;background:var(--ink);color:#fff;border-radius:6px;padding:clamp(22px,3vw,34px);display:flex;flex-direction:column}
.zlabel{margin:0 0 16px;color:#c9cfe0;font-size:15px;min-height:1.5em}
.zlabel b{color:#fff;font-weight:600}
.stabs{display:flex;gap:4px;padding:4px;background:rgba(255,255,255,.08);border-radius:999px;margin-bottom:22px}
.stab{flex:1;font:600 14px Figtree,sans-serif;color:#c9cfe0;background:none;border:0;border-radius:999px;padding:10px 8px;min-height:44px;cursor:pointer;transition:background .2s,color .2s}
.stab[aria-selected=true]{background:#fff;color:var(--ink)}
.spanel{display:flex;flex-direction:column;flex:1}.spanel[hidden]{display:none}
.spanel h3{font:600 clamp(26px,3vw,38px)/1.05 Saira,sans-serif;letter-spacing:-.02em;margin:0 0 10px;color:#fff}
.spanel p{margin:0;color:#c9cfe0;max-width:42ch}
.spanel .dlabel{margin:20px 0 8px;font-size:14px;font-weight:600;color:#8fb3ff}
.durs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.dur{font:600 16px Figtree,sans-serif;color:#fff;background:none;border:1px solid rgba(255,255,255,.25);border-radius:10px;min-height:52px;cursor:pointer;transition:background .2s,border-color .2s}
.dur[aria-pressed=true]{background:var(--blue);border-color:var(--blue)}
.stab:focus-visible,.dur:focus-visible,.zgo a:focus-visible{outline:3px solid #8fb3ff;outline-offset:2px}
.zgo{margin-top:auto;padding-top:24px;display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px}
.zgo a{background:var(--blue);color:#fff;text-decoration:none;font-weight:600;padding:13px 24px;border-radius:999px}
.zgo a.more{background:none;padding:13px 0;color:#c9cfe0;text-decoration:underline;text-underline-offset:3px;font-weight:500}
.zgo span{color:#fff;font-size:15px}
@media(max-width:860px){.stage3d{grid-template-columns:minmax(0,1fr)}.viewer{min-height:min(118vw,560px)}}
@media(max-width:480px){.stab{font-size:13px;padding:8px 4px}}
'''

def apply(s, prices, script_src):
    i = s.index('   <div class="stage3d">')
    j = s.index('   <p class="pnote">', i)
    s = s[:i] + section_html(prices) + s[j:]
    old = V1.CSS
    if old in s:
        s = s.replace(old, CSS)
    else:
        s = s.replace('</style>', CSS + '</style>', 1)
    s = re.sub(r'/assets/body3d\.js\?v=[\w]+', script_src, s)
    s = s.replace('<span lang="fr">Tournez le corps, touchez la zone. On trouve la cause, puis on la traite.</span><span lang="en">Turn the body, tap the area. We find the cause, then treat it.</span>',
                  '<span lang="fr">Tournez le corps, touchez la zone, choisissez votre soin.</span><span lang="en">Turn the body, tap the area, choose your treatment.</span>')
    return s
