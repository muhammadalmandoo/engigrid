const c = require('./calc.js'); let fail = 0;
function eq(name, got, exp, tol) { tol = tol || 1e-9; const ok = Math.abs(got - exp) <= tol * Math.max(1, Math.abs(exp)); if (!ok) fail++; console.log((ok ? 'PASS ' : 'FAIL ') + name + ' got=' + got + ' exp=' + exp); }
// Asphalt: 1000 m x 7 m x 5 cm = 350 m3 ; x2.4 = 840 t (hand calc)
let a = c.asphalt(1000, 7, 5, 2.4, 0); eq('asphalt vol', a.volume, 350); eq('asphalt t', a.tonnes, 840); eq('asphalt area', a.area, 7000);
a = c.asphalt(100, 3.5, 4, 2.35, 10); eq('asphalt waste vol', a.volumeWithWaste, 14 * 1.1); eq('asphalt waste t', a.tonnesWithWaste, 14 * 1.1 * 2.35);
// Misclosure spread (hand calc): start 100, readings BS 1.524 IS 1.210 FS 0.985 BS 1.340 FS 1.755 -> end 100.124. Known closing 100.100 => m = +0.024, 2 setups.
{ const P = c.parseLevels('BS 1.524\nIS 1.210\nFS 0.985\nBS 1.340\nFS 1.755'), R = c.levels(P.rows, 100), A = c.adjustLevels(P.rows, R.endRL - 100.1);
  eq('adj row0', A[0], 0); eq('adj IS', A[1], -0.012); eq('adj FS (cp)', A[2], -0.012); eq('adj BS (cp)', A[3], -0.012); eq('adj last', A[4], -0.024);
  eq('adj last RL = closing', R.rows[4].rl + A[4], 100.1, 1e-12);
  const Z = c.adjustLevels(P.rows, 0); eq('adj zero misclosure', Z[4] + 0, 0); console.log('adj bad input null:', c.adjustLevels(null, 1) === null && c.adjustLevels(P.rows, NaN) === null); }
// Rebar stock bars: 100 bars x 12 m, 5% waste = 1260 m; 12 m stock => 105 bars. Independent weight: pi/4*0.012^2*7850 = 0.88781 kg/m
{ const x = c.rebar(12, 12, 100, 5); eq('rebar len+waste', x.lengthWithWaste, 1260); eq('rebar stock bars', Math.ceil(x.lengthWithWaste / 12 - 1e-9), 105); eq('rebar kg/m independent', x.kgPerM, Math.PI / 4 * 0.012 * 0.012 * 7850, 1e-12); }
// Partly full pipe, D 300 mm, 1 %, n 0.013. Half full: same velocity as full, half the flow (hand: R = D/4 for y/D = 0.5).
{ const f = c.manningFull(300, 1, 0.013), h = c.manningPartial(300, 1, 0.013, 50), z = c.manningPartial(300, 1, 0.013, 100);
  eq('half-full velocity = full', h.velocity, f.velocity, 1e-12); eq('half-full flow = half', h.flowLps, f.flowLps / 2, 1e-12); eq('half-full depth mm', h.depthMm, 150); eq('100% = full', z.flowLps, f.flowLps, 1e-12);
  // 25 % depth from the circular segment formulas: r = .15, h = .075
  const r = .15, hh = .075, a = Math.acos((r - hh) / r), A = r * r * a - (r - hh) * Math.sqrt(2 * r * hh - hh * hh), P = 2 * r * a, V = Math.pow(A / P, 2 / 3) * Math.sqrt(0.01) / 0.013, q = c.manningPartial(300, 1, 0.013, 25);
  eq('25% velocity (segment formula)', q.velocity, V, 1e-12); eq('25% flow L/s', q.flowLps, V * A * 1000, 1e-12);
  console.log('partial invalid null:', c.manningPartial(300, 1, 0.013, 0) === null && c.manningPartial(300, 1, 0.013, 101) === null); }
// Concrete mix: 1 m3 of 1:2:4, w/c 0.5 => dry 1.54 m3, cement 1.54/7 = 0.22 m3 = 316.8 kg = 6.336 bags, sand 0.44, gravel 0.88, water 158.4 L (hand calc)
{ const x = c.mixMaterials(1, 1, 2, 4, 0.5, 0); eq('mix dry', x.dryVolume, 1.54); eq('mix cement kg', x.cementKg, 316.8); eq('mix bags', x.bags, 6.336); eq('mix sand', x.sandM3, 0.44); eq('mix gravel', x.gravelM3, 0.88); eq('mix water', x.waterL, 158.4);
  const w = c.mixMaterials(10, 1, 2, 4, 0.5, 5); eq('mix 10 m3 +5% cement kg', w.cementKg, 3326.4); console.log('mix invalid null:', c.mixMaterials(0, 1, 2, 4, 0.5, 0) === null && c.mixMaterials(1, 0, 2, 4, 0.5, 0) === null && c.mixMaterials(1, 1, 2, 4, 3, 0) === null); }
console.log('asphalt invalid null:', c.asphalt(0, 3, 5, 2.4, 0) === null && c.asphalt(1, 1, -1, 2.4, 0) === null && c.asphalt(NaN, 1, 1, 2.4, 0) === null);
// Concrete: slab 5x4x0.2=4 m3; column 0.3x0.3x3=0.27 x10=2.7; round d=0.5,h=3 => pi*0.0625*3=0.589048622..
let k = c.concrete('box', { a: 5, b: 4, c: 0.2 }, 1, 0); eq('slab', k.total, 4);
k = c.concrete('box', { a: 0.3, b: 0.3, c: 3 }, 10, 5); eq('cols', k.total, 2.7); eq('cols+5%', k.totalWithWaste, 2.835);
k = c.concrete('round', { dia: 0.5, h: 3 }, 1, 0); eq('round col', k.total, 0.5890486225480862);
// Survey: (0,0)->(30,40): dist 50, az = atan2(30,40)=36.8698976
let l = c.line(0, 0, 30, 40); eq('dist', l.distance, 50); eq('az NE', l.azimuth, 36.86989764584402, 1e-9);
eq('az E', c.line(0, 0, 10, 0).azimuth, 90); eq('az S', c.line(0, 0, 0, -5).azimuth, 180); eq('az W', c.line(0, 0, -5, 0).azimuth, 270); eq('az NW', c.line(0, 0, -1, 1).azimuth, 315);
eq('az N', c.line(5, 5, 5, 9).azimuth, 0); console.log('same point az null:', c.line(1, 1, 1, 1).azimuth === null);
eq('dE', c.line(100, 200, 130, 180).dE, 30); eq('dN', c.line(100, 200, 130, 180).dN, -20);
// Polygon: 10x5 rectangle = 50, perimeter 30; triangle (0,0),(4,0),(0,3)= 6, perim 12; works CW and CCW and with large coords
let p = c.polygon([[0, 0], [10, 0], [10, 5], [0, 5]]); eq('rect area', p.area, 50); eq('rect perim', p.perimeter, 30);
p = c.polygon([[0, 0], [0, 3], [4, 0]]); eq('tri CW', p.area, 6); eq('tri perim', p.perimeter, 12);
p = c.polygon([[500000, 4000000], [500010, 4000000], [500010, 4000010], [500000, 4000010]]); eq('big coords', p.area, 100, 1e-6);
p = c.polygon([[0,0],[4,0],[4,4],[2,2],[0,4]]); eq('concave (square 16 minus triangle 4)', p.area, 12);
console.log('polygon <3 null:', c.polygon([[0,0],[1,1]]) === null);
console.log('parse:', JSON.stringify(c.parsePoints('1,2\n3 4\n\n5;6')), c.parsePoints('1,a') === null);
// Units (independent known values)
eq('1 in->mm', c.convert('length', 1, 'in', 'mm'), 25.4); eq('1 mi->km', c.convert('length', 1, 'mi', 'km'), 1.609344);
eq('100 ft->m', c.convert('length', 100, 'ft', 'm'), 30.48); eq('1 ha->m2', c.convert('area', 1, 'ha', 'm²'), 10000);
eq('1 acre->ha', c.convert('area', 1, 'acre', 'ha'), 0.40468564224); eq('1 m3->L', c.convert('volume', 1, 'm³', 'L'), 1000);
eq('1 yd3->m3', c.convert('volume', 1, 'yd³', 'm³'), 0.764554857984); eq('1 gal->L', c.convert('volume', 1, 'gal (US)', 'L'), 3.785411784);
eq('1 t->kg', c.convert('mass', 1, 't', 'kg'), 1000); eq('1 lb->kg', c.convert('mass', 1, 'lb', 'kg'), 0.45359237);
eq('1 ft3->L', c.convert('volume', 1, 'ft³', 'L'), 28.316846592); eq('12 in->ft', c.convert('length', 12, 'in', 'ft'), 1);
eq('1 ft2 -> in2', c.convert('area', 1, 'ft²', 'in²'), 144); eq('roundtrip', c.convert('length', c.convert('length', 7.3, 'km', 'mi'), 'mi', 'km'), 7.3);

