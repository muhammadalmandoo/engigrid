(function () {
  var U = UI, IDS = ['cin', 'ct', 'flow'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.dilution(v.cin, v.ct, v.flow);
    if (!x) { U.render('out', { title: 'dil_h1', inputs: U.inputs(IDS), warn: ['dil_w'], rows: [] }); return; }
    U.render('out', { title: 'dil_h1', inputs: U.inputs(IDS), rows: [
      ['dil_o_ratio', U.fmt(x.ratio, 2)], ['dil_o_dil', U.fmt(x.dilFlow, 1)], ['dil_o_total', U.fmt(x.total, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('cin').value = 500; U.$('ct').value = 50; U.$('flow').value = 100;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
