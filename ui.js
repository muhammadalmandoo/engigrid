window.UI = (function () {
  var U = {}, last = {}, ran = {};
  U.$ = function (id) { return document.getElementById(id); };
  // Fixed decimals by default (engineering look). trim=true drops trailing zeros.
  U.fmt = function (v, d, trim) {
    if (v === null || v === undefined || !isFinite(v)) return '-';
    d = d === undefined ? 3 : d;
    var x = Number(v.toFixed(d)); if (Object.is(x, -0)) x = 0;
    return x.toLocaleString('en-US', { minimumFractionDigits: trim ? 0 : d, maximumFractionDigits: d });
  };
  // ----- field validation (rules come from data-* attributes on each input) -----
  U.setErr = function (id, msg) {
    var el = U.$(id), e = U.$('e_' + id);
    if (e) e.textContent = msg || '';
    if (el) { if (msg) { el.classList.add('bad'); el.setAttribute('aria-invalid', 'true'); } else { el.classList.remove('bad'); el.removeAttribute('aria-invalid'); } }
  };
  function rulesOf(el) {
    var r = {};
    if (el.hasAttribute('data-min')) r.min = parseFloat(el.getAttribute('data-min'));
    if (el.hasAttribute('data-minx')) r.minExcl = parseFloat(el.getAttribute('data-minx'));
    if (el.hasAttribute('data-max')) r.max = parseFloat(el.getAttribute('data-max'));
    if (el.hasAttribute('data-int')) r.integer = true;
    return r;
  }
  function rangeText(r) {
    var lo = r.minExcl !== undefined ? '> ' + r.minExcl : r.min !== undefined ? '≥ ' + r.min : '';
    var hi = r.max !== undefined ? '≤ ' + r.max : '';
    return (lo && hi) ? lo + ', ' + hi : (lo || hi);
  }
  U.errText = function (code, r) {
    var m = EKI.t('e_' + code);
    return m.replace('{r}', rangeText(r || {}));
  };
  // Validate all ids. Returns {ok, v:{id:number}}. Shows a message under every bad field.
  U.read = function (ids) {
    var ok = true, v = {};
    ids.forEach(function (id) {
      var el = U.$(id), r = rulesOf(el), code = EK.check(el.value, r);
      if (code) { ok = false; U.setErr(id, U.errText(code, r)); } else { U.setErr(id, ''); v[id] = EK.num(el.value); }
    });
    return { ok: ok, v: v };
  };
  U.clearErr = function (ids) { ids.forEach(function (id) { U.setErr(id, ''); }); };
  // Label text + current value of each field, for copy and print
  U.inputs = function (ids) {
    return ids.map(function (id) {
      var el = U.$(id), lab = document.querySelector('label[for="' + id + '"]');
      var txt = el.tagName === 'SELECT' ? el.options[el.selectedIndex].textContent : el.value.trim();
      if (el.tagName === 'TEXTAREA') txt = txt.replace(/\r?\n/g, ' | ');
      return [lab ? lab.textContent : id, txt];
    });
  };
  // ----- output -----
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
  U.clear = function (outId) { var o = U.$(outId); o.innerHTML = ''; delete last[outId]; };
  U.fail = function (outId, msgKey) {
    var o = U.$(outId); o.innerHTML = ''; delete last[outId];
    o.appendChild(el('div', 'err', EKI.t(msgKey || 'fix_fields')));
  };
  // cfg: {title:key, inputs:[[label,text]], rows:[[labelKey|text, value]], warn:[keys], raw:true to treat row label as text}
  U.render = function (outId, cfg) {
    var o = U.$(outId); o.innerHTML = ''; last[outId] = cfg;
    var prn = el('div', 'printonly');
    prn.appendChild(el('h2', '', EKI.t('site_name') + ': ' + EKI.t(cfg.title)));
    prn.appendChild(el('p', '', EKI.t('rep_date') + ': ' + new Date().toISOString().slice(0, 10) + '  |  ' + location.href));
    var pi = el('div', 'res'); pi.appendChild(el('strong', 'ph', EKI.t('rep_inputs')));
    cfg.inputs.forEach(function (x) { var d = el('div'); d.appendChild(el('span', '', x[0])); d.appendChild(el('strong', '', x[1])); pi.appendChild(d); });
    prn.appendChild(pi);
    var fo = document.querySelector('.formula');
    if (fo && fo.textContent.trim()) { var pf = el('div', 'res'); pf.appendChild(el('strong', 'ph', EKI.t('rep_formula'))); var pd = el('div', '', fo.textContent.trim()); pd.style.whiteSpace = 'pre-line'; pf.appendChild(pd); prn.appendChild(pf); }
    o.appendChild(prn);
    var r = el('div', 'res');
    cfg.rows.forEach(function (x) { var d = el('div'); d.appendChild(el('span', '', cfg.raw ? x[0] : EKI.t(x[0]))); d.appendChild(el('strong', '', x[1])); r.appendChild(d); });
    o.appendChild(r);
    (cfg.warn || []).forEach(function (k) { o.appendChild(el('div', 'note', EKI.t(k))); });
    var act = el('div', 'actions');
    var cb = el('button', 'btn sec', EKI.t('copy')); cb.type = 'button';
    cb.onclick = function () { U.copy(outId, cb); };
    var pb = el('button', 'btn sec', EKI.t('print')); pb.type = 'button';
    pb.onclick = function () { window.print(); };
    act.appendChild(cb); act.appendChild(pb); o.appendChild(act);
  };
  U.report = function (outId) {
    var c = last[outId]; if (!c) return '';
    var L = [EKI.t('site_name') + ' - ' + EKI.t(c.title), EKI.t('rep_date') + ': ' + new Date().toISOString().slice(0, 10), '', EKI.t('rep_inputs') + ':'];
    c.inputs.forEach(function (x) { L.push('  ' + x[0] + ': ' + x[1]); });
    var fo = document.querySelector('.formula');
    if (fo && fo.textContent.trim()) { L.push('', EKI.t('rep_formula') + ':'); fo.textContent.trim().split('\n').forEach(function (x) { L.push('  ' + x.trim()); }); }
    L.push('', EKI.t('rep_results') + ':');
    c.rows.forEach(function (x) { L.push('  ' + (c.raw ? x[0] : EKI.t(x[0])) + ': ' + x[1]); });
    (c.warn || []).forEach(function (k) { L.push('  ! ' + EKI.t(k)); });
    L.push('', EKI.t('rep_note'), location.href);
    return L.join('\n');
  };
  U.copy = function (outId, btn) {
    var txt = U.report(outId), done = function (okc) { var old = btn.textContent; btn.textContent = EKI.t(okc ? 'copied' : 'copy_fail'); setTimeout(function () { btn.textContent = old; }, 1800); };
    function fallback() {
      var ta = document.createElement('textarea'); ta.value = txt; ta.style.position = 'fixed'; ta.style.opacity = '0'; document.body.appendChild(ta); ta.select();
      var ok = false; try { ok = document.execCommand('copy'); } catch (e) {} document.body.removeChild(ta); done(ok);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(function () { done(true); }, fallback); else fallback();
  };
  // Re-run a tool after a language switch, but only if the user already ran it
  U.onLang = function (fn) { document.addEventListener('ek-lang', function () { if (ran[fn.outId]) fn(); }); };
  U.mark = function (outId) { ran[outId] = true; };
  U.unmark = function (outId) { ran[outId] = false; };
  return U;
})();

(function () {
  var h = document.querySelector('header'), b = document.getElementById('menuBtn'); if (!h || !b) return;
  function set(o) { h.classList.toggle('open', o); b.setAttribute('aria-expanded', o ? 'true' : 'false'); }
  b.addEventListener('click', function () { set(!h.classList.contains('open')); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(false); });
  document.addEventListener('click', function (e) { if (h.classList.contains('open') && !h.contains(e.target)) set(false); });
})();
// Remember a manual language choice on this device only (local storage, never sent anywhere), so the auto language redirect never fights the user.
(function(){var b=document.getElementById('langBtn');if(b)b.addEventListener('click',function(){try{localStorage.setItem('eg-lang',b.getAttribute('hreflang')||'en')}catch(e){}})})();

// Example button: puts the starting values of a calculator back and runs it. Added by script so a page without JavaScript stays clean.
(function () {
  [].slice.call(document.querySelectorAll('button[id^="go"]')).forEach(function (g) {
    var card = g.closest ? g.closest('.card') : null; if (!card) return;
    var fields = [].slice.call(card.querySelectorAll('input,select,textarea')), defs = fields.map(function (f) { return f.value; });
    var b = document.createElement('button'); b.type = 'button'; b.className = 'btn sec'; b.setAttribute('data-i18n', 'ex_btn'); b.textContent = EKI.t('ex_btn');
    b.addEventListener('click', function () {
      fields.forEach(function (f, i) { f.value = defs[i]; f.dispatchEvent(new Event(f.tagName === 'SELECT' ? 'change' : 'input', { bubbles: true })); });
      g.click();
    });
    g.parentNode.appendChild(document.createTextNode(' ')); g.parentNode.appendChild(b);
  });
})();
// Home page search: hides the cards that do not match, and the group titles that end up empty.
(function () {
  var q = document.getElementById('q'); if (!q) return;
  var none = document.getElementById('qn');
  q.addEventListener('input', function () {
    var v = q.value.trim().toLowerCase(), shown = 0;
    [].slice.call(document.querySelectorAll('main .grid')).forEach(function (grid) {
      var any = 0;
      [].slice.call(grid.querySelectorAll('.card')).forEach(function (c) { var m = !v || c.textContent.toLowerCase().indexOf(v) !== -1; c.hidden = !m; if (m) any++; });
      grid.hidden = !any; var h = grid.previousElementSibling; if (h && h.tagName === 'H2') h.hidden = !any; shown += any;
    });
    if (none) none.hidden = shown > 0;
  });
})();