// ===== Round 2: validation, angles, forward, polygon checks =====
function is(name, cond) { if (!cond) fail++; console.log((cond ? 'PASS ' : 'FAIL ') + name); }
// num parsing
eq('num 1,5', c.num('1,5'), 1.5); eq('num arabic digits', c.num('\u0663\u066B\u0665'), 3.5); eq('num 1e3', c.num('1e3'), 1000); eq('num spaces', c.num(' 12 '), 12);
is('num 5abc nan', isNaN(c.num('5abc'))); is('num empty nan', isNaN(c.num(''))); is('num 1,000.5 nan', isNaN(c.num('1,000.5'))); is('num 1,2,3 nan', isNaN(c.num('1,2,3')));
is('num Infinity nan-like', !isFinite(c.num('Infinity'))); is('num NaN text', isNaN(c.num('NaN'))); is('num dash only', isNaN(c.num('-')));
// check codes
is('check empty', c.check('', {}) === 'empty'); is('check nan', c.check('abc', {}) === 'nan'); is('check neg', c.check('-1', {min:0}) === 'neg');
is('check zero', c.check('0', {minExcl:0}) === 'zero'); is('check int', c.check('2.5', {integer:true}) === 'int'); is('check big', c.check('1e12', {}) === 'big');
is('check range', c.check('150', {min:0, max:100}) === 'range'); is('check ok', c.check('7.5', {minExcl:0}) === null); is('check zero ok for min0', c.check('0', {min:0}) === null);
is('check signed ok', c.check('-250.5', {}) === null); is('check Infinity', c.check('Infinity', {}) === 'nan');
// concrete count must be whole
is('concrete fractional count null', c.concrete('box', {a:1,b:1,c:1}, 1.5, 0) === null);
is('concrete zero dim null', c.concrete('round', {dia:0,h:3}, 1, 0) === null);
is('concrete negative waste null', c.concrete('box', {a:1,b:1,c:1}, 1, -5) === null);
// extra concrete references: footing 1.2x1.2x0.4 = 0.576 x 8 = 4.608 ; column d=0.4 h=3.2 -> pi*0.04*3.2 = 0.40212385965949
k = c.concrete('box', {a:1.2,b:1.2,c:0.4}, 8, 0); eq('footings', k.total, 4.608);
k = c.concrete('round', {dia:0.4,h:3.2}, 1, 0); eq('round col 2', k.total, 0.40212385965949, 1e-9);
// extra asphalt: 250 x 3.65 x 6 cm x 2.4 = 131.4 t ; 913 m3? area 912.5 *0.06 = 54.75 m3 *2.4 = 131.4
a = c.asphalt(250, 3.65, 6, 2.4, 0); eq('asphalt 2 area', a.area, 912.5); eq('asphalt 2 vol', a.volume, 54.75); eq('asphalt 2 t', a.tonnes, 131.4);
is('asphalt warn thick', c.asphaltWarnings(40, 2.4, 0).indexOf('w_thick') >= 0); is('asphalt warn density', c.asphaltWarnings(5, 1.0, 0).indexOf('w_density') >= 0); is('asphalt no warn', c.asphaltWarnings(5, 2.4, 5).length === 0);
// angles
eq('100 gon = 90 deg', c.toDeg(100, 'gon'), 90); eq('200 gon = 180', c.toDeg(200, 'gon'), 180); eq('50 gon = 45', c.toDeg(50, 'gon'), 45); eq('400 gon = 360', c.toDeg(400, 'gon'), 360);
eq('pi rad = 180', c.toDeg(Math.PI, 'rad'), 180); eq('90 deg = 100 gon', c.fromDeg(90, 'gon'), 100); eq('1 rad = 57.29577951', c.toDeg(1, 'rad'), 57.29577951308232);
eq('dms 36 52 11.63', c.parseDMS('36 52 11.63'), 36.86989722, 1e-8); eq('dms symbols', c.parseDMS('36\u00B052\u203211.63\u2033'), 36.86989722, 1e-8);
eq('dms ascii symbols', c.parseDMS('36d52\'11.63"'.replace('d','\u00B0')), 36.86989722, 1e-8); eq('dms colon', c.parseDMS('10:30:00'), 10.5); eq('dms neg', c.parseDMS('-12 30 0'), -12.5);
eq('dms deg only', c.parseDMS('45'), 45); eq('dms deg frac only', c.parseDMS('45.5'), 45.5); eq('dms deg min', c.parseDMS('45 30'), 45.5);
is('dms minutes 60 rejected', c.parseDMS('10 60 0') === null); is('dms seconds 60 rejected', c.parseDMS('10 5 60') === null); is('dms junk rejected', c.parseDMS('abc') === null);
is('dms empty rejected', c.parseDMS('') === null); is('dms 4 parts rejected', c.parseDMS('1 2 3 4') === null); is('dms frac deg with min rejected', c.parseDMS('10.5 30') === null);
is('fmtDMS 36.86989765', c.fmtDMS(36.86989764584402, 2) === '36\u00B0 52\u2032 11.63\u2033'); is('fmtDMS rounding carry', c.fmtDMS(29.99999999, 2) === '30\u00B0 0\u2032 0.00\u2033');
is('fmtDMS 0', c.fmtDMS(0, 2) === '0\u00B0 0\u2032 0.00\u2033'); is('fmtDMS 180.5', c.fmtDMS(180.5, 0) === '180\u00B0 30\u2032 0\u2033');
eq('azToDeg gon', c.azToDeg('100', 'gon'), 90); eq('azToDeg dms', c.azToDeg('90 0 0', 'dms'), 90); eq('azToDeg 360 -> 0', c.azToDeg('360', 'deg'), 0); eq('azToDeg 400 gon -> 0', c.azToDeg('400', 'gon'), 0);
is('azToDeg negative rejected', c.azToDeg('-5', 'deg') === null); is('azToDeg 361 rejected', c.azToDeg('361', 'deg') === null); is('azToDeg 401 gon rejected', c.azToDeg('401', 'gon') === null); is('azToDeg junk', c.azToDeg('x', 'deg') === null);
eq('normAz -90', c.normAz(-90), 270); eq('normAz 450', c.normAz(450), 90);
let b = c.bearing(125); is('bearing 125 = S 55 E', b.ns === 'S' && b.ew === 'E' && Math.abs(b.deg - 55) < 1e-9);
b = c.bearing(225); is('bearing 225 = S 45 W', b.ns === 'S' && b.ew === 'W' && Math.abs(b.deg - 45) < 1e-9);
b = c.bearing(315); is('bearing 315 = N 45 W', b.ns === 'N' && b.ew === 'W' && Math.abs(b.deg - 45) < 1e-9);
b = c.bearing(30); is('bearing 30 = N 30 E', b.ns === 'N' && b.ew === 'E' && b.deg === 30); b = c.bearing(90); is('bearing 90 = due E', b.ew === 'E' && b.ns === '');
b = c.bearing(0); is('bearing 0 = due N', b.ns === 'N' && b.ew === ''); b = c.bearing(180); is('bearing 180 = due S', b.ns === 'S' && b.ew === '');
// back azimuth
eq('back az of 36.87', c.line(0,0,30,40).backAzimuth, 216.86989764584402, 1e-9); eq('back az of 270', c.line(0,0,-5,0).backAzimuth, 90);
// forward
let f = c.forward(1000, 2000, 90, 50); eq('fwd E', f.e, 1050); eq('fwd N', f.n, 2000, 1e-9);
f = c.forward(1000, 2000, 36.86989764584402, 50); eq('fwd 3-4-5 E', f.e, 1030, 1e-9); eq('fwd 3-4-5 N', f.n, 2040, 1e-9);
f = c.forward(0, 0, 180, 10); eq('fwd south E', f.e, 0, 1e-9); eq('fwd south N', f.n, -10);
f = c.forward(0, 0, 225, Math.sqrt(2)); eq('fwd SW E', f.e, -1, 1e-9); eq('fwd SW N', f.n, -1, 1e-9);
is('fwd negative distance null', c.forward(0,0,0,-1) === null); is('fwd NaN null', c.forward(0,0,NaN,1) === null);
// forward then inverse should recover azimuth and distance
for (const az of [0.5, 33, 90, 123.456, 200, 271, 359.9]) { const p = c.forward(500000, 4000000, az, 123.456); const r = c.line(500000, 4000000, p.e, p.n); eq('roundtrip az ' + az, r.azimuth, az, 1e-9); eq('roundtrip dist ' + az, r.distance, 123.456, 1e-9); }
// polygon parsing and checks
let pe = c.parsePointsEx('0,0\n10,0\n10,5\n0,5\n0,0'); is('closing point dropped', pe.pts.length === 4 && pe.notes.indexOf('p_closed') >= 0);
pe = c.parsePointsEx('0 0\n0 0\n5 0\n5 5'); is('duplicate flagged', pe.notes.indexOf('p_dup') >= 0);
pe = c.parsePointsEx('0,0\n1,x\n2,2'); is('bad number line 2', pe.error && pe.error.code === 'nan' && pe.error.line === 2);
pe = c.parsePointsEx('0,0\n1\n2,2'); is('one column line 2', pe.error && pe.error.code === 'cols' && pe.error.line === 2);
pe = c.parsePointsEx('0,0\n1,2,3\n2,2'); is('three columns', pe.error && pe.error.code === 'cols' && pe.error.line === 2);
pe = c.parsePointsEx('\u0663 \u0664\n1 1'); is('arabic digits point', pe.pts[0][0] === 3 && pe.pts[0][1] === 4);
pe = c.parsePointsEx('1.5, 2.5\n3\t4'); is('mixed separators', pe.pts.length === 2 && pe.pts[0][0] === 1.5 && pe.pts[1][1] === 4);
is('bowtie self intersects', c.selfIntersects([[0,0],[2,2],[2,0],[0,2]])); is('square no intersect', !c.selfIntersects([[0,0],[2,0],[2,2],[0,2]]));
is('concave no intersect', !c.selfIntersects([[0,0],[4,0],[4,4],[2,2],[0,4]])); is('triangle no intersect', !c.selfIntersects([[0,0],[4,0],[0,3]]));
is('figure-8 six pts intersects', c.selfIntersects([[0,0],[4,4],[4,0],[0,4],[1,5],[-1,5]]));
p = c.polygon([[0,0],[1,0],[2,0]]); eq('collinear area 0', p.area, 0);
// review fixes: near-degenerate polygons, tolerance, digits
is('collinear polygon flagged degenerate', c.polygon([[0,0],[1,0],[2,0]]).degenerate === true);
is('float-noise sliver flagged degenerate', c.polygon([[0,0],[0.1,0.1],[0.3,0.3],[0.6,0.6000000000000001]]).degenerate === true);
is('real polygon not degenerate', c.polygon([[0,0],[10,0],[10,5],[0,5]]).degenerate === false);
is('long thin real polygon not degenerate', c.polygon([[0,0],[1000,0],[1000,0.01],[0,0.01]]).degenerate === false);
is('utm-size bowtie intersects', c.selfIntersects([[500000,4000000],[500100,4000100],[500100,4000000],[500000,4000100]]));
is('utm-size rectangle ok', !c.selfIntersects([[500000.123,4000000.456],[500100.123,4000000.456],[500100.123,4000050.456],[500000.123,4000050.456]]));
is('utm-size T-touch within float noise', c.selfIntersects([[500000,4000000],[500040,4000000],[500040,4000040],[500020,4000000.00000001],[500000,4000040]]));
is('utm-size collinear vertex ok', !c.selfIntersects([[500000,4000000],[500020,4000000],[500040,4000000],[500040,4000040],[500000,4000040]]));
is('tiny coordinates bowtie', c.selfIntersects([[0,0],[2e-6,2e-6],[2e-6,0],[0,2e-6]]));
is('all same point no crash', c.selfIntersects([[1,1],[1,1],[1,1]]) === false);
pe = c.parsePointsEx('500000 4000000\n500100 4000000\n500100 4000100\n500000.0000000001 4000000'); is('near-identical closing point dropped', pe.notes.indexOf('p_closed') >= 0 && pe.pts.length === 3);
pe = c.parsePointsEx('\u06F3 \u06F4\n1 1'); is('persian digits point', pe.pts[0][0] === 3 && pe.pts[0][1] === 4);
pe = c.parsePointsEx('\u0663\u060C\u0664\n1\u061B1'); is('arabic comma and semicolon separate columns', pe.pts && pe.pts[0][0] === 3 && pe.pts[0][1] === 4 && pe.pts[1][0] === 1);
eq('persian digits DMS', c.parseDMS("\u06F3\u06F6\u00B0 \u06F5\u06F2' \u06F1\u06F1.\u06F6\u06F3\""), 36 + 52/60 + 11.63/3600);
eq('arabic digits DMS', c.parseDMS("\u0663\u0666\u00B0 \u0665\u0662' \u0661\u0661.\u0666\u0663\""), 36 + 52/60 + 11.63/3600);
eq('arabic decimal mark DMS', c.parseDMS('\u0663\u0666\u066B\u0665'), 36.5);
is('DMS minutes 60 rejected (persian)', c.parseDMS('\u06F1\u06F0 \u06F6\u06F0 \u06F0') === null);
is('DMS seconds 60 rejected', c.parseDMS('10 5 60') === null);
eq('normDigits mixed', c.normDigits('\u06F1\u0662.\u06F5'), '12.5');

p = c.polygon([[0,0],[4,0],[4,3]]); eq('right triangle 3-4-5 area', p.area, 6); eq('right triangle perim', p.perimeter, 12);
p = c.polygon([[0,0],[6,0],[6,2],[3,2],[3,5],[0,5]]); eq('L shape area (6x2 + 3x3 = 21)', p.area, 21);
// units
for (const cat of Object.keys(c.UNITS)) { const keys = Object.keys(c.UNITS[cat]); let okAll = true;
  for (const x of keys) for (const y of keys) { const v = c.convert(cat, 123.456, x, y); const back = c.convert(cat, v, y, x); if (Math.abs(back - 123.456) > 1e-9 * 123.456) okAll = false; }
  is('units roundtrip all pairs: ' + cat + ' (' + keys.length + ')', okAll); }
eq('1 turn = 400 gon', c.convert('angle', 1, 'turn', 'gon'), 400); eq('1 deg = 60 arcmin', c.convert('angle', 1, 'deg', 'arcmin'), 60); eq('1 deg = 3600 arcsec', c.convert('angle', 1, 'deg', 'arcsec'), 3600);
eq('180 deg = pi rad', c.convert('angle', 180, 'deg', 'rad'), Math.PI); eq('1 gon = 54 arcmin', c.convert('angle', 1, 'gon', 'arcmin'), 54);
eq('1 km -> m', c.convert('length', 1, 'km', 'm'), 1000); eq('1 yd -> ft', c.convert('length', 1, 'yd', 'ft'), 3); eq('1 mi -> ft', c.convert('length', 1, 'mi', 'ft'), 5280);
eq('1 km2 -> ha', c.convert('area', 1, 'km²', 'ha'), 100); eq('1 acre -> ft2', c.convert('area', 1, 'acre', 'ft²'), 43560, 1e-9); eq('1 yd2 -> ft2', c.convert('area', 1, 'yd²', 'ft²'), 9);
eq('1 yd3 -> ft3', c.convert('volume', 1, 'yd³', 'ft³'), 27); eq('1 ft3 -> in3', c.convert('volume', 1, 'ft³', 'in³'), 1728, 1e-9); eq('1 gal -> in3', c.convert('volume', 1, 'gal (US)', 'in³'), 231, 1e-9);
eq('1 ton US -> lb', c.convert('mass', 1, 'ton (US)', 'lb'), 2000, 1e-9); eq('1 kg -> g', c.convert('mass', 1, 'kg', 'g'), 1000); eq('1 cm3 -> L', c.convert('volume', 1000, 'cm³', 'L'), 1);
is('convert wrong category unit null', c.convert('length', 1, 'kg', 'm') === null); is('convert NaN null', c.convert('length', NaN, 'm', 'km') === null);
is('convert string null', c.convert('length', '5', 'm', 'km') === null);

