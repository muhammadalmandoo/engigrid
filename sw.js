(function () {
  var U = UI, IDS = ['area', 'len', 'rho', 'qty'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.steelWeight(v.area, v.len, v.rho, v.qty); if (!x) return U.fail('out');
    U.render('out', { title: 'sw_h1', inputs: U.inputs(IDS), rows: [
      ['sw_o_am', U.fmt(x.area, 5)], ['sw_o_w', U.fmt(x.weight, 1)], ['sw_o_total', U.fmt(x.total, 1)], ['sw_o_ton', U.fmt(x.tonnes, 3)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('area').value = 50; U.$('len').value = 6; U.$('rho').value = 7850; U.$('qty').value = 1;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
