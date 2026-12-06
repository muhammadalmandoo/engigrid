(function () {
  var U = UI, IDS = ['len', 'wid', 'thk', 'den', 'waste'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.asphalt(v.len, v.wid, v.thk, v.den, v.waste); if (!x) return U.fail('out');
    U.render('out', { title: 'a_h1', inputs: U.inputs(IDS), warn: EK.asphaltWarnings(v.thk, v.den, v.waste), rows: [
      ['a_area', U.fmt(x.area, 2)], ['a_vol', U.fmt(x.volume)], ['a_volw', U.fmt(x.volumeWithWaste)], ['a_t', U.fmt(x.tonnes, 2)], ['a_tw', U.fmt(x.tonnesWithWaste, 2)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () { ['len', 'wid', 'thk'].forEach(function (i) { U.$(i).value = ''; }); U.$('waste').value = 0; U.clearErr(IDS); U.clear('out'); U.unmark('out'); };
  U.onLang(run);
})();
