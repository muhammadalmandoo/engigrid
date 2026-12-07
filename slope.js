(function () {
  var U = UI;
  function show(outId, title, inputs, x) {
    var dir = x.rise > 0 ? EKI.t('k_up') : x.rise < 0 ? EKI.t('k_down') : EKI.t('k_flat');
    U.render(outId, { title: title, inputs: inputs, raw: true, rows: [
      [EKI.t('k_o_pct'), U.fmt(x.percent, 3) + ' (' + dir + ')'], [EKI.t('k_o_deg'), U.fmt(x.angleDeg, 4)],
      [EKI.t('k_o_ratio'), x.ratio === null ? '-' : '1 : ' + U.fmt(x.ratio, 2, true)], [EKI.t('k_o_rise'), U.fmt(x.rise, 3)], [EKI.t('k_o_len'), U.fmt(x.slopedLength, 3)]] });
  }
  function a() {
    U.mark('out1');
    var r = U.read(['sr', 'sv']); if (!r.ok) return U.fail('out1');
    var x = EK.slope(r.v.sr, r.v.sv); if (!x) return U.fail('out1');
    show('out1', 'k_a', U.inputs(['sr', 'sv']), x);
  }
  a.outId = 'out1';
  function b() {
    U.mark('out2');
    var r = U.read(['sp', 'sd']); if (!r.ok) return U.fail('out2');
    var x = EK.slope(r.v.sd, r.v.sp / 100 * r.v.sd); if (!x) return U.fail('out2');
    show('out2', 'k_b', U.inputs(['sp', 'sd']), x);
  }
  b.outId = 'out2';
  U.$('go1').onclick = a; U.$('go2').onclick = b;
  U.$('clr1').onclick = function () { ['sr', 'sv'].forEach(function (i) { U.$(i).value = ''; }); U.clearErr(['sr', 'sv']); U.clear('out1'); U.unmark('out1'); };
  U.$('clr2').onclick = function () { ['sp', 'sd'].forEach(function (i) { U.$(i).value = ''; }); U.clearErr(['sp', 'sd']); U.clear('out2'); U.unmark('out2'); };
  U.onLang(a); U.onLang(b);
})();
