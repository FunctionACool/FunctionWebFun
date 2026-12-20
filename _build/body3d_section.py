# Génère la section 3D « Où avez-vous mal ? » et l’insère dans index.html (remplace la grille .ptiles).
import re, sys

Z = [
 ("nuque", "Massothérapie sportive", "Sports massage", "Nuque et épaules", "Neck and shoulders",
  "Tensions des longues heures assises et du stress.", "Tension from long hours sitting and stress.", "/massotherapie-sportive/", "dès 120 $", "from $120"),
 ("dos", "Massothérapie sportive", "Sports massage", "Dos et lombaires", "Back and lower back",
  "Raideur au lever, douleur après l’effort.", "Stiff in the morning, sore after effort.", "/massotherapie-sportive/", "dès 120 $", "from $120"),
 ("coude", "Massothérapie sportive", "Sports massage", "Coude et poignet", "Elbow and wrist",
  "Clavier, souris, grimpe ou raquette : les gestes qui se répètent.", "Keyboard, mouse, climbing or racquet: repetitive strain.", "/massotherapie-sportive/", "dès 120 $", "from $120"),
 ("genou", "Posturologie", "Posturology", "Hanches et genoux", "Hips and knees",
  "Course, escaliers, longues marches : la douleur qui revient.", "Running, stairs, long walks: the pain that keeps coming back.", "/posturologie/", "120 $", "$120"),
 ("recup", "Massothérapie sportive", "Sports massage", "Récupération sportive", "Sports recovery",
  "Après un marathon, un Hyrox ou une saison chargée.", "After a marathon, a Hyrox or a heavy season.", "/massotherapie-sportive/", "dès 120 $", "from $120"),
 ("force", "Entraînement personnel", "Personal training", "Force et performance", "Strength and performance",
  "Plus fort et plus mobile, sans vous blesser.", "Stronger and more mobile, without injury.", "/entrainement-personnel/", "dès 75 $", "from $75"),
]

def L(fr, en):
    return f'<span lang="fr">{fr}</span><span lang="en">{en}</span>'

def section_html():
    chips = "".join(f'<button type="button" data-i="{i}" aria-pressed="{str(i == 0).lower()}">{L(z[3], z[4])}</button>' for i, z in enumerate(Z))
    infos = "".join(
        f'<div class="zinfo" data-i="{i}"{"" if i == 0 else " hidden"}><small>{L(z[1], z[2])}</small><h3>{L(z[3], z[4])}</h3><p>{L(z[5], z[6])}</p>'
        f'<div class="zgo"><a href="{z[7]}">{L("Voir le traitement", "See the treatment")}</a><span>{L(z[8] + ", + taxes", z[9] + ", + tax")}</span></div></div>'
        for i, z in enumerate(Z))
    return f'''   <div class="stage3d">
    <div class="viewer" data-body3d>
     <canvas aria-label="Silhouette 3D : glissez pour tourner, touchez un point bleu"></canvas>
     <div class="hint">{L("Glissez pour tourner, touchez un point bleu", "Drag to turn, tap a blue dot")}</div>
     <div class="v-off">{L("Choisissez une zone.", "Pick an area.")}</div>
    </div>
    <div class="zside">
     <div class="zchips" role="group" aria-label="Zones">{chips}</div>
     <div class="zcard" aria-live="polite">{infos}</div>
    </div>
   </div>
'''

CSS = '''
/* section 3D « Où avez-vous mal ? » */
.stage3d{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(16px,3vw,40px);align-items:stretch;margin-top:clamp(18px,3vw,34px)}
.viewer{position:relative;min-height:clamp(470px,52vw,640px);border-radius:6px;overflow:hidden;background:radial-gradient(55% 45% at 28% 28%,rgba(138,108,255,.17),transparent 70%),radial-gradient(50% 42% at 76% 72%,rgba(55,198,214,.17),transparent 70%),radial-gradient(70% 60% at 50% 45%,#fff,#eceef5)}
.viewer canvas{position:absolute;inset:0;width:100%;height:100%;display:block;touch-action:pan-y;cursor:grab;opacity:0;transition:opacity .8s}
.viewer.ready canvas{opacity:1}.viewer canvas:active{cursor:grabbing}
.viewer .hint{position:absolute;left:14px;bottom:14px;font-size:13px;color:var(--mute);background:rgba(255,255,255,.88);padding:7px 12px;border-radius:999px;pointer-events:none;transition:opacity .6s;opacity:0}
.viewer.ready .hint{opacity:1}
.viewer .v-off{position:absolute;inset:0;display:none;place-items:center;color:var(--mute)}
.viewer.no3d .v-off{display:grid}
.zside{display:flex;flex-direction:column;gap:16px}
.zchips{display:flex;flex-wrap:wrap;gap:8px}
.zchips button{font:500 15px Figtree,sans-serif;border:1px solid var(--line);background:#fff;color:var(--ink);padding:10px 15px;border-radius:999px;cursor:pointer;min-height:44px;transition:background .2s,color .2s,border-color .2s}
.zchips button[aria-pressed=true]{background:var(--blue);border-color:var(--blue);color:#fff}
.zchips button:focus-visible,.zcard a:focus-visible{outline:3px solid #8fb3ff;outline-offset:2px}
.zcard{flex:1;display:flex}
.zinfo{flex:1;background:var(--ink);color:#fff;border-radius:6px;padding:clamp(22px,3vw,36px);display:flex;flex-direction:column;min-height:260px}
.zinfo[hidden]{display:none}
.zinfo small{color:#8fb3ff;font-weight:600;font-size:14px}
.zinfo h3{font:600 clamp(28px,3.2vw,42px)/1.05 Saira,sans-serif;letter-spacing:-.02em;margin:8px 0 10px;color:#fff}
.zinfo p{margin:0;color:#c9cfe0;max-width:40ch}
.zgo{margin-top:auto;padding-top:24px;display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px}
.zgo a{background:var(--blue);color:#fff;text-decoration:none;font-weight:600;padding:13px 22px;border-radius:999px}
.zgo span{color:#c9cfe0;font-size:15px}
@media(max-width:860px){.stage3d{grid-template-columns:minmax(0,1fr)}.viewer{min-height:min(118vw,560px)}
 .zchips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin:0 calc(-1*max(5vw,20px));padding:2px max(5vw,20px)}.zchips::-webkit-scrollbar{display:none}.zchips button{flex:none}}
'''

def apply(s, script_src):
    i = s.index('   <div class="ptiles">')
    j = s.index('   <p class="pnote">', i)
    s = s[:i] + section_html() + s[j:]
    s = s.replace('<span lang="fr">Touchez la zone. On trouve la cause, puis on la traite.</span><span lang="en">Tap the area. We find the cause, then treat it.</span>',
                  '<span lang="fr">Tournez le corps, touchez la zone. On trouve la cause, puis on la traite.</span><span lang="en">Turn the body, tap the area. We find the cause, then treat it.</span>')
    s = s.replace('</style>', CSS + '</style>', 1)
    s = s.replace('</body>', f'<script type="module" src="{script_src}"></script>\n</body>', 1)
    return s

if __name__ == "__main__":
    src, dst, script = sys.argv[1:4]
    s = open(src).read()
    open(dst, "w").write(apply(s, script))
