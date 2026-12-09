(function () {
  var U = UI, IDS = ['steam', 'fw', 'hst', 'eff', 'cv'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.boilerFuel(v.steam, v.fw, v.hst, v.eff, v.cv); if (!x) return U.fail('out');
    U.render('out', { title: 'bf_h1', inputs: U.inputs(IDS), rows: [
      ['bf_o_q', U.fmt(x.heatKw, 0)], ['bf_o_fk', U.fmt(x.fuelKw, 0)], ['bf_o_f', U.fmt(x.fuelM3h, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('steam').value = 1000; U.$('fw').value = 20; U.$('hst').value = 2700; U.$('eff').value = 85; U.$('cv').value = 35.5;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