// ===== Round 3: polygon touch/overlap cases =====
is('bowtie touching at a vertex', c.selfIntersects([[0,0],[4,0],[2,2],[4,4],[0,4],[2,2]]));
is('T-touch: vertex on non-adjacent edge', c.selfIntersects([[0,0],[4,0],[4,4],[2,0],[0,4]]));
is('overlapping collinear edges', c.selfIntersects([[0,0],[4,0],[4,4],[1,0],[0,1],[0,3]]));
is('repeated non-consecutive point', c.selfIntersects([[0,0],[4,0],[4,4],[0,0],[0,4]]));
is('fold-back spike', c.selfIntersects([[0,0],[4,0],[6,0],[4,0],[4,4],[0,4]]));
is('rectangle ok', !c.selfIntersects([[0,0],[10,0],[10,5],[0,5]])); is('L-shape ok', !c.selfIntersects([[0,0],[4,0],[4,2],[2,2],[2,4],[0,4]]));
is('collinear vertex on straight side ok', !c.selfIntersects([[0,0],[2,0],[4,0],[4,4],[0,4]]));
// ===== Round 4: leveling =====
let lp = c.parseLevels('BS 1.524\nIS 1.210\nFS 0.985\nBS 1.340\nFS 1.755'); is('level parse ok', lp.error === null && lp.rows.length === 5);
let lr = c.levels(lp.rows, 100);
eq('lvl IS RL', lr.rows[1].rl, 100.314); eq('lvl FS1 RL', lr.rows[2].rl, 100.539); eq('lvl CP RL', lr.rows[3].rl, 100.539); eq('lvl HI2', lr.rows[3].hi, 101.879); eq('lvl end', lr.endRL, 100.124);
eq('lvl sumBS', lr.sumBS, 2.864); eq('lvl sumFS', lr.sumFS, 2.74); eq('lvl diff', lr.diff, 0.124); is('lvl check ok', lr.ok);
is('lvl rise on first IS', Math.abs(lr.rows[1].rise - 0.314) < 1e-9 && lr.rows[1].fall === null); is('lvl fall on last FS', Math.abs(lr.rows[4].fall - 0.415) < 1e-9 || Math.abs(lr.rows[4].fall - 0.415) < 1e-6);
is('lvl commas and decimal comma', c.parseLevels('bs, 1,524\nfs;0.5').error === null && c.parseLevels('bs, 1,524\nfs;0.5').rows[0].v === 1.524);
is('lvl err first not BS', c.parseLevels('FS 1\nBS 1').error.code === 'first'); is('lvl err two BS in a row', c.parseLevels('BS 1\nBS 2\nFS 1').error.code === 'order');
is('lvl err IS after FS', c.parseLevels('BS 1\nFS 1\nIS 1\nFS 1').error.code === 'order' && c.parseLevels('BS 1\nFS 1\nIS 1\nFS 1').error.line === 3);
is('lvl err last not FS', c.parseLevels('BS 1\nFS 1\nBS 1').error.code === 'last'); is('lvl err few', c.parseLevels('BS 1').error.code === 'few');
is('lvl err bad type', c.parseLevels('XX 1\nFS 1').error.code === 'type'); is('lvl err bad value', c.parseLevels('BS abc\nFS 1').error.code === 'val' && c.parseLevels('BS -1\nFS 1').error.code === 'val');
is('lvl err cols', c.parseLevels('BS\nFS 1').error.code === 'cols' && c.parseLevels('BS 1 2\nFS 1').error.code === 'cols');
// ===== Round 5: rebar, slope, earthwork =====
let rb = c.rebar(12, 12, 100, 0); eq('rebar kg/m 12mm', rb.kgPerM, 0.8878, 1e-3); eq('rebar total len', rb.totalLength, 1200); eq('rebar weight', rb.weight, 1065.3, 1e-3);
rb = c.rebar(10, 6, 20, 5); eq('rebar 10mm kg/m', rb.kgPerM, 0.6165, 1e-3); eq('rebar 10mm waste', rb.weightWithWaste, 0.6165 * 120 * 1.05, 1e-3);
eq('rebar vs d2/162 rule (16mm)', c.rebar(16, 1, 1, 0).kgPerM, 256 / 162, 5e-3);
is('rebar invalid', c.rebar(0, 1, 1, 0) === null && c.rebar(12, 1, 1.5, 0) === null && c.rebar(12, -1, 1, 0) === null && c.rebar(12, 1, 1, -1) === null && c.rebar(NaN, 1, 1, 0) === null);
let sl = c.slope(100, 2.5); eq('slope %', sl.percent, 2.5); eq('slope deg', sl.angleDeg, 1.4321, 1e-4); eq('slope ratio', sl.ratio, 40); eq('slope sloped length', sl.slopedLength, Math.sqrt(10006.25));
eq('slope 100% = 45 deg', c.slope(10, 10).angleDeg, 45); eq('slope downhill %', c.slope(50, -1).percent, -2); is('slope flat ratio null', c.slope(10, 0).ratio === null);
is('slope invalid', c.slope(0, 1) === null && c.slope(-5, 1) === null && c.slope(NaN, 1) === null);
let sp = c.parseSections('0 0 5\n20 2 3\n40 6 0\n60 8 0'); is('sections parse', sp.error === null && sp.rows.length === 4);
let ew = c.earthwork(sp.rows); eq('earthwork cut', ew.cut, 240); eq('earthwork fill', ew.fill, 110); eq('earthwork net', ew.net, 130); eq('earthwork length', ew.length, 60);
eq('earthwork uneven spacing', c.earthwork(c.parseSections('0 1 0\n10 3 0\n25 3 0').rows).cut, (1 + 3) / 2 * 10 + 3 * 15);
is('sections err cols', c.parseSections('0 1\n10 2 3').error.code === 'cols'); is('sections err nan', c.parseSections('0 a 1\n1 1 1').error.code === 'nan');
is('sections err neg', c.parseSections('0 -1 1\n1 1 1').error.code === 'neg'); is('sections err order', c.parseSections('0 1 1\n0 1 1').error.code === 'order' && c.parseSections('5 1 1\n3 1 1').error.line === 2);
is('sections err few', c.parseSections('0 1 1').error.code === 'few'); is('sections decimal comma', c.parseSections('0 1,5 0\n10 2 0').rows[0].cut === 1.5);
// ===== Round 6: coordinates, geo area, pipe slope (reference values from PROJ / pyproj and geodesic library) =====
let u = c.toUTM(33.5138, 36.2765); is('utm zone', u.zone === 37 && u.hemisphere === 'N' && u.band === 'S');
eq('utm Damascus E', u.easting, 247029.35925849277, 1e-9); eq('utm Damascus N', u.northing, 3711570.3743844894, 1e-9);
u = c.toUTM(48.8584, 2.2945); eq('utm Paris E', u.easting, 448252.0013753649, 1e-9); eq('utm Paris N', u.northing, 5411954.909947274, 1e-9);
u = c.toUTM(-33.8688, 151.2093); is('utm Sydney south', u.zone === 56 && u.hemisphere === 'S'); eq('utm Sydney N', u.northing, 6250948.345385009, 1e-9);
u = c.toUTM(0.5, -179.9); is('utm zone 1', u.zone === 1); eq('utm zone 1 E', u.easting, 177176.0374467527, 1e-9);
let bk = c.fromUTM(37, 'N', 247029.35925849277, 3711570.3743844894); eq('utm back lat', bk.lat, 33.5138, 1e-9); eq('utm back lon', bk.lon, 36.2765, 1e-9);
bk = c.fromUTM(56, 'S', 334368.633648097, 6250948.345385009); eq('utm back S lat', bk.lat, -33.8688, 1e-9);
is('utm forced zone', c.toUTM(33.5, 41.9, 37).zone === 37 && c.toUTM(33.5, 36.3, 38).easting < 500000);
is('utm invalid', c.toUTM(85, 10) === null && c.toUTM(-81, 10) === null && c.toUTM(10, 181) === null && c.toUTM(10, 10, 61) === null && c.toUTM(10, 10, 2.5) === null && c.fromUTM(0, 'N', 5e5, 1e6) === null && c.fromUTM(37, 'X', 5e5, 1e6) === null && c.toUTM(NaN, 1) === null);
let rt = true; [[10, 20], [-45, 170.1], [60, 10], [0, 0], [83, 50], [-79, -100]].forEach(function (q) { const a2 = c.toUTM(q[0], q[1]), b2 = c.fromUTM(a2.zone, a2.hemisphere, a2.easting, a2.northing); if (Math.abs(b2.lat - q[0]) > 1e-9 || Math.abs(b2.lon - q[1]) > 1e-9) rt = false; }); is('utm round trip', rt);
let ga = c.geoPolygon([[33, 36], [33, 36.001], [33.001, 36.001], [33.001, 36]]); eq('geo area small', ga.area, 10364.320415377617, 1e-6); eq('geo perimeter small', ga.perimeter, 408.7143072028415, 1e-6);
ga = c.geoPolygon([[0, 179.9], [0, -179.9], [0.1, -179.9], [0.1, 179.9]]); eq('geo area antimeridian', ga.area, 246181571.60204673, 1e-5); eq('geo perimeter antimeridian', ga.perimeter, 66642.61802423492, 1e-6);
ga = c.geoPolygon([[0, 0], [0, 1], [1, 1], [1, 0]]); eq('geo area 1 deg box', ga.area, 12308778361.469452, 1e-4);
eq('geo area CW = CCW', c.geoPolygon([[33, 36], [33.001, 36], [33.001, 36.001], [33, 36.001]]).area, 10364.320415377617, 1e-6);
is('geo invalid', c.geoPolygon([[0, 0], [1, 1]]) === null && c.geoPolygon([[91, 0], [0, 1], [1, 1]]) === null);
let pg = c.parseGeo('33.5, 36.3\n33.5 36.301\n33.501;36.301\n33.5,36.3'); is('geo parse closes', pg.pts.length === 3 && pg.notes[0] === 'p_closed');
is('geo parse errors', c.parseGeo('33.5').error.code === 'cols' && c.parseGeo('a,b').error.code === 'nan' && c.parseGeo('95,10').error.code === 'lat' && c.parseGeo('10,190').error.code === 'lon' && c.parseGeo('1,2\n3').error.line === 2);
let ps = c.pipeSlope(100, 99, 50); eq('pipe fall', ps.fall, 1); eq('pipe %', ps.percent, 2); eq('pipe permille', ps.permille, 20); eq('pipe ratio', ps.ratio, 50);
is('pipe backward', c.pipeSlope(99, 100, 50).percent < 0); is('pipe flat ratio null', c.pipeSlope(10, 10, 5).ratio === null); is('pipe invalid', c.pipeSlope(1, 0, 0) === null && c.pipeSlope(NaN, 0, 5) === null);
// Manning: D=0.3, S=0.01, n=0.013 -> R=0.075, V = 0.075^(2/3)*0.1/0.013 = 1.36804 m/s; Q = V*0.0706858 = 0.0967 m3/s
let mf = c.manningFull(300, 1, 0.013); eq('manning V', mf.velocity, 1.3680358863423319, 1e-9); eq('manning Q L/s', mf.flowLps, 96.7007585335561, 1e-9); eq('manning m3/h', mf.flowM3h, 348.12273072080194, 1e-9);
is('manning invalid', c.manningFull(0, 1, 0.013) === null && c.manningFull(300, 0, 0.013) === null && c.manningFull(300, 1, 0) === null && c.manningFull(NaN, 1, 0.013) === null);
// Electrical and mechanical (reference values from independent Python calc)
let vd = c.voltageDrop('3','cu',100,100,35,400,1); eq('vd 3ph cu pf1', vd.dv, 11.134612334371353, 1e-9);
eq('vd pf0.9', c.voltageDrop('3','cu',100,100,35,400,0.9).dv, 10.625137855755877, 1e-9);
eq('vd 1ph al', c.voltageDrop('1','al',32,50,16,230,0.95).dv, 6.919935974379499, 1e-9);
eq('min section', c.minSection('3','cu',100,100,400,0.9,3).section, 35);
console.log('vd invalid null:', c.voltageDrop('3','cu',0,100,35,400,1) === null && c.voltageDrop('3','cu',1,1,1,400,1.2) === null);
let ef = c.elecFromKw('3',400,0.85,15); eq('ep I', ef.current, 25.471335405424668); eq('ep kva', ef.kva, 17.647058823529413); eq('ep kvar', ef.kvar, 9.296165076046538);
eq('ep kw 1ph', c.elecFromCurrent('1',230,0.85,25).kw, 4.8875);
let pdr = c.pipeDrop(100,100,10,0.045,1000,1); eq('pd v', pdr.velocity, 1.2732395447, 1e-9); eq('pd Re', pdr.reynolds, 127323.954, 1e-6); eq('pd f', pdr.friction, 0.01958931498877749, 1e-9); eq('pd kPa', pdr.dpKPa, 15.8785, 1e-4); eq('pd head', pdr.headM, 1.619156, 1e-5);
eq('SJ vs Colebrook f within 1.5%', Math.abs(pdr.friction - 0.0195019) / 0.0195019 < 0.015 ? 1 : 0, 1);
eq('pd laminar f', c.pipeDrop(20,10,0.02,0.045,1000,1).friction, 64 / c.pipeDrop(20,10,0.02,0.045,1000,1).reynolds, 1e-12);
let pp = c.pumpPower(20,30,1000,70,90); eq('pp hyd', pp.hydraulic, 5.88399, 1e-6); eq('pp shaft', pp.shaft, 8.4057, 1e-5); eq('pp in', pp.input, 9.339667, 1e-6); eq('pp std', pp.motorStd, 11);
eq('motor torque', c.motorTorque(15,1450).torque, 98.78582674669366); eq('sync', c.syncSpeed(50,4,1450).sync, 1500); eq('slip', c.syncSpeed(50,4,1450).slipPct, 3.3333333333, 1e-9);
console.log('odd poles null:', c.syncSpeed(50,3,1450) === null);
// Block wall: 10 x 3 m, 0.40x0.20x0.20 blocks, 10 mm joint, 1:4, 5% waste. Module 0.41*0.21 = 0.0861 m2 => 11.6144 blocks/m2 (hand calc)
{ const x = c.blockWall(10, 3, 0, 0.4, 0.2, 0.2, 0.01, 1, 4, 5);
  eq('block per m2', x.perM2, 1 / (0.41 * 0.21), 1e-12); eq('block net', x.blocksNet, 30 / (0.41 * 0.21), 1e-12);
  eq('block count ceil', x.blocks, Math.ceil(30 / (0.41 * 0.21) * 1.05 - 1e-9)); eq('block count', x.blocks, 366);
  eq('block wall vol', x.wallVolume, 6); eq('block mortar wet', x.mortarWet, 6 - 30 / (0.41 * 0.21) * 0.4 * 0.2 * 0.2, 1e-12);
  eq('block mortar dry', x.mortarDry, x.mortarWet * 1.33, 1e-12); eq('block cement kg', x.cementKg, x.mortarDry / 5 * 1440, 1e-12);
  eq('block bags', x.bags, x.mortarDry / 5 * 1440 / 50, 1e-12); eq('block sand', x.sandM3, x.mortarDry * 4 / 5, 1e-12);
  eq('block courses', x.courses, 14);
  const o = c.blockWall(10, 3, 6, 0.4, 0.2, 0.2, 0.01, 1, 4, 0); eq('block with openings area', o.area, 24); eq('block openings count', o.blocks, Math.ceil(24 / (0.41 * 0.21) - 1e-9));
  // Boundary: course module above wall height gave 0 courses; joint as wide as the block rejected; exact fits accepted
  eq('block course=wall courses', c.blockWall(5,0.21,0,0.4,0.2,0.15,0.01,1,4,0).courses, 1);
  console.log('block module null:', c.blockWall(5,0.20,0,0.4,0.2,0.15,0.01,1,4,0)===null && c.blockWall(5,3,0,0.4,0.2,0.15,0.2,1,4,0)===null && c.blockWall(5,3,0,0.4,0.2,0.15,0.19,1,4,0)!==null);
  console.log('block invalid null:', c.blockWall(10, 0, 0, 0.4, 0.2, 0.2, 0.01, 1, 4, 0) === null && c.blockWall(10, 3, 31, 0.4, 0.2, 0.2, 0.01, 1, 4, 0) === null && c.blockWall(10, 3, 0, 0, 0.2, 0.2, 0.01, 1, 4, 0) === null); }
