(function () {
  var U = UI, IDS = ['kw', 'pf', 'dem', 'spare', 'vsec', 'vpri'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, ph = U.$('ph').value === '1' ? 1 : 3;
    var x = EK.transformer(v.kw, v.pf, v.dem, v.spare, v.vsec, v.vpri, ph); if (!x) return U.fail('out');
    U.render('out', { title: 'tx_h1', inputs: U.inputs(IDS), warn: ['tx_w'], rows: [
      ['tx_o_load', U.fmt(x.loadKva, 1)], ['tx_o_need', U.fmt(x.needKva, 1)], ['tx_o_size', U.fmt(x.size, 1)],
      ['tx_o_load_pct', U.fmt(x.loading, 1)], ['tx_o_ipri', U.fmt(x.iPri, 2)], ['tx_o_isec', U.fmt(x.iSec, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    ['kw', 'pf', 'dem', 'spare', 'vsec', 'vpri'].forEach(function (i) { U.$(i).value = ''; });
    U.$('kw').value = 400; U.$('pf').value = 0.85; U.$('dem').value = 80; U.$('spare').value = 20;
    U.$('vsec').value = 400; U.$('vpri').value = 11; U.$('ph').value = '3'; U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
