(function () {
  var U = UI, IDS = ['flow', 'bodin', 'bodout'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.bodLoad(v.flow, v.bodin, v.bodout); if (!x) return U.fail('out');
    U.render('out', { title: 'bl_h1', inputs: U.inputs(IDS), rows: [
      ['bl_o_in', U.fmt(x.loadIn, 1)], ['bl_o_out', U.fmt(x.loadOut, 1)], ['bl_o_rm', U.fmt(x.removed, 1)], ['bl_o_eff', U.fmt(x.eff, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('flow').value = 1000; U.$('bodin').value = 300; U.$('bodout').value = 30;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
