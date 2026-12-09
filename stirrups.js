(function () {
  var U = UI, IDS = ['col_h', 'sp', 'cb', 'ch', 'cover', 'sdia', 'ncol', 'sr_waste'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.stirrups(v.col_h, v.sp, v.cb, v.ch, v.cover, v.sdia, v.ncol, v.sr_waste); if (!x) return U.fail('out');
    U.render('out', { title: 'str_h1', inputs: U.inputs(IDS), warn: ['str_w'], rows: [
      ['str_o_count', String(x.count)], ['str_o_perim', U.fmt(x.perimeter, 3)], ['str_o_hooks', U.fmt(x.hooks, 3)],
      ['str_o_cut', U.fmt(x.cutLength, 3)], ['str_o_kgm', U.fmt(x.kgPerM, 3)], ['str_o_per', U.fmt(x.kgPerStirrup, 3)],
      ['str_o_len', U.fmt(x.totalLength, 2)], ['str_o_kg', U.fmt(x.weight, 2)], ['str_o_kgw', U.fmt(x.weightWithWaste, 2)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    ['col_h', 'cb', 'ch'].forEach(function (i) { U.$(i).value = ''; });
    U.$('sp').value = 0.15; U.$('cover').value = 0.04; U.$('sdia').value = 8; U.$('ncol').value = 1; U.$('sr_waste').value = 0;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
