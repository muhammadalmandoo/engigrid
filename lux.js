(function () {
  var U = UI, IDS = ['l', 'w', 'lux', 'lm', 'uf', 'mf', 'watts'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.lighting(v.l, v.w, v.lux, v.lm, v.uf, v.mf, v.watts); if (!x) return U.fail('out');
    U.render('out', { title: 'lx_h1', inputs: U.inputs(IDS), warn: ['lx_w'], rows: [
      ['lx_o_area', U.fmt(x.area, 1)], ['lx_o_n', String(x.n)], ['lx_o_lux', U.fmt(x.actual, 1)],
      ['lx_o_dens', U.fmt(x.density, 2)], ['lx_o_kw', U.fmt(x.totalW / 1000, 2)], ['lx_o_fix', U.fmt(x.perFixture, 0)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    ['l', 'w', 'lux', 'lm', 'uf', 'mf', 'watts'].forEach(function (i) { U.$(i).value = ''; });
    U.$('l').value = 12; U.$('w').value = 8; U.$('lux').value = 300; U.$('lm').value = 3000;
    U.$('uf').value = 0.6; U.$('mf').value = 0.8; U.$('watts').value = 36;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
