import json, numpy as np, cairosvg, io
from shapely.geometry import Polygon
from pypdf import PdfWriter, PdfReader
OUT='../'
P=json.load(open('pieces.json'))
# old index -> (new number, wood)
MAP={0:(1,'W'),3:(2,'M'),1:(3,'W'),2:(4,'M'),4:(5,'C'),6:(6,'C'),7:(7,'W'),9:(8,'M'),11:(9,'W'),5:(10,'W'),8:(11,'M'),10:(12,'W')}
WOOD={'W':('Walnut','dark','#5b3521','1/2" (lowest)'),
      'C':('Cherry or Padauk','medium','#b4592b','5/8"'),
      'M':('Hard Maple','light','#ecc995','3/4" (highest)')}
pieces=[]
for i,(pts,_) in enumerate(P):
    n,w=MAP[i]; g=Polygon(pts)
    a=np.array(pts); a=a-a.mean(0)
    v=np.linalg.svd(a,full_matrices=False)[2][0]   # long axis = grain
    pieces.append(dict(n=n,w=w,g=g,v=v))
pieces.sort(key=lambda p:p['n'])
minx,miny,maxx,maxy=unary=(min(p['g'].bounds[0] for p in pieces),min(p['g'].bounds[1] for p in pieces),
                           max(p['g'].bounds[2] for p in pieces),max(p['g'].bounds[3] for p in pieces))
H_IN=14.0; S=H_IN/(maxy-miny)          # inches per unit
W_IN=(maxx-minx)*S
def tx(x,y): return ((x-minx)*S, (y-miny)*S)
def poly(g): return ' '.join('%.4f,%.4f'%tx(*p) for p in g.exterior.coords)
ARROW_LABEL_OFFSET={}
def pattern_group(color=False, labels=True):
    s=''
    for p in pieces:
        fill=WOOD[p['w']][2] if color else 'white'
        s+=f'<polygon points="{poly(p["g"])}" fill="{fill}" stroke="black" stroke-width="0.02" stroke-linejoin="round"/>'
    if not labels: return s
    for p in pieces:
        from shapely.ops import polylabel
        rp=polylabel(p['g'],1); x,y=tx(rp.x,rp.y)
        tc='white' if (color and p['w']!='M') else 'black'
        s+=f'<text x="{x:.3f}" y="{y:.3f}" font-family="Helvetica,Arial" font-weight="bold" font-size="0.36" text-anchor="middle" fill="{tc}">{p["n"]}</text>'
        s+=f'<text x="{x:.3f}" y="{y+0.27:.3f}" font-family="Helvetica,Arial" font-size="0.2" text-anchor="middle" fill="{tc}">{WOOD[p["w"]][0].split()[0] if p["w"]!="M" else "Maple"}</text>'
        # grain arrow
        from shapely.geometry import Point
        v=p['v']; L=0.4
        if v[1]<0: v=-v
        best=None
        cands=[(x,y+0.75),(x,y-0.75),(x+v[0]*0.95,y+v[1]*0.95),(x-v[0]*0.95,y-v[1]*0.95),(x+v[0]*1.3,y+v[1]*1.3),(x-v[0]*1.3,y-v[1]*1.3),(x,y+0.55),(x,y-0.6)]
        for cx,cy in cands:
            for LL in (0.4,0.3):
                if all(p['g'].buffer(-6).contains(Point(minx+(cx+v[0]*t)/S, miny+(cy+v[1]*t)/S)) for t in (-LL,-LL/2,0,LL/2,LL)):
                    best=(cx,cy); L=LL; break
            if best: break
        if best is None: print('NO ARROW SPOT', p['n']); best=(x,y+0.5)
        cx,cy=best
        x1,y1,x2,y2=cx-v[0]*L,cy-v[1]*L,cx+v[0]*L,cy+v[1]*L
        s+=f'<line x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" stroke="{tc}" stroke-width="0.025" marker-start="url(#ah{"w" if tc=="white" else "b"})" marker-end="url(#ah{"w" if tc=="white" else "b"})"/>'
    return s
DEFS='''<defs><marker id="ahb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="black"/></marker>
<marker id="ahw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="white"/></marker></defs>'''

