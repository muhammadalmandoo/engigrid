"""Cross-checks the calculators against independent formulas and pyproj (pip install pyproj).
Usage: node qa/crosscheck.js | python3 qa/crosscheck.py
"""
import json,math
from pyproj import Transformer,Geod,CRS
import sys
D=json.load(sys.stdin);res={}
def rel(a,b): return abs(a-b)/max(1e-12,abs(b))
# UTM vs pyproj (WGS84)
me=mn=mb=0;bad=0
for p in D['utm']:
    zone=p['z'];ep=32600+zone if p['h']=='N' else 32700+zone
    t=Transformer.from_crs(4326,ep,always_xy=True);E,N=t.transform(p['lon'],p['lat'])
    # zone may differ at Norway/Svalbard exceptions; calc may apply them
    me=max(me,abs(E-p['e']));mn=max(mn,abs(N-p['n']))
    mb=max(mb,abs(p['blat']-p['lat']),abs(p['blon']-p['lon']))
res['UTM max err E,N (m)']=(round(me,6),round(mn,6));res['UTM round-trip max err (deg)']=mb
# geo area vs geodesic
g=Geod(ellps='WGS84');ma=mp=0
for p in D['geoarea']:
    lats=[x[0] for x in p['pts']];lons=[x[1] for x in p['pts']]
    a,per=g.polygon_area_perimeter(lons,lats);ma=max(ma,rel(p['area'],abs(a)));mp=max(mp,rel(p['per'],per))
res['geo area max rel err vs geodesic']=ma;res['geo perimeter max rel err']=mp
# pipe: Colebrook
mx=0
for p in D['pipe']:
    r=p['r'];Re=r['reynolds'];eD=r['relRough']
    if Re>4000:
        f=0.02
        for _ in range(200): f=(-2*math.log10(eD/3.7+2.51/(Re*math.sqrt(f))))**-2
        mx=max(mx,rel(r['friction'],f))
res['pipe friction (Swamee-Jain) max rel err vs Colebrook, turbulent']=mx
mv=0
for p in D['manning']:
    d=p['d']/1000;A=math.pi*d*d/4;v=(d/4)**(2/3)*math.sqrt(p['sl']/100)/p['n'];mv=max(mv,rel(p['v'],v),rel(p['q'],v*A*1000))
res['manning max rel err']=mv
mv=0
for p in D['vd']:
    k=math.sqrt(3) if p['sys']=='3' else 2;rho={'cu':0.0225,'al':0.036}[p['mat']];R=rho/p['S'];dv=k*p['I']*p['L']*(R*p['pf']+0.00008*math.sqrt(1-p['pf']**2));mv=max(mv,rel(p['dv'],dv))
res['voltage drop max rel err (same model)']=mv
mv=0
for p in D['pump']:
    h=p['rho']*9.80665*p['q']/1000*p['h']/1000;mv=max(mv,rel(p['hyd'],h),rel(p['shaft'],h/(p['ep']/100)),rel(p['inp'],h/(p['ep']/100)/(p['em']/100)))
res['pump max rel err (g=9.80665)']=mv
res['motor']=max(rel(p['t'],p['kw']*1000/(p['n']*2*math.pi/60)) for p in D['motor'])
res['rebar kg/m vs d^2/162.2 (rule of thumb)']=max(rel(p['kg'],p['d']**2/162.2) for p in D['rebar'])
res['rebar exact']=max(rel(p['kg'],math.pi/4*(p['d']/1000)**2*7850) for p in D['rebar'])
m=0
for p in D['line']:
    dE=p['e2']-p['e1'] if 'e2' in p else 0
for p in D['line']:
    dE=p['e2']-p['e1'];dN=p['n2']-p['n1'];az=math.degrees(math.atan2(dE,dN))%360
    m=max(m,abs(p['d']-math.hypot(dE,dN)),min(abs(p['az']-az),360-abs(p['az']-az)),min(abs(p['baz']-(az+180)%360),360-abs(p['baz']-(az+180)%360)))
res['line distance/azimuth max abs err']=m
m=0
for p in D['poly']:
    P=p['pts'];s=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)))/2;m=max(m,rel(p['area'],abs(s)))
res['polygon area max rel err']=m
# partly full pipe: circular segment area/perimeter from the segment formulas (independent of the tool's theta form)
m=0
for p in D['part']:
    r=p['d']/2000;h=p['y']/100*p['d']/1000;a=math.acos((r-h)/r);A=r*r*a-(r-h)*math.sqrt(max(0,2*r*h-h*h));P=2*r*a;v=(A/P)**(2/3)*math.sqrt(p['sl']/100)/p['n']
    Af=math.pi*r*r;vf=(r/2)**(2/3)*math.sqrt(p['sl']/100)/p['n']
    m=max(m,rel(p['v'],v),rel(p['q'],v*A*1000),rel(p['pf'],v*A/(vf*Af)*100))
res['partial-flow Manning max rel err (segment formulas)']=m
m=0
for p in D['mix']:
    dry=p['v']*1.54*(1+p['w']/100);s=p['pc']+p['ps']+p['pg'];kg=dry*p['pc']/s*1440
    m=max(m,rel(p['dry'],dry),rel(p['kg'],kg),rel(p['bags'],kg/50),rel(p['water'],kg*p['wc']),abs(p['sand']+p['grav']+kg/1440-dry))
res['concrete mix max rel err (hand formula, volumes add to dry volume)']=m
for k,v in res.items(): print(k,'=',v)
