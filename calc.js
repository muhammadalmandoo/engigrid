(function (root) {
  'use strict';
  var PI = Math.PI, MAXV = 1e9;

  // ---------- Input parsing and validation ----------
  // Accepts Western and Arabic-Indic digits, "." or "," or Arabic "٫" as the decimal mark.
  // Rejects empty text, trailing junk like "5abc", and anything that is not a finite number.
  function num(v) {
    if (typeof v === 'number') return v;
    var s = String(v === undefined || v === null ? '' : v).trim();
    if (s === '') return NaN;
    s = s.replace(/[\u0660-\u0669]/g, function (c) { return c.charCodeAt(0) - 0x660; })
         .replace(/[\u06F0-\u06F9]/g, function (c) { return c.charCodeAt(0) - 0x6F0; })
         .replace(/\u066B/g, '.').replace(/\u066C/g, '').replace(/\u2212/g, '-').replace(/\s+/g, '');
    var commas = (s.match(/,/g) || []).length;
    if (commas > 1) return NaN;
    if (commas === 1) { if (s.indexOf('.') !== -1) return NaN; s = s.replace(',', '.'); }
    if (!/^[+-]?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?$/i.test(s)) return NaN;
    return parseFloat(s);
  }
  // rules: {min, minExcl, max, integer, signed}. Returns null if OK, else an error code:
  // empty, nan, neg, zero, int, big, range
  function check(raw, rules) {
    rules = rules || {};
    var s = String(raw === undefined || raw === null ? '' : raw).trim();
    if (s === '') return 'empty';
    var v = num(raw);
    if (!isFinite(v)) return 'nan';
    if (Math.abs(v) > MAXV) return 'big';
    if (rules.integer && Math.floor(v) !== v) return 'int';
    if (rules.minExcl !== undefined && v <= rules.minExcl) return rules.minExcl === 0 ? 'zero' : 'range';
    if (rules.min !== undefined && v < rules.min) return rules.min === 0 ? 'neg' : 'range';
    if (rules.max !== undefined && v > rules.max) return 'range';
    return null;
  }
  function bad(a) { for (var i = 0; i < a.length; i++) if (typeof a[i] !== 'number' || !isFinite(a[i])) return true; return false; }

  // ---------- Asphalt ----------
  // length m, width m, thickness cm (compacted), density t/m3, waste %
  function asphalt(L, W, Tcm, density, wastePct) {
    if (bad([L, W, Tcm, density, wastePct]) || L <= 0 || W <= 0 || Tcm <= 0 || density <= 0 || wastePct < 0) return null;
    var area = L * W, vol = area * (Tcm / 100), volW = vol * (1 + wastePct / 100);
    return { area: area, volume: vol, volumeWithWaste: volW, tonnes: vol * density, tonnesWithWaste: volW * density };
  }
  // Soft warnings (not errors): values that are legal but unusual
  function asphaltWarnings(Tcm, density, wastePct) {
    var w = [];
    if (Tcm > 30) w.push('w_thick');
    if (density < 1.8 || density > 2.8) w.push('w_density');
    if (wastePct > 25) w.push('w_waste');
    return w;
  }

  // ---------- Concrete ----------
  function concrete(type, d, count, wastePct) {
    if (bad([count, wastePct]) || count < 1 || Math.floor(count) !== count || wastePct < 0) return null;
    var v;
    if (type === 'box') {
      if (bad([d.a, d.b, d.c]) || d.a <= 0 || d.b <= 0 || d.c <= 0) return null;
      v = d.a * d.b * d.c;
    } else if (type === 'round') {
      if (bad([d.dia, d.h]) || d.dia <= 0 || d.h <= 0) return null;
      v = PI * d.dia * d.dia / 4 * d.h;
    } else return null;
    var total = v * count;
    return { single: v, total: total, totalWithWaste: total * (1 + wastePct / 100) };
  }
  function concreteWarnings(wastePct) { return wastePct > 15 ? ['w_waste'] : []; }

  // ---------- Angles ----------
  // Units: deg (decimal degrees), gon (grads, 400 per circle), dms (degrees, minutes, seconds), rad
  var FULL = { deg: 360, gon: 400, rad: 2 * PI };
  function toDeg(v, unit) {
    if (unit === 'deg') return v;
    if (unit === 'gon') return v * 0.9;
    if (unit === 'rad') return v * 180 / PI;
    return NaN;
  }
  function fromDeg(deg, unit) {
    if (unit === 'deg') return deg;
    if (unit === 'gon') return deg / 0.9;
    if (unit === 'rad') return deg * PI / 180;
    return NaN;
  }
  // Parse "36 52 11.6", "36°52'11.6\"", "36:52:11.6", "-12 30 0" into decimal degrees. Returns null if invalid.
  function parseDMS(text) {
    var s = String(text === undefined || text === null ? '' : text).trim();
    if (s === '') return null;
    var neg = false;
    if (s.charAt(0) === '-' || s.charAt(0) === '\u2212') { neg = true; s = s.slice(1); }
    else if (s.charAt(0) === '+') s = s.slice(1);
    var parts = s.split(/[^0-9.,\u0660-\u0669]+/).filter(function (x) { return x !== ''; });
    if (parts.length < 1 || parts.length > 3) return null;
    var v = parts.map(num);
    for (var i = 0; i < v.length; i++) if (!isFinite(v[i]) || v[i] < 0) return null;
    var d = v[0], m = v.length > 1 ? v[1] : 0, sec = v.length > 2 ? v[2] : 0;
    if (v.length > 1 && Math.floor(d) !== d) return null;      // fractional degrees only without minutes
    if (v.length > 2 && Math.floor(m) !== m) return null;      // fractional minutes only without seconds
    if (m >= 60 || sec >= 60) return null;
    var deg = d + m / 60 + sec / 3600;
    return neg ? -deg : deg;
  }
  function toDMS(deg) {
    var sign = deg < 0 ? -1 : 1, a = Math.abs(deg);
    var d = Math.floor(a), m = Math.floor((a - d) * 60), s = ((a - d) * 60 - m) * 60;
    s = Math.round(s * 1000) / 1000;
    if (s >= 60) { s = 0; m++; }
    if (m >= 60) { m = 0; d++; }
    return { sign: sign, d: d, m: m, s: s };
  }
  function fmtDMS(deg, decimals) {
    var t = toDMS(deg), dp = decimals === undefined ? 2 : decimals;
    var s = t.s.toFixed(dp);
    if (parseFloat(s) >= 60) { s = (0).toFixed(dp); t.m++; if (t.m >= 60) { t.m = 0; t.d++; } }
    return (t.sign < 0 ? '-' : '') + t.d + '\u00B0 ' + t.m + '\u2032 ' + s + '\u2033';
  }
  function normAz(deg) { var a = deg % 360; if (a < 0) a += 360; if (Math.abs(a - 360) < 1e-12) a = 0; return a; }
  // Azimuth value (any unit) -> degrees 0..360, or null if outside [0, full circle]
  function azToDeg(text, unit) {
    var deg = unit === 'dms' ? parseDMS(text) : toDeg(num(text), unit);
    if (deg === null || !isFinite(deg)) return null;
    if (deg < 0 || deg > 360 + 1e-9) return null;
    return normAz(deg);
  }
  function angleAll(deg) { return { deg: deg, gon: fromDeg(deg, 'gon'), rad: fromDeg(deg, 'rad'), dms: fmtDMS(deg, 2) }; }
  // Quadrant bearing from azimuth: N 36.87 E style. Returns {ns, deg, ew}
  function bearing(az) {
    az = normAz(az);
    if (az === 0) return { ns: 'N', deg: 0, ew: '' };
    if (az === 90) return { ns: '', deg: 90, ew: 'E' };
    if (az === 180) return { ns: 'S', deg: 0, ew: '' };
    if (az === 270) return { ns: '', deg: 90, ew: 'W' };
    if (az < 90) return { ns: 'N', deg: az, ew: 'E' };
    if (az < 180) return { ns: 'S', deg: 180 - az, ew: 'E' };
    if (az < 270) return { ns: 'S', deg: az - 180, ew: 'W' };
    return { ns: 'N', deg: 360 - az, ew: 'W' };
  }

  // ---------- Survey ----------
  // Easting/Northing. Azimuth is measured clockwise from grid North, 0..360 degrees.
  function line(e1, n1, e2, n2) {
    if (bad([e1, n1, e2, n2])) return null;
    var dE = e2 - e1, dN = n2 - n1, dist = Math.sqrt(dE * dE + dN * dN);
    if (dist === 0) return { dE: 0, dN: 0, distance: 0, azimuth: null, backAzimuth: null };
    var az = normAz(Math.atan2(dE, dN) * 180 / PI);
    return { dE: dE, dN: dN, distance: dist, azimuth: az, backAzimuth: normAz(az + 180) };
  }
  // Forward (direct) problem: from point 1, azimuth (deg) and horizontal distance -> point 2
  function forward(e1, n1, azDeg, dist) {
    if (bad([e1, n1, azDeg, dist]) || dist < 0) return null;
    var r = azDeg * PI / 180;
    return { e: e1 + dist * Math.sin(r), n: n1 + dist * Math.cos(r), dE: dist * Math.sin(r), dN: dist * Math.cos(r) };
  }
  function polygon(pts) {
    if (!pts || pts.length < 3) return null;
    for (var i = 0; i < pts.length; i++) if (bad(pts[i])) return null;
    var s = 0, p = 0;
    for (var j = 0; j < pts.length; j++) {
      var a = pts[j], b = pts[(j + 1) % pts.length];
      s += a[0] * b[1] - b[0] * a[1];
      p += Math.sqrt(Math.pow(b[0] - a[0], 2) + Math.pow(b[1] - a[1], 2));
    }
    return { area: Math.abs(s) / 2, perimeter: p };
  }
  // Parse polygon lines "E,N" / "E N" / "E;N" / tab. Decimal mark must be "." here.
  // Returns {pts, error:null|{code,line}, notes:[codes]}. Drops a repeated closing point.
  function parsePointsEx(text) {
    var out = [], notes = [], lines = String(text).split(/\r?\n/);
    for (var i = 0; i < lines.length; i++) {
      var t = lines[i].trim(); if (!t) continue;
      var parts = t.split(/[\s,;]+/).filter(function (x) { return x !== ''; });
      if (parts.length !== 2) return { pts: null, error: { code: 'cols', line: i + 1 }, notes: [] };
      var e = num(parts[0]), n = num(parts[1]);
      if (!isFinite(e) || !isFinite(n)) return { pts: null, error: { code: 'nan', line: i + 1 }, notes: [] };
      out.push([e, n]);
    }
    if (out.length > 1) {
      var f = out[0], l = out[out.length - 1];
      if (f[0] === l[0] && f[1] === l[1]) { out.pop(); notes.push('p_closed'); }
    }
    for (var k = 0; k < out.length; k++) {
      var nx = out[(k + 1) % out.length];
      if (out.length > 1 && out[k][0] === nx[0] && out[k][1] === nx[1]) { notes.push('p_dup'); break; }
    }
    return { pts: out, error: null, notes: notes };
  }
  function parsePoints(text) { var r = parsePointsEx(text); return r.error ? null : r.pts; }
  // Do any two non-adjacent edges cross? (proper intersection test)
  function selfIntersects(pts) {
    var n = pts.length;
    function orient(a, b, c) { var v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); return v > 0 ? 1 : v < 0 ? -1 : 0; }
    for (var i = 0; i < n; i++) {
      var a = pts[i], b = pts[(i + 1) % n];
      for (var j = i + 1; j < n; j++) {
        if (j === i || (j + 1) % n === i || (i + 1) % n === j) continue;
        var c = pts[j], d = pts[(j + 1) % n];
        if (orient(a, b, c) * orient(a, b, d) < 0 && orient(c, d, a) * orient(c, d, b) < 0) return true;
      }
    }
    return false;
  }

  // Is the polygon a valid simple polygon? Returns null if OK, else a code:
  // dupv (same vertex used twice, not next to each other), cross (two edges cross),
  // touch (a vertex lies on a non-adjacent edge, or edges overlap), zero (area is negligible, points almost on one line)
  function polygonIssue(all) {
    var pts = all.filter(function (p, k) { var q = all[(k + all.length - 1) % all.length]; return !(p[0] === q[0] && p[1] === q[1]); });  // ignore a point repeated right after itself
    var n = pts.length, i, j;
    if (n < 3) return 'zero';
    for (i = 0; i < n; i++) for (j = i + 1; j < n; j++) if (pts[i][0] === pts[j][0] && pts[i][1] === pts[j][1]) return 'dupv';
    var minE = Infinity, maxE = -Infinity, minN = Infinity, maxN = -Infinity;
    pts.forEach(function (p) { minE = Math.min(minE, p[0]); maxE = Math.max(maxE, p[0]); minN = Math.min(minN, p[1]); maxN = Math.max(maxN, p[1]); });
    var ext = Math.max(maxE - minE, maxN - minN);
    var r = polygon(pts);
    var zero = !r || ext === 0 || r.area <= 1e-9 * ext * ext;
    function orient(a, b, c) {
      var v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
      var tol = 1e-12 * ext * ext;
      return v > tol ? 1 : v < -tol ? -1 : 0;
    }
    function onSeg(a, b, p) { return Math.min(a[0], b[0]) <= p[0] && p[0] <= Math.max(a[0], b[0]) && Math.min(a[1], b[1]) <= p[1] && p[1] <= Math.max(a[1], b[1]); }
    var touch = false;
    for (i = 0; i < n; i++) {
      var a = pts[i], b = pts[(i + 1) % n];
      for (j = i + 1; j < n; j++) {
        if ((j + 1) % n === i || (i + 1) % n === j) continue;
        var c = pts[j], d = pts[(j + 1) % n];
        var o1 = orient(a, b, c), o2 = orient(a, b, d), o3 = orient(c, d, a), o4 = orient(c, d, b);
        if (o1 * o2 < 0 && o3 * o4 < 0) return 'cross';
        if ((o1 === 0 && onSeg(a, b, c)) || (o2 === 0 && onSeg(a, b, d)) || (o3 === 0 && onSeg(c, d, a)) || (o4 === 0 && onSeg(c, d, b))) touch = true;
      }
    }
    if (zero) return 'zero';
    return touch ? 'touch' : null;
  }

  // ---------- Units ----------
  // Factor to base unit (m, m2, m3, kg, degree). Exact definitions.
  var UNITS = {
    length: { mm: 0.001, cm: 0.01, m: 1, km: 1000, in: 0.0254, ft: 0.3048, yd: 0.9144, mi: 1609.344 },
    area: { 'cm²': 0.0001, 'm²': 1, ha: 10000, 'km²': 1e6, 'in²': 0.00064516, 'ft²': 0.09290304, 'yd²': 0.83612736, acre: 4046.8564224 },
    volume: { 'cm³': 1e-6, L: 0.001, 'm³': 1, 'in³': 1.6387064e-5, 'ft³': 0.028316846592, 'yd³': 0.764554857984, 'gal (US)': 0.003785411784 },
    mass: { g: 0.001, kg: 1, t: 1000, lb: 0.45359237, 'ton (US)': 907.18474 },
    angle: { 'deg': 1, 'gon': 0.9, 'rad': 180 / PI, 'arcmin': 1 / 60, 'arcsec': 1 / 3600, 'turn': 360 }
  };
  function convert(cat, v, from, to) {
    var t = UNITS[cat]; if (!t || typeof v !== 'number' || !isFinite(v) || !(from in t) || !(to in t)) return null;
    return v * t[from] / t[to];
  }

  var api = {
    num: num, check: check, asphalt: asphalt, asphaltWarnings: asphaltWarnings, concrete: concrete, concreteWarnings: concreteWarnings,
    toDeg: toDeg, fromDeg: fromDeg, parseDMS: parseDMS, toDMS: toDMS, fmtDMS: fmtDMS, normAz: normAz, azToDeg: azToDeg, angleAll: angleAll, bearing: bearing,
    line: line, forward: forward, polygon: polygon, parsePoints: parsePoints, parsePointsEx: parsePointsEx, selfIntersects: selfIntersects, polygonIssue: polygonIssue,
    convert: convert, UNITS: UNITS
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.EK = api;
})(typeof window !== 'undefined' ? window : this);
