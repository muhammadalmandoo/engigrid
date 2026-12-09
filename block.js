(function () {
  var U = UI, IDS = ['len', 'hgt', 'open', 'blk_l', 'blk_h', 'blk_t', 'jt', 'mixc', 'mixs', 'bw'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.blockWall(v.len, v.hgt, v.open, v.blk_l, v.blk_h, v.blk_t, v.jt, v.mixc, v.mixs, v.bw); if (!x) return U.fail('out');
    U.render('out', { title: 'bw_h1', inputs: U.inputs(IDS), warn: ['bw_w'], rows: [
      ['bw_o_area', U.fmt(x.area, 2)], ['bw_o_per', U.fmt(x.perM2, 2)], ['bw_o_blocks', String(x.blocks)],
      ['bw_o_courses', String(x.courses)], ['bw_o_mortar', U.fmt(x.mortarWet, 3)], ['bw_o_dry', U.fmt(x.mortarDry, 3)],
      ['bw_o_cement', U.fmt(x.cementKg, 1)], ['bw_o_bags', U.fmt(x.bags, 2)], ['bw_o_sand', U.fmt(x.sandM3, 3)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    ['len', 'hgt', 'open'].forEach(function (i) { U.$(i).value = ''; });
    U.$('blk_l').value = 0.4; U.$('blk_h').value = 0.2; U.$('blk_t').value = 0.2; U.$('jt').value = 0.01;
    U.$('mixc').value = 1; U.$('mixs').value = 4; U.$('bw').value = 0;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
