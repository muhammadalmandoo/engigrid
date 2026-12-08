(function () {
  var U = UI;
  function run() {
    U.mark('out');
    var ids = ['pdd', 'pdl', 'pdq', 'pde', 'pdr', 'pdm'], r = U.read(ids); if (!r.ok) return U.fail('out');
    var x = EK.pipeDrop(r.v.pdd, r.v.pdl, r.v.pdq, r.v.pde, r.v.pdr, r.v.pdm); if (!x) return U.fail('out');
    var warn = [];
    if (x.regime === 'trans') warn.push('w_pd_trans');
    if (x.regime === 'turb' && (x.reynolds < 5000 || x.relRough > 0.01)) warn.push('w_pd_range');
    if (x.velocity > 3) warn.push('w_pd_fast');
    U.render('out', { title: 'pd_h1', inputs: U.inputs(ids), warn: warn, rows: [
      ['pd_o_v', U.fmt(x.velocity, 3)], ['pd_o_re', U.fmt(x.reynolds, 0)], ['pd_o_reg', EKI.t('pd_r_' + x.regime)], ['pd_o_f', U.fmt(x.friction, 4)], ['pd_o_dp', U.fmt(x.dpKPa, 3)], ['pd_o_h', U.fmt(x.headM, 3)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () { var ids = ['pdd', 'pdl', 'pdq', 'pde', 'pdr', 'pdm']; ids.forEach(function (i) { U.$(i).value = ''; }); U.clearErr(ids); U.clear('out'); U.unmark('out'); };
  U.onLang(run);
})();
