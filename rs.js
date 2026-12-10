(function () {
  var U = UI, IDS = ['rise', 'run'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.rampSlope(v.rise, v.run); if (!x) return U.fail('out');
    var key = x.passes ? 'rs_ok' : 'rs_no';
    var name = (typeof EKI !== 'undefined' && EKI.t) ? EKI.t(key) : key;
    U.render('out', { title: 'rs_h1', inputs: U.inputs(IDS), rows: [
      ['rs_o_p', U.fmt(x.percent, 2)], ['rs_o_ratio', '1 : ' + U.fmt(x.ratio, 2)], ['rs_o_deg', U.fmt(x.angle, 2)], ['rs_o_chk', name]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('rise').value = 500; U.$('run').value = 6000;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
