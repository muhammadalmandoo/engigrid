(function () {
  var U = UI, IDS = ['thi', 'tho', 'tci', 'tco'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.lmtd(v.thi, v.tho, v.tci, v.tco, U.$('flow').value === 'counter'); if (!x) return U.fail('out');
    U.render('out', { title: 'lmtd_h1', inputs: U.inputs(IDS), warn: ['lmtd_w'], rows: [
      ['lmtd_o_d1', U.fmt(x.d1, 1)], ['lmtd_o_d2', U.fmt(x.d2, 1)], ['lmtd_o_lmtd', U.fmt(x.lmtd, 2)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('thi').value = 90; U.$('tho').value = 60; U.$('tci').value = 20; U.$('tco').value = 45; U.$('flow').value = 'counter';
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
