(function () {
  var U = UI, IDS = ['flow', 'dia', 'rho', 'mu'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.conveyorCap(v.flow, v.dia, v.rho, v.mu); if (!x) return U.fail('out');
    U.render('out', { title: 'cvc_h1', inputs: U.inputs(IDS), rows: [
      ['cvc_o_a', U.fmt(x.area, 4)], ['cvc_o_q', U.fmt(x.volumePerHour, 1)], ['cvc_o_t', U.fmt(x.tonnesPerHour, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('flow').value = 1.5; U.$('dia').value = 800; U.$('rho').value = 1.6; U.$('mu').value = 0.09;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
