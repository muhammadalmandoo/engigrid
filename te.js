(function () {
  var U = UI, IDS = ['len', 'dt', 'alpha'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.thermalExpansion(v.len, v.dt, v.alpha); if (!x) return U.fail('out');
    U.render('out', { title: 'te_h1', inputs: U.inputs(IDS), rows: [
      ['te_o_dl', U.fmt(x.changeMm, 2)], ['te_o_new', U.fmt(x.newLength, 4)], ['te_o_strain', U.fmt(x.strain, 3)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('len').value = 20; U.$('dt').value = 40; U.$('alpha').value = 12;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
