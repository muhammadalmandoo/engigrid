(function () {
  var U = UI, IDS = ['c', 'p', 'rpm', 'hours'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.bearingL10(v.c, v.p, v.rpm, v.hours); if (!x) return U.fail('out');
    U.render('out', { title: 'brg_h1', inputs: U.inputs(IDS), rows: [
      ['brg_o_ratio', U.fmt(x.ratio, 2)], ['brg_o_rev', U.fmt(x.revM, 1)], ['brg_o_hours', U.fmt(x.hours, 0)],
      ['brg_o_need', x.needC === null ? '-' : U.fmt(x.needC, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('c').value = 30; U.$('p').value = 5; U.$('rpm').value = 1500; U.$('hours').value = 20000;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
