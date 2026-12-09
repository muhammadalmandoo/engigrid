(function () {
  var U = UI;
  function run() {
    U.mark('out');
    var ok = true, v0 = U.$('rl0').value, vc = U.$('rlc').value.trim();
    var c0 = EK.check(v0, {}); if (c0) { ok = false; U.setErr('rl0', U.errText(c0, {})); } else U.setErr('rl0', '');
    var close = null;
    if (vc !== '') { var cc = EK.check(vc, {}); if (cc) { ok = false; U.setErr('rlc', U.errText(cc, {})); } else { U.setErr('rlc', ''); close = EK.num(vc); } } else U.setErr('rlc', '');
    var p = EK.parseLevels(U.$('lv').value);
    if (p.error) { ok = false; U.setErr('lv', EKI.t('e_lv_' + p.error.code).replace('{n}', p.error.line)); } else U.setErr('lv', '');
    if (!ok) return U.fail('out');
    var r = EK.levels(p.rows, EK.num(v0)); if (!r) return U.fail('out');
    var rf = U.$('lm').value === 'rf', rows = [], n = 0;
    var spread = U.$('ld').value === 'eq' && close !== null, adj = spread ? EK.adjustLevels(p.rows, r.endRL - close) : null;
    r.rows.forEach(function (x) {
      n++;
      var lab = n + '. ' + x.t + ' ' + U.fmt(x.v, 3) + (x.cp ? ' (' + EKI.t('l_cp') + ')' : ''), val;
      if (rf) val = (x.rise !== null ? '+' + U.fmt(x.rise, 3) + ' ' + EKI.t('l_rise') + ', ' : x.fall !== null ? '-' + U.fmt(x.fall, 3) + ' ' + EKI.t('l_fall') + ', ' : '') + 'RL ' + U.fmt(x.rl, 3);
      else val = (x.hi !== null ? EKI.t('l_hi_s') + ' ' + U.fmt(x.hi, 3) + ', ' : '') + 'RL ' + U.fmt(x.rl, 3);
      if (adj) val += ', ' + EKI.t('l_adj') + ' RL ' + U.fmt(x.rl + adj[n - 1], 3);
      rows.push([lab, val]);
    });
    rows.push([EKI.t('l_sbs'), U.fmt(r.sumBS, 3)], [EKI.t('l_sfs'), U.fmt(r.sumFS, 3)], [EKI.t('l_diff'), U.fmt(r.diff, 3)], [EKI.t('l_net'), U.fmt(r.net, 3)],
      [EKI.t('l_chk'), EKI.t(r.ok ? 'l_chk_ok' : 'l_chk_bad')], [EKI.t('l_end'), U.fmt(r.endRL, 3)]);
    var warn = [];
    if (U.$('ld').value === 'eq' && close === null) warn.push('l_w_needclose');
    if (close !== null) { var m = r.endRL - close; rows.push([EKI.t('l_misc'), U.fmt(m, 3) + ' m (' + U.fmt(m * 1000, 1) + ' mm)']); if (Math.abs(m) > 1e-9) warn.push('l_w_misc'); }
    U.render('out', { title: 'l_h1', inputs: U.inputs(['rl0', 'rlc', 'lm', 'ld', 'lv']), warn: warn, raw: true, rows: rows });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () { U.$('rlc').value = ''; U.$('lv').value = ''; U.$('ld').value = 'no'; U.clearErr(['rl0', 'rlc', 'lv']); U.clear('out'); U.unmark('out'); };
  U.onLang(run);
})();