// Stairs: 2.90 m, wanted riser 0.17, tread 0.28, width 1.20, 5% waste (hand calc: 18 risers, real riser 0.16111, going 4.76, pitch 29.916 deg, stringer 5.5738)
{ const x = c.stairs(2.9, 0.17, 0.28, 1.2, 5);
  eq('stairs risers', x.risers, 18); eq('stairs riser', x.riser, 2.9 / 18, 1e-12); eq('stairs treads', x.treads, 17);
  eq('stairs going', x.going, 17 * 0.28, 1e-12); eq('stairs pitch', x.pitch, Math.atan(2.9 / 18 / 0.28) * 180 / Math.PI, 1e-12);
  eq('stairs stringer', x.stringer, Math.sqrt(4.76 * 4.76 + 2.9 * 2.9), 1e-12); eq('stairs comfort', x.comfort, 2 * 2.9 / 18 + 0.28, 1e-12);
  eq('stairs volume', x.volume, 17 * 0.5 * (2.9 / 18) * 0.28 * 1.2, 1e-12); eq('stairs volume waste', x.volumeWithWaste, x.volume * 1.05, 1e-12);
  const r = c.stairs(2.8, 0.2, 0.3, 1, 0); eq('stairs exact risers', r.risers, 14); eq('stairs exact riser', r.riser, 0.2, 1e-12); eq('stairs exact treads', r.treads, 13);
  console.log('stairs invalid null:', c.stairs(0, 0.17, 0.28, 1.2, 0) === null && c.stairs(2.9, 0, 0.28, 1.2, 0) === null && c.stairs(2.9, 0.17, 0, 1.2, 0) === null);
  // Boundary: riser target at/above total rise would give 1 riser, 0 treads; just below gives 2 risers, 1 tread
  console.log('stairs riser>=rise null:', c.stairs(3, 3, 0.28, 1, 0) === null && c.stairs(3, 3.5, 0.28, 1, 0) === null);
  const two = c.stairs(3, 2.99, 0.28, 1, 0); eq('stairs just-below risers', two.risers, 2); eq('stairs just-below treads', two.treads, 1); }
// Stirrups: 3.00 m, spacing 0.15, 0.30x0.50, cover 0.04, 8 mm, 1 column, 5% waste (hand calc: 21, cut 1.44 m, 0.568 kg each, 11.93 kg)
{ const x = c.stirrups(3, 0.15, 0.3, 0.5, 0.04, 8, 1, 5);
  eq('stirrup count', x.count, 21); eq('stirrup perimeter', x.perimeter, 2 * (0.22 + 0.42), 1e-12); eq('stirrup hooks', x.hooks, 0.16, 1e-12);
  eq('stirrup cut', x.cutLength, 1.44, 1e-12); eq('stirrup kg/m independent', x.kgPerM, Math.PI / 4 * 0.008 * 0.008 * 7850, 1e-12);
  eq('stirrup per kg', x.kgPerStirrup, 1.44 * Math.PI / 4 * 0.008 * 0.008 * 7850, 1e-12); eq('stirrup weight', x.weight, 21 * x.kgPerStirrup, 1e-12);
  eq('stirrup weight waste', x.weightWithWaste, x.weight * 1.05, 1e-12); eq('stirrup total length', x.totalLength, 21 * 1.44, 1e-12);
  const two = c.stirrups(3, 0.15, 0.3, 0.5, 0.04, 8, 2, 0); eq('stirrup two columns', two.weight, 2 * x.weight, 1e-12);
  console.log('stirrups invalid null:', c.stirrups(3, 0, 0.3, 0.5, 0.04, 8, 1, 0) === null && c.stirrups(3, 0.15, 0.3, 0.3, 0.15, 8, 1, 0) === null && c.stirrups(3, 0.15, 0.3, 0.5, 0.04, 8, 0.5, 0) === null);
  // Boundary: spacing above column height would give a single stirrup; spacing = height gives one at each end
  console.log('stirrups spacing>height null:', c.stirrups(3, 3.5, 0.3, 0.5, 0.04, 8, 1, 0) === null);
  eq('stirrups spacing=height count', c.stirrups(3, 3, 0.3, 0.5, 0.04, 8, 1, 0).count, 2); }

// ---- batch 5: electrical part 1 ----
{ const x = c.pfCorrect(100, 0.8, 0.95, 400, 50, 3);
  eq('pf s1', x.s1, 125); eq('pf q1', x.q1, 75); eq('pf s2', x.s2, 105.26315789); eq('pf q2', x.q2, 32.8681, 1e-4);
  eq('pf qc', x.qc, 42.1319, 1e-4); eq('pf cap star uF', x.capStar * 1e6, 838.2, 1e-3); eq('pf cap delta uF', x.capDelta * 1e6, 279.4, 1e-3);
  eq('pf i1', x.i1, 180.4217, 1e-4); eq('pf i2', x.i2, 151.9345, 1e-4); eq('pf red', x.redPct, 15.7895, 1e-4);
  console.log('pf invalid null:', c.pfCorrect(100, 0.9, 0.8, 400, 50, 3) === null && c.pfCorrect(0, 0.8, 0.95, 400, 50, 3) === null && c.pfCorrect(100, 0.8, 1.2, 400, 50, 3) === null); }
{ const x = c.transformer(400, 0.85, 80, 20, 400, 11, 3);
  eq('xfmr load kva', x.loadKva, 376.4706, 1e-4); eq('xfmr need', x.needKva, 451.7647, 1e-4); eq('xfmr size', x.size, 500);
  eq('xfmr loading', x.loading, 75.2941, 1e-4); eq('xfmr ipri', x.iPri, 26.2436, 1e-4); eq('xfmr isec', x.iSec, 721.6878, 1e-4);
  eq('xfmr next size up', c.transformer(100, 0.9, 100, 0, 400, 11, 3).size, 125);
  console.log('xfmr invalid null:', c.transformer(0, 0.85, 80, 20, 400, 11, 3) === null && c.transformer(400, 0, 80, 20, 400, 11, 3) === null); }
{ const x = c.motorFlc(15, 400, 0.86, 91, 3);
  eq('flc input kw', x.inputKw, 16.4835, 1e-4); eq('flc kva', x.kva, 19.1679, 1e-4); eq('flc current', x.current, 27.6650, 1e-4);
  eq('flc losses', x.losses, 1.4835, 1e-4); eq('flc hp', x.hp, 20.1156, 1e-4);
  eq('flc single phase', c.motorFlc(2.2, 230, 0.85, 88, 1).current, 12.7877, 1e-4);
  console.log('flc invalid null:', c.motorFlc(15, 0, 0.86, 91, 3) === null && c.motorFlc(15, 400, 0.86, 0, 3) === null); }
{ const x = c.conduitFill('25', 4.5, 4, 40);
  eq('conduit area', x.conduitArea, 359.6803, 1e-4); eq('conduit cond area', x.condArea, 15.9043, 1e-4);
  eq('conduit fill', x.fill, 17.6879, 1e-4); eq('conduit max', x.max, 9); eq('conduit spare', x.spare, 5);
  console.log('conduit invalid null:', c.conduitFill('99', 4.5, 4, 40) === null && c.conduitFill('25', 0, 4, 40) === null); }
{ const x = c.earthConductor(95); eq('earth need', x.need, 47.5); eq('earth size', x.size, 50);
  eq('earth small', c.earthConductor(10).size, 10); eq('earth mid', c.earthConductor(25).size, 16);
  console.log('earth invalid null:', c.earthConductor(0) === null); }
{ const x = c.shortCircuit(1000, 6, 400, 0);
  eq('sc zt ohm', x.zt, 0.0096, 1e-9); eq('sc isc1 ka', x.isc1 / 1000, 24.0563, 1e-4); eq('sc mva1', x.mva1, 16.6667, 1e-4);
  const y = c.shortCircuit(1000, 6, 400, 5);
  eq('sc ztot', y.ztot, 0.0146, 1e-9); eq('sc isc2 ka', y.isc2 / 1000, 15.8178, 1e-4);
  console.log('sc invalid null:', c.shortCircuit(0, 6, 400, 0) === null && c.shortCircuit(1000, 0, 400, 0) === null); }
{ const x = c.lighting(12, 8, 300, 3000, 0.6, 0.8, 36);
  eq('lux area', x.area, 96); eq('lux n', x.n, 20); eq('lux actual', x.actual, 300); eq('lux density', x.density, 7.5);
  eq('lux rounds up', c.lighting(5, 4, 300, 3000, 0.6, 0.8, 36).n, 5);
  console.log('lux invalid null:', c.lighting(0, 8, 300, 3000, 0.6, 0.8, 36) === null && c.lighting(12, 8, 300, 3000, 1.5, 0.8, 36) === null); }


