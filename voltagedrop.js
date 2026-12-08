(function () {
  var U = UI;
  function run() {
    U.mark('out');
    var ids = ['vi', 'vl', 'vsec', 'vv', 'vpf', 'vmax'], r = U.read(ids); if (!r.ok) return U.fail('out');
    var sys = U.$('vs').value, mat = U.$('vm').value;
    var x = EK.voltageDrop(sys, mat, r.v.vi, r.v.vl, r.v.vsec, r.v.vv, r.v.vpf); if (!x) return U.fail('out');
    var m = EK.minSection(sys, mat, r.v.vi, r.v.vl, r.v.vv, r.v.vpf, r.v.vmax);
    var warn = ['w_vd_amp']; if (x.pct > r.v.vmax) warn.unshift('w_vd_over');
    var ms = !m || m.section === null ? EKI.t('vd_none') : U.fmt(m.section, 1, true) + ' mm² (' + U.fmt(m.pct, 2) + ' %)';
    U.render('out', { title: 'vd_h1', inputs: U.inputs(['vs', 'vm'].concat(ids)), warn: warn, rows: [
      ['vd_o_dv', U.fmt(x.dv, 2)], ['vd_o_pct', U.fmt(x.pct, 2)], ['vd_o_vl', U.fmt(x.vLoad, 1)], ['vd_o_min', ms]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () { var ids = ['vi', 'vl', 'vsec', 'vv', 'vpf', 'vmax']; ids.forEach(function (i) { U.$(i).value = ''; }); U.clearErr(ids); U.clear('out'); U.unmark('out'); };
  U.onLang(run);
})();
