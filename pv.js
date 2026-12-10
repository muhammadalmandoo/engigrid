(function () {
  var U = UI, IDS = ['kwp', 'psh', 'pr'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.pvYield(v.kwp, v.psh, v.pr); if (!x) return U.fail('out');
    U.render('out', { title: 'pvy_h1', inputs: U.inputs(IDS), rows: [
      ['pvy_o_day', U.fmt(x.daily, 1)], ['pvy_o_mon', U.fmt(x.monthly, 0)], ['pvy_o_year', U.fmt(x.yearly, 0)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('kwp').value = 5; U.$('psh').value = 5; U.$('pr').value = 80;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
