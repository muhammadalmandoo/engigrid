(function () {
  var U = UI, IDS = ['q', 'hs', 'hd', 'hf', 'eff'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.pumpTdh(v.q, v.hs, v.hd, v.hf, v.eff); if (!x) return U.fail('out');
    U.render('out', { title: 'tdh_h1', inputs: U.inputs(IDS), rows: [
      ['tdh_o_h', U.fmt(x.tdh, 2)], ['tdh_o_lps', U.fmt(x.lps, 2)], ['tdh_o_hyd', U.fmt(x.hydKw, 3)], ['tdh_o_shaft', U.fmt(x.shaftKw, 3)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('q').value = 50; U.$('hs').value = 4; U.$('hd').value = 20; U.$('hf').value = 6; U.$('eff').value = 70;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
