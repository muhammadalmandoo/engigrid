(function () {
  var U = UI, TABS = [['tl', 'pl'], ['tf', 'pf'], ['tp', 'pp'], ['ta', 'pa']];
  function tab(id) {
    TABS.forEach(function (t) { U.$(t[1]).hidden = t[0] !== id; U.$(t[0]).className = 'btn' + (t[0] === id ? '' : ' sec'); U.$(t[0]).setAttribute('aria-pressed', t[0] === id ? 'true' : 'false'); });
  }
  TABS.forEach(function (t) { U.$(t[0]).onclick = function () { tab(t[0]); }; });
  function azRows(az, withBack) {
    var d = EK.angleAll(az), b = EK.bearing(az);
    var btxt = (b.ns && b.ew) ? b.ns + ' ' + EK.fmtDMS(b.deg, 2) + ' ' + b.ew : (b.ns || b.ew);
    var rows = [['s_az', U.fmt(az, 4) + '°'], ['s_az_dms', d.dms], ['s_az_gon', U.fmt(d.gon, 4) + ' gon'], ['s_bearing', btxt]];
    if (withBack) rows.push(['s_baz', U.fmt(EK.normAz(az + 180), 4) + '°']);
    return rows;
  }
  // 1. Inverse
  var I1 = ['e1', 'n1', 'e2', 'n2'];
  function inverse() {
    U.mark('out1');
    var r = U.read(I1); if (!r.ok) return U.fail('out1');
    var v = r.v, x = EK.line(v.e1, v.n1, v.e2, v.n2); if (!x) return U.fail('out1');
    var rows = [['s_dE', U.fmt(x.dE)], ['s_dN', U.fmt(x.dN)], ['s_dist', U.fmt(x.distance)]];
    var warn = [];
    if (x.azimuth === null) warn.push('s_same'); else rows = rows.concat(azRows(x.azimuth, true));
    U.render('out1', { title: 's_line', inputs: U.inputs(I1), rows: rows, warn: warn });
  }
  inverse.outId = 'out1';
  U.$('go1').onclick = inverse;
  U.$('clr1').onclick = function () { I1.forEach(function (i) { U.$(i).value = ''; }); U.clearErr(I1); U.clear('out1'); U.unmark('out1'); };
  U.onLang(inverse);
  // 2. Forward
  var I3 = ['fe', 'fn', 'fd'];
  function forward() {
    U.mark('out3');
    var r = U.read(I3), unit = U.$('fazu').value, az = EK.azToDeg(U.$('faz').value, unit), ok = r.ok;
    if (az === null) { ok = false; U.setErr('faz', EKI.t('e_az_' + unit)); } else U.setErr('faz', '');
    if (!ok) return U.fail('out3');
    var x = EK.forward(r.v.fe, r.v.fn, az, r.v.fd); if (!x) return U.fail('out3');
    var I = U.inputs(I3.concat(['faz', 'fazu']));
    U.render('out3', { title: 's_fwd', inputs: I, rows: [['s_e2', U.fmt(x.e, 4)], ['s_n2', U.fmt(x.n, 4)], ['s_dE', U.fmt(x.dE, 4)], ['s_dN', U.fmt(x.dN, 4)], ['s_az', U.fmt(az, 4) + '°']] });
  }
  forward.outId = 'out3';
  U.$('go3').onclick = forward;
  U.$('clr3').onclick = function () { I3.concat(['faz']).forEach(function (i) { U.$(i).value = ''; }); U.clearErr(I3.concat(['faz'])); U.clear('out3'); U.unmark('out3'); };
  U.onLang(forward);
  // 3. Polygon
  function poly() {
    U.mark('out2');
    var p = EK.parsePointsEx(U.$('pts').value);
    function bad(msg) { U.setErr('pts', msg); U.fail('out2'); }
    if (p.error) return bad(EKI.t('e_pline_' + p.error.code).replace('{n}', p.error.line));
    if (p.pts.length < 3) return bad(EKI.t('e_pmin'));
    var r = EK.polygon(p.pts); if (!r) return bad(EKI.t('e_pmin'));
    var issue = EK.polygonIssue(p.pts);
    if (issue) return bad(EKI.t('e_p' + issue));
    U.setErr('pts', '');
    var warn = p.notes.slice();
    U.render('out2', { title: 's_poly', inputs: U.inputs(['pts']), warn: warn, rows: [['s_pts_n', String(p.pts.length)], ['s_parea', U.fmt(r.area)], ['s_pperim', U.fmt(r.perimeter)], ['s_parea_ha', U.fmt(r.area / 10000, 4)]] });
  }
  poly.outId = 'out2';
  U.$('go2').onclick = poly; U.onLang(poly);
  U.$('pex').onclick = function () { U.$('pts').value = '0,0\n10,0\n10,5\n0,5'; U.setErr('pts', ''); U.clear('out2'); U.unmark('out2'); };
  // 4. Angle converter
  function ang() {
    U.mark('out4');
    var unit = U.$('avu').value, txt = U.$('av').value, deg;
    if (EK.check(unit === 'dms' ? '0' : txt, {}) === null && unit !== 'dms') deg = EK.toDeg(EK.num(txt), unit);
    else if (unit === 'dms') { deg = EK.parseDMS(txt); if (deg === null) deg = NaN; }
    else deg = NaN;
    if (!isFinite(deg) || Math.abs(deg) > 1e7) { U.setErr('av', EKI.t('e_ang')); return U.fail('out4'); }
    U.setErr('av', '');
    var a = EK.angleAll(deg);
    U.render('out4', { title: 's_ang', inputs: U.inputs(['av', 'avu']), rows: [['s_a_deg', U.fmt(a.deg, 6, true) + '°'], ['s_a_dms', a.dms], ['s_a_gon', U.fmt(a.gon, 6, true) + ' gon'], ['s_a_rad', U.fmt(a.rad, 8, true) + ' rad']] });
  }
  ang.outId = 'out4';
  U.$('go4').onclick = ang;
  U.$('clr4').onclick = function () { U.$('av').value = ''; U.setErr('av', ''); U.clear('out4'); U.unmark('out4'); };
  U.onLang(ang);
  tab('tl');
})();
