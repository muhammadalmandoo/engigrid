(function () {
  var U = UI, IDS = ['vol', 'flow'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.residence(v.vol, v.flow); if (!x) return U.fail('out');
    U.render('out', { title: 'res_h1', inputs: U.inputs(IDS), rows: [
      ['res_o_h', U.fmt(x.hours, 3)], ['res_o_min', U.fmt(x.minutes, 1)], ['res_o_day', U.fmt(x.volumePerDay, 0)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('vol').value = 50; U.$('flow').value = 100;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
