(function () {
  var U = UI, IDS = ['ppm', 'mw', 'temp'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.ppmToMgm3(v.ppm, v.mw, v.temp); if (!x) return U.fail('out');
    U.render('out', { title: 'pm_h1', inputs: U.inputs(IDS), rows: [
      ['pm_o_mg', U.fmt(x.mgm3, 1)], ['pm_o_vm', U.fmt(x.vm, 3)], ['pm_o_mgp', U.fmt(x.back, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('ppm').value = 100; U.$('mw').value = 64; U.$('temp').value = 0;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
