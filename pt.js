(function () {
  var U = UI, IDS = ['area', 'cov', 'coats', 'can'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.paintQuantity(v.area, v.cov, v.coats, v.can); if (!x) return U.fail('out');
    U.render('out', { title: 'pt_h1', inputs: U.inputs(IDS), rows: [
      ['pt_o_l', U.fmt(x.litres, 1)], ['pt_o_lc', U.fmt(x.litresWaste, 1)], ['pt_o_cans', String(x.cans)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('area').value = 120; U.$('cov').value = 10; U.$('coats').value = 2; U.$('can').value = 20;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
