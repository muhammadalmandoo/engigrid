(function () {
  var U = UI;
  function a() {
    U.mark('out1');
    var r = U.read(['mp', 'mn']); if (!r.ok) return U.fail('out1');
    var x = EK.motorTorque(r.v.mp, r.v.mn); if (!x) return U.fail('out1');
    U.render('out1', { title: 'mt_a', inputs: U.inputs(['mp', 'mn']), rows: [['mt_o_t', U.fmt(x.torque, 2)], ['mt_o_w', U.fmt(x.omega, 3)]] });
  }
  a.outId = 'out1';
  function b() {
    U.mark('out2');
    var r = U.read(['mf', 'mpl', 'mr']); if (!r.ok) return U.fail('out2');
    if (r.v.mpl % 2 !== 0) { U.setErr('mpl', EKI.t('e_mt_even')); return U.fail('out2'); }
    var x = EK.syncSpeed(r.v.mf, r.v.mpl, r.v.mr); if (!x) return U.fail('out2');
    var warn = []; if (r.v.mr > x.sync) warn.push('w_mt_above');
    U.render('out2', { title: 'mt_b', inputs: U.inputs(['mf', 'mpl', 'mr']), warn: warn, rows: [['mt_o_ns', U.fmt(x.sync, 1)], ['mt_o_slip', U.fmt(x.slipPct, 2)]] });
  }
  b.outId = 'out2';
  U.$('go1').onclick = a; U.$('go2').onclick = b;
  U.$('clr1').onclick = function () { ['mp', 'mn'].forEach(function (i) { U.$(i).value = ''; }); U.clearErr(['mp', 'mn']); U.clear('out1'); U.unmark('out1'); };
  U.$('clr2').onclick = function () { ['mf', 'mpl', 'mr'].forEach(function (i) { U.$(i).value = ''; }); U.clearErr(['mf', 'mpl', 'mr']); U.clear('out2'); U.unmark('out2'); };
  U.onLang(a); U.onLang(b);
})();
