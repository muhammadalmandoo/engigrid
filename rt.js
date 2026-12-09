(function () {
  var U = UI, IDS = ['vol', 'surf', 'alpha'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.rt60(v.vol, v.surf, v.alpha); if (!x) return U.fail('out');
    var key = x.rt >= 1.2 ? 'rt_live' : (x.rt >= 0.6 ? 'rt_neutral' : 'rt_dead');
    var name = (typeof EKI !== 'undefined' && EKI.t) ? EKI.t(key) : key;
    U.render('out', { title: 'rt_h1', inputs: U.inputs(IDS), rows: [
      ['rt_o_t', U.fmt(x.rt, 2)], ['rt_o_abs', U.fmt(x.absorption, 1)], ['rt_o_c', name]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('vol').value = 200; U.$('surf').value = 250; U.$('alpha').value = 0.1;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
