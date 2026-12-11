(function () {
  var U = UI, IDS = ['area', 'thk', 'mixc', 'mixs', 'waste'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.plasterQuantity(v.area, v.thk, v.mixc, v.mixs, v.waste); if (!x) return U.fail('out');
    U.render('out', { title: 'pl_h1', inputs: U.inputs(IDS), warn: ['pl_w'], rows: [
      ['pl_o_wet', U.fmt(x.wetVolume, 3)], ['pl_o_dry', U.fmt(x.dryVolume, 3)],
      ['pl_o_cement', U.fmt(x.cementKg, 1)], ['pl_o_bags', U.fmt(x.bags, 2)], ['pl_o_sand', U.fmt(x.sandM3, 3)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('area').value = 50; U.$('thk').value = 12; U.$('mixc').value = 1; U.$('mixs').value = 4; U.$('waste').value = 0;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
