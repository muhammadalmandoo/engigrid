(function () {
  var U = UI, IDS = ['flow', 'dia', 'rho', 'mu'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.pipeRe(v.flow, v.dia, v.rho, v.mu); if (!x) return U.fail('out');
    var key = { laminar: 're_laminar', transitional: 're_trans', turbulent: 're_turb' }[x.regime];
    var name = (typeof EKI !== 'undefined' && EKI.t) ? EKI.t(key) : x.regime;
    U.render('out', { title: 're_h1', inputs: U.inputs(IDS), rows: [
      ['re_o_area', U.fmt(x.area, 5)], ['re_o_v', U.fmt(x.velocity, 3)], ['re_o_re', U.fmt(x.re, 0)], ['re_o_reg', name]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('flow').value = 10; U.$('dia').value = 100; U.$('rho').value = 1000; U.$('mu').value = 0.001;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
