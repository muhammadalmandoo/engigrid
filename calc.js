(function (root) {
  'use strict';
  var PI = Math.PI;
  function num(v) { var n = typeof v === 'number' ? v : parseFloat(String(v).replace(',', '.')); return n; }
  function bad(a) { for (var i = 0; i < a.length; i++) if (!isFinite(a[i])) return true; return false; }

  // Asphalt: length m, width m, thickness cm, density t/m3, waste %
  function asphalt(L, W, Tcm, density, wastePct) {
    if (bad([L, W, Tcm, density, wastePct]) || L <= 0 || W <= 0 || Tcm <= 0 || density <= 0 || wastePct < 0) return null;
    var area = L * W, vol = area * (Tcm / 100), volW = vol * (1 + wastePct / 100);
    return { area: area, volume: vol, volumeWithWaste: volW, tonnes: vol * density, tonnesWithWaste: volW * density };
  }

  // Concrete elements. dims in m. Returns volume in m3 (single and total with count and waste)
  function concrete(type, d, count, wastePct) {
    if (bad([count, wastePct]) || count < 1 || wastePct < 0) return null;
    var v;
    if (type === 'box') { // slab, footing, tie beam, beam: a x b x c
      if (bad([d.a, d.b, d.c]) || d.a <= 0 || d.b <= 0 || d.c <= 0) return null;
      v = d.a * d.b * d.c;
    } else if (type === 'round') { // circular column: diameter, height
      if (bad([d.dia, d.h]) || d.dia <= 0 || d.h <= 0) return null;
      v = PI * d.dia * d.dia / 4 * d.h;
    } else return null;
    var total = v * count;
    return { single: v, total: total, totalWithWaste: total * (1 + wastePct / 100) };
  }

  // Survey. Easting/Northing. Azimuth clockwise from North, 0..360
  function line(e1, n1, e2, n2) {
    if (bad([e1, n1, e2, n2])) return null;
    var dE = e2 - e1, dN = n2 - n1, dist = Math.sqrt(dE * dE + dN * dN);
    if (dist === 0) return { dE: 0, dN: 0, distance: 0, azimuth: null };
    var az = Math.atan2(dE, dN) * 180 / PI; if (az < 0) az += 360;
    return { dE: dE, dN: dN, distance: dist, azimuth: az };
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
  function parsePoints(text) {
    var out = [], lines = String(text).split(/\r?\n/);
    for (var i = 0; i < lines.length; i++) {
      var t = lines[i].trim(); if (!t) continue;
      var parts = t.split(/[\s,;]+/);
      if (parts.length < 2) return null;
      var e = parseFloat(parts[0]), n = parseFloat(parts[1]);
      if (!isFinite(e) || !isFinite(n)) return null;
      out.push([e, n]);
    }
    return out;
  }

  // Units: factor to base unit (m, m2, m3, kg). Exact definitions.
  var UNITS = {
    length: { mm: 0.001, cm: 0.01, m: 1, km: 1000, in: 0.0254, ft: 0.3048, yd: 0.9144, mi: 1609.344 },
    area: { 'cm²': 0.0001, 'm²': 1, ha: 10000, 'km²': 1e6, 'in²': 0.00064516, 'ft²': 0.09290304, 'yd²': 0.83612736, acre: 4046.8564224 },
    volume: { 'cm³': 1e-6, L: 0.001, 'm³': 1, 'in³': 1.6387064e-5, 'ft³': 0.028316846592, 'yd³': 0.764554857984, 'gal (US)': 0.003785411784 },
    mass: { g: 0.001, kg: 1, t: 1000, lb: 0.45359237, 'ton (US)': 907.18474 }
  };
  function convert(cat, v, from, to) {
    var t = UNITS[cat]; if (!t || !isFinite(v) || !(from in t) || !(to in t)) return null;
    return v * t[from] / t[to];
  }

  var api = { num: num, asphalt: asphalt, concrete: concrete, line: line, polygon: polygon, parsePoints: parsePoints, convert: convert, UNITS: UNITS };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.EK = api;
})(typeof window !== 'undefined' ? window : this);
