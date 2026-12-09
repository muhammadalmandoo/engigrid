(function () {
  var U = UI, IDS = ['od', 'n', 'lim'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.conduitFill(U.$('size').value, v.od, v.n, v.lim); if (!x) return U.fail('out');
    U.render('out', { title: 'cf_h1', inputs: U.inputs(IDS), warn: ['cf_w'], rows: [
      ['cf_o_area', U.fmt(x.conduitArea, 1)], ['cf_o_ca', U.fmt(x.condArea, 2)], ['cf_o_used', U.fmt(x.used, 1)],
      ['cf_o_fill', U.fmt(x.fill, 1)], ['cf_o_max', String(x.max)], ['cf_o_spare', String(x.spare)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    ['od', 'n', 'lim'].forEach(function (i) { U.$(i).value = ''; });
    U.$('size').value = '25'; U.$('od').value = 4.5; U.$('n').value = 4; U.$('lim').value = 40;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
