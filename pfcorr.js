(function () {
  var U = UI, IDS = ['p', 'pf1', 'pf2', 'v', 'f'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, ph = U.$('ph').value === '1' ? 1 : 3;
    var x = EK.pfCorrect(v.p, v.pf1, v.pf2, v.v, v.f, ph); if (!x) return U.fail('out');
    U.render('out', { title: 'pf_h1', inputs: U.inputs(IDS), warn: ['pf_w'], rows: [
      ['pf_o_s1', U.fmt(x.s1, 2)], ['pf_o_s2', U.fmt(x.s2, 2)], ['pf_o_q1', U.fmt(x.q1, 2)], ['pf_o_q2', U.fmt(x.q2, 2)],
      ['pf_o_qc', U.fmt(x.qc, 2)], ['pf_o_c', U.fmt(x.capStar * 1e6, 0)], ['pf_o_cp', ph === 3 ? U.fmt(x.capDelta * 1e6, 0) : '—'],
      ['pf_o_i1', U.fmt(x.i1, 1)], ['pf_o_i2', U.fmt(x.i2, 1)], ['pf_o_red', U.fmt(x.redPct, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    ['p', 'pf1', 'pf2', 'v', 'f'].forEach(function (i) { U.$(i).value = ''; });
    U.$('p').value = 100; U.$('pf1').value = 0.8; U.$('pf2').value = 0.95; U.$('v').value = 400; U.$('f').value = 50;
    U.$('ph').value = '3'; U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
