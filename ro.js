(function () {
  var U = UI, IDS = ['area', 'rain', 'coef', 'dur'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.runoffVolume(v.area, v.rain, v.coef, v.dur); if (!x) return U.fail('out');
    U.render('out', { title: 'ro_h1', inputs: U.inputs(IDS), rows: [
      ['ro_o_v', U.fmt(x.volume, 1)], ['ro_o_l', U.fmt(x.litres, 0)], ['ro_o_i', U.fmt(x.intensity, 1)], ['ro_o_q', U.fmt(x.peak, 3)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('area').value = 2; U.$('rain').value = 30; U.$('coef').value = 0.6; U.$('dur').value = 1;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
