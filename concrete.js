(function () {
  var U = UI;
  function ids() { return (U.$('type').value === 'round' ? ['dia', 'h'] : ['a', 'b', 'c']).concat(['cnt', 'waste']); }
  function sync() { var r = U.$('type').value === 'round'; U.$('boxf').hidden = r; U.$('roundf').hidden = !r; }
  function run() {
    U.mark('out');
    var t = U.$('type').value, I = ids(), r = U.read(I); if (!r.ok) return U.fail('out');
    var v = r.v, d = t === 'round' ? { dia: v.dia, h: v.h } : { a: v.a, b: v.b, c: v.c };
    var x = EK.concrete(t, d, v.cnt, v.waste); if (!x) return U.fail('out');
    U.render('out', { title: 'c_h1', inputs: [[document.querySelector('label[for=type]').textContent, U.$('type').options[U.$('type').selectedIndex].textContent]].concat(U.inputs(I)), warn: EK.concreteWarnings(v.waste), rows: [
      ['c_single', U.fmt(x.single, 4)], ['c_total', U.fmt(x.total, 3)], ['c_totalw', U.fmt(x.totalWithWaste, 3)]] });
  }
  run.outId = 'out';
  U.$('type').onchange = function () { sync(); U.clearErr(['a', 'b', 'c', 'dia', 'h', 'cnt', 'waste']); U.clear('out'); U.unmark('out'); };
  U.$('go').onclick = run;
  U.$('clr').onclick = function () { ['a', 'b', 'c', 'dia', 'h'].forEach(function (i) { U.$(i).value = ''; }); U.$('cnt').value = 1; U.$('waste').value = 0; U.clearErr(['a', 'b', 'c', 'dia', 'h', 'cnt', 'waste']); U.clear('out'); U.unmark('out'); };
  sync(); U.onLang(run);
})();
