"""Génère assets/hero-walls.svg : murs de labyrinthe discrets (le chemin lumineux est tracé en JS)."""
import random
random.seed(14)
CW=60; C,R=27,16
walls_v={(x,y) for x in range(C+1) for y in range(R)}; walls_h={(x,y) for x in range(C) for y in range(R+1)}
seen={(0,0)}; st=[(0,0)]
while st:
    x,y=st[-1]; nb=[(x+a,y+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+a<C and 0<=y+b<R and (x+a,y+b) not in seen]
    if nb:
        n=random.choice(nb); seen.add(n); st.append(n)
        if n[0]!=x: walls_v.discard((max(x,n[0]),y))
        else: walls_h.discard((x,max(y,n[1])))
    else: st.pop()
segs=[f"M{x*CW},{y*CW}v{CW}" for x,y in walls_v]+[f"M{x*CW},{y*CW}h{CW}" for x,y in walls_h]
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMaxYMid slice">
<defs><linearGradient id="f" x1="0" x2="1"><stop offset=".42" stop-color="#fff" stop-opacity="0"/><stop offset=".78" stop-color="#fff"/></linearGradient><mask id="m"><rect width="1600" height="900" fill="url(#f)"/></mask></defs>
<path d="{''.join(segs)}" stroke="#8FB0FF" stroke-opacity=".2" stroke-width="2" stroke-linecap="square" fill="none" mask="url(#m)"/>
</svg>'''
open('assets/hero-walls.svg','w').write(svg); print('ok',len(svg))
