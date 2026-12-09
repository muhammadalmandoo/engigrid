(function () {
  var U = UI, IDS = ['kw', 'sf', 'n1', 'n2', 'c'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.beltDrive(v.kw, v.sf, v.n1, v.n2, v.c);
    if (!x) { U.render('out', { title: 'belt_h1', inputs: U.inputs(IDS), warn: ['belt_w'], rows: [] }); return; }
    U.render('out', { title: 'belt_h1', inputs: U.inputs(IDS), rows: [
      ['belt_o_design', U.fmt(x.design, 2)], ['belt_o_ratio', U.fmt(x.ratio, 3)], ['belt_o_d1', U.fmt(x.d1, 0)], ['belt_o_d2', U.fmt(x.d2, 0)],
      ['belt_o_speed', U.fmt(x.speed, 2)], ['belt_o_len', U.fmt(x.length, 1)], ['belt_o_arc', U.fmt(x.arc, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('kw').value = 7.5; U.$('sf').value = 1.2; U.$('n1').value = 1450; U.$('n2').value = 580; U.$('c').value = 600;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
