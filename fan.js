(function () {
  var U = UI, IDS = ['q', 'dp', 'kw', 'n1', 'n2'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.fanLaws(v.q, v.dp, v.kw, v.n1, v.n2); if (!x) return U.fail('out');
    U.render('out', { title: 'fan_h1', inputs: U.inputs(IDS), rows: [
      ['fan_o_ratio', U.fmt(x.ratio, 3)], ['fan_o_q2', U.fmt(x.q2, 0)], ['fan_o_dp2', U.fmt(x.dp2, 0)], ['fan_o_kw2', U.fmt(x.kw2, 3)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('q').value = 10000; U.$('dp').value = 500; U.$('kw').value = 2.2; U.$('n1').value = 1450; U.$('n2').value = 1740;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
