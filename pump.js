(function () {
  var U = UI;
  function run() {
    U.mark('out');
    var ids = ['ppq', 'pph', 'ppr', 'ppe', 'ppm'], r = U.read(ids); if (!r.ok) return U.fail('out');
    var x = EK.pumpPower(r.v.ppq, r.v.pph, r.v.ppr, r.v.ppe, r.v.ppm); if (!x) return U.fail('out');
    var warn = []; if (x.motorStd === null) warn.push('w_pp_big');
    U.render('out', { title: 'pp_h1', inputs: U.inputs(ids), warn: warn, rows: [
      ['pp_o_hyd', U.fmt(x.hydraulic, 3)], ['pp_o_shaft', U.fmt(x.shaft, 3)], ['pp_o_in', U.fmt(x.input, 3)], ['pp_o_std', x.motorStd === null ? '-' : U.fmt(x.motorStd, 2, true)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () { var ids = ['ppq', 'pph', 'ppr', 'ppe', 'ppm']; ids.forEach(function (i) { U.$(i).value = ''; }); U.clearErr(ids); U.clear('out'); U.unmark('out'); };
  U.onLang(run);
})();
