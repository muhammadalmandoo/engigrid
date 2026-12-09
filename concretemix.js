(function () {
  var U = UI, IDS = ['mv', 'mc', 'ms', 'mg', 'mw', 'mx'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.mixMaterials(v.mv, v.mc, v.ms, v.mg, v.mw, v.mx); if (!x) return U.fail('out');
    U.render('out', { title: 'cm_h1', inputs: U.inputs(IDS), warn: ['cm_w'], rows: [
      ['cm_o_dry', U.fmt(x.dryVolume, 3)], ['cm_o_kg', U.fmt(x.cementKg, 1)], ['cm_o_bags', U.fmt(x.bags, 1)], ['cm_o_sand', U.fmt(x.sandM3, 3)], ['cm_o_grav', U.fmt(x.gravelM3, 3)], ['cm_o_water', U.fmt(x.waterL, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () { ['mv'].forEach(function (i) { U.$(i).value = ''; }); U.$('mc').value = 1; U.$('ms').value = 2; U.$('mg').value = 4; U.$('mw').value = 0.5; U.$('mx').value = 0; U.clearErr(IDS); U.clear('out'); U.unmark('out'); };
  U.onLang(run);
})();
