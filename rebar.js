(function () {
  var U = UI, IDS = ['rd', 'rl', 'rn', 'rw'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.rebar(v.rd, v.rl, v.rn, v.rw); if (!x) return U.fail('out');
    U.render('out', { title: 'r_h1', inputs: U.inputs(IDS), warn: (v.rd < 6 || v.rd > 40) ? ['r_w_dia'] : [], rows: [
      ['r_kgm', U.fmt(x.kgPerM, 3)], ['r_tlen', U.fmt(x.totalLength, 2)], ['r_wt', U.fmt(x.weight, 2)], ['r_wtw', U.fmt(x.weightWithWaste, 2)], ['r_wtt', U.fmt(x.tonnesWithWaste, 3)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () { ['rd', 'rl', 'rn'].forEach(function (i) { U.$(i).value = ''; }); U.$('rw').value = 0; U.clearErr(IDS); U.clear('out'); U.unmark('out'); };
  U.onLang(run);
})();
