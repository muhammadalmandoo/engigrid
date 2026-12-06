(function(){var U=UI;function fill(){var cat=U.$('cat').value,keys=Object.keys(EK.UNITS[cat]);
 ['from','to'].forEach(function(id,i){var s=U.$(id);s.innerHTML='';keys.forEach(function(k){var o=document.createElement('option');o.value=k;o.textContent=k;s.appendChild(o)});s.selectedIndex=Math.min(i===0?(cat==='length'?2:cat==='mass'?1:2):(cat==='length'?5:cat==='area'?5:cat==='mass'?3:5),keys.length-1)});run()}
 function run(){var v=U.val('val'),r=EK.convert(U.$('cat').value,v,U.$('from').value,U.$('to').value);
  if(r===null)return U.show('res','err',null,'invalid');
  var out=Math.abs(r)>=1e6||(r!==0&&Math.abs(r)<1e-4)?r.toExponential(6):U.fmt(r,6);
  U.show('res','err',[['result',v+' '+U.$('from').value+' = '+out+' '+U.$('to').value]])}
 U.$('cat').onchange=fill;['val','from','to'].forEach(function(i){U.$(i).oninput=run;U.$(i).onchange=run});fill();document.addEventListener('ek-lang',run)})();
