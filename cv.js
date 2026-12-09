(function () {
  var U = UI, IDS = ['flow', 'sg', 'dp'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.valveCv(v.flow, v.sg, v.dp); if (!x) return U.fail('out');
    U.render('out', { title: 'cv_h1', inputs: U.inputs(IDS), rows: [
      ['cv_o_cv', U.fmt(x.cv, 2)], ['cv_o_kv', U.fmt(x.kv, 2)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('flow').value = 20; U.$('sg').value = 1; U.$('dp').value = 1;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
