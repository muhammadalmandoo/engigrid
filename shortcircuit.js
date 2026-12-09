(function () {
  var U = UI, IDS = ['kva', 'z', 'v', 'zc'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.shortCircuit(v.kva, v.z, v.v, v.zc); if (!x) return U.fail('out');
    U.render('out', { title: 'sc_h1', inputs: U.inputs(IDS), warn: ['sc_w'], rows: [
      ['sc_o_zt', U.fmt(x.zt * 1000, 2)], ['sc_o_isc1', U.fmt(x.isc1 / 1000, 2)], ['sc_o_mva1', U.fmt(x.mva1, 2)],
      ['sc_o_ztot', U.fmt(x.ztot * 1000, 2)], ['sc_o_isc2', U.fmt(x.isc2 / 1000, 2)], ['sc_o_mva2', U.fmt(x.mva2, 2)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    ['kva', 'z', 'v', 'zc'].forEach(function (i) { U.$(i).value = ''; });
    U.$('kva').value = 1000; U.$('z').value = 6; U.$('v').value = 400; U.$('zc').value = 0;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