// ---------- batch 2: mechanical ----------
(function(){
  var x=c.pumpTdh(50,4,20,6,70);
  eq('tdh h', x.tdh, 30, 1e-9); eq('tdh lps', x.lps, 13.8889, 1e-4); eq('tdh hyd', x.hydKw, 4.0875, 1e-6); eq('tdh shaft', x.shaftKw, 5.8393, 1e-4);
  var f=c.fanLaws(10000,500,2.2,1450,1740);
  eq('fan ratio', f.ratio, 1.2, 1e-9); eq('fan q2', f.q2, 12000, 1e-6); eq('fan dp2', f.dp2, 720, 1e-6); eq('fan kw2', f.kw2, 3.8016, 1e-6);
  var b=c.beltDrive(7.5,1.2,1450,580,600);
  eq('belt design', b.design, 9, 1e-9); eq('belt ratio', b.ratio, 2.5, 1e-9); eq('belt d1', b.d1, 160, 1e-9); eq('belt d2', b.d2, 400, 1e-9);
  eq('belt speed', b.speed, 12.1475, 1e-4); eq('belt len', b.length, 2103.646, 1e-3); eq('belt arc', b.arc, 156.926, 1e-3);
  // Short centre: 160/400 needs C > 280, so C=200 falls to 112/280 (hand: v=pi*112*1450/60000=8.5032, L=400+pi*392/2+168^2/800=1051.032, arc=180-2*asin(168/400)=130.331); C=100 fits no pair (smallest 63/160 needs C>111.5) -> null, never a NaN arc.
  var bs=c.beltDrive(7.5,1.2,1450,580,200);
  eq('belt short-C d1', bs.d1, 112, 1e-9); eq('belt short-C d2', bs.d2, 280, 1e-9); eq('belt short-C speed', bs.speed, 8.5032, 1e-4);
  eq('belt short-C len', bs.length, 1051.032, 1e-3); eq('belt short-C arc', bs.arc, 130.331, 1e-3);
  console.log('belt impossible centre null:', c.beltDrive(7.5,1.2,1450,580,100) === null);
  // Standard rounding: wanted 600 rpm (ratio 2.4167) -> 90/224 (actual 2.4889, 582.6 rpm); ratio 3.0 has no pair within 3% -> null.
  var br=c.beltDrive(7.5,1.2,1450,600,600);
  eq('belt round d1', br.d1, 90, 1e-9); eq('belt round d2', br.d2, 224, 1e-9); eq('belt round actual', br.actual, 2.4889, 1e-4);
  eq('belt round speed', br.speed, 6.8330, 1e-4); eq('belt round len', br.length, 1700.712, 1e-3);
  console.log('belt ratio-3 null:', c.beltDrive(7.5,1.2,1450,483,600) === null);
  var ch=c.chainDrive(5.5,900,300,15.875);
  eq('chain ratio', ch.ratio, 3, 1e-9); eq('chain z1', ch.z1, 19, 1e-9); eq('chain z2', ch.z2, 57, 1e-9); eq('chain speed', ch.speed, 4.524375, 1e-6);
  eq('chain tension', ch.tension, 1215.638, 1e-3); eq('chain center', ch.centerMm, 643.715, 1e-3); eq('chain links', ch.links, 120, 1e-9);
  var ch2=c.chainDrive(7.5,1450,580,19.05); eq('chain z2 round', ch2.z2, 48, 1e-9); eq('chain actual', ch2.actual, 48/19, 1e-9); eq('chain links2', ch2.links, 116, 1e-9); eq('chain center2', ch2.centerMm, 780.862, 1e-3);
  var ch3=c.chainDrive(11,1450,290,25.4); eq('chain z1 17', ch3.z1, 17, 1e-9); eq('chain links3', ch3.links, 134, 1e-9); eq('chain center3', ch3.centerMm, 1016.947, 1e-3);
  console.log('chain invalid null:', c.chainDrive(0,900,300,15.875) === null && c.chainDrive(5.5,900,0,15.875) === null);
  // Drive bounds 2026-12-27: belt sf=1 accepted (design = motor power 7.5), sf=0.99/0.5 rejected (would size under power);
  // chain z2=3 boundary: ratio 3/19 -> n2=1450*19/3=9183.3 accepted with z2=3, n2=14500 (z2=2) and n2=29000 (z2=1) rejected.
  eq('belt sf=1 design', c.beltDrive(7.5,1,1450,580,600).design, 7.5, 1e-9);
  console.log('belt sf<1 null:', c.beltDrive(7.5,0.99,1450,580,600) === null && c.beltDrive(7.5,0.5,1450,580,600) === null);
  eq('chain z2=3 boundary', c.chainDrive(7.5,1450,1450*19/3,25.4).z2, 3, 1e-9);
  console.log('chain z2<3 null:', c.chainDrive(7.5,1450,14500,25.4) === null && c.chainDrive(7.5,1450,29000,25.4) === null);
  var g=c.bearingL10(30,5,1500,20000);
  eq('brg ratio', g.ratio, 6, 1e-9); eq('brg rev', g.revM, 216, 1e-9); eq('brg hours', g.hours, 2400, 1e-9); eq('brg needC', g.needC, 60.822, 1e-3);
  var l1=c.lmtd(90,60,20,45,true), l2=c.lmtd(90,60,20,45,false);
  eq('lmtd counter d1', l1.d1, 45, 1e-9); eq('lmtd counter d2', l1.d2, 40, 1e-9); eq('lmtd counter', l1.lmtd, 42.4509, 1e-4);
  eq('lmtd parallel d1', l2.d1, 70, 1e-9); eq('lmtd parallel d2', l2.d2, 15, 1e-9); eq('lmtd parallel', l2.lmtd, 35.7040, 1e-4);
})();


// ---------- batch 3: HVAC ----------
(function(){
  var x=c.coolingLoad(100,1.5,10,10,1000,2000,50);
  eq('cool fabric', x.fabric, 1500, 1e-9); eq('cool sens', x.sens, 5850, 1e-9); eq('cool lat', x.lat, 550, 1e-9);
  eq('cool total', x.total, 6400, 1e-9); eq('cool kw', x.kw, 6.4, 1e-9); eq('cool shr', x.shr, 0.9141, 1e-4);
  var d=c.ductSize(500,5);
  eq('duct area', d.area, 0.1, 1e-9); eq('duct dia', d.dia, 356.8248, 1e-4); eq('duct w', d.w, 447.2136, 1e-4); eq('duct h', d.h, 223.6068, 1e-4);
  var a=c.airChanges(300,1200);
  eq('ach', a.ach, 4, 1e-9); eq('ach lps', a.lps, 333.3333, 1e-4);
  var w=c.chilledFlow(100,6);
  eq('chw lps', w.lps, 3.9777, 1e-4); eq('chw m3h', w.m3h, 14.3198, 1e-4);
})();


// ---------- batch 4: chemical ----------
(function(){
  var x=c.pipeRe(10,100,1000,0.001);
  eq('re area', x.area, 0.0078540, 1e-7); eq('re v', x.velocity, 1.2732, 1e-4); eq('re re', x.re, 127324.0, 1e-1); eq('re regime', x.regime==='turbulent'?1:0, 1, 0);
  var x50=c.pipeRe(10,50,1000,0.001); // halving D: v x4, Re x2
  eq('re 50 v', x50.velocity, 5.092958178940651, 1e-12); eq('re 50 re', x50.re, 254647.90894703253, 1e-9);
  var xl=c.pipeRe(2,50,900,0.05); // viscous liquid: laminar
  eq('re lam re', xl.re, 916.7324722093173, 1e-9); eq('re lam regime', xl.regime==='laminar'?1:0, 1, 0);
  var xt=c.pipeRe(0.25,100,1000,0.001); // inside the 2300-4000 band
  eq('re trans re', xt.re, 3183.098861837907, 1e-9); eq('re trans regime', xt.regime==='transitional'?1:0, 1, 0);
  var xh=c.pipeRe(10,100,1000,0.00047); // hot-water viscosity
  eq('re hot re', xh.re, 270902.03079471545, 1e-9);
  eq('re flow0 null', c.pipeRe(0,100,1000,0.001), null, 0); eq('re mu0 null', c.pipeRe(10,100,1000,0), null, 0);
  var v=c.valveCv(20,1,1);
  eq('cv kv', v.kv, 20, 1e-9); eq('cv cv', v.cv, 23.12138728323699, 1e-9);
  var v2=c.valveCv(50,1,0.5);
  eq('cv kv dp.5', v2.kv, 70.71067811865476, 1e-9); eq('cv cv dp.5', v2.cv, 81.74644869208642, 1e-9);
  var v3=c.valveCv(20,0.85,1);
  eq('cv kv sg.85', v3.kv, 18.439088914585774, 1e-9);
  eq('cv dp0 null', c.valveCv(20,1,0), null, 0); eq('cv flow0 null', c.valveCv(0,1,1), null, 0);
  var r=c.residence(50,100);
  eq('res h', r.hours, 0.5, 1e-9); eq('res min', r.minutes, 30, 1e-9); eq('res day', r.volumePerDay, 2400, 1e-9);
  var d=c.dilution(500,50,100);
  eq('dil ratio', d.ratio, 10, 1e-9); eq('dil flow', d.dilFlow, 900, 1e-9); eq('dil total', d.total, 1000, 1e-9);
})();


