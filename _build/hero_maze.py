"""Génère assets/hero-maze.svg : labyrinthe discret + chemin lumineux animé (portée de l'accueil)."""
import random
from collections import deque
random.seed(14)
CW=60; X0=1100; C,R=8,14
walls_v={(x,y) for x in range(C+1) for y in range(R)}; walls_h={(x,y) for x in range(C) for y in range(R+1)}
seen={(0,0)}; st=[(0,0)]; adj={}
while st:
    x,y=st[-1]; nb=[(x+a,y+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+a<C and 0<=y+b<R and (x+a,y+b) not in seen]
    if nb:
        n=random.choice(nb); seen.add(n); st.append(n); adj.setdefault((x,y),[]).append(n); adj.setdefault(n,[]).append((x,y))
        if n[0]!=x: walls_v.discard((max(x,n[0]),y))
        else: walls_h.discard((x,max(y,n[1])))
    else: st.pop()
ENT=(5,0); EXT=(0,12)
walls_h.discard(ENT); walls_v.discard((0,EXT[1]))
prev={ENT:None}; dq=deque([ENT])
while dq:
    c=dq.popleft()
    for m in adj.get(c,[]):
        if m not in prev: prev[m]=c; dq.append(m)
path=[]; c=EXT
while c: path.append(c); c=prev[c]
path=path[::-1]
P=lambda c:(X0+c[0]*CW+CW/2, c[1]*CW+CW/2)
pts=[(P(ENT)[0],-10)]+[P(c) for c in path]+[(700,P(EXT)[1])]
# simplify collinear points
s=[pts[0]]
for a,b in zip(pts[1:],pts[2:]+[None]):
    if b and ((s[-1][0]==a[0]==b[0]) or (s[-1][1]==a[1]==b[1])): continue
    s.append(a)
d="M"+" L".join(f"{x:.0f},{y:.0f}" for x,y in s)
L=sum(abs(a[0]-b[0])+abs(a[1]-b[1]) for a,b in zip(s,s[1:]))
segs=[f"M{X0+x*CW},{y*CW}v{CW}" for x,y in walls_v]+[f"M{X0+x*CW},{y*CW}h{CW}" for x,y in walls_h]
ex,ey=s[-1]
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
<style>
.p{{stroke-dasharray:{L:.0f};stroke-dashoffset:{L:.0f};animation:draw 2.6s cubic-bezier(.45,.05,.3,1) .5s forwards}}
.dot{{opacity:0;transform-origin:{ex:.0f}px {ey:.0f}px;animation:pop .5s ease 3s forwards,pulse 2.4s ease-in-out 3.5s infinite}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
@keyframes pop{{to{{opacity:1}}}}
@keyframes pulse{{50%{{transform:scale(1.5);opacity:.55}}}}
@media (prefers-reduced-motion:reduce){{.p{{animation:none;stroke-dashoffset:0}}.dot{{animation:none;opacity:1}}}}
</style>
<defs>
<linearGradient id="fade" x1="0" x2="1"><stop offset=".62" stop-color="#fff" stop-opacity="0"/><stop offset=".8" stop-color="#fff" stop-opacity="1"/></linearGradient>
<mask id="m"><rect width="1600" height="900" fill="url(#fade)"/></mask>
<filter id="g1" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="g2" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
</defs>
<path d="{''.join(segs)}" stroke="#8FB0FF" stroke-opacity=".2" stroke-width="2" stroke-linecap="square" fill="none" mask="url(#m)"/>
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path class="p" d="{d}" stroke="#2F6BFF" stroke-width="16" opacity=".55" filter="url(#g1)"/>
<path class="p" d="{d}" stroke="#4F86FF" stroke-width="7" filter="url(#g2)"/>
<path class="p" d="{d}" stroke="#D6E3FF" stroke-width="2.6"/>
</g>
<g class="dot"><circle cx="{ex:.0f}" cy="{ey:.0f}" r="13" fill="#2F6BFF" filter="url(#g1)"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="5" fill="#fff"/></g>
</svg>'''
open('assets/hero-maze.svg','w').write(svg); print('ok', len(svg), (ex,ey))
