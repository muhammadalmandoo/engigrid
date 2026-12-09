(function () {
  var U = UI, IDS = ['dia', 'wind', 'rho', 'cp'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.windPower(v.dia, v.wind, v.rho, v.cp); if (!x) return U.fail('out');
    U.render('out', { title: 'wp_h1', inputs: U.inputs(IDS), rows: [
      ['wp_o_a', U.fmt(x.area, 1)], ['wp_o_p', U.fmt(x.windKw, 1)], ['wp_o_out', U.fmt(x.outputKw, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('dia').value = 10; U.$('wind').value = 8; U.$('rho').value = 1.225; U.$('cp').value = 0.4;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
