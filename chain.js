(function () {
  var U = UI, IDS = ['kw', 'n1', 'n2', 'pitch'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.chainDrive(v.kw, v.n1, v.n2, v.pitch); if (!x) return U.fail('out');
    U.render('out', { title: 'chain_h1', inputs: U.inputs(IDS), rows: [
      ['chain_o_ratio', U.fmt(x.ratio, 3)], ['chain_o_z1', String(x.z1)], ['chain_o_z2', String(x.z2)], ['chain_o_actual', U.fmt(x.actual, 3)],
      ['chain_o_speed', U.fmt(x.speed, 2)], ['chain_o_tension', U.fmt(x.tension, 0)], ['chain_o_center', U.fmt(x.centerMm, 0)], ['chain_o_links', String(x.links)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('kw').value = 5.5; U.$('n1').value = 900; U.$('n2').value = 300; U.$('pitch').value = 15.875;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