// ---------- batch 5: industrial ----------
(function(){
  var cv=c.conveyorCap(1.5,800,1.6,0.09);
  eq('cvc area', cv.area, 0.0576, 1e-9); eq('cvc q', cv.volumePerHour, 311.04, 1e-6); eq('cvc t', cv.tonnesPerHour, 497.664, 1e-5);
  // conveyor article worked examples (2026-12-21)
  var cf=c.conveyorCap(1.5,800,1.6,0.067);
  eq('cvc flat a', cf.area, 0.04288, 1e-9); eq('cvc flat q', cf.volumePerHour, 231.552, 1e-6); eq('cvc flat t', cf.tonnesPerHour, 370.4832, 1e-5);
  var c20=c.conveyorCap(1.5,800,1.6,0.078);
  eq('cvc 20 t', c20.tonnesPerHour, 431.3088, 1e-5);
  var c30=c.conveyorCap(1.5,800,1.6,0.091);
  eq('cvc 30 a', c30.area, 0.05824, 1e-9); eq('cvc 30 q', c30.volumePerHour, 314.496, 1e-6); eq('cvc 30 t', c30.tonnesPerHour, 503.1936, 1e-5);
  var c45=c.conveyorCap(1.5,800,1.6,0.111);
  eq('cvc 45 t', c45.tonnesPerHour, 613.7856, 1e-5);
  eq('cvc flat->45 pct', (c45.tonnesPerHour/cf.tonnesPerHour-1)*100, 65.7, 0.05);
  var cw=c.conveyorCap(1.5,1000,1.6,0.091);
  eq('cvc 1000 t', cw.tonnesPerHour, 786.24, 1e-5); eq('cvc width sq pct', (cw.tonnesPerHour/c30.tonnesPerHour-1)*100, 56.25, 1e-6);
  var c6=c.conveyorCap(1.5,600,1.6,0.091);
  eq('cvc 600 t', c6.tonnesPerHour, 283.0464, 1e-5);
  var cs=c.conveyorCap(2.0,800,1.6,0.091);
  eq('cvc speed2 q', cs.volumePerHour, 419.328, 1e-6); eq('cvc speed2 t', cs.tonnesPerHour, 670.9248, 1e-5);
  var cd=c.conveyorCap(1.5,800,0.8,0.091);
  eq('cvc density half t', cd.tonnesPerHour, 251.5968, 1e-5);
  eq('cvc design 80', c30.tonnesPerHour*0.8, 402.6, 0.05); eq('cvc design 90', c30.tonnesPerHour*0.9, 452.9, 0.05);
  eq('cvc v for 400 (30deg)', 400/(3600*c30.area*1.6), 1.19, 0.005);
  eq('cvc v for 400 (flat)', 400/(3600*cf.area*1.6), 1.62, 0.005);
  eq('cvc k>0.5 null', c.conveyorCap(1.5,800,1.6,0.51), null, 0);
  eq('cvc k=5 null', c.conveyorCap(1.5,800,1.6,5), null, 0);
  eq('cvc k0 null', c.conveyorCap(1.5,800,1.6,0), null, 0);
  eq('cvc speed0 null', c.conveyorCap(0,800,1.6,0.09), null, 0);
  var tk=c.taktTime(450,2,1800);
  eq('tk hours', tk.hours, 15, 1e-9); eq('tk s', tk.taktSeconds, 30, 1e-9); eq('tk rate', tk.ratePerHour, 120, 1e-9);
  // takt article worked examples
  var tkg=c.taktTime(480,2,1800);
  eq('tk gross takt', tkg.taktSeconds, 32, 1e-9); eq('tk gross rate', tkg.ratePerHour, 112.5, 1e-9);
  var tkn=c.taktTime(430,2,1800);
  eq('tk net minutes', tkn.minutes, 860, 1e-9); eq('tk net takt', tkn.taktSeconds, 28.666667, 1e-5); eq('tk net rate', tkn.ratePerHour, 125.58140, 1e-4);
  eq('tk gross-cycle output in net time', tkn.minutes*60/32, 1612.5, 1e-9);
  var tkc=c.taktTime(420,2,1800);
  eq('tk changeover takt', tkc.taktSeconds, 28, 1e-9); eq('tk changeover rate', tkc.ratePerHour, 128.57143, 1e-4);
  eq('tk d900', c.taktTime(450,2,900).taktSeconds, 60, 1e-9);
  eq('tk d1200', c.taktTime(450,2,1200).taktSeconds, 45, 1e-9);
  eq('tk d2400', c.taktTime(450,2,2400).taktSeconds, 22.5, 1e-9);
  eq('tk d3600', c.taktTime(450,2,3600).taktSeconds, 15, 1e-9);
  var tk25=c.taktTime(450,2,2250);
  eq('tk +25% takt', tk25.taktSeconds, 24, 1e-9); eq('tk +25% rate', tk25.ratePerHour, 150, 1e-9);
  eq('tk bottleneck36 output', 900*60/36, 1500, 1e-9);
  eq('tk bottleneck36 minutes needed', 1800*36/60, 1080, 1e-9);
  eq('tk operators 135/30', Math.ceil(135/30), 5, 0); eq('tk balance eff', 135/(5*30)*100, 90, 1e-9);
  eq('tk operators 135/60', Math.ceil(135/60), 3, 0); eq('tk balance eff 60', 135/(3*60)*100, 75, 1e-9);
  var tk3=c.taktTime(450,3,2250);
  eq('tk 3-shift takt', tk3.taktSeconds, 36, 1e-9); eq('tk 3-shift hours', tk3.hours, 22.5, 1e-9); eq('tk 3-shift rate', tk3.ratePerHour, 100, 1e-9);
  eq('tk overtime minutes', 2250*30/60-900, 225, 1e-9);
  eq('tk scrap starts', Math.ceil(1800/0.95), 1895, 0);
  var tks=c.taktTime(450,2,1895);
  eq('tk scrap takt', tks.taktSeconds, 28.49604, 1e-4); eq('tk scrap rate', tks.ratePerHour, 126.33333, 1e-4);
  eq('tk 27s capacity', 900*60/27, 2000, 1e-9);
  eq('tk weekly crossed', c.taktTime(450,2,9000).taktSeconds, 6, 1e-9);
  eq('tk zero avail null', c.taktTime(0,2,1800), null, 0);
  eq('tk zero shifts null', c.taktTime(450,0,1800), null, 0);
  eq('tk zero demand null', c.taktTime(450,2,0), null, 0);
  eq('tk negative null', c.taktTime(-450,2,1800), null, 0);
  var sv=c.siloVolume(3,8,1.5,0.75,90);
  eq('sv area', sv.area, 7.068583, 1e-5); eq('sv cyl', sv.cylinder, 56.54867, 1e-4); eq('sv cone', sv.cone, 3.53429, 1e-4);
  eq('sv total', sv.total, 60.08296, 1e-4); eq('sv usable', sv.usable, 54.07467, 1e-4); eq('sv t', sv.tonnes, 40.55600, 1e-4);
  // silo article worked examples
  var sv100=c.siloVolume(3,8,1.5,0.75,100);
  eq('sv fill100 usable', sv100.usable, 60.08296, 1e-4); eq('sv fill100 t', sv100.tonnes, 45.06222, 1e-4);
  var sv85=c.siloVolume(3,8,1.5,0.75,85);
  eq('sv fill85 usable', sv85.usable, 51.07052, 1e-4); eq('sv fill85 t', sv85.tonnes, 38.30289, 1e-4);
  var sv80=c.siloVolume(3,8,1.5,0.75,80);
  eq('sv fill80 usable', sv80.usable, 48.06637, 1e-4); eq('sv fill80 t', sv80.tonnes, 36.04978, 1e-4);
  eq('sv cone share pct', sv.cone/sv.total*100, 5.882, 0.005);
  var svnc=c.siloVolume(3,8,0,0.75,90);
  eq('sv no-cone t', svnc.tonnes, 38.17035, 1e-4);
  var svc3=c.siloVolume(3,8,3,0.75,90);
  eq('sv cone3 total', svc3.total, 63.61725, 1e-4); eq('sv cone3 t', svc3.tonnes, 42.94164, 1e-4);
  var svd4=c.siloVolume(4,8,1.5,0.75,90);
  eq('sv d4 total', svd4.total, 106.81415, 1e-4); eq('sv d4 usable', svd4.usable, 96.13274, 1e-4); eq('sv d4 t', svd4.tonnes, 72.09955, 1e-4);
  eq('sv d4 pct', (svd4.tonnes/sv.tonnes-1)*100, 77.78, 0.05);
  var svd25=c.siloVolume(2.5,8,1.5,0.75,90);
  eq('sv d2.5 t', svd25.tonnes, 28.16389, 1e-4);
  var svh9=c.siloVolume(3,9,1.5,0.75,90);
  eq('sv h+1 t', svh9.tonnes, 45.32729, 1e-4); eq('sv per-metre t', svh9.tonnes-sv.tonnes, 4.77129, 1e-4);
  var svcem=c.siloVolume(3,8,1.5,1.3,90);
  eq('sv cement t', svcem.tonnes, 70.29706, 1e-4);
  var svsand=c.siloVolume(3,8,1.5,1.6,90);
  eq('sv sand t', svsand.tonnes, 86.51946, 1e-4);
  var svsolid=c.siloVolume(3,8,1.5,2.65,90);
  eq('sv solid-trap t', svsolid.tonnes, 143.29786, 1e-4);
  var svset=c.siloVolume(3,8,1.5,0.86,90);
  eq('sv settled t', svset.tonnes, 46.50421, 1e-4);
  // reverse sizing: 50 t on D3 needs H=9.979; 100 t on D4 needs H=11.289
  var svr50=c.siloVolume(3,9.9793378,1.5,0.75,90);
  eq('sv reverse 50t', svr50.tonnes, 50, 1e-4);
  var svr100=c.siloVolume(4,11.2892550,1.5,0.75,90);
  eq('sv reverse 100t d4', svr100.tonnes, 100, 1e-4);
  eq('sv reverse 100t cyl', svr100.cylinder, 141.86496, 1e-4);
  // radius entered as diameter quarters the volume
  var svrad=c.siloVolume(1.5,8,1.5,0.75,90);
  eq('sv radius-trap total', svrad.total, 15.02074, 1e-4);
  // impossible inputs are rejected, not clamped
  eq('sv fill>100 null', c.siloVolume(3,8,1.5,0.75,120), null, 0);
  eq('sv fill0 null', c.siloVolume(3,8,1.5,0.75,0), null, 0);
  eq('sv cone<0 null', c.siloVolume(3,8,-1,0.75,90), null, 0);
  eq('sv rho0 null', c.siloVolume(3,8,1.5,0,90), null, 0);
  eq('sv dia0 null', c.siloVolume(0,8,1.5,0.75,90), null, 0);
  eq('sv h0 null', c.siloVolume(3,0,1.5,0.75,90), null, 0);
})();


// ---------- batch 6: energy ----------
(function(){
  var p=c.pvYield(5,5,80);
  eq('pv day', p.daily, 20, 1e-9); eq('pv month', p.monthly, 600, 1e-9); eq('pv year', p.yearly, 7300, 1e-9);
  var o=c.offGrid(10,2,80,48,5);
  eq('og bank', o.bankKwh, 25, 1e-9); eq('og ah', o.bankAh, 520.8333333, 1e-6); eq('og pv', o.pvKwp, 2.6666666, 1e-6);
  var w=c.windPower(10,8,1.225,0.4);
  eq('wp area', w.area, 78.5398163, 1e-6); eq('wp wind', w.windKw, 24.6300864, 1e-5); eq('wp out', w.outputKw, 9.8520346, 1e-5);
  var b=c.boilerFuel(1000,20,2700,85,35.5);
  eq('bf heat', b.heatKw, 726.7222222, 1e-5); eq('bf fuel', b.fuelKw, 854.9673202, 1e-5); eq('bf m3', b.fuelM3h, 86.7009113, 1e-5);
  // physical bounds: at the limit accepted, above it rejected
  eq('pv PR100 ok', c.pvYield(5,5,100).daily, 25, 1e-9);
  eq('pv PR>100 null', c.pvYield(5,5,150), null, 0);
  eq('pv PSH24 ok', c.pvYield(5,24,80).daily, 96, 1e-9);
  eq('pv PSH>24 null', c.pvYield(5,25,80), null, 0);
  eq('og DoD100 ok', c.offGrid(10,2,100,48,5).bankKwh, 20, 1e-9);
  eq('og DoD>100 null', c.offGrid(10,2,150,48,5), null, 0);
  eq('og PSH>24 null', c.offGrid(10,2,80,48,25), null, 0);
  eq('wp Cp Betz ok', c.windPower(10,8,1.225,0.593).outputKw, 14.6056412, 1e-6);
  eq('wp Cp>Betz null', c.windPower(10,8,1.225,0.9), null, 0);
  eq('bf eff100 ok', c.boilerFuel(1000,20,2700,100,35.5).fuelKw, 726.7222222, 1e-5);
  eq('bf eff>100 null', c.boilerFuel(1000,20,2700,150,35.5), null, 0);
  eq('bf fw enthalpy>=steam null', c.boilerFuel(1000,700,2700,85,35.5), null, 0);
  eq('bf fw<0 null', c.boilerFuel(1000,-5,2700,85,35.5), null, 0);
})();


// ---------- batch 7: materials ----------
(function(){
  var s=c.steelWeight(50,6,7850,10);
  eq('sw area', s.area, 0.005, 1e-9); eq('sw w', s.weight, 235.5, 1e-6); eq('sw total', s.total, 2355, 1e-6); eq('sw t', s.tonnes, 2.355, 1e-9);
  var t=c.thermalExpansion(20,40,12);
  eq('te mm', t.changeMm, 9.6, 1e-9); eq('te new', t.newLength, 20.0096, 1e-9); eq('te strain', t.strain, 0.48, 1e-9);
  var st=c.stressFos(100,500,250);
  eq('st stress', st.stress, 200, 1e-9); eq('st fos', st.fos, 1.25, 1e-9); eq('st allow', st.allowableForce, 83.3333333, 1e-6);
  var st2=c.stressFos(120,640,355);
  eq('st2 stress', st2.stress, 187.5, 1e-9); eq('st2 fos', st2.fos, 1.8933333, 1e-6); eq('st2 allow', st2.allowableForce, 151.4666667, 1e-6);
  var st3=c.stressFos(100,780,250);
  eq('st3 stress', st3.stress, 128.2051282, 1e-6); eq('st3 fos', st3.fos, 1.95, 1e-9);
  eq('st invalid zero force', c.stressFos(0,500,250), null);
  eq('st invalid zero area', c.stressFos(100,0,250), null);
  eq('st invalid zero yield', c.stressFos(100,500,0), null);
  var b=c.beamDeflection(10,6,200,8000);
  eq('bd mm', b.deflectionMm, 10.546875, 1e-6); eq('bd ratio', b.ratio, 568.8888889, 1e-6); eq('bd moment', b.moment, 45, 1e-9);
})();


