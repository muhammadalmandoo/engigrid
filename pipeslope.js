(function () {
  var U = UI;
  function a() {
    U.mark('out1');
    var r = U.read(['pu', 'pd', 'pl']); if (!r.ok) return U.fail('out1');
    var x = EK.pipeSlope(r.v.pu, r.v.pd, r.v.pl); if (!x) return U.fail('out1');
    var warn = []; if (x.fall < 0) warn.push('w_q_back'); else if (x.fall === 0) warn.push('w_q_flat');
    U.render('out1', { title: 'q_a', inputs: U.inputs(['pu', 'pd', 'pl']), warn: warn, rows: [
      ['q_o_fall', U.fmt(x.fall, 3)], ['q_o_pct', U.fmt(x.percent, 3)], ['q_o_pm', U.fmt(x.permille, 2)], ['q_o_ratio', x.ratio === null ? '-' : '1 : ' + U.fmt(x.ratio, 1, true)]] });
  }
  a.outId = 'out1';
  function b() {
    U.mark('out2');
    var r = U.read(['pdm', 'ps', 'pn', 'pyd']); if (!r.ok) return U.fail('out2');
    var part = r.v.pyd < 100, x = part ? EK.manningPartial(r.v.pdm, r.v.ps, r.v.pn, r.v.pyd) : EK.manningFull(r.v.pdm, r.v.ps, r.v.pn); if (!x) return U.fail('out2');
    var warn = []; if (x.velocity < 0.6) warn.push('w_q_slow'); else if (x.velocity > 3) warn.push('w_q_fast');
    U.render('out2', { title: 'q_b', inputs: U.inputs(['pdm', 'ps', 'pn', 'pyd']), warn: warn.concat(part ? ['w_q_part'] : []), rows: [['q_o_v', U.fmt(x.velocity, 3)], ['q_o_q', U.fmt(x.flowLps, 2)], ['q_o_qh', U.fmt(x.flowM3h, 2)]].concat(part ? [['q_o_y', U.fmt(x.depthMm, 1)], ['q_o_fp', U.fmt(x.flowPctOfFull, 1)]] : []) });
  }
  b.outId = 'out2';
  U.$('go1').onclick = a; U.$('go2').onclick = b;
  U.$('clr1').onclick = function () { ['pu', 'pd', 'pl'].forEach(function (i) { U.$(i).value = ''; }); U.clearErr(['pu', 'pd', 'pl']); U.clear('out1'); U.unmark('out1'); };
  U.$('clr2').onclick = function () { ['pdm', 'ps', 'pn'].forEach(function (i) { U.$(i).value = ''; }); U.$('pyd').value = 100; U.clearErr(['pdm', 'ps', 'pn', 'pyd']); U.clear('out2'); U.unmark('out2'); };
  U.onLang(a); U.onLang(b);
})();
