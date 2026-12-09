(function () {
  var U = UI, IDS = ['load', 'days', 'dod', 'v', 'psh'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.offGrid(v.load, v.days, v.dod, v.v, v.psh); if (!x) return U.fail('out');
    U.render('out', { title: 'og_h1', inputs: U.inputs(IDS), rows: [
      ['og_o_bank', U.fmt(x.bankKwh, 1)], ['og_o_ah', U.fmt(x.bankAh, 0)], ['og_o_pv', U.fmt(x.pvKwp, 2)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('load').value = 10; U.$('days').value = 2; U.$('dod').value = 80; U.$('v').value = 48; U.$('psh').value = 5;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
