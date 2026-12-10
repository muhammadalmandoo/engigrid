(function () {
  var U = UI, IDS = ['rise_total', 'riser_t', 'tread', 'width', 'sw'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.stairs(v.rise_total, v.riser_t, v.tread, v.width, v.sw); if (!x) return U.fail('out');
    var warn = []; if (x.comfort < 0.6 || x.comfort > 0.64) warn.push('stair_w_comfort');
    U.render('out', { title: 'stair_h1', inputs: U.inputs(IDS), warn: warn.concat(['stair_w']), rows: [
      ['stair_o_risers', String(x.risers)], ['stair_o_riser', U.fmt(x.riser, 4)], ['stair_o_treads', String(x.treads)],
      ['stair_o_going', U.fmt(x.going, 3)], ['stair_o_pitch', U.fmt(x.pitch, 2)], ['stair_o_stringer', U.fmt(x.stringer, 3)],
      ['stair_o_comfort', U.fmt(x.comfort, 3)], ['stair_o_vol', U.fmt(x.volume, 3)], ['stair_o_volw', U.fmt(x.volumeWithWaste, 3)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    ['rise_total'].forEach(function (i) { U.$(i).value = ''; });
    U.$('riser_t').value = 0.17; U.$('tread').value = 0.28; U.$('width').value = 1.2; U.$('sw').value = 0;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