// ---------- batch 8: environment and architecture ----------
(function(){
  var b=c.bodLoad(1000,300,30);
  eq('bl in', b.loadIn, 300, 1e-9); eq('bl out', b.loadOut, 30, 1e-9); eq('bl rm', b.removed, 270, 1e-9); eq('bl eff', b.eff, 90, 1e-9);
  // bod-load article worked examples (bod-load-kg-per-day-removal)
  var bl2=c.bodLoad(2000,300,30);
  eq('bl 2xflow in', bl2.loadIn, 600, 1e-9); eq('bl 2xflow out', bl2.loadOut, 60, 1e-9); eq('bl 2xflow rm', bl2.removed, 540, 1e-9); eq('bl 2xflow eff', bl2.eff, 90, 1e-9);
  var blRain=c.bodLoad(2000,150,15);
  eq('bl rain in', blRain.loadIn, 300, 1e-9); eq('bl rain rm', blRain.removed, 270, 1e-9); eq('bl rain eff', blRain.eff, 90, 1e-9);
  var bl400=c.bodLoad(1000,400,40);
  eq('bl 400 in', bl400.loadIn, 400, 1e-9); eq('bl 400 out', bl400.loadOut, 40, 1e-9); eq('bl 400 eff', bl400.eff, 90, 1e-9);
  var blReq=c.bodLoad(1000,400,30);
  eq('bl 400to30 rm', blReq.removed, 370, 1e-9); eq('bl 400to30 eff', blReq.eff, 92.5, 1e-9);
  var blReq2=c.bodLoad(1000,350,20);
  eq('bl 350to20 rm', blReq2.removed, 330, 1e-9); eq('bl 350to20 eff', blReq2.eff, 94.28571428571428, 1e-9);
  var bl600=c.bodLoad(1000,600,20);
  eq('bl 600to20 eff', bl600.eff, 96.66666666666667, 1e-9);
  var blInd=c.bodLoad(100,2000,50);
  eq('bl ind in', blInd.loadIn, 200, 1e-9); eq('bl ind out', blInd.loadOut, 5, 1e-9); eq('bl ind rm', blInd.removed, 195, 1e-9); eq('bl ind eff', blInd.eff, 97.5, 1e-9);
  var blLs=c.bodLoad(864,250,25);
  eq('bl Ls in', blLs.loadIn, 216, 1e-9); eq('bl Ls out', blLs.loadOut, 21.6, 1e-9); eq('bl Ls rm', blLs.removed, 194.4, 1e-9);
  var blGrow=c.bodLoad(1500,300,30);
  eq('bl grow in', blGrow.loadIn, 450, 1e-9); eq('bl grow out', blGrow.loadOut, 45, 1e-9); eq('bl grow rm', blGrow.removed, 405, 1e-9);
  var blSlip=c.bodLoad(11.574074074074074,300,30);
  eq('bl Ls-slip in', blSlip.loadIn, 3.4722222222222223, 1e-9);
  var blZero=c.bodLoad(1000,300,0);
  eq('bl zero out', blZero.loadOut, 0, 1e-9); eq('bl zero eff', blZero.eff, 100, 1e-9);
  var blEq=c.bodLoad(1000,300,300);
  eq('bl equal rm', blEq.removed, 0, 1e-9); eq('bl equal eff', blEq.eff, 0, 1e-9);
  eq('bl out>in null', c.bodLoad(1000,300,350), null, 0);
  eq('bl flow0 null', c.bodLoad(0,300,30), null, 0);
  eq('bl in0 null', c.bodLoad(1000,0,0), null, 0);
  eq('bl outNeg null', c.bodLoad(1000,300,-5), null, 0);
  var ro=c.runoffVolume(2,30,0.6,1);
  eq('ro vol', ro.volume, 360, 1e-9); eq('ro l', ro.litres, 360000, 1e-6); eq('ro i', ro.intensity, 30, 1e-9); eq('ro q', ro.peak, 0.1, 1e-9);
  var roHalf=c.runoffVolume(2,30,0.6,0.5);
  eq('ro half-dur vol', roHalf.volume, 360, 1e-9); eq('ro half-dur q', roHalf.peak, 0.2, 1e-9);
  var roBurst=c.runoffVolume(2,12,0.6,0.25);
  eq('ro burst vol', roBurst.volume, 144, 1e-9); eq('ro burst q', roBurst.peak, 0.16, 1e-9);
  eq('ro coef>1 null', c.runoffVolume(2,30,1.2,1), null, 0);
  eq('ro dur0 null', c.runoffVolume(2,30,0.6,0), null, 0);
  eq('ro rain0 null', c.runoffVolume(2,0,0.6,1), null, 0);
  var pm=c.ppmToMgm3(100,64,0);
  eq('pm mg', pm.mgm3, 285.5358, 1e-3); eq('pm vm', pm.vm, 22.414, 1e-9); eq('pm back', pm.back, 100, 1e-6);
  var pm2=c.ppmToMgm3(100,64,25);
  eq('pm mg 25C', pm2.mgm3, 261.588, 1e-2);
  // ppm article worked examples (ppm-to-mgm3-gas-concentration)
  eq('pm vm 25C', pm2.vm, 24.46543693941058, 1e-9);
  var pm20=c.ppmToMgm3(100,64,20);
  eq('pm mg 20C', pm20.mgm3, 266.05529873304584, 1e-9); eq('pm vm 20C', pm20.vm, 24.055149551528466, 1e-9);
  var pmM10=c.ppmToMgm3(100,64,-10);
  eq('pm mg -10C', pmM10.mgm3, 296.38651272503284, 1e-9);
  var pm40=c.ppmToMgm3(100,64,40);
  eq('pm mg 40C', pm40.mgm3, 249.0631033804643, 1e-9);
  var pmCO=c.ppmToMgm3(50,28,25);
  eq('pm CO 50ppm', pmCO.mgm3, 57.22358458044889, 1e-9);
  var pmH2S=c.ppmToMgm3(10,34,25);
  eq('pm H2S 10ppm', pmH2S.mgm3, 13.897156255251874, 1e-9);
  var pmNO2=c.ppmToMgm3(250,46,25);
  eq('pm NO2 250ppm 25C', pmNO2.mgm3, 470.0508733394016, 1e-9);
  var pmNO20=c.ppmToMgm3(250,46,0);
  eq('pm NO2 250ppm 0C', pmNO20.mgm3, 513.0721870259658, 1e-9);
  eq('pm 1ppm SO2', c.ppmToMgm3(1,64,25).mgm3, 2.615935295106235, 1e-9);
  eq('pm 1ppm NH3', c.ppmToMgm3(1,17,25).mgm3, 0.6948578127625937, 1e-9);
  eq('pm CO2 1pct', c.ppmToMgm3(10000,44,25).mgm3, 17984.555153855366, 1e-9);
  eq('pm SO2 0.5ppm (500ppb)', c.ppmToMgm3(0.5,64,25).mgm3, 1.3079676475531175, 1e-9);
  eq('pm alarm 500ppm CO mg', c.ppmToMgm3(500,28,25).mgm3, 572.2358458044889, 1e-9);
  eq('pm abszero null', c.ppmToMgm3(100,64,-273.15), null, 0);
  eq('pm below abszero null', c.ppmToMgm3(100,64,-300), null, 0);
  eq('pm zero ppm null', c.ppmToMgm3(0,64,25), null, 0);
  eq('pm zero mw null', c.ppmToMgm3(100,0,25), null, 0);
  eq('pm 1e6 accepted', c.ppmToMgm3(1000000,28,25).mgm3 > 0 ? 1 : 0, 1);
  eq('pm above 1e6 null', c.ppmToMgm3(1000001,28,25), null, 0);
  var f=c.farCoverage(1000,400,1600);
  eq('fa far', f.far, 1.6, 1e-9); eq('fa cov', f.coverage, 40, 1e-9); eq('fa open', f.open, 60, 1e-9); eq('fa fl', f.floors, 4, 1e-9);
  var rs=c.rampSlope(500,6000);
  eq('rs pct', rs.percent, 8.333333333, 1e-6); eq('rs ratio', rs.ratio, 12, 1e-9); eq('rs deg', rs.angle, 4.7636417, 1e-5); eq('rs pass', rs.passes, true, 0);
  var r=c.rt60(200,250,0.1);
  eq('rt t', r.rt, 1.288, 1e-9); eq('rt abs', r.absorption, 25, 1e-9);
  var p=c.paintQuantity(120,10,2,20);
  eq('pt l', p.litres, 24, 1e-9); eq('pt lw', p.litresWaste, 26.4, 1e-9); eq('pt cans', p.cans, 2, 0);
})();

// ---------- batch 9: tile, plaster, generator (2026-12-11) ----------
// Tile worked example: 5x4 m room, 60x60 cm tiles, 3 mm gap, 10 mm thick, 10% waste, 4/box.
// Module 0.603x0.603=0.363609 m2, 2.7502/m2, net 55.004, with waste 60.505 -> 61 tiles, 16 boxes.
// Adhesive 20x4=80 kg -> 4 bags of 25 kg. Grout 20 x (1-0.36/0.363609) x 0.01 x 1600 = 3.176 kg.
(function(){
  var t=c.tileQuantity(5,4,60,60,3,10,10,4);
  eq('tl area', t.area, 20, 1e-9); eq('tl module', t.module, 0.363609, 1e-9); eq('tl per m2', t.perM2, 2.7502070, 1e-6);
  eq('tl net', t.tilesNet, 55.0041391, 1e-6); eq('tl tiles', t.tiles, 61, 0); eq('tl boxes', t.boxes, 16, 0);
  eq('tl adhesive kg', t.adhesiveKg, 80, 1e-9); eq('tl adhesive bags', t.adhesiveBags, 4, 0); eq('tl grout kg', t.groutKg, 3.1764, 1e-3);
  var t0=c.tileQuantity(5,4,60,60,0,10,0,4);
  eq('tl no-gap per m2', t0.perM2, 1/0.36, 1e-9); eq('tl no-gap grout 0', t0.groutKg, 0, 1e-9);
  console.log('tile gap null:', c.tileQuantity(5,4,60,60,600,10,10,4)===null && c.tileQuantity(5,4,60,30,300,10,10,4)===null && c.tileQuantity(5,4,60,30,299,10,10,4)!==null);
  console.log('tile invalid null:', c.tileQuantity(0,4,60,60,3,10,10,4)===null && c.tileQuantity(5,4,60,60,-1,10,10,4)===null && c.tileQuantity(5,4,60,60,3,10,10,0)===null && c.tileQuantity(5,4,60,60,3,10,10,2.5)===null);
  // Plaster worked example: 50 m2, 12 mm, 1:4, no waste -> wet 0.600, dry 0.798,
  // cement 0.798/5x1440 = 229.824 kg = 4.596 bags, sand 0.6384 m3.
  var p=c.plasterQuantity(50,12,1,4,0);
  eq('pl wet', p.wetVolume, 0.6, 1e-9); eq('pl dry', p.dryVolume, 0.798, 1e-9);
  eq('pl cement kg', p.cementKg, 229.824, 1e-6); eq('pl bags', p.bags, 4.59648, 1e-6); eq('pl sand', p.sandM3, 0.6384, 1e-9);
  var pw=c.plasterQuantity(50,12,1,4,10);
  eq('pl waste wet', pw.wetVolume, 0.66, 1e-9); eq('pl waste cement', pw.cementKg, 229.824*1.1, 1e-6);
  var p3=c.plasterQuantity(10,20,1,3,0);
  eq('pl 1:3 wet', p3.wetVolume, 0.2, 1e-9); eq('pl 1:3 cement', p3.cementKg, 0.2*1.33/4*1440, 1e-6); eq('pl 1:3 sand', p3.sandM3, 0.2*1.33*3/4, 1e-9);
  console.log('plaster invalid null:', c.plasterQuantity(0,12,1,4,0)===null && c.plasterQuantity(50,0,1,4,0)===null && c.plasterQuantity(50,12,0,4,0)===null);
  // Generator worked example: 80 kW, PF 0.8, demand 80%, margin 25% -> 64 kW, 80 kVA, 100 required, 100 size, 80% loading.
  var g=c.generatorSize(80,0.8,80,25);
  eq('gn demand kw', g.demandKw, 64, 1e-9); eq('gn load kva', g.loadKva, 80, 1e-9); eq('gn need', g.needKva, 100, 1e-9);
  eq('gn size', g.size, 100, 0); eq('gn capacity kw', g.capacityKw, 80, 1e-9); eq('gn loading', g.loading, 80, 1e-9);
  eq('gn next size up', c.generatorSize(30,0.8,100,0).size, 40, 0);
  eq('gn exact size kept', c.generatorSize(40,0.8,100,0).size, 50, 0);
  eq('gn above list rounds to 100', c.generatorSize(3000,0.8,100,0).size, 3800, 0);
  console.log('generator invalid null:', c.generatorSize(0,0.8,80,25)===null && c.generatorSize(80,0,80,25)===null && c.generatorSize(80,1.2,80,25)===null && c.generatorSize(80,0.8,0,25)===null && c.generatorSize(80,0.8,101,25)===null);
})();


// Geo-area article examples (2026-12-20): Damascus box, pentagon, triangle,
// latitude effect, GPS corner-shift sensitivity, bowtie.
(function(){
  var d=c.geoPolygon([[33.5,36.3],[33.5,36.301],[33.501,36.301],[33.501,36.3]]);
  eq('ga damascus area', d.area, 10306.30, 0.01); eq('ga damascus per', d.perimeter, 407.67, 0.01);
  var p=c.geoPolygon([[33.5,36.3],[33.5,36.302],[33.5015,36.3025],[33.5025,36.301],[33.5018,36.2998]]);
  eq('ga pentagon area', p.area, 51788.78, 0.01); eq('ga pentagon per', p.perimeter, 873.09, 0.01);
  var tr=c.geoPolygon([[33.5,36.3],[33.5,36.302],[33.502,36.3]]);
  eq('ga triangle area', tr.area, 20612.47, 0.01); eq('ga triangle per', tr.perimeter, 697.06, 0.01);
  eq('ga equator box', c.geoPolygon([[0,0],[0,0.001],[0.001,0.001],[0.001,0]]).area, 12309.07, 0.01);
  eq('ga 60N box', c.geoPolygon([[60,0],[60,0.001],[60.001,0.001],[60.001,0]]).area, 6216.71, 0.01);
  eq('ga corner shift 3m', c.geoPolygon([[33.5,36.3000323],[33.5,36.301],[33.501,36.301],[33.501,36.3]]).area, 10139.85, 0.01);
  eq('ga pentagon reversed', c.geoPolygon([[33.5018,36.2998],[33.5025,36.301],[33.5015,36.3025],[33.5,36.302],[33.5,36.3]]).area, p.area, 1e-6);
  console.log('ga bowtie zero area:', Math.abs(c.geoPolygon([[33.5,36.3],[33.501,36.301],[33.5,36.301],[33.501,36.3]]).area) < 1e-6);
})();

