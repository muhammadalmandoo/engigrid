(function () {
  var U = UI, IDS = ['plot', 'foot', 'floor'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.farCoverage(v.plot, v.foot, v.floor); if (!x) return U.fail('out');
    U.render('out', { title: 'fa_h1', inputs: U.inputs(IDS), rows: [
      ['fa_o_far', U.fmt(x.far, 2)], ['fa_o_cov', U.fmt(x.coverage, 1)], ['fa_o_fl', U.fmt(x.floors, 2)], ['fa_o_open', U.fmt(x.open, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('plot').value = 1000; U.$('foot').value = 400; U.$('floor').value = 1600;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
