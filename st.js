(function () {
  var U = UI, IDS = ['force', 'area', 'yield'];
  function run() {
    U.mark('out');
    var r = U.read(IDS); if (!r.ok) return U.fail('out');
    var v = r.v, x = EK.stressFos(v.force, v.area, v.yield); if (!x) return U.fail('out');
    var key = x.stress >= v.yield ? 'st_over' : (x.fos < 1.5 ? 'st_low' : 'st_safe');
    var name = (typeof EKI !== 'undefined' && EKI.t) ? EKI.t(key) : key;
    U.render('out', { title: 'st_h1', inputs: U.inputs(IDS), rows: [
      ['st_o_s', U.fmt(x.stress, 1)], ['st_o_fos', U.fmt(x.fos, 2) + ' (' + name + ')'], ['st_o_allow', U.fmt(x.allowableForce, 1)]] });
  }
  run.outId = 'out';
  U.$('go').onclick = run;
  U.$('clr').onclick = function () {
    IDS.forEach(function (i) { U.$(i).value = ''; });
    U.$('force').value = 100; U.$('area').value = 500; U.$('yield').value = 250;
    U.clearErr(IDS); U.clear('out'); U.unmark('out');
  };
  U.onLang(run);
})();