# ---------- 1) full-size tabloid pattern (11x17) ----------
PW,PH=11,17; ox=(PW-W_IN)/2; oy=1.6
full=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{PW}in" height="{PH}in" viewBox="0 0 {PW} {PH}">{DEFS}
<rect width="{PW}" height="{PH}" fill="white"/>
<text x="{PW/2}" y="0.75" font-family="Helvetica,Arial" font-size="0.42" font-weight="bold" text-anchor="middle">Flowing Ribbon Cross – Intarsia Pattern</text>
<text x="{PW/2}" y="1.12" font-family="Helvetica,Arial" font-size="0.2" text-anchor="middle">Full size: {W_IN:.2f}" W × {H_IN:.0f}" H  ·  12 pieces  ·  3 woods  ·  ↔ arrows = grain direction</text>
<g transform="translate({ox:.3f},{oy})">{pattern_group(False)}</g>
<rect x="0.6" y="{PH-1.6}" width="1" height="1" fill="none" stroke="black" stroke-width="0.02"/>
<text x="1.75" y="{PH-1.05}" font-family="Helvetica,Arial" font-size="0.18">← 1" × 1" check square: print at 100% / "Actual size"</text>
<text x="{PW/2}" y="{PH-0.3}" font-family="Helvetica,Arial" font-size="0.15" text-anchor="middle" fill="#555">Print 2 copies: one to cut apart for the pieces, one uncut as the assembly guide.</text>
</svg>'''
open(OUT+'cross_intarsia_pattern_fullsize.svg','w').write(full)

# ---------- 2) color guide + legend (letter) ----------
from collections import Counter
cs=6.3/H_IN; gw=W_IN*cs
rows=''
for k,(name,tone,colr,th) in WOOD.items():
    nums=', '.join(str(p['n']) for p in pieces if p['w']==k)
    rows+=f'<tr><td style="background:{colr}"></td><td><b>{name}</b> ({tone})</td><td>{th}</td><td>{nums}</td></tr>'
legend_y=7.95
leg=''
yy=legend_y
for k,(name,tone,colr,th) in WOOD.items():
    nums=', '.join(str(p['n']) for p in pieces if p['w']==k)
    leg+=f'<rect x="0.9" y="{yy-0.22}" width="0.32" height="0.32" fill="{colr}" stroke="black" stroke-width="0.01"/>'
    leg+=f'<text x="1.35" y="{yy}" font-size="0.17" font-weight="bold">{name} <tspan font-weight="normal">({tone})</tspan></text>'
    leg+=f'<text x="4.3" y="{yy}" font-size="0.16">Thickness: {th}</text>'
    leg+=f'<text x="6.1" y="{yy}" font-size="0.16">Pieces: {nums}</text>'
    yy+=0.42
notes=["SHAPING ORDER: sand walnut pieces lowest and round toward the ribbons.",
"Maple ribbons (2, 4, 8, 11) sit highest – raise with 1/8\" shims if stock is thin.",
"Ribbon 2 should appear to pass OVER ribbon 8 at the center (cherry 6 dips down there).",
"Grain: run it along each ribbon's flow; walnut/cherry grain runs with the arm/shaft.",
"Glue pieces to a 1/8\" (3 mm) plywood backer cut 1/16\" inside the outline.",
"Finish: wipe-on oil or satin poly – no stain needed; the woods supply the color."]
nt=''.join(f'<text x="0.9" y="{yy+0.35+i*0.26:.2f}" font-size="0.145">• {t}</text>' for i,t in enumerate(notes))
guide=f'''<svg xmlns="http://www.w3.org/2000/svg" width="8.5in" height="11in" viewBox="0 0 8.5 11" font-family="Helvetica,Arial">{DEFS}
<rect width="8.5" height="11" fill="white"/>
<text x="4.25" y="0.65" font-size="0.32" font-weight="bold" text-anchor="middle">Flowing Ribbon Cross – Color &amp; Wood Guide</text>
<text x="4.25" y="0.92" font-size="0.15" text-anchor="middle" fill="#555">Reduced reference view (not to scale) – use the full-size pattern for cutting</text>
<g transform="translate({(8.5-gw)/2:.3f},1.05) scale({cs:.4f})">{pattern_group(True)}</g>
{leg}
<text x="0.9" y="{yy+0.05:.2f}" font-size="0.18" font-weight="bold">Build notes</text>
{nt}
</svg>'''
open(OUT+'cross_intarsia_color_guide.svg','w').write(guide)

# ---------- 3) tiled letter pages for home printers ----------
TW,TH=7.5,10.0; OV=0.5   # printable area, overlap
cols=int(np.ceil((W_IN-OV)/(TW-OV))); rws=int(np.ceil((H_IN-OV)/(TH-OV)))
tiles=[]
for r in range(rws):
    for c_ in range(cols):
        x0=c_*(TW-OV); y0=r*(TH-OV)
        t=f'''<svg xmlns="http://www.w3.org/2000/svg" width="8.5in" height="11in" viewBox="0 0 8.5 11" font-family="Helvetica,Arial">{DEFS}
<rect width="8.5" height="11" fill="white"/>
<svg x="0.5" y="0.5" width="{TW}" height="{TH}" viewBox="{x0} {y0} {TW} {TH}">{pattern_group(False)}
<rect x="{x0}" y="{y0}" width="{TW}" height="{TH}" fill="none" stroke="#999" stroke-width="0.015" stroke-dasharray="0.1,0.06"/></svg>
<text x="4.25" y="10.8" font-size="0.15" text-anchor="middle">Tile row {r+1}, col {c_+1} of {rws}×{cols}  ·  dashed border = edge; overlap {OV}" with neighbours and align the lines  ·  print at 100%</text>
<rect x="0.6" y="10.25" width="1" height="0.3" fill="none" stroke="black" stroke-width="0.015"/><text x="1.7" y="10.48" font-size="0.13">= 1 inch</text>
</svg>'''
        tiles.append(t)

def pdf(svgs, path):
    w=PdfWriter()
    for s in svgs:
        for pg in PdfReader(io.BytesIO(cairosvg.svg2pdf(bytestring=s.encode()))).pages: w.add_page(pg)
    w.write(path)
pdf([full], OUT+'cross_intarsia_pattern_11x17.pdf')
pdf([guide]+tiles, OUT+'cross_intarsia_pattern_letter_tiled.pdf')
cairosvg.svg2png(bytestring=guide.encode(), write_to=OUT+'cross_intarsia_color_guide.png', output_width=1275)
cairosvg.svg2png(bytestring=full.encode(), write_to=OUT+'cross_intarsia_pattern_preview.png', output_width=1100)
print(W_IN, H_IN, cols, rws)
