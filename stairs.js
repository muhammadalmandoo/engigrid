(function () {
  var U = UI, IDS = ['rise_total', 'riser_t', 'tread', 'width', 'sw'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.stairs(v.rise_total, v.riser_t, v.tread, v.width, v.sw); if (!x) return U.fail('out');
    var warn = []; if (x.comfort < 0.6 || x.comfort > 0.64) warn.push('st_w_comfort');
    U.render('out', { title: 'st_h1', inputs: U.inputs(IDS), warn: warn.concat(['st_w']), rows: [
      ['st_o_risers', String(x.risers)], ['st_o_riser', U.fmt(x.riser, 4)], ['st_o_treads', String(x.treads)],
      ['st_o_going', U.fmt(x.going, 3)], ['st_o_pitch', U.fmt(x.pitch, 2)], ['st_o_stringer', U.fmt(x.stringer, 3)],
      ['st_o_comfort', U.fmt(x.comfort, 3)], ['st_o_vol', U.fmt(x.volume, 3)], ['st_o_volw', U.fmt(x.volumeWithWaste, 3)]] });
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
