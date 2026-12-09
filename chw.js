(function () {
  var U = UI, IDS = ['kw', 'dT'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.chilledFlow(v.kw, v.dT); if (!x) return U.fail('out');
    U.render('out', { title: 'chw_h1', inputs: U.inputs(IDS), rows: [
      ['chw_o_lps', U.fmt(x.lps, 2)], ['chw_o_m3h', U.fmt(x.m3h, 2)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('kw').value = 100; U.$('dT').value = 6;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
