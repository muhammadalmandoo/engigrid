(function () {
  var U = UI, IDS = ['area', 'u', 'dT', 'persons', 'light', 'equip', 'vent'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.coolingLoad(v.area, v.u, v.dT, v.persons, v.light, v.equip, v.vent); if (!x) return U.fail('out');
    U.render('out', { title: 'cool_h1', inputs: U.inputs(IDS), rows: [
      ['cool_o_fabric', U.fmt(x.fabric, 0)], ['cool_o_sens', U.fmt(x.sens, 0)], ['cool_o_lat', U.fmt(x.lat, 0)],
      ['cool_o_total', U.fmt(x.kw, 2)], ['cool_o_shr', U.fmt(x.shr, 2)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('area').value = 100; U.$('u').value = 1.5; U.$('dT').value = 10; U.$('persons').value = 10;
    U.$('light').value = 1000; U.$('equip').value = 2000; U.$('vent').value = 50;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
