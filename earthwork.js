(function () {
  var U = UI;
  function run() {
    U.mark('out');
    var p = EK.parseSections(U.$('ew').value);
    if (p.error) { U.setErr('ew', EKI.t('e_ew_' + p.error.code).replace('{n}', p.error.line)); return U.fail('out'); }
    U.setErr('ew', '');
    var x = EK.earthwork(p.rows); if (!x) return U.fail('out');
    var warn = []; if (x.cut - x.fill > 1e-9) warn.push('w_surplus'); else if (x.fill - x.cut > 1e-9) warn.push('w_deficit');
    U.render('out', { title: 'w_h1', inputs: U.inputs(['ew']), warn: warn, rows: [['w_cut', U.fmt(x.cut, 2)], ['w_fill', U.fmt(x.fill, 2)], ['w_net', U.fmt(x.net, 2)], ['w_len', U.fmt(x.length, 2)], ['w_nsec', String(x.sections)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () { U.$('ew').value = ''; U.setErr('ew', ''); U.clear('out'); U.unmark('out'); };
  U.onLang(run);
})();
