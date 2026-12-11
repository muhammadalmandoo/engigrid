(function () {
  var U = UI, IDS = ['kw', 'pf', 'dem', 'margin'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.generatorSize(v.kw, v.pf, v.dem, v.margin); if (!x) return U.fail('out');
    U.render('out', { title: 'gn_h1', inputs: U.inputs(IDS), warn: ['gn_w'], rows: [
      ['gn_o_demkw', U.fmt(x.demandKw, 1)], ['gn_o_load', U.fmt(x.loadKva, 1)], ['gn_o_need', U.fmt(x.needKva, 1)],
      ['gn_o_size', U.fmt(x.size, 1)], ['gn_o_capkw', U.fmt(x.capacityKw, 1)], ['gn_o_loading', U.fmt(x.loading, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('kw').value = 80; U.$('pf').value = 0.8; U.$('dem').value = 80; U.$('margin').value = 25;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
