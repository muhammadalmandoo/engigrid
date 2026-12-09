// Writes random calculator cases as JSON. Pipe it to crosscheck.py: node qa/crosscheck.js | python3 qa/crosscheck.py
const c=require(require('path').join(__dirname,'..','calc.js'));let s=1234567;const r=()=>{s=(s*1664525+1013904223)%4294967296;return s/4294967296};
const U=(a,b)=>a+(b-a)*r();const out={part:[],mix:[],utm:[],geoarea:[],pipe:[],manning:[],vd:[],pump:[],motor:[],rebar:[],line:[],poly:[],units:[]};
for(let i=0;i<300;i++){const lat=U(-79,83),lon=U(-179.9,179.9);const u=c.toUTM(lat,lon);const b=c.fromUTM(u.zone,u.hemisphere,u.easting,u.northing);out.utm.push({lat,lon,z:u.zone,h:u.hemisphere,e:u.easting,n:u.northing,blat:b.lat,blon:b.lon})}
for(let i=0;i<100;i++){const lat=U(-60,60),lon=U(-170,170),w=U(.0005,.05),h=U(.0005,.05);const pts=[[lat,lon],[lat,lon+w],[lat+h,lon+w*U(.5,1)],[lat+h,lon]];const t=pts.map(p=>p.join(',')).join('\n');const g=c.parseGeo(t);const a=c.geoPolygon(g.pts||g.points);out.geoarea.push({pts,area:a&&a.area,per:a&&a.perimeter})}
for(let i=0;i<100;i++){const D=U(20,600),L=U(5,500),Q=U(.5,200),e=U(0,1);const x=c.pipeDrop(D,L,Q,e,U(800,1100),U(.3,3));out.pipe.push({D,L,Q,e,rho:null,r:x})}
for(let i=0;i<60;i++){const d=U(100,1500),sl=U(.1,5),n=U(.009,.02);const x=c.manningFull(d,sl,n);out.manning.push({d,sl,n,v:x.velocity,q:x.flowLps})}
for(let i=0;i<100;i++){const sys=r()<.5?'3':'1',mat=r()<.5?'cu':'al',I=U(5,400),L=U(5,400),S=[2.5,6,16,35,95,240][Math.floor(r()*6)],V=sys==='3'?400:230,pf=U(.6,1);const x=c.voltageDrop(sys,mat,I,L,S,V,pf);out.vd.push({sys,mat,I,L,S,V,pf,dv:x.dv,pct:x.pct})}
for(let i=0;i<60;i++){const q=U(1,300),h=U(2,120),rho=U(900,1200),ep=U(40,90),em=U(80,97);const x=c.pumpPower(q,h,rho,ep,em);out.pump.push({q,h,rho,ep,em,hyd:x.hydraulic,shaft:x.shaft,inp:x.input,std:x.motorStd})}
for(let i=0;i<40;i++){const kw=U(.4,250),n=U(300,3000);const x=c.motorTorque(kw,n);out.motor.push({kw,n,t:x.torque})}
for(let i=0;i<40;i++){const d=[6,8,10,12,14,16,20,25,32,40][Math.floor(r()*10)],l=U(1,12),n=Math.floor(U(1,500)),w=U(0,15);const x=c.rebar(d,l,n,w);out.rebar.push({d,l,n,w,kg:x.kgPerM,tot:x.weightWithWaste})}
for(let i=0;i<200;i++){const e1=U(-1e5,1e6),n1=U(-1e5,1e7),e2=e1+U(-5e3,5e3),n2=n1+U(-5e3,5e3);const x=c.line(e1,n1,e2,n2);out.line.push({e1,n1,e2,n2,d:x.distance,az:x.azimuth,baz:x.backAzimuth})}
for(let i=0;i<100;i++){const k=3+Math.floor(r()*8),cx=U(-1e3,1e3),cy=U(-1e3,1e3);const pts=[];for(let j=0;j<k;j++){const a=2*Math.PI*j/k,rad=U(50,300);pts.push([cx+rad*Math.cos(a),cy+rad*Math.sin(a)])}const x=c.polygon(pts);out.poly.push({pts,area:x.area,per:x.perimeter})}
for(let i=0;i<80;i++){const d=U(100,1200),sl=U(.1,5),n=U(.009,.02),y=U(5,100);const x=c.manningPartial(d,sl,n,y);out.part.push({d,sl,n,y,v:x.velocity,q:x.flowLps,pf:x.flowPctOfFull})}
for(let i=0;i<60;i++){const v=U(.2,30),pc=U(1,2),ps=U(0,4),pg=U(0,8),wc=U(.3,.8),w=U(0,10);const x=c.mixMaterials(v,pc,ps,pg,wc,w);out.mix.push({v,pc,ps,pg,wc,w,dry:x.dryVolume,kg:x.cementKg,bags:x.bags,sand:x.sandM3,grav:x.gravelM3,water:x.waterL})}
console.log(JSON.stringify(out));
