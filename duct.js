(function () {
  var U = UI, IDS = ['flow', 'vel'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.ductSize(v.flow, v.vel); if (!x) return U.fail('out');
    U.render('out', { title: 'duct_h1', inputs: U.inputs(IDS), rows: [
      ['duct_o_area', U.fmt(x.area, 3)], ['duct_o_dia', U.fmt(x.dia, 0)], ['duct_o_w', U.fmt(x.w, 0)], ['duct_o_h', U.fmt(x.h, 0)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('flow').value = 500; U.$('vel').value = 5;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
