(function () {
  var U = UI, IDS = ['len', 'wid', 'tl', 'tw', 'gap', 'thk', 'waste', 'perbox'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.tileQuantity(v.len, v.wid, v.tl, v.tw, v.gap, v.thk, v.waste, v.perbox); if (!x) return U.fail('out');
    U.render('out', { title: 'tl_h1', inputs: U.inputs(IDS), warn: ['tl_w'], rows: [
      ['tl_o_area', U.fmt(x.area, 2)], ['tl_o_per', U.fmt(x.perM2, 2)], ['tl_o_net', U.fmt(x.tilesNet, 1)],
      ['tl_o_tiles', String(x.tiles)], ['tl_o_boxes', String(x.boxes)],
      ['tl_o_adh', U.fmt(x.adhesiveKg, 1)], ['tl_o_adhbags', String(x.adhesiveBags)], ['tl_o_grout', U.fmt(x.groutKg, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('len').value = 5; U.$('wid').value = 4; U.$('tl').value = 60; U.$('tw').value = 60;
    U.$('gap').value = 3; U.$('thk').value = 10; U.$('waste').value = 10; U.$('perbox').value = 4;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
