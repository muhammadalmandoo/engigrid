(function(){var U=UI,last=null;
 function tab(p){U.$('pl').hidden=p;U.$('pp').hidden=!p;U.$('tl').className='btn'+(p?' sec':'');U.$('tp').className='btn'+(p?'':' sec')}
 U.$('tl').onclick=function(){tab(false)};U.$('tp').onclick=function(){tab(true)};
 function line(){var r=EK.line(U.val('e1'),U.val('n1'),U.val('e2'),U.val('n2'));if(!r)return U.show('res1','err1',null,'invalid');
  var rows=[['s_dE',U.fmt(r.dE)],['s_dN',U.fmt(r.dN)],['s_dist',U.fmt(r.distance)]];
  if(r.azimuth===null){U.show('res1','err1',rows);var d=document.createElement('div');d.textContent=EKI.t('s_same');U.$('res1').appendChild(d);return}
  rows.push(['s_az',U.fmt(r.azimuth,4)+'°']);rows.push(['s_az_dms',U.dms(r.azimuth)]);U.show('res1','err1',rows)}
 function poly(){var pts=EK.parsePoints(U.$('pts').value),r=pts&&EK.polygon(pts);if(!r)return U.show('res2','err2',null,'s_bad');
  U.show('res2','err2',[['s_parea',U.fmt(r.area)],['s_pperim',U.fmt(r.perimeter)],['s_parea_ha',U.fmt(r.area/10000,4)]])}
 U.$('go1').onclick=line;U.$('go2').onclick=poly;
 U.$('clr1').onclick=function(){['e1','n1','e2','n2'].forEach(function(i){U.$(i).value=''});U.$('res1').hidden=true;U.$('err1').hidden=true};
 document.addEventListener('ek-lang',function(){if(!U.$('res1').hidden)line();if(!U.$('res2').hidden)poly()})})();
