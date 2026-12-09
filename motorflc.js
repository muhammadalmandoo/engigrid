(function () {
  var U = UI, IDS = ['kw', 'v', 'pf', 'eff'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, ph = U.$('ph').value === '1' ? 1 : 3;
    var x = EK.motorFlc(v.kw, v.v, v.pf, v.eff, ph); if (!x) return U.fail('out');
    U.render('out', { title: 'mf_h1', inputs: U.inputs(IDS), warn: ['mf_w'], rows: [
      ['mf_o_kw', U.fmt(x.inputKw, 2)], ['mf_o_kva', U.fmt(x.kva, 2)], ['mf_o_i', U.fmt(x.current, 2)],
      ['mf_o_loss', U.fmt(x.losses, 2)], ['mf_o_hp', U.fmt(x.hp, 2)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    ['kw', 'v', 'pf', 'eff'].forEach(function (i) { U.$(i).value = ''; });
    U.$('kw').value = 15; U.$('v').value = 400; U.$('pf').value = 0.86; U.$('eff').value = 91; U.$('ph').value = '3';
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
