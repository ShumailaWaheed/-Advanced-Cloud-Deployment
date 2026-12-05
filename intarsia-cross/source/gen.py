import numpy as np, sys, json
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import split, unary_union
from shapely import affinity

def q(p0,p1,p2,n=40):
    t=np.linspace(0,1,n)[:,None]; p0,p1,p2=map(np.array,(p0,p1,p2))
    return ((1-t)**2*p0+2*t*(1-t)*p1+t**2*p2).tolist()
def c(p0,p1,p2,p3,n=60):
    t=np.linspace(0,1,n)[:,None]; P=[np.array(p) for p in (p0,p1,p2,p3)]
    return ((1-t)**3*P[0]+3*t*(1-t)**2*P[1]+3*t**2*(1-t)*P[2]+t**3*P[3]).tolist()

# ---- outline (quadratic segments) ----
O=[((280,40),(410,8),(540,40)),((540,40),(505,160),(510,300)),((510,300),(620,315),(780,268)),
   ((780,268),(805,390),(790,512)),((790,512),(620,470),(510,490)),((510,490),(515,820),(590,1170)),
   ((590,1170),(410,1198),(230,1170)),((230,1170),(305,820),(310,490)),((310,490),(200,470),(30,512)),
   ((30,512),(5,390),(40,268)),((40,268),(200,315),(310,300)),((310,300),(315,160),(280,40))]
pts=[]
for s in O: pts+=q(*s)[:-1]
cross=Polygon(pts).buffer(0)

def path_c(*segs):
    out=[]
    for s in segs: out+=c(*s)
    return out
CUTS={
 'A1':path_c(((450,-20),(455,300),(380,372),(-30,385))),
 'A2':path_c(((660,170),(560,300),(400,440),(-30,442))),
 'F' :[(326,256),(229,530)],
 'G' :[(290,282),(380,350)],
 'C' :path_c(((440,330),(330,560),(440,860),(360,1240))),
 'B1':path_c(((830,318),(620,322),(445,355),(412,560)),((412,560),(395,760),(505,920),(482,1240))),
 'B2':path_c(((830,385),(620,392),(485,425),(460,580)),((460,580),(445,720),(455,860),(660,1060))),
 'D' :[(570,240),(548,400)],
 'H' :[(530,512),(450,428)],
}
geoms=[cross]
for k,l in CUTS.items():
    ln=LineString(l); new=[]
    for g in geoms:
        r=split(g,ln); new+=list(r.geoms)
    geoms=new
geoms=[g for g in geoms if g.area>1]
SEEDS=[(350,110,'W'),(490,230,'M'),(150,330,'W'),(150,415,'M'),(150,478,'W'),(300,800,'W'),
 (420,420,'C'),(700,290,'W'),(700,345,'M'),(700,460,'W'),(490,700,'W'),(400,800,'C'),(520,1100,'M'),(270,420,'M'),(270,470,'W'),(500,250,'M')]
WOOD={'W':('Walnut (dark)','#5b3521'),'C':('Cherry / Padauk (medium)','#b4592b'),'M':('Maple (light)','#ecc995')}
pieces=[]
for g in geoms:
    w=[s[2] for s in SEEDS if g.contains(Point(s[0],s[1]))]
    pieces.append((g,w))
for g,w in pieces:
    rp=g.representative_point()
    thin=g.buffer(-18).is_empty
    print(round(g.area), w, (round(rp.x),round(rp.y)), 'THIN' if thin else '')
json.dump([(list(g.exterior.coords), w) for g,w in pieces], open('pieces.json','w'))
