const c = require('./calc.js'); let fail = 0;
function eq(name, got, exp, tol) { tol = tol || 1e-9; const ok = Math.abs(got - exp) <= tol * Math.max(1, Math.abs(exp)); if (!ok) fail++; console.log((ok ? 'PASS ' : 'FAIL ') + name + ' got=' + got + ' exp=' + exp); }
// Asphalt: 1000 m x 7 m x 5 cm = 350 m3 ; x2.4 = 840 t (hand calc)
let a = c.asphalt(1000, 7, 5, 2.4, 0); eq('asphalt vol', a.volume, 350); eq('asphalt t', a.tonnes, 840); eq('asphalt area', a.area, 7000);
a = c.asphalt(100, 3.5, 4, 2.35, 10); eq('asphalt waste vol', a.volumeWithWaste, 14 * 1.1); eq('asphalt waste t', a.tonnesWithWaste, 14 * 1.1 * 2.35);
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
console.log(fail ? 'FAILURES: ' + fail : 'ALL PASSED'); process.exit(fail ? 1 : 0);
