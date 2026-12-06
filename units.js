(function () {
  var U = UI, started = false;
  var DEF = { length: ['ft', 'm'], area: ['ft²', 'm²'], volume: ['yd³', 'm³'], mass: ['lb', 'kg'], angle: ['gon', 'deg'] };
  function fill() {
    var cat = U.$('cat').value, keys = Object.keys(EK.UNITS[cat]);
    ['from', 'to'].forEach(function (id, i) {
      var s = U.$(id); s.innerHTML = '';
      keys.forEach(function (k) { var o = document.createElement('option'); o.value = k; o.textContent = k; s.appendChild(o); });
      s.value = DEF[cat][i];
    });
    run();
  }
  function run() {
    started = true;
    var r = U.read(['val']); if (!r.ok) return U.fail('out');
    var cat = U.$('cat').value, from = U.$('from').value, to = U.$('to').value, v = r.v.val;
    var x = EK.convert(cat, v, from, to); if (x === null) return U.fail('out');
    var s = (Math.abs(x) >= 1e9 || (x !== 0 && Math.abs(x) < 1e-6)) ? x.toExponential(6) : U.fmt(x, 6, true);
    U.render('out', { title: 'u_h1', raw: true, inputs: [[document.querySelector('label[for=val]').textContent, U.$('val').value.trim() + ' ' + from], [EKI.t('u_to'), to]], rows: [[EKI.t('result'), U.$('val').value.trim() + ' ' + from + ' = ' + s + ' ' + to]] });
  }
  U.$('cat').onchange = fill;
  ['val', 'from', 'to'].forEach(function (i) { U.$(i).oninput = run; U.$(i).onchange = run; });
  U.$('swap').onclick = function () { var a = U.$('from').value; U.$('from').value = U.$('to').value; U.$('to').value = a; run(); };
  fill();
  document.addEventListener('ek-lang', function () { if (started) run(); });
})();
