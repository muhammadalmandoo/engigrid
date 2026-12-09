(function () {
  var U = UI, IDS = ['s'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var x = EK.earthConductor(r.v.s); if (!x) return U.fail('out');
    U.render('out', { title: 'ec_h1', inputs: U.inputs(IDS), warn: ['ec_w'], rows: [
      ['ec_o_need', U.fmt(x.need, 1)], ['ec_o_size', U.fmt(x.size, 1)], ['ec_o_ratio', U.fmt(x.ratio * 100, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () { U.$('s').value = '95'; U.clearErr(IDS); U.clear('out'); U.unmark('out'); };
  U.onLang(run);
})();
