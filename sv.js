(function () {
  var U = UI, IDS = ['dia', 'h', 'cone', 'rho', 'fill'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.siloVolume(v.dia, v.h, v.cone, v.rho, v.fill); if (!x) return U.fail('out');
    U.render('out', { title: 'sv_h1', inputs: U.inputs(IDS), rows: [
      ['sv_o_ac', U.fmt(x.area, 3)], ['sv_o_vc', U.fmt(x.cylinder, 1)], ['sv_o_vk', U.fmt(x.cone, 2)],
      ['sv_o_vt', U.fmt(x.total, 1)], ['sv_o_vu', U.fmt(x.usable, 1)], ['sv_o_t', U.fmt(x.tonnes, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('dia').value = 3; U.$('h').value = 8; U.$('cone').value = 1.5; U.$('rho').value = 0.75; U.$('fill').value = 90;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
