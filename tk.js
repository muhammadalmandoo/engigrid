(function () {
  var U = UI, IDS = ['avail', 'shifts', 'demand'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.taktTime(v.avail, v.shifts, v.demand); if (!x) return U.fail('out');
    U.render('out', { title: 'tk_h1', inputs: U.inputs(IDS), rows: [
      ['tk_o_h', U.fmt(x.hours, 2)], ['tk_o_s', U.fmt(x.taktSeconds, 1)], ['tk_o_m', U.fmt(x.taktSeconds / 60, 3)], ['tk_o_rate', U.fmt(x.ratePerHour, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('avail').value = 450; U.$('shifts').value = 2; U.$('demand').value = 1800;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
