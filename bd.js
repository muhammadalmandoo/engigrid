(function () {
  var U = UI, IDS = ['load', 'span', 'e', 'inertia'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.beamDeflection(v.load, v.span, v.e, v.inertia); if (!x) return U.fail('out');
    U.render('out', { title: 'bd_h1', inputs: U.inputs(IDS), rows: [
      ['bd_o_d', U.fmt(x.deflectionMm, 2)], ['bd_o_ratio', U.fmt(x.ratio, 0)], ['bd_o_m', U.fmt(x.moment, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('load').value = 10; U.$('span').value = 6; U.$('e').value = 200; U.$('inertia').value = 8000;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