// ---------- ramp slope article (2026-12-20) ----------
// 900/10800 = 8.333% 1:12 4.7636 deg passes; 900/6000 = 15% 1:6.6667 8.5308 deg fails.
// 300/2400 = 12.5% 1:8 7.125 deg fails; 500/5999 ratio 11.998 fails (just under 12).
(function(){
  var a=c.rampSlope(900,10800);
  eq('rs900 pct', a.percent, 8.333333333, 1e-6); eq('rs900 ratio', a.ratio, 12, 1e-9); eq('rs900 deg', a.angle, 4.7636417, 1e-5); eq('rs900 pass', a.passes, true, 0);
  var b=c.rampSlope(900,6000);
  eq('rs900/6 pct', b.percent, 15, 1e-9); eq('rs900/6 ratio', b.ratio, 6.6666667, 1e-6); eq('rs900/6 deg', b.angle, 8.5307656, 1e-5); eq('rs900/6 pass', b.passes, false, 0);
  var d=c.rampSlope(300,2400);
  eq('rs300 pct', d.percent, 12.5, 1e-9); eq('rs300 ratio', d.ratio, 8, 1e-9); eq('rs300 deg', d.angle, 7.1250163, 1e-5); eq('rs300 pass', d.passes, false, 0);
  var e=c.rampSlope(900,18000);
  eq('rs900/18 pct', e.percent, 5, 1e-9); eq('rs900/18 ratio', e.ratio, 20, 1e-9); eq('rs900/18 deg', e.angle, 2.8624052, 1e-5); eq('rs900/18 pass', e.passes, true, 0);
  var f=c.rampSlope(500,5999);
  eq('rs edge ratio', f.ratio, 11.998, 1e-9); eq('rs edge pass', f.passes, false, 0);
  console.log('ramp invalid null:', c.rampSlope(0,6000) === null && c.rampSlope(500,0) === null && c.rampSlope(-100,6000) === null && c.rampSlope(NaN,6000) === null);
})();

// ---------- RT60 article (2026-12-20) ----------
// Sabine RT = 0.161*V/(S*alpha). 200/250 sweep; classroom 153.6/185.6; hall 1440/864.
(function(){
  eq('rt 0.02', c.rt60(200,250,0.02).rt, 6.44, 1e-9);
  eq('rt 0.05', c.rt60(200,250,0.05).rt, 2.576, 1e-9);
  eq('rt 0.2', c.rt60(200,250,0.2).rt, 0.644, 1e-9);
  eq('rt 0.3', c.rt60(200,250,0.3).rt, 0.4293333333, 1e-9);
  eq('rt 0.5', c.rt60(200,250,0.5).rt, 0.2576, 1e-9);
  var cl=c.rt60(153.6,185.6,0.08);
  eq('rt class bare A', cl.absorption, 14.848, 1e-9); eq('rt class bare', cl.rt, 1.665517241, 1e-9);
  var mix=c.rt60(153.6,185.6,49.792/185.6);
  eq('rt class mixed A', mix.absorption, 49.792, 1e-9); eq('rt class mixed', mix.rt, 0.4966580977, 1e-9);
  eq('rt class 0.6 target', c.rt60(153.6,185.6,41.216/185.6).rt, 0.6, 1e-9);
  eq('rt hall 0.1', c.rt60(1440,864,0.1).rt, 2.683333333, 1e-9);
  eq('rt hall 0.25', c.rt60(1440,864,0.25).rt, 1.073333333, 1e-9);
  eq('rt hall 1.2 target', c.rt60(1440,864,193.2/864).rt, 1.2, 1e-9);
  eq('rt class 0.15', c.rt60(153.6,185.6,0.15).rt, 0.8882758621, 1e-9);
  eq('rt hall 0.15', c.rt60(1440,864,0.15).rt, 1.788888889, 1e-9);
  console.log('rt invalid null:', c.rt60(200,250,1.2) === null && c.rt60(200,250,0) === null && c.rt60(0,250,0.1) === null && c.rt60(200,0,0.1) === null && c.rt60(NaN,250,0.1) === null);
})();

// ---------- FAR article (2026-12-20) ----------
// FAR = floor/plot; coverage = footprint/plot*100; floors = floor/footprint; FAR = coverage(frac)*floors.
(function(){
  var a=c.farCoverage(1000,400,1600);
  eq('far 1.6', a.far, 1.6, 1e-9); eq('far cov 40', a.coverage, 40, 1e-9); eq('far open 60', a.open, 60, 1e-9); eq('far floors 4', a.floors, 4, 1e-9);
  eq('far identity', a.coverage/100*a.floors, a.far, 1e-9);
  var b=c.farCoverage(800,320,1280);
  eq('far 800 fail-case', b.far, 1.6, 1e-9); eq('far 800 cov', b.coverage, 40, 1e-9);
  eq('far 800 3fl', c.farCoverage(800,320,960).far, 1.2, 1e-9);
  eq('far 800 240x4 cov', c.farCoverage(800,240,960).coverage, 30, 1e-9);
  eq('far 800 480x2 cov', c.farCoverage(800,480,960).coverage, 60, 1e-9);
  eq('far 800 160x6 fl', c.farCoverage(800,160,960).floors, 6, 1e-9);
  eq('far 800 maxfoot floors', c.farCoverage(800,360,960).floors, 2.666666667, 1e-9);
  var d=c.farCoverage(300,150,450);
  eq('far 300', d.far, 1.5, 1e-9); eq('far 300 cov', d.coverage, 50, 1e-9); eq('far 300 open m2', d.open/100*300, 150, 1e-9);
  eq('far 300 +1 floor', c.farCoverage(300,150,600).far, 2, 1e-9);
  eq('far half floor', c.farCoverage(1000,400,1800).floors, 4.5, 1e-9);
  eq('far per-floor trap', c.farCoverage(1000,400,400).far, 0.4, 1e-9);
  eq('far 600', c.farCoverage(600,250,1000).far, 1.666666667, 1e-9);
  eq('far 1200', c.farCoverage(1200,300,1500).far, 1.25, 1e-9);
  console.log('far invalid null:', c.farCoverage(1000,1200,1600) === null && c.farCoverage(1000,400,300) === null && c.farCoverage(0,400,1600) === null && c.farCoverage(1000,0,1600) === null && c.farCoverage(1000,400,0) === null && c.farCoverage(NaN,400,1600) === null);
})();


// ---------- Electrical physical bounds (2026-12-26) ----------
(function(){
  // At-limit accepted, above rejected; independent checks from definitions.
  eq('tx demand100 loadKva', c.transformer(100,0.9,100,20,400,11,3).loadKva, 100/0.9, 1e-9);
  console.log('tx demand>100 null:', c.transformer(100,0.9,150,20,400,11,3) === null && c.transformer(100,0.9,100.1,20,400,11,3) === null);
  console.log('tx phase invalid null:', c.transformer(100,0.9,80,20,400,11,2) === null && c.transformer(100,0.9,80,20,400,11,1) !== null);
  console.log('mf phase invalid null:', c.motorFlc(11,400,0.85,90,2) === null && c.motorFlc(11,400,0.85,90,1) !== null);
  // Single-phase FLC must exceed three-phase by exactly sqrt(3) for same kW/V/pf/eff.
  eq('mf 1ph/3ph ratio', c.motorFlc(11,400,0.85,90,1).current / c.motorFlc(11,400,0.85,90,3).current, Math.sqrt(3), 1e-9);
  console.log('conduit fractional null:', c.conduitFill(25,10,2.5,40) === null && c.conduitFill(25,10,0,40) === null && c.conduitFill(25,10,2,40) !== null);
  eq('conduit spare whole', c.conduitFill(25,10,1,40).spare, 0, 1e-9);
  // z=100%: Isc equals full-load current kVA*1000/(sqrt3*V); above rejected.
  eq('sc z100 isc=ifl', c.shortCircuit(500,100,400,0).isc1, 500000/(Math.sqrt(3)*400), 1e-6);
  console.log('sc z>100 null:', c.shortCircuit(500,150,400,0) === null && c.shortCircuit(500,100.1,400,0) === null);
})();

// ---------- Whole-count / day bounds (2026-12-26) ----------
(function(){
  // At-limit accepted, fractional/above rejected; independent checks from definitions.
  // Zero occupants is a real empty room: total = fabric 1500 + light 1000 + equip 2000 + vent 1.2*50*10=600.
  eq('cool persons0 total', c.coolingLoad(100,1.5,10,0,1000,2000,50).total, 5100, 1e-9);
  console.log('cool fractional persons null:', c.coolingLoad(100,1.5,10,2.5,1000,2000,50) === null && c.coolingLoad(100,1.5,10,3,1000,2000,50) !== null);
  // 480 min x 3 shifts = exactly the 1440 minutes in a day; a fourth shift claims 32 h.
  eq('tk 480x3 minutes', c.taktTime(480,3,1800).minutes, 1440, 1e-9);
  eq('tk 480x3 takt', c.taktTime(480,3,1800).taktSeconds, 48, 1e-9);
  console.log('tk over-day null:', c.taktTime(480,4,1800) === null && c.taktTime(2000,1,1800) === null && c.taktTime(1440,1,1800) !== null);
  console.log('tk fractional shifts null:', c.taktTime(450,1.5,1800) === null);
  // One piece: 50 cm2 x 6 m x 7850 = 235.5 kg; fractional/zero/negative pieces rejected, not silently one.
  eq('sw one piece total', c.steelWeight(50,6,7850,1).total, 235.5, 1e-9);
  console.log('sw fractional/zero/neg pieces null:', c.steelWeight(50,6,7850,2.5) === null && c.steelWeight(50,6,7850,0) === null && c.steelWeight(50,6,7850,-3) === null);
  // One coat: 120 m2 / 10 m2/L = 12 L; fractional coats rejected.
  eq('pt one coat litres', c.paintQuantity(120,10,1,20).litres, 12, 1e-9);
  console.log('pt fractional coats null:', c.paintQuantity(120,10,2.5,20) === null && c.paintQuantity(120,10,0,20) === null && c.paintQuantity(120,10,2,20) !== null);
})();

// ---------- Fit bounds (2026-12-27) ----------
(function(){
  // Roughness just under the diameter is extreme but computable; at/above it the bore is blocked.
  console.log('pipe eps>=D null:', c.pipeDrop(50,10,5,50,1000,1) === null && c.pipeDrop(50,10,5,100,1000,1) === null && c.pipeDrop(50,10,5,49.9,1000,1) !== null);
  eq('pipe relRough', c.pipeDrop(50,10,5,0.05,1000,1).relRough, 0.001, 1e-12);
  // Conduit 20 has inner diameter 16.1 mm: a 16.1 mm cable cannot enter; 16 mm can (fill = (16/16.1)^2).
  console.log('conduit cond>=id null:', c.conduitFill(20,16.1,1,40) === null && c.conduitFill(20,20,1,40) === null && c.conduitFill(20,16,1,40) !== null);
  eq('conduit 16/16.1 fill', c.conduitFill(20,16,1,100).fill, Math.pow(16/16.1,2)*100, 1e-9);
  // Allowed drop 100% is the at-limit case (load voltage zero); above it a negative load voltage would pass.
  console.log('minSection max>100 null:', c.minSection('1','cu',100,500,230,0.9,150) === null && c.minSection('1','cu',100,500,230,0.9,100.1) === null && c.minSection('1','cu',100,500,230,0.9,100) !== null);
})();

// ---------- Impossible-output bounds (2026-12-27) ----------
(function(){
  // Zone 36 central meridian is 33E: lon 123 is exactly 90 deg away (singularity, was Infinity/NaN),
  // lon -60 is 93 deg away and folds back to a plausible-looking but wrong easting. Just inside 90 stays finite.
  console.log('toUTM lam>=90 null:', c.toUTM(0,123,36) === null && c.toUTM(0,-57,36) === null && c.toUTM(36,-60,36) === null && isFinite(c.toUTM(36,122.9,36).easting));
  // Damascus in its own zone 37 (central meridian 39E) still converts and round-trips.
  var u = c.toUTM(33.5138, 36.2765), back = c.fromUTM(u.zone, u.hemisphere, u.easting, u.northing);
  console.log('utm damascus roundtrip:', u.zone === 37 && Math.abs(back.lat - 33.5138) < 1e-8 && Math.abs(back.lon - 36.2765) < 1e-8);
  // Zone 60 (central meridian 177E) at easting 1000000 on the equator gave lon 181.5; 500000 is the meridian itself.
  console.log('fromUTM lon>180 null:', c.fromUTM(60,'N',1000000,0) === null && c.fromUTM(36,'N',500000,20000000) === null);
  eq('fromUTM meridian lon', c.fromUTM(60,'N',500000,0).lon, 177, 1e-12);
  // Contraction strain -100% (alpha 10 um/m/C x -100000 C) is zero length; just above it a hair remains.
  console.log('thermal contract>=length null:', c.thermalExpansion(10,-100000,10) === null && c.thermalExpansion(10,-100001,10) === null && c.thermalExpansion(10,-99999,10) !== null);
  eq('thermal near-zero length', c.thermalExpansion(10,-99999,10).newLength, 0.0001, 1e-12);
  eq('thermal normal change', c.thermalExpansion(20,40,12).changeMm, 9.6, 1e-12);
  // Column 0.30x0.50, cover 0.04: inner width 0.22 m, so a 220 mm bar leaves no loop; 219 mm fits.
  console.log('stirrup dia>=core null:', c.stirrups(3,0.15,0.3,0.5,0.04,220,1,5) === null && c.stirrups(3,0.15,0.3,0.5,0.04,500,1,5) === null && c.stirrups(3,0.15,0.3,0.5,0.04,219,1,5) !== null && c.stirrups(3,0.15,0.3,0.5,0.04,8,1,5).count === 21);
})();

console.log(fail ? 'SOME FAILED' : 'ALL PASSED');
