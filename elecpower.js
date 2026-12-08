(function () {
  var U = UI;
  function a() {
    U.mark('out1');
    var r = U.read(['ev', 'epf', 'ekw']); if (!r.ok) return U.fail('out1');
    var x = EK.elecFromKw(U.$('es').value, r.v.ev, r.v.epf, r.v.ekw); if (!x) return U.fail('out1');
    U.render('out1', { title: 'ep_a', inputs: U.inputs(['es', 'ev', 'epf', 'ekw']), rows: [['ep_o_i', U.fmt(x.current, 2)], ['ep_o_kva', U.fmt(x.kva, 2)], ['ep_o_kvar', U.fmt(x.kvar, 2)]] });
  }
  a.outId = 'out1';
  function b() {
    U.mark('out2');
    var r = U.read(['ev2', 'epf2', 'ei2']); if (!r.ok) return U.fail('out2');
    var x = EK.elecFromCurrent(U.$('es2').value, r.v.ev2, r.v.epf2, r.v.ei2); if (!x) return U.fail('out2');
    U.render('out2', { title: 'ep_b', inputs: U.inputs(['es2', 'ev2', 'epf2', 'ei2']), rows: [['ep_o_kw', U.fmt(x.kw, 3)], ['ep_o_kva', U.fmt(x.kva, 3)], ['ep_o_kvar', U.fmt(x.kvar, 3)]] });
  }
  b.outId = 'out2';
  U.$('go1').onclick = a; U.$('go2').onclick = b;
  U.$('clr1').onclick = function () { ['ev', 'epf', 'ekw'].forEach(function (i) { U.$(i).value = ''; }); U.clearErr(['ev', 'epf', 'ekw']); U.clear('out1'); U.unmark('out1'); };
  U.$('clr2').onclick = function () { ['ev2', 'epf2', 'ei2'].forEach(function (i) { U.$(i).value = ''; }); U.clearErr(['ev2', 'epf2', 'ei2']); U.clear('out2'); U.unmark('out2'); };
  U.onLang(a); U.onLang(b);
})();
