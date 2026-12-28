(function (root) {
  'use strict';
  var PI = Math.PI, MAXV = 1e9;

  // ---------- Input parsing and validation ----------
  // Accepts Western and Arabic-Indic digits, "." or "," or Arabic "٫" as the decimal mark.
  // Rejects empty text, trailing junk like "5abc", and anything that is not a finite number.
  // One place that turns Arabic-Indic and Persian digits and the Arabic decimal mark into plain ASCII.
  // Every parser (numbers, DMS, point lists) goes through this, so a value is accepted or rejected the same way everywhere.
  function normDigits(v) {
    return String(v === undefined || v === null ? '' : v)
      .replace(/[\u0660-\u0669]/g, function (c) { return String(c.charCodeAt(0) - 0x660); })
      .replace(/[\u06F0-\u06F9]/g, function (c) { return String(c.charCodeAt(0) - 0x6F0); })
      .replace(/\u066B/g, '.').replace(/\u2212/g, '-');
  }
  function num(v) {
    if (typeof v === 'number') return v;
    var s = String(v === undefined || v === null ? '' : v).trim();
    if (s === '') return NaN;
    s = normDigits(s).replace(/\u066C/g, '').replace(/\s+/g, '');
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
    var s = normDigits(text).trim();
    if (s === '') return null;
    var neg = false;
    if (s.charAt(0) === '-' || s.charAt(0) === '\u2212') { neg = true; s = s.slice(1); }
    else if (s.charAt(0) === '+') s = s.slice(1);
    var parts = s.split(/[^0-9.,]+/).filter(function (x) { return x !== ''; });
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
    var area = Math.abs(s) / 2;
    // A shape whose area is a hair of its perimeter squared is a line in practice (float noise), not a real polygon.
    return { area: area, perimeter: p, degenerate: !(area > 1e-10 * p * p) };
  }
  // Two points count as the same point when they differ by less than a billionth of the coordinate size.
  function same(a, b) {
    var t = 1e-9 * Math.max(1, Math.abs(a[0]), Math.abs(a[1]), Math.abs(b[0]), Math.abs(b[1]));
    return Math.abs(a[0] - b[0]) <= t && Math.abs(a[1] - b[1]) <= t;
  }
  // Parse polygon lines "E,N" / "E N" / "E;N" / tab. Decimal mark must be "." here.
  // Returns {pts, error:null|{code,line}, notes:[codes]}. Drops a repeated closing point.
  function parsePointsEx(text) {
    var out = [], notes = [], lines = String(text).split(/\r?\n/);
    for (var i = 0; i < lines.length; i++) {
      var t = lines[i].trim(); if (!t) continue;
      var parts = t.split(/[\s,;\u060C\u061B]+/).filter(function (x) { return x !== ''; });
      if (parts.length !== 2) return { pts: null, error: { code: 'cols', line: i + 1 }, notes: [] };
      var e = num(parts[0]), n = num(parts[1]);
      if (!isFinite(e) || !isFinite(n)) return { pts: null, error: { code: 'nan', line: i + 1 }, notes: [] };
      out.push([e, n]);
    }
    if (out.length > 1) {
      var f = out[0], l = out[out.length - 1];
      if (same(f, l)) { out.pop(); notes.push('p_closed'); }
    }
    for (var k = 0; k < out.length; k++) {
      var nx = out[(k + 1) % out.length];
      if (out.length > 1 && same(out[k], nx)) { notes.push('p_dup'); break; }
    }
    return { pts: out, error: null, notes: notes };
  }
  function parsePoints(text) { var r = parsePointsEx(text); return r.error ? null : r.pts; }
  // Is the polygon invalid as a simple shape? True if any two non-adjacent edges cross, touch or overlap,
  // or two adjacent edges fold back on each other along one line. Also catches repeated non-consecutive points.
  function selfIntersects(pts) {
    var n = pts.length;
    if (n < 3) return false;
    // Work relative to the first point and scale the tolerance to the size of the shape, so UTM-sized
    // coordinates (millions) and small local ones are judged the same way.
    var ox = pts[0][0], oy = pts[0][1], q = [], mx = 0, big = 0;
    for (var z = 0; z < n; z++) {
      q.push([pts[z][0] - ox, pts[z][1] - oy]);
      mx = Math.max(mx, Math.abs(q[z][0]), Math.abs(q[z][1]));
      big = Math.max(big, Math.abs(pts[z][0]), Math.abs(pts[z][1]));
    }
    if (mx === 0) return false;
    pts = q;
    // Distance tolerance: a billionth of the shape size plus a few steps of the number format at the original
    // coordinate size (UTM values near 4,000,000 cannot be told apart below about 5e-10).
    var dtol = 1e-9 * mx + 8 * 2.3e-16 * big;
    function cross(a, b, c) { return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); }
    function side(a, b, c) {                // which side of line a-b the point c is on; 0 when within dtol of the line
      var L = Math.sqrt((b[0] - a[0]) * (b[0] - a[0]) + (b[1] - a[1]) * (b[1] - a[1]));
      if (L === 0) return 0;
      var v = cross(a, b, c) / L;
      return v > dtol ? 1 : v < -dtol ? -1 : 0;
    }
    function onSeg(a, b, p) { return Math.min(a[0], b[0]) - dtol <= p[0] && p[0] <= Math.max(a[0], b[0]) + dtol && Math.min(a[1], b[1]) - dtol <= p[1] && p[1] <= Math.max(a[1], b[1]) + dtol; }
    function meet(a, b, c, d) {
      var o1 = side(a, b, c), o2 = side(a, b, d), o3 = side(c, d, a), o4 = side(c, d, b);
      if (o1 * o2 < 0 && o3 * o4 < 0) return true;
      return (o1 === 0 && onSeg(a, b, c)) || (o2 === 0 && onSeg(a, b, d)) || (o3 === 0 && onSeg(c, d, a)) || (o4 === 0 && onSeg(c, d, b));
    }
    for (var i = 0; i < n; i++) {
      var a = pts[i], b = pts[(i + 1) % n];
      for (var j = i + 1; j < n; j++) {
        var c = pts[j], d = pts[(j + 1) % n];
        if ((i + 1) % n === j) {            // adjacent edges share b === c: bad only if they fold back along a line
          if (side(a, b, d) === 0 && ((b[0] - a[0]) * (d[0] - c[0]) + (b[1] - a[1]) * (d[1] - c[1])) < 0) return true;
          continue;
        }
        if ((j + 1) % n === i) {            // adjacent through the wrap-around
          if (side(c, d, b) === 0 && ((d[0] - c[0]) * (b[0] - a[0]) + (d[1] - c[1]) * (b[1] - a[1])) < 0) return true;
          continue;
        }
        if (meet(a, b, c, d)) return true;
      }
    }
    return false;
  }

  // ---------- Leveling ----------
  // Readings: array of {t:'BS'|'IS'|'FS', v:meters}. Order: BS (IS)* FS, then repeat BS (IS)* FS (change point).
  function parseLevels(text) {
    var rows = [], lines = String(text === undefined || text === null ? '' : text).split(/\r?\n/), prev = null;
    for (var i = 0; i < lines.length; i++) {
      var s = lines[i].trim(); if (!s) continue;
      var mm = /^([A-Za-z]{2})\s*[,;:]\s*(\S.*)$/.exec(s), parts = mm ? [mm[1], mm[2]] : s.split(/\s+/);
      if (parts.length !== 2) return { rows: null, error: { code: 'cols', line: i + 1 } };
      var t = parts[0].toUpperCase();
      if (t !== 'BS' && t !== 'IS' && t !== 'FS') return { rows: null, error: { code: 'type', line: i + 1 } };
      var v = num(parts[1]);
      if (!isFinite(v) || v < 0 || v > 100) return { rows: null, error: { code: 'val', line: i + 1 } };
      if (prev === null) { if (t !== 'BS') return { rows: null, error: { code: 'first', line: i + 1 } }; }
      else if ((prev === 'FS' && t !== 'BS') || (prev !== 'FS' && t === 'BS')) return { rows: null, error: { code: 'order', line: i + 1 } };
      prev = t; rows.push({ t: t, v: v });
    }
    if (rows.length < 2) return { rows: null, error: { code: 'few', line: 0 } };
    if (prev !== 'FS') return { rows: null, error: { code: 'last', line: 0 } };
    return { rows: rows, error: null };
  }
  // Reduces levels both ways (HI and rise/fall) and checks they agree.
  function levels(rows, startRL) {
    if (!rows || rows.length < 2 || typeof startRL !== 'number' || !isFinite(startRL)) return null;
    var out = [], hi = 0, lastRL = startRL, sBS = 0, sFS = 0, ok = true, prevV = null, prevRF = null;
    for (var i = 0; i < rows.length; i++) {
      var r = rows[i], rl, rf, rise = null, fall = null, cp = false;
      if (r.t === 'BS') {
        rl = i === 0 ? startRL : lastRL; cp = i !== 0; hi = rl + r.v; rf = rl; sBS += r.v; prevV = r.v; prevRF = rf;
      } else {
        rl = hi - r.v;
        var d = prevV - r.v; rf = prevRF + d; if (d > 0) rise = d; else fall = -d;
        prevV = r.v; prevRF = rf; if (r.t === 'FS') sFS += r.v;
        if (Math.abs(rl - rf) > 1e-9 * Math.max(1, Math.abs(rl))) ok = false;
      }
      out.push({ t: r.t, v: r.v, rl: rl, hi: r.t === 'BS' ? hi : null, rise: rise, fall: fall, cp: cp });
      if (r.t !== 'BS') lastRL = rl; else if (i !== 0) lastRL = rl;
    }
    var end = out[out.length - 1].rl, diff = sBS - sFS, net = end - startRL;
    if (Math.abs(diff - net) > 1e-9 * Math.max(1, Math.abs(diff))) ok = false;
    return { rows: out, sumBS: sBS, sumFS: sFS, diff: diff, net: net, endRL: end, ok: ok };
  }

  // Spread a misclosure m (computed end RL - known closing RL) equally over the instrument setups.
  // Returns one correction per row (add it to the RL). A change point keeps the correction of the foresight that made it.
  function adjustLevels(rows, m) {
    if (!rows || rows.length < 2 || typeof m !== 'number' || !isFinite(m)) return null;
    var n = 0, i; for (i = 0; i < rows.length; i++) if (rows[i].t === 'BS') n++;
    if (n < 1) return null;
    var out = [], setup = 0, prev = 0;
    for (i = 0; i < rows.length; i++) {
      var r = rows[i], corr;
      if (r.t === 'BS') { if (i === 0) { corr = 0; } else { corr = prev; } setup++; }
      else corr = -m * setup / n;
      out.push(corr); prev = corr;
    }
    return out;
  }

  // ---------- Rebar weight ----------
  var STEEL_DENSITY = 7850; // kg/m3
  function rebar(dMm, len, count, wastePct) {
    if (bad([dMm, len, count, wastePct]) || dMm <= 0 || len <= 0 || count < 1 || Math.floor(count) !== count || wastePct < 0) return null;
    var areaMm2 = PI * dMm * dMm / 4, kgm = areaMm2 * 1e-6 * STEEL_DENSITY, totalLen = len * count, w = kgm * totalLen;
    return { area: areaMm2, kgPerM: kgm, totalLength: totalLen, weight: w, weightWithWaste: w * (1 + wastePct / 100), tonnesWithWaste: w * (1 + wastePct / 100) / 1000, lengthWithWaste: totalLen * (1 + wastePct / 100) };
  }

  // ---------- Slope ----------
  // run = horizontal distance (> 0), rise = vertical change (+ up, - down)
  function slope(run, rise) {
    if (bad([run, rise]) || run <= 0) return null;
    return { percent: rise / run * 100, angleDeg: Math.atan(rise / run) * 180 / PI, ratio: rise === 0 ? null : run / Math.abs(rise), rise: rise, slopedLength: Math.sqrt(run * run + rise * rise) };
  }

  // ---------- Earthwork (average end area) ----------
  // Lines: "station cutArea fillArea" (m, m2, m2), stations strictly increasing
  function parseSections(text) {
    var rows = [], lines = String(text === undefined || text === null ? '' : text).split(/\r?\n/);
    for (var i = 0; i < lines.length; i++) {
      var s = lines[i].trim(); if (!s) continue;
      var parts = s.split(/[\s;]+/).filter(function (x) { return x !== ''; });
      if (parts.length !== 3) return { rows: null, error: { code: 'cols', line: i + 1 } };
      var a = num(parts[0]), b = num(parts[1]), d = num(parts[2]);
      if (!isFinite(a) || !isFinite(b) || !isFinite(d)) return { rows: null, error: { code: 'nan', line: i + 1 } };
      if (b < 0 || d < 0) return { rows: null, error: { code: 'neg', line: i + 1 } };
      if (rows.length && a <= rows[rows.length - 1].x) return { rows: null, error: { code: 'order', line: i + 1 } };
      rows.push({ x: a, cut: b, fill: d });
    }
    if (rows.length < 2) return { rows: null, error: { code: 'few', line: 0 } };
    return { rows: rows, error: null };
  }
  function earthwork(rows) {
    if (!rows || rows.length < 2) return null;
    var cut = 0, fill = 0;
    for (var i = 0; i + 1 < rows.length; i++) {
      var d = rows[i + 1].x - rows[i].x;
      cut += (rows[i].cut + rows[i + 1].cut) / 2 * d; fill += (rows[i].fill + rows[i + 1].fill) / 2 * d;
    }
    return { cut: cut, fill: fill, net: cut - fill, length: rows[rows.length - 1].x - rows[0].x, sections: rows.length };
  }

  // ---------- Coordinates: WGS84 latitude/longitude <-> UTM (Kruger series, order 6) ----------
  var WA = 6378137, WF = 1 / 298.257223563, K0 = 0.9996;
  var N3 = WF / (2 - WF), N2 = N3 * N3, N4 = N2 * N2, N5 = N4 * N3, N6 = N4 * N2, N3c = N2 * N3;
  var AA = WA / (1 + N3) * (1 + N2 / 4 + N4 / 64 + N6 / 256);
  var ALPHA = [
    N3 / 2 - 2 * N2 / 3 + 5 * N3c / 16 + 41 * N4 / 180 - 127 * N5 / 288 + 7891 * N6 / 37800,
    13 * N2 / 48 - 3 * N3c / 5 + 557 * N4 / 1440 + 281 * N5 / 630 - 1983433 * N6 / 1935360,
    61 * N3c / 240 - 103 * N4 / 140 + 15061 * N5 / 26880 + 167603 * N6 / 181440,
    49561 * N4 / 161280 - 179 * N5 / 168 + 6601661 * N6 / 7257600,
    34729 * N5 / 80640 - 3418889 * N6 / 1995840,
    212378941 * N6 / 319334400];
  var BETA = [
    N3 / 2 - 2 * N2 / 3 + 37 * N3c / 96 - N4 / 360 - 81 * N5 / 512 + 96199 * N6 / 604800,
    N2 / 48 + N3c / 15 - 437 * N4 / 1440 + 46 * N5 / 105 - 1118711 * N6 / 3870720,
    17 * N3c / 480 - 37 * N4 / 840 - 209 * N5 / 4480 + 5569 * N6 / 90720,
    4397 * N4 / 161280 - 11 * N5 / 504 - 830251 * N6 / 7257600,
    4583 * N5 / 161280 - 108847 * N6 / 3991680,
    20648693 * N6 / 638668800];
  var DELTA = [
    2 * N3 - 2 * N2 / 3 - 2 * N3c + 116 * N4 / 45 + 26 * N5 / 45 - 2854 * N6 / 675,
    7 * N2 / 3 - 8 * N3c / 5 - 227 * N4 / 45 + 2704 * N5 / 315 + 2323 * N6 / 945,
    56 * N3c / 15 - 136 * N4 / 35 - 1262 * N5 / 105 + 73814 * N6 / 2835,
    4279 * N4 / 630 - 332 * N5 / 35 - 399572 * N6 / 14175,
    4174 * N5 / 315 - 144838 * N6 / 6237,
    601676 * N6 / 22275];
  var BANDS = 'CDEFGHJKLMNPQRSTUVWX';
  function utmZone(lon) { var z = Math.floor((lon + 180) / 6) + 1; return z > 60 ? 60 : z < 1 ? 1 : z; }
  function utmBand(lat) { if (lat < -80 || lat > 84) return ''; var i = Math.floor((lat + 80) / 8); return BANDS.charAt(i > 19 ? 19 : i); }
  // lat, lon in degrees. zone optional (1..60, integer): forces that zone. Valid for latitude -80 to 84.
  function toUTM(lat, lon, zone) {
    if (bad([lat, lon]) || lat < -80 || lat > 84 || lon < -180 || lon > 180) return null;
    if (zone === undefined || zone === null) zone = utmZone(lon);
    else if (bad([zone]) || Math.floor(zone) !== zone || zone < 1 || zone > 60) return null;
    var lam0 = ((zone - 1) * 6 - 180 + 3) * PI / 180, phi = lat * PI / 180, lam = lon * PI / 180 - lam0;
    if (lam > PI) lam -= 2 * PI; if (lam < -PI) lam += 2 * PI;
    if (Math.abs(lam) >= PI / 2) return null; // 90 deg from the central meridian is the transverse-Mercator singularity (easting Infinity at the equator); beyond it the projection folds back and returns plausible-looking but wrong coordinates
    var q = 2 * Math.sqrt(N3) / (1 + N3), s = Math.sin(phi);
    var t = Math.sinh(Math.atanh(s) - q * Math.atanh(q * s));
    var xi0 = Math.atan2(t, Math.cos(lam)), eta0 = Math.atanh(Math.sin(lam) / Math.sqrt(1 + t * t));
    var xi = xi0, eta = eta0;
    for (var j = 1; j <= 6; j++) {
      xi += ALPHA[j - 1] * Math.sin(2 * j * xi0) * Math.cosh(2 * j * eta0);
      eta += ALPHA[j - 1] * Math.cos(2 * j * xi0) * Math.sinh(2 * j * eta0);
    }
    var E = 500000 + K0 * AA * eta, Nn = K0 * AA * xi, south = lat < 0;
    if (!isFinite(E) || !isFinite(Nn)) return null;
    if (south) Nn += 10000000;
    return { zone: zone, hemisphere: south ? 'S' : 'N', band: utmBand(lat), easting: E, northing: Nn };
  }
  // zone 1..60, hemisphere 'N' or 'S', easting and northing in metres
  function fromUTM(zone, hemisphere, E, Nn) {
    if (bad([zone, E, Nn]) || Math.floor(zone) !== zone || zone < 1 || zone > 60) return null;
    var south = String(hemisphere).toUpperCase() === 'S'; if (!south && String(hemisphere).toUpperCase() !== 'N') return null;
    var xi = ((south ? Nn - 10000000 : Nn)) / (K0 * AA), eta = (E - 500000) / (K0 * AA);
    var xi0 = xi, eta0 = eta;
    for (var j = 1; j <= 6; j++) {
      xi0 -= BETA[j - 1] * Math.sin(2 * j * xi) * Math.cosh(2 * j * eta);
      eta0 -= BETA[j - 1] * Math.cos(2 * j * xi) * Math.sinh(2 * j * eta);
    }
    var chi = Math.asin(Math.sin(xi0) / Math.cosh(eta0)), phi = chi;
    for (var k = 1; k <= 6; k++) phi += DELTA[k - 1] * Math.sin(2 * k * chi);
    var lam = Math.atan2(Math.sinh(eta0), Math.cos(xi0)), lam0 = ((zone - 1) * 6 - 180 + 3) * PI / 180;
    var lat = phi * 180 / PI, lon = (lam + lam0) * 180 / PI;
    if (!isFinite(lat) || !isFinite(lon) || Math.abs(lat) > 85 || Math.abs(lon) > 180) return null; // a longitude past 180 is not a place (zone 60, easting 1000000 gave lon 181.5)
    return { lat: lat, lon: lon };
  }

  // ---------- Area and perimeter from latitude/longitude points (WGS84) ----------
  // pts: [[lat, lon], ...] in degrees. Area on the ellipsoid via the authalic sphere (equal-area), perimeter by Vincenty.
  var E2 = WF * (2 - WF), EE = Math.sqrt(E2);
  function authQ(sinp) { return (1 - E2) * (sinp / (1 - E2 * sinp * sinp) - Math.log((1 - EE * sinp) / (1 + EE * sinp)) / (2 * EE)); }
  var QP = authQ(1), RQ = WA * Math.sqrt(QP / 2);
  function vincenty(lat1, lon1, lat2, lon2) {
    var b = WA * (1 - WF), r = Math.PI / 180;
    var U1 = Math.atan((1 - WF) * Math.tan(lat1 * r)), U2 = Math.atan((1 - WF) * Math.tan(lat2 * r));
    var L = (lon2 - lon1) * r, lam = L, sinS, cosS, sig, cosA2, cos2m, sinU1 = Math.sin(U1), cosU1 = Math.cos(U1), sinU2 = Math.sin(U2), cosU2 = Math.cos(U2);
    for (var i = 0; i < 200; i++) {
      var sl = Math.sin(lam), cl = Math.cos(lam);
      sinS = Math.sqrt(Math.pow(cosU2 * sl, 2) + Math.pow(cosU1 * sinU2 - sinU1 * cosU2 * cl, 2));
      if (sinS === 0) return 0;
      cosS = sinU1 * sinU2 + cosU1 * cosU2 * cl; sig = Math.atan2(sinS, cosS);
      var sinA = cosU1 * cosU2 * sl / sinS; cosA2 = 1 - sinA * sinA;
      cos2m = cosA2 === 0 ? 0 : cosS - 2 * sinU1 * sinU2 / cosA2;
      var C = WF / 16 * cosA2 * (4 + WF * (4 - 3 * cosA2)), prev = lam;
      lam = L + (1 - C) * WF * sinA * (sig + C * sinS * (cos2m + C * cosS * (-1 + 2 * cos2m * cos2m)));
      if (Math.abs(lam - prev) < 1e-12) break;
    }
    var u2 = cosA2 * (WA * WA - b * b) / (b * b), A = 1 + u2 / 16384 * (4096 + u2 * (-768 + u2 * (320 - 175 * u2))), B = u2 / 1024 * (256 + u2 * (-128 + u2 * (74 - 47 * u2)));
    var ds = B * sinS * (cos2m + B / 4 * (cosS * (-1 + 2 * cos2m * cos2m) - B / 6 * cos2m * (-3 + 4 * sinS * sinS) * (-3 + 4 * cos2m * cos2m)));
    return b * A * (sig - ds);
  }
  function geoPolygon(pts) {
    if (!pts || pts.length < 3) return null;
    for (var i = 0; i < pts.length; i++) {
      if (bad(pts[i]) || pts[i][0] < -90 || pts[i][0] > 90 || pts[i][1] < -180 || pts[i][1] > 180) return null;
    }
    var n = pts.length, lons = [pts[0][1]], k;
    for (k = 1; k < n; k++) { var d = pts[k][1] - pts[k - 1][1]; while (d > 180) d -= 360; while (d < -180) d += 360; lons.push(lons[k - 1] + d); }
    var s = 0, per = 0, r = PI / 180;
    for (k = 0; k < n; k++) {
      var j = (k + 1) % n, l2 = j === 0 ? lons[0] : lons[j];
      var dl = (j === 0 ? lons[0] - lons[n - 1] : lons[j] - lons[k]);
      var b1 = authQ(Math.sin(pts[k][0] * r)) / QP, b2 = authQ(Math.sin(pts[j][0] * r)) / QP;
      s += dl * r * (b1 + b2);
      per += vincenty(pts[k][0], lons[k], pts[j][0], l2);
    }
    return { area: Math.abs(s) / 2 * RQ * RQ, perimeter: per, lons: lons };
  }
  // Parse "lat, lon" lines. Errors: cols, nan, lat, lon. Drops a repeated closing point.
  function parseGeo(text) {
    var out = [], notes = [], lines = String(text === undefined || text === null ? '' : text).split(/\r?\n/);
    for (var i = 0; i < lines.length; i++) {
      var t = lines[i].trim(); if (!t) continue;
      var parts = t.split(/[\s,;]+/).filter(function (x) { return x !== ''; });
      if (parts.length !== 2) return { pts: null, error: { code: 'cols', line: i + 1 }, notes: [] };
      var la = num(parts[0]), lo = num(parts[1]);
      if (!isFinite(la) || !isFinite(lo)) return { pts: null, error: { code: 'nan', line: i + 1 }, notes: [] };
      if (la < -90 || la > 90) return { pts: null, error: { code: 'lat', line: i + 1 }, notes: [] };
      if (lo < -180 || lo > 180) return { pts: null, error: { code: 'lon', line: i + 1 }, notes: [] };
      out.push([la, lo]);
    }
    if (out.length > 1) {
      var f = out[0], l = out[out.length - 1];
      if (f[0] === l[0] && f[1] === l[1]) { out.pop(); notes.push('p_closed'); }
    }
    return { pts: out, error: null, notes: notes };
  }

  // ---------- Pipe slope and full-pipe flow (Manning) ----------
  // Invert levels (m) at the upstream and downstream ends, horizontal length (m) > 0.
  function pipeSlope(invUp, invDown, len) {
    if (bad([invUp, invDown, len]) || len <= 0) return null;
    var fall = invUp - invDown;
    return { fall: fall, percent: fall / len * 100, permille: fall / len * 1000, ratio: fall === 0 ? null : len / Math.abs(fall) };
  }
  // Circular pipe flowing full. dMm internal diameter (mm), slopePct (> 0), n Manning roughness (> 0).
  function manningFull(dMm, slopePct, n) {
    if (bad([dMm, slopePct, n]) || dMm <= 0 || slopePct <= 0 || n <= 0) return null;
    var D = dMm / 1000, A = PI * D * D / 4, R = D / 4, S = slopePct / 100;
    var V = Math.pow(R, 2 / 3) * Math.sqrt(S) / n, Q = V * A;
    return { velocity: V, flowLps: Q * 1000, flowM3h: Q * 3600, area: A };
  }

  // Circular pipe running partly full (Manning). yPct = water depth as % of the diameter, 0 < y <= 100.
  function manningPartial(dMm, slopePct, n, yPct) {
    if (bad([dMm, slopePct, n, yPct]) || dMm <= 0 || slopePct <= 0 || n <= 0 || yPct <= 0 || yPct > 100) return null;
    var D = dMm / 1000, S = slopePct / 100, th = 2 * Math.acos(1 - 2 * yPct / 100);
    var A = D * D / 8 * (th - Math.sin(th)), P = D * th / 2, R = A / P;
    var V = Math.pow(R, 2 / 3) * Math.sqrt(S) / n, Q = V * A, full = manningFull(dMm, slopePct, n);
    return { velocity: V, flowLps: Q * 1000, flowM3h: Q * 3600, area: A, depthMm: dMm * yPct / 100, flowPctOfFull: Q * 1000 / full.flowLps * 100 };
  }

  // ---------- Concrete mix materials (volume ratio method) ----------
  var DRY_FACTOR = 1.54, CEMENT_KG_M3 = 1440, BAG_KG = 50;
  // wetM3 finished concrete, parts c:s:g by volume, w/c by mass, waste %. Returns dry volume, cement kg and 50 kg bags, sand and gravel m3, water litres.
  function mixMaterials(wetM3, pc, ps, pg, wc, wastePct) {
    if (bad([wetM3, pc, ps, pg, wc, wastePct]) || wetM3 <= 0 || pc <= 0 || ps < 0 || pg < 0 || wc <= 0 || wc > 2 || wastePct < 0) return null;
    var dry = wetM3 * DRY_FACTOR * (1 + wastePct / 100), sum = pc + ps + pg, cem = dry * pc / sum * CEMENT_KG_M3;
    return { dryVolume: dry, cementKg: cem, bags: cem / BAG_KG, sandM3: dry * ps / sum, gravelM3: dry * pg / sum, waterL: cem * wc };
  }

  // ---------- Electrical: voltage drop, cable size, power and current ----------
  var RHO = { cu: 0.0225, al: 0.036 };      // ohm mm2 / m at about 70 C conductor temperature
  var X_OHM_M = 0.00008;                    // 0.08 ohm/km typical cable reactance
  var STD_SECTIONS = [1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120, 150, 185, 240, 300, 400, 500, 630];
  function sysK(sys) { return sys === '3' ? Math.sqrt(3) : sys === '1' ? 2 : null; }
  // sys '1' (single phase, 2 conductors) or '3' (three phase). I amps, L one-way metres, S mm2, V volts, pf 0..1
  function voltageDrop(sys, mat, I, L, S, V, pf) {
    var k = sysK(sys);
    if (k === null || !(mat in RHO) || bad([I, L, S, V, pf]) || I <= 0 || L <= 0 || S <= 0 || V <= 0 || pf <= 0 || pf > 1) return null;
    var R = RHO[mat] / S, sin = Math.sqrt(Math.max(0, 1 - pf * pf)), dv = k * I * L * (R * pf + X_OHM_M * sin);
    return { dv: dv, pct: dv / V * 100, vLoad: V - dv };
  }
  function minSection(sys, mat, I, L, V, pf, maxPct) {
    if (bad([maxPct]) || maxPct <= 0 || maxPct > 100) return null; // an allowed drop above 100% would accept a section whose load voltage is negative (the field already caps at 20%)
    for (var i = 0; i < STD_SECTIONS.length; i++) {
      var r = voltageDrop(sys, mat, I, L, STD_SECTIONS[i], V, pf);
      if (!r) return null;
      if (r.pct <= maxPct) return { section: STD_SECTIONS[i], pct: r.pct };
    }
    return { section: null, pct: null };
  }
  function elecFromKw(sys, V, pf, kw) {
    var k = sys === '3' ? Math.sqrt(3) : sys === '1' ? 1 : null;
    if (k === null || bad([V, pf, kw]) || V <= 0 || pf <= 0 || pf > 1 || kw <= 0) return null;
    var kva = kw / pf;
    return { current: kw * 1000 / (k * V * pf), kva: kva, kvar: Math.sqrt(Math.max(0, kva * kva - kw * kw)) };
  }
  function elecFromCurrent(sys, V, pf, I) {
    var k = sys === '3' ? Math.sqrt(3) : sys === '1' ? 1 : null;
    if (k === null || bad([V, pf, I]) || V <= 0 || pf <= 0 || pf > 1 || I <= 0) return null;
    var kva = k * V * I / 1000, kw = kva * pf;
    return { kw: kw, kva: kva, kvar: Math.sqrt(Math.max(0, kva * kva - kw * kw)) };
  }

  // ---------- Mechanical: pipe pressure drop, pump power, motor ----------
  var G = 9.80665;
  // D mm, L m, Q L/s, eps mm (roughness), rho kg/m3, mu mPa.s. Darcy-Weisbach, friction factor: 64/Re (laminar) or Swamee-Jain.
  function pipeDrop(Dmm, L, Qls, epsMm, rho, muMPas) {
    if (bad([Dmm, L, Qls, epsMm, rho, muMPas]) || Dmm <= 0 || L <= 0 || Qls <= 0 || epsMm < 0 || epsMm >= Dmm || rho <= 0 || muMPas <= 0) return null; // roughness cannot reach the pipe diameter: at eps=D the bore is blocked and Swamee-Jain is meaningless
    var D = Dmm / 1000, Q = Qls / 1000, A = PI * D * D / 4, v = Q / A, Re = rho * v * D / (muMPas / 1000), f, regime;
    if (Re < 2300) { f = 64 / Re; regime = 'lam'; }
    else { f = 0.25 / Math.pow(Math.log10(epsMm / 1000 / (3.7 * D) + 5.74 / Math.pow(Re, 0.9)), 2); regime = Re < 4000 ? 'trans' : 'turb'; }
    var dp = f * (L / D) * rho * v * v / 2;
    return { velocity: v, reynolds: Re, friction: f, regime: regime, dpKPa: dp / 1000, headM: dp / (rho * G), relRough: epsMm / 1000 / D };
  }
  var STD_MOTORS = [0.37, 0.55, 0.75, 1.1, 1.5, 2.2, 3, 4, 5.5, 7.5, 11, 15, 18.5, 22, 30, 37, 45, 55, 75, 90, 110, 132, 160, 200, 250, 315];
  // Q L/s, H m, rho kg/m3, pump efficiency %, motor efficiency %
  function pumpPower(Qls, H, rho, etaP, etaM) {
    if (bad([Qls, H, rho, etaP, etaM]) || Qls <= 0 || H <= 0 || rho <= 0 || etaP <= 0 || etaP > 100 || etaM <= 0 || etaM > 100) return null;
    var hyd = rho * G * (Qls / 1000) * H / 1000, shaft = hyd / (etaP / 100), input = shaft / (etaM / 100), need = shaft * 1.15, std = null;
    for (var i = 0; i < STD_MOTORS.length; i++) if (STD_MOTORS[i] >= need) { std = STD_MOTORS[i]; break; }
    return { hydraulic: hyd, shaft: shaft, input: input, motorStd: std };
  }
  function motorTorque(kw, rpm) {
    if (bad([kw, rpm]) || kw <= 0 || rpm <= 0) return null;
    var w = rpm * 2 * PI / 60;
    return { torque: kw * 1000 / w, omega: w };
  }
  function syncSpeed(f, poles, rated) {
    if (bad([f, poles, rated]) || f <= 0 || poles < 2 || Math.floor(poles) !== poles || poles % 2 !== 0 || rated <= 0) return null;
    var ns = 120 * f / poles;
    return { sync: ns, slipPct: (ns - rated) / ns * 100 };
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


  // ---------- Block wall quantity ----------
  // wall length/height m, openings m2, block length/height/thickness m, mortar joint m, mortar parts, waste %
  var MORTAR_DRY = 1.33; // wet mortar -> dry loose materials
  function blockWall(len, hgt, openM2, bl, bh, bt, joint, pc, ps, wastePct) {
    if (bad([len, hgt, openM2, bl, bh, bt, joint, pc, ps, wastePct])) return null;
    if (len <= 0 || hgt <= 0 || openM2 < 0 || bl <= 0 || bh <= 0 || bt <= 0 || joint < 0 || pc <= 0 || ps < 0 || wastePct < 0) return null;
    if (bh + joint > hgt + 1e-9 || joint >= Math.min(bl, bh)) return null; // a course taller than the wall gives 0 courses; a mortar joint as wide as the block itself is not a joint
    var gross = len * hgt, net = gross - openM2;
    if (net <= 0) return null;
    var modW = bl + joint, modH = bh + joint, perM2 = 1 / (modW * modH);
    var blocksNet = net * perM2, blocks = Math.ceil(blocksNet * (1 + wastePct / 100) - 1e-9);
    var wallVol = net * bt, blockVol = blocksNet * bl * bh * bt;
    var mortarWet = wallVol - blockVol; if (mortarWet < 0) mortarWet = 0;
    var mortarDry = mortarWet * MORTAR_DRY, sum = pc + ps;
    var cementM3 = mortarDry * pc / sum, sandM3 = mortarDry * ps / sum, cementKg = cementM3 * CEMENT_KG_M3;
    return { grossArea: gross, area: net, perM2: perM2, blocksNet: blocksNet, blocks: blocks,
      courses: Math.floor(hgt / modH + 1e-9), wallVolume: wallVol, mortarWet: mortarWet, mortarDry: mortarDry,
      cementKg: cementKg, bags: cementKg / BAG_KG, sandM3: sandM3 };
  }

  // ---------- Stair steps ----------
  function stairs(totalRise, riserTarget, tread, width, wastePct) {
    if (bad([totalRise, riserTarget, tread, width, wastePct])) return null;
    if (totalRise <= 0 || riserTarget <= 0 || riserTarget >= totalRise || tread <= 0 || width <= 0 || wastePct < 0) return null;
    var risers = Math.max(1, Math.ceil(totalRise / riserTarget - 1e-9));
    var riser = totalRise / risers, treads = risers - 1, going = treads * tread;
    var pitch = Math.atan(riser / tread) * 180 / PI, stringer = Math.sqrt(going * going + totalRise * totalRise);
    var vol = treads * 0.5 * riser * tread * width;
    return { risers: risers, riser: riser, treads: treads, going: going, pitch: pitch, stringer: stringer,
      comfort: 2 * riser + tread, volume: vol, volumeWithWaste: vol * (1 + wastePct / 100) };
  }

  // ---------- Column stirrups ----------
  function stirrups(colH, spacing, b, h, cover, diaMm, cols, wastePct) {
    if (bad([colH, spacing, b, h, cover, diaMm, cols, wastePct])) return null;
    if (colH <= 0 || spacing <= 0 || spacing > colH || b <= 0 || h <= 0 || cover < 0 || diaMm <= 0 || cols < 1 || Math.floor(cols) !== cols || wastePct < 0) return null;
    if (2 * cover >= Math.min(b, h)) return null;
    if (diaMm / 1000 >= Math.min(b, h) - 2 * cover) return null; // the stirrup bar must fit inside the core: a bar as thick as the inner width leaves no loop
    var n = Math.floor(colH / spacing + 1e-9) + 1;
    var perim = 2 * ((b - 2 * cover) + (h - 2 * cover)), hooks = 2 * 10 * diaMm / 1000;
    var cut = perim + hooks, kgm = PI * diaMm * diaMm / 4 * 1e-6 * STEEL_DENSITY;
    var per = cut * kgm, total = per * n * cols;
    return { count: n, perimeter: perim, hooks: hooks, cutLength: cut, kgPerM: kgm, kgPerStirrup: per,
      totalLength: cut * n * cols, weight: total, weightWithWaste: total * (1 + wastePct / 100) };
  }


  // ---------- Electrical: power factor correction ----------
  function pfCorrect(p, pf1, pf2, v, f, ph) {
    if (bad([p, pf1, pf2, v, f, ph])) return null;
    if (p <= 0 || pf1 <= 0 || pf1 > 1 || pf2 <= 0 || pf2 > 1 || pf2 < pf1 || v <= 0 || f <= 0 || (ph !== 1 && ph !== 3)) return null;
    var s1 = p / pf1, s2 = p / pf2;
    var q1 = Math.sqrt(Math.max(0, s1 * s1 - p * p)), q2 = Math.sqrt(Math.max(0, s2 * s2 - p * p));
    var qc = q1 - q2;
    var k = ph === 3 ? Math.sqrt(3) : 1;
    var i1 = p * 1000 / (k * v * pf1), i2 = p * 1000 / (k * v * pf2);
    var c = qc * 1000 / (2 * PI * f * v * v);
    // c is the per-phase capacitance of a star bank (each phase sees V/√3, so
    // Qc = 3·ω·C·(V/√3)² = ω·C·V²). A delta phase sees the full line voltage,
    // so the same kVAr needs one third of the star capacitance per phase.
    return { s1: s1, s2: s2, q1: q1, q2: q2, qc: qc, capStar: c, capDelta: ph === 3 ? c / 3 : c,
      i1: i1, i2: i2, redPct: i1 > 0 ? (i1 - i2) / i1 * 100 : 0 };
  }

  // ---------- Electrical: transformer sizing ----------
  var XFMR_SIZES = [15, 25, 37.5, 50, 75, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500];
  function transformer(kw, pf, demandPct, sparePct, vSec, vPri, ph) {
    if (bad([kw, pf, demandPct, sparePct, vSec, vPri, ph])) return null;
    if (kw <= 0 || pf <= 0 || pf > 1 || demandPct <= 0 || demandPct > 100 || sparePct < 0 || vSec <= 0 || vPri <= 0 || (ph !== 1 && ph !== 3)) return null; // demand factor cannot exceed the connected load (as in generatorSize); phase must be 1 or 3, not silently three-phase
    var loadKva = kw / pf * demandPct / 100;
    var need = loadKva * (1 + sparePct / 100);
    var size = null, i;
    for (i = 0; i < XFMR_SIZES.length; i++) { if (XFMR_SIZES[i] >= need - 1e-9) { size = XFMR_SIZES[i]; break; } }
    if (size === null) size = Math.ceil(need / 100) * 100;
    var k = ph === 1 ? 1 : Math.sqrt(3);
    var iPri = size * 1000 / (k * vPri * 1000), iSec = size * 1000 / (k * vSec);
    return { loadKva: loadKva, needKva: need, size: size, loading: loadKva / size * 100, iPri: iPri, iSec: iSec };
  }

  // ---------- Electrical: motor full load current ----------
  function motorFlc(kw, v, pf, effPct, ph) {
    if (bad([kw, v, pf, effPct, ph])) return null;
    if (kw <= 0 || v <= 0 || pf <= 0 || pf > 1 || effPct <= 0 || effPct > 100 || (ph !== 1 && ph !== 3)) return null; // phase must be 1 or 3, not silently three-phase
    var eff = effPct / 100, k = ph === 1 ? 1 : Math.sqrt(3);
    var inputKw = kw / eff, i = inputKw * 1000 / (k * v * pf);
    return { inputKw: inputKw, kva: inputKw / pf, current: i, losses: inputKw - kw, hp: kw / 0.745699872 };
  }


  // ---------- Electrical: conduit fill ----------
  var CONDUIT_ID = { '20': 16.1, '25': 21.4, '32': 27.4, '40': 35.4, '50': 44.0, '63': 55.4, '75': 66.9 };
  function conduitFill(size, condOd, count, limitPct) {
    if (bad([condOd, count, limitPct])) return null;
    var id = CONDUIT_ID[String(size)];
    if (!id || condOd <= 0 || condOd >= id || count < 1 || Math.floor(count) !== count || limitPct <= 0 || limitPct > 100) return null; // cables come whole (a fractional count gave a fractional spare) and must fit the bore: a cable as thick as the inner diameter cannot be pulled in
    var ac = PI * id * id / 4, ak = PI * condOd * condOd / 4;
    var used = ak * count, fill = used / ac * 100;
    var maxN = Math.floor(limitPct / 100 * ac / ak + 1e-9);
    return { inner: id, conduitArea: ac, condArea: ak, used: used, fill: fill, max: maxN, spare: maxN - count };
  }

  // ---------- Electrical: earthing conductor ----------
  var PE_SIZES = [1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120, 150, 185, 240, 300];
  function earthConductor(phase) {
    if (bad([phase])) return null;
    if (phase <= 0) return null;
    var need = phase <= 16 ? phase : (phase <= 35 ? 16 : phase / 2);
    var pick = null, i;
    for (i = 0; i < PE_SIZES.length; i++) { if (PE_SIZES[i] >= need - 1e-9) { pick = PE_SIZES[i]; break; } }
    if (pick === null) pick = Math.ceil(need);
    return { need: need, size: pick, ratio: pick / phase };
  }

  // ---------- Electrical: short circuit current ----------
  function shortCircuit(kva, zPct, vSec, cableMohm) {
    if (bad([kva, zPct, vSec, cableMohm])) return null;
    if (kva <= 0 || zPct <= 0 || zPct > 100 || vSec <= 0 || cableMohm < 0) return null; // above 100% impedance the short-circuit current falls below full-load current
    var zt = (vSec * vSec * zPct / 100) / (kva * 1000);
    var zc = cableMohm / 1000, ztot = zt + zc;
    var i1 = vSec / (Math.sqrt(3) * zt), i2 = vSec / (Math.sqrt(3) * ztot);
    return { zt: zt, zc: zc, ztot: ztot, isc1: i1, isc2: i2, mva1: Math.sqrt(3) * vSec * i1 / 1e6, mva2: Math.sqrt(3) * vSec * i2 / 1e6 };
  }

  // ---------- Electrical: lighting by lumen method ----------
  function lighting(l, w, lux, lumens, uf, mf, watts) {
    if (bad([l, w, lux, lumens, uf, mf, watts])) return null;
    if (l <= 0 || w <= 0 || lux <= 0 || lumens <= 0 || uf <= 0 || uf > 1 || mf <= 0 || mf > 1 || watts < 0) return null;
    var area = l * w;
    var n = Math.ceil(lux * area / (lumens * uf * mf) - 1e-9);
    var actual = n * lumens * uf * mf / area;
    return { area: area, n: n, actual: actual, density: n * watts / area, totalW: n * watts, perFixture: lumens * uf * mf };
  }

  // ---------- Mechanical: pump total dynamic head ----------
  // q m3/h, hs suction lift m, hd discharge static m, hf friction m, eff pump efficiency %
  function pumpTdh(q, hs, hd, hf, eff) {
    if (bad([q, hs, hd, hf, eff])) return null;
    if (q <= 0 || hs < 0 || hd < 0 || hf < 0 || eff <= 0 || eff > 100) return null;
    var H = hs + hd + hf;
    var hyd = 9.81 * (q / 3600) * H;
    var shaft = hyd / (eff / 100);
    return { tdh: H, lps: q / 3.6, hydKw: hyd, shaftKw: shaft };
  }

  // ---------- Mechanical: fan laws (same fan, speed change) ----------
  function fanLaws(q, dp, kw, n1, n2) {
    if (bad([q, dp, kw, n1, n2])) return null;
    if (q <= 0 || dp <= 0 || kw <= 0 || n1 <= 0 || n2 <= 0) return null;
    var r = n2 / n1;
    return { ratio: r, q2: q * r, dp2: dp * r * r, kw2: kw * r * r * r };
  }

  // ---------- Mechanical: v-belt drive ----------
  var STD_PULLEYS = [63, 71, 80, 90, 100, 112, 125, 140, 160, 180, 200, 224, 250, 280, 315, 355, 400];
  function beltDrive(kw, sf, n1, n2, center) {
    if (bad([kw, sf, n1, n2, center])) return null;
    if (kw <= 0 || sf < 1 || n1 <= 0 || n2 <= 0 || center <= 0) return null; // a service factor below 1 sizes the drive under the motor power (page note: 1.0 and up)
    var design = kw * sf, ratio = n1 / n2, i, d1 = null, d2 = null, v = 0;
    for (i = STD_PULLEYS.length - 1; i >= 0; i--) {
      var dd1 = STD_PULLEYS[i], want = dd1 * ratio, best = null, j;
      for (j = 0; j < STD_PULLEYS.length; j++) if (best === null || Math.abs(STD_PULLEYS[j] - want) < Math.abs(best - want)) best = STD_PULLEYS[j];
      var vv = Math.PI * dd1 * n1 / 60000;
      // The centre distance must clear both pulley radii, otherwise the pulleys overlap
      // (and the arc formula has no real angle). A shorter centre falls through to a smaller pair.
      if (Math.abs(best / dd1 - ratio) / ratio <= 0.03 && vv <= 25 && center > (dd1 + best) / 2) { d1 = dd1; d2 = best; v = vv; break; }
    }
    if (d1 === null) return null;
    var L = 2 * center + Math.PI * (d2 + d1) / 2 + (d2 - d1) * (d2 - d1) / (4 * center);
    return { design: design, ratio: ratio, d1: d1, d2: d2, actual: d2 / d1, speed: v, length: L, arc: 180 - 2 * Math.asin((d2 - d1) / (2 * center)) * 180 / Math.PI };
  }

  // ---------- Mechanical: roller chain drive ----------
  function chainDrive(kw, n1, n2, pitch) {
    if (bad([kw, n1, n2, pitch])) return null;
    if (kw <= 0 || n1 <= 0 || n2 <= 0 || pitch <= 0) return null;
    var ratio = n1 / n2, z1 = ratio > 4 ? 17 : 19, z2 = Math.round(z1 * ratio);
    if (z2 < 3) return null; // a 1- or 2-tooth driven sprocket is degenerate geometry, not a sprocket (extreme speed-up)
    var speed = pitch * z1 * n1 / 60000;
    var cp = 40;
    var links = 2 * cp + (z1 + z2) / 2 + Math.pow((z2 - z1) / (2 * Math.PI), 2) / cp;
    links = Math.ceil(links / 2) * 2; // round UP to an even count: rounding down leaves the chain too short for the centre
    var a = links - (z1 + z2) / 2, b = Math.pow((z2 - z1) / (2 * Math.PI), 2);
    cp = 0.25 * (a + Math.sqrt(a * a - 8 * b)); // actual centre (pitches) that fits the rounded chain
    return { ratio: ratio, z1: z1, z2: z2, actual: z2 / z1, speed: speed, tension: 1000 * kw / speed, centerMm: cp * pitch, links: links };
  }

  // ---------- Mechanical: bearing rating life ----------
  function bearingL10(cKn, pKn, rpm, targetHours) {
    if (bad([cKn, pKn, rpm, targetHours])) return null;
    if (cKn <= 0 || pKn <= 0 || rpm <= 0 || targetHours < 0) return null;
    var ratio = cKn / pKn, rev = Math.pow(ratio, 3);
    var hours = rev * 1e6 / (60 * rpm);
    var need = targetHours > 0 ? pKn * Math.pow(60 * rpm * targetHours / 1e6, 1 / 3) : null;
    return { ratio: ratio, revM: rev, hours: hours, needC: need };
  }

  // ---------- Mechanical: LMTD ----------
  function lmtd(thi, tho, tci, tco, counter) {
    if (bad([thi, tho, tci, tco])) return null;
    var d1 = counter ? thi - tco : thi - tci, d2 = counter ? tho - tci : tho - tco;
    if (d1 <= 0 || d2 <= 0) return null;
    var l = Math.abs(d1 - d2) < 1e-9 ? d1 : (d1 - d2) / Math.log(d1 / d2);
    return { d1: d1, d2: d2, lmtd: l };
  }

  // ---------- HVAC: room cooling load ----------
  // area m2, u W/m2K, dT K, persons, lightW, equipW, vent L/s (sensible only)
  function coolingLoad(area, u, dT, persons, lightW, equipW, ventLps) {
    if (bad([area, u, dT, persons, lightW, equipW, ventLps])) return null;
    if (area <= 0 || u <= 0 || dT < 0 || persons < 0 || Math.floor(persons) !== persons || lightW < 0 || equipW < 0 || ventLps < 0) return null; // occupants come whole: 2.5 persons gave fractional sensible/latent gains
    var fabric = area * u * dT;
    var pplS = persons * 75, pplL = persons * 55;
    var ventS = 1.2 * ventLps * dT;
    var sens = fabric + pplS + lightW + equipW + ventS;
    var lat = pplL;
    var total = sens + lat;
    return { fabric: fabric, sens: sens, lat: lat, total: total, kw: total / 1000, shr: total > 0 ? sens / total : 0 };
  }

  // ---------- HVAC: duct sizing by velocity ----------
  function ductSize(flowLps, velocity) {
    if (bad([flowLps, velocity])) return null;
    if (flowLps <= 0 || velocity <= 0) return null;
    var a = flowLps / 1000 / velocity;
    var dia = Math.sqrt(4 * a / Math.PI) * 1000;
    var side = Math.sqrt(a * 2), other = a / side;
    return { area: a, dia: dia, w: side * 1000, h: other * 1000 };
  }

  // ---------- HVAC: air changes per hour ----------
  function airChanges(volume, flowM3h) {
    if (bad([volume, flowM3h])) return null;
    if (volume <= 0 || flowM3h <= 0) return null;
    return { ach: flowM3h / volume, lps: flowM3h / 3.6 };
  }

  // ---------- HVAC: chilled water flow ----------
  function chilledFlow(kw, dT) {
    if (bad([kw, dT])) return null;
    if (kw <= 0 || dT <= 0) return null;
    var lps = kw / (4.19 * dT);
    return { lps: lps, m3h: lps * 3.6 };
  }

  // ---------- Chemical: pipe velocity and Reynolds number ----------
  // flow L/s, dia mm, density kg/m3, viscosity Pa.s
  function pipeRe(flowLps, diaMm, density, visc) {
    if (bad([flowLps, diaMm, density, visc])) return null;
    if (flowLps <= 0 || diaMm <= 0 || density <= 0 || visc <= 0) return null;
    var d = diaMm / 1000, a = Math.PI * d * d / 4;
    var v = (flowLps / 1000) / a;
    var re = density * v * d / visc;
    var regime = re < 2300 ? 'laminar' : (re < 4000 ? 'transitional' : 'turbulent');
    return { area: a, velocity: v, re: re, regime: regime };
  }

  // ---------- Chemical: valve flow coefficient ----------
  // flow m3/h, specific gravity, pressure drop bar
  function valveCv(flowM3h, sg, dpBar) {
    if (bad([flowM3h, sg, dpBar])) return null;
    if (flowM3h <= 0 || sg <= 0 || dpBar <= 0) return null;
    var kv = flowM3h * Math.sqrt(sg / dpBar);
    return { cv: kv / 0.865, kv: kv, flow: flowM3h };
  }

  // ---------- Chemical: residence time ----------
  function residence(volumeM3, flowM3h) {
    if (bad([volumeM3, flowM3h])) return null;
    if (volumeM3 <= 0 || flowM3h <= 0) return null;
    var h = volumeM3 / flowM3h;
    return { hours: h, minutes: h * 60, volumePerDay: flowM3h * 24 };
  }

  // ---------- Chemical: dilution ----------
  // inlet concentration, target concentration, waste flow m3/d
  function dilution(cIn, cTarget, flowM3d) {
    if (bad([cIn, cTarget, flowM3d])) return null;
    if (cIn <= 0 || cTarget <= 0 || flowM3d <= 0 || cTarget > cIn) return null;
    var ratio = cIn / cTarget;
    var dil = flowM3d * (ratio - 1);
    return { ratio: ratio, dilFlow: dil, total: flowM3d + dil };
  }

  // ---------- Industrial: conveyor belt capacity ----------
  // speed m/s, belt width mm, bulk density t/m3, load section factor
  function conveyorCap(speed, widthMm, density, k) {
    if (bad([speed, widthMm, density, k])) return null;
    if (speed <= 0 || widthMm <= 0 || density <= 0 || k <= 0 || k > 0.5) return null;
    var bw = widthMm / 1000, a = k * bw * bw;
    var q = 3600 * a * speed;
    return { area: a, volumePerHour: q, tonnesPerHour: q * density };
  }

  // ---------- Industrial: takt time ----------
  // available minutes per shift, shifts, demand units per day
  function taktTime(availMin, shifts, demand) {
    if (bad([availMin, shifts, demand])) return null;
    if (availMin <= 0 || shifts < 1 || Math.floor(shifts) !== shifts || availMin * shifts > 1440 || demand <= 0) return null; // shifts come whole and a day holds 1440 minutes: 480x4 claimed 32 available hours
    var totalMin = availMin * shifts, hours = totalMin / 60;
    return { minutes: totalMin, hours: hours, taktSeconds: totalMin * 60 / demand, ratePerHour: demand / hours };
  }

  // ---------- Industrial: silo volume ----------
  // dia m, cylinder height m, cone height m, bulk density t/m3, fill percent
  function siloVolume(diaM, cylH, coneH, density, fillPct) {
    if (bad([diaM, cylH, coneH, density, fillPct])) return null;
    if (diaM <= 0 || cylH <= 0 || coneH < 0 || density <= 0 || fillPct <= 0 || fillPct > 100) return null;
    var a = Math.PI * diaM * diaM / 4;
    var vc = a * cylH, vk = a * coneH / 3;
    var total = vc + vk, fill = fillPct / 100;
    var usable = total * fill;
    return { area: a, cylinder: vc, cone: vk, total: total, usable: usable, tonnes: usable * density };
  }

  // ---------- Energy: solar PV yield ----------
  // kWp, peak sun hours per day, performance ratio percent
  function pvYield(kwp, psh, prPct) {
    if (bad([kwp, psh, prPct])) return null;
    if (kwp <= 0 || psh <= 0 || psh > 24 || prPct <= 0 || prPct > 100) return null; // PSH is hours in a day; PR cannot exceed 100%
    var day = kwp * psh * prPct / 100;
    return { daily: day, monthly: day * 30, yearly: day * 365 };
  }

  // ---------- Energy: off-grid sizing ----------
  // daily kWh, autonomy days, depth of discharge percent, system volts, peak sun hours
  function offGrid(dailyKwh, days, dodPct, volts, psh) {
    if (bad([dailyKwh, days, dodPct, volts, psh])) return null;
    if (dailyKwh <= 0 || days <= 0 || dodPct <= 0 || dodPct > 100 || volts <= 0 || psh <= 0 || psh > 24) return null; // DoD cannot exceed the whole bank; PSH is hours in a day
    var bank = dailyKwh * days / (dodPct / 100);
    return { bankKwh: bank, bankAh: bank * 1000 / volts, pvKwp: dailyKwh / (psh * 0.75) };
  }

  // ---------- Energy: wind turbine power ----------
  // rotor diameter m, wind speed m/s, air density, power coefficient
  function windPower(diaM, windMs, density, cp) {
    if (bad([diaM, windMs, density, cp])) return null;
    if (diaM <= 0 || windMs <= 0 || density <= 0 || cp <= 0 || cp > 0.593) return null; // Betz limit: no bare rotor extracts more than 59.3% of wind power
    var a = Math.PI * diaM * diaM / 4;
    var p = 0.5 * density * a * windMs * windMs * windMs;
    return { area: a, windKw: p / 1000, outputKw: p * cp / 1000 };
  }

  // ---------- Energy: boiler fuel ----------
  // steam kg/h, feedwater C, steam enthalpy kJ/kg, efficiency percent, fuel MJ/m3
  function boilerFuel(steamKgh, feedC, steamH, effPct, cvMjM3) {
    if (bad([steamKgh, feedC, steamH, effPct, cvMjM3])) return null;
    if (steamKgh <= 0 || feedC < 0 || steamH <= 0 || effPct <= 0 || effPct > 100 || cvMjM3 <= 0) return null;
    var hfw = 4.19 * feedC;
    if (steamH <= hfw) return null; // feedwater already carries the steam enthalpy: no heat to add, fuel would be zero or negative
    var q = steamKgh / 3600 * (steamH - hfw);
    var fuel = q / (effPct / 100);
    return { heatKw: q, fuelKw: fuel, fuelM3h: fuel * 3600 / (cvMjM3 * 1000) };
  }

  // ---------- Materials: steel weight ----------
  // area cm2, length m, density kg/m3, pieces
  function steelWeight(areaCm2, lengthM, density, pieces) {
    if (bad([areaCm2, lengthM, density, pieces])) return null;
    if (areaCm2 <= 0 || lengthM <= 0 || density <= 0 || pieces < 1 || Math.floor(pieces) !== pieces) return null; // pieces come whole; 0 or negative was silently treated as one piece
    var a = areaCm2 / 10000, w = a * lengthM * density;
    var n = pieces;
    return { area: a, weight: w, total: w * n, tonnes: w * n / 1000 };
  }

  // ---------- Materials: thermal expansion ----------
  // length m, temperature change C, coefficient um/m/C
  function thermalExpansion(lengthM, dTemp, alpha) {
    if (bad([lengthM, dTemp, alpha])) return null;
    if (lengthM <= 0 || alpha <= 0) return null;
    if (alpha * dTemp <= -1000000) return null; // contraction cannot reach the whole length: strain -100% would give a zero or negative new length
    var mm = alpha * lengthM * dTemp / 1000;
    return { changeMm: mm, newLength: lengthM + mm / 1000, strain: mm / lengthM };
  }

  // ---------- Materials: stress and factor of safety ----------
  // force kN, area mm2, yield MPa
  function stressFos(forceKn, areaMm2, yieldMpa) {
    if (bad([forceKn, areaMm2, yieldMpa])) return null;
    if (forceKn <= 0 || areaMm2 <= 0 || yieldMpa <= 0) return null;
    var s = forceKn * 1000 / areaMm2;
    return { stress: s, fos: yieldMpa / s, allowableForce: yieldMpa * areaMm2 / 1000 / 1.5 };
  }

  // ---------- Materials: simply supported beam deflection ----------
  // uniform load kN/m, span m, E GPa, I cm4
  function beamDeflection(loadKnm, spanM, eGpa, iCm4) {
    if (bad([loadKnm, spanM, eGpa, iCm4])) return null;
    if (loadKnm <= 0 || spanM <= 0 || eGpa <= 0 || iCm4 <= 0) return null;
    var w = loadKnm * 1000, e = eGpa * 1e9, i = iCm4 / 1e8;
    var d = 5 * w * Math.pow(spanM, 4) / (384 * e * i);
    return { deflectionMm: d * 1000, ratio: (spanM * 1000) / (d * 1000), moment: loadKnm * spanM * spanM / 8 };
  }

  // ---------- Environment: BOD load ----------
  // flow m3/d, BOD in mg/L, BOD out mg/L
  function bodLoad(flowM3d, bodIn, bodOut) {
    if (bad([flowM3d, bodIn, bodOut])) return null;
    if (flowM3d <= 0 || bodIn <= 0 || bodOut < 0 || bodOut > bodIn) return null;
    var li = flowM3d * bodIn / 1000, lo = flowM3d * bodOut / 1000;
    return { loadIn: li, loadOut: lo, removed: li - lo, eff: li > 0 ? (li - lo) / li * 100 : 0 };
  }

  // ---------- Environment: runoff volume and peak flow ----------
  // area ha, rainfall mm, coefficient 0-1, duration h
  function runoffVolume(areaHa, rainMm, coef, durH) {
    if (bad([areaHa, rainMm, coef, durH])) return null;
    if (areaHa <= 0 || rainMm <= 0 || coef <= 0 || coef > 1 || durH <= 0) return null;
    var v = coef * areaHa * 10 * rainMm, i = rainMm / durH;
    return { volume: v, litres: v * 1000, intensity: i, peak: coef * i * areaHa / 360 };
  }

  // ---------- Environment: ppm to mg/m3 ----------
  // ppm, molecular weight g/mol, temperature C
  function ppmToMgm3(ppm, mw, tempC) {
    if (bad([ppm, mw])) return null;
    if (ppm <= 0 || ppm > 1000000 || mw <= 0) return null; // ppm is parts per million: above 1,000,000 is more than the whole mixture
    var t = (tempC === null || tempC === undefined || isNaN(tempC)) ? 0 : tempC;
    if (t <= -273.15) return null; // at/below absolute zero the molar volume is zero or negative
    var vm = 22.414 * (273.15 + t) / 273.15;
    var mg = ppm * mw / vm;
    return { mgm3: mg, vm: vm, back: mg * vm / mw };
  }

  // ---------- Architecture: FAR and coverage ----------
  // plot m2, footprint m2, total floor area m2
  function farCoverage(plot, footprint, floorArea) {
    if (bad([plot, footprint, floorArea])) return null;
    if (plot <= 0 || footprint <= 0 || floorArea <= 0) return null;
    if (footprint > plot || floorArea < footprint) return null; // impossible: footprint cannot exceed the plot, total floor area cannot be less than the footprint
    var cov = footprint / plot * 100;
    return { far: floorArea / plot, coverage: cov, open: 100 - cov, floors: floorArea / footprint };
  }

  // ---------- Architecture: ramp slope ----------
  // rise mm, run mm
  function rampSlope(rise, run) {
    if (bad([rise, run])) return null;
    if (rise <= 0 || run <= 0) return null;
    var r = run / rise;
    return { percent: rise / run * 100, ratio: r, angle: Math.atan(rise / run) * 180 / Math.PI, passes: r >= 11.999 };
  }

  // ---------- Architecture: reverberation time (Sabine) ----------
  // volume m3, surface area m2, absorption coefficient 0-1
  function rt60(volume, area, alpha) {
    if (bad([volume, area, alpha])) return null;
    if (volume <= 0 || area <= 0 || alpha <= 0 || alpha > 1) return null;
    var abs = area * alpha;
    return { rt: 0.161 * volume / abs, absorption: abs };
  }

  // ---------- Architecture: paint quantity ----------
  // area m2, coverage m2/L, coats, can size L
  function paintQuantity(area, coverage, coats, canSize) {
    if (bad([area, coverage, coats, canSize])) return null;
    if (area <= 0 || coverage <= 0 || coats < 1 || Math.floor(coats) !== coats || canSize <= 0) return null; // coats come whole: 2.5 coats is not an application
    var l = area * coats / coverage, lw = l * 1.1;
    return { litres: l, litresWaste: lw, cans: Math.ceil(lw / canSize) };
  }

  // ---------- Civil: tile quantity ----------
  // room length/width m, tile length/width cm, grout gap mm, tile thickness mm, waste %, tiles per box
  // Adhesive assumes 4 kg/m2 of thin-bed adhesive; grout assumes 1600 kg/m3 in the joints.
  var TILE_ADHESIVE_KG_M2 = 4, TILE_ADHESIVE_BAG_KG = 25, GROUT_KG_M3 = 1600;
  function tileQuantity(len, wid, tileLcm, tileWcm, gapMm, thickMm, wastePct, perBox) {
    if (bad([len, wid, tileLcm, tileWcm, gapMm, thickMm, wastePct, perBox])) return null;
    if (len <= 0 || wid <= 0 || tileLcm <= 0 || tileWcm <= 0 || gapMm < 0 || thickMm <= 0 || wastePct < 0) return null;
    if (gapMm >= Math.min(tileLcm, tileWcm) * 10) return null; // a grout joint as wide as the tile itself is not a joint (grout would dominate the floor)
    if (perBox < 1 || Math.floor(perBox) !== perBox) return null;
    var area = len * wid;
    var module = (tileLcm + gapMm / 10) / 100 * ((tileWcm + gapMm / 10) / 100);
    var perM2 = 1 / module, tilesNet = area * perM2;
    var tiles = Math.ceil(tilesNet * (1 + wastePct / 100) - 1e-9);
    var boxes = Math.ceil(tiles / perBox - 1e-9);
    var adhesiveKg = area * TILE_ADHESIVE_KG_M2;
    var jointFrac = 1 - (tileLcm * tileWcm / 10000) / module;
    var groutKg = area * jointFrac * (thickMm / 1000) * GROUT_KG_M3;
    return { area: area, module: module, perM2: perM2, tilesNet: tilesNet, tiles: tiles, boxes: boxes,
      adhesiveKg: adhesiveKg, adhesiveBags: Math.ceil(adhesiveKg / TILE_ADHESIVE_BAG_KG - 1e-9), groutKg: groutKg };
  }

  // ---------- Civil: plaster quantity ----------
  // wall area m2, total plaster thickness mm, cement:sand parts by volume, waste %
  // Dry loose materials = wet mortar x 1.33 (same factor as block-wall mortar);
  // cement 1440 kg/m3, 50 kg bags; sand is the loose dry volume share.
  function plasterQuantity(area, thickMm, pc, ps, wastePct) {
    if (bad([area, thickMm, pc, ps, wastePct])) return null;
    if (area <= 0 || thickMm <= 0 || pc <= 0 || ps < 0 || wastePct < 0) return null;
    var wet = area * thickMm / 1000 * (1 + wastePct / 100);
    var dry = wet * MORTAR_DRY, sum = pc + ps;
    var cementKg = dry * pc / sum * CEMENT_KG_M3;
    return { wetVolume: wet, dryVolume: dry, cementKg: cementKg, bags: cementKg / BAG_KG, sandM3: dry * ps / sum };
  }

  // ---------- Electrical: generator sizing ----------
  // connected load kW, power factor, demand factor %, safety margin %
  var GEN_SIZES = [5, 7.5, 10, 12.5, 15, 20, 25, 30, 40, 50, 60, 75, 100, 125, 150, 200, 250, 300, 400, 500, 625, 750, 1000, 1250, 1500, 2000];
  function generatorSize(kw, pf, demandPct, marginPct) {
    if (bad([kw, pf, demandPct, marginPct])) return null;
    if (kw <= 0 || pf <= 0 || pf > 1 || demandPct <= 0 || demandPct > 100 || marginPct < 0) return null;
    var demandKw = kw * demandPct / 100, loadKva = demandKw / pf;
    var need = loadKva * (1 + marginPct / 100);
    var size = null, i;
    for (i = 0; i < GEN_SIZES.length; i++) { if (GEN_SIZES[i] >= need - 1e-9) { size = GEN_SIZES[i]; break; } }
    if (size === null) size = Math.ceil(need / 100) * 100;
    return { demandKw: demandKw, loadKva: loadKva, needKva: need, size: size,
      loading: loadKva / size * 100, capacityKw: size * pf };
  }

  var api = {
    num: num, check: check, asphalt: asphalt, asphaltWarnings: asphaltWarnings, concrete: concrete, concreteWarnings: concreteWarnings,
    toDeg: toDeg, fromDeg: fromDeg, parseDMS: parseDMS, toDMS: toDMS, fmtDMS: fmtDMS, normAz: normAz, azToDeg: azToDeg, angleAll: angleAll, bearing: bearing,
    line: line, forward: forward, polygon: polygon, parsePoints: parsePoints, parsePointsEx: parsePointsEx, normDigits: normDigits, selfIntersects: selfIntersects,
    parseLevels: parseLevels, levels: levels, adjustLevels: adjustLevels, rebar: rebar, slope: slope, parseSections: parseSections, earthwork: earthwork,
    toUTM: toUTM, fromUTM: fromUTM, utmZone: utmZone, geoPolygon: geoPolygon, parseGeo: parseGeo, pipeSlope: pipeSlope, manningFull: manningFull, manningPartial: manningPartial, mixMaterials: mixMaterials, blockWall: blockWall, stairs: stairs, stirrups: stirrups,
    conduitFill: conduitFill, earthConductor: earthConductor, shortCircuit: shortCircuit, lighting: lighting, CONDUIT_ID: CONDUIT_ID, PE_SIZES: PE_SIZES,
    pfCorrect: pfCorrect, transformer: transformer, motorFlc: motorFlc, XFMR_SIZES: XFMR_SIZES,
    voltageDrop: voltageDrop, minSection: minSection, elecFromKw: elecFromKw, elecFromCurrent: elecFromCurrent, STD_SECTIONS: STD_SECTIONS,
    pipeDrop: pipeDrop, pumpPower: pumpPower, motorTorque: motorTorque, syncSpeed: syncSpeed,
    pipeRe: pipeRe, valveCv: valveCv, residence: residence, dilution: dilution,
    conveyorCap: conveyorCap, taktTime: taktTime, siloVolume: siloVolume,
    pvYield: pvYield, offGrid: offGrid, windPower: windPower, boilerFuel: boilerFuel,
    steelWeight: steelWeight, thermalExpansion: thermalExpansion, stressFos: stressFos, beamDeflection: beamDeflection,
    bodLoad: bodLoad, runoffVolume: runoffVolume, ppmToMgm3: ppmToMgm3, farCoverage: farCoverage, rampSlope: rampSlope, rt60: rt60, paintQuantity: paintQuantity,
    coolingLoad: coolingLoad, ductSize: ductSize, airChanges: airChanges, chilledFlow: chilledFlow,
    pumpTdh: pumpTdh, fanLaws: fanLaws, beltDrive: beltDrive, chainDrive: chainDrive, bearingL10: bearingL10, lmtd: lmtd, STD_PULLEYS: STD_PULLEYS,
    tileQuantity: tileQuantity, plasterQuantity: plasterQuantity, generatorSize: generatorSize, GEN_SIZES: GEN_SIZES,
    convert: convert, UNITS: UNITS
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.EK = api;
})(typeof window !== 'undefined' ? window : this);
