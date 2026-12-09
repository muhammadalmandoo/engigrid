(function () {
  var U = UI;
  function run() {
    U.mark('out');
    var p = EK.parseGeo(U.$('gp').value);
    function bad(msg) { U.setErr('gp', msg); U.fail('out'); }
    if (p.error) return bad(EKI.t('e_h_' + p.error.code).replace('{n}', p.error.line));
    if (p.pts.length < 3) return bad(EKI.t('e_pmin'));
    var r = EK.geoPolygon(p.pts); if (!r) return bad(EKI.t('e_pmin'));
    if (r.area < 1e-6) return bad(EKI.t('e_pzero'));
    var planar = p.pts.map(function (q, i) { return [r.lons[i], q[0]]; });
    if (EK.selfIntersects(planar)) return bad(EKI.t('e_pcross'));
    U.setErr('gp', '');
    var warn = p.notes.slice();
    U.render('out', { title: 'h_h1', inputs: U.inputs(['gp']), warn: warn, rows: [['h_o_n', String(p.pts.length)], ['h_o_area', U.fmt(r.area, 2)], ['h_o_ha', U.fmt(r.area / 10000, 4)], ['h_o_acre', U.fmt(r.area / 4046.8564224, 4)], ['h_o_perim', U.fmt(r.perimeter, 2)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () { U.$('gp').value = ''; U.setErr('gp', ''); U.clear('out'); U.unmark('out'); };
  U.onLang(run);
})();
