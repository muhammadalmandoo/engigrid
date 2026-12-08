(function () {
  var U = UI;
  function a() {
    U.mark('out1');
    var r = U.read(['glat', 'glon']), zraw = U.$('gz').value.trim(), zone = null, ok = r.ok;
    if (zraw === '') U.setErr('gz', '');
    else {
      var zr = { min: 1, max: 60, integer: true }, code = EK.check(zraw, zr);
      if (code) { ok = false; U.setErr('gz', U.errText(code, zr)); } else { U.setErr('gz', ''); zone = EK.num(zraw); }
    }
    if (!ok) return U.fail('out1');
    var x = EK.toUTM(r.v.glat, r.v.glon, zone === null ? undefined : zone); if (!x) return U.fail('out1', 'e_g_out');
    var warn = []; if (zone !== null && zone !== EK.utmZone(r.v.glon)) warn.push('w_g_zone');
    if (x.easting < 100000 || x.easting > 900000) warn.push('w_g_edge');
    U.render('out1', { title: 'g_a', inputs: U.inputs(['glat', 'glon', 'gz']), warn: warn, rows: [
      ['g_o_zone', String(x.zone)], ['g_o_band', x.band], ['g_o_hem', EKI.t(x.hemisphere === 'N' ? 'g_hemN' : 'g_hemS')], ['g_o_e', U.fmt(x.easting, 2)], ['g_o_n', U.fmt(x.northing, 2)]] });
  }
  a.outId = 'out1';
  function b() {
    U.mark('out2');
    var r = U.read(['uz', 'ue', 'un']); if (!r.ok) return U.fail('out2');
    var hem = U.$('uh').value, x = EK.fromUTM(r.v.uz, hem, r.v.ue, r.v.un); if (!x) return U.fail('out2', 'e_g_out');
    var warn = []; if (r.v.ue < 100000 || r.v.ue > 900000) warn.push('w_g_edge');
    U.render('out2', { title: 'g_b', inputs: U.inputs(['uz', 'uh', 'ue', 'un']), warn: warn, rows: [['g_o_lat', U.fmt(x.lat, 8)], ['g_o_lon', U.fmt(x.lon, 8)]] });
  }
  b.outId = 'out2';
  U.$('go1').onclick = a; U.$('go2').onclick = b;
  U.$('clr1').onclick = function () { ['glat', 'glon', 'gz'].forEach(function (i) { U.$(i).value = ''; }); U.clearErr(['glat', 'glon', 'gz']); U.clear('out1'); U.unmark('out1'); };
  U.$('clr2').onclick = function () { ['uz', 'ue', 'un'].forEach(function (i) { U.$(i).value = ''; }); U.clearErr(['uz', 'ue', 'un']); U.clear('out2'); U.unmark('out2'); };
  U.onLang(a); U.onLang(b);
})();
