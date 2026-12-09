(function () {
  var U = UI, IDS = ['vol', 'flow'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.airChanges(v.vol, v.flow); if (!x) return U.fail('out');
    U.render('out', { title: 'ach_h1', inputs: U.inputs(IDS), rows: [
      ['ach_o_ach', U.fmt(x.ach, 2)], ['ach_o_lps', U.fmt(x.lps, 0)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('vol').value = 300; U.$('flow').value = 1200;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
