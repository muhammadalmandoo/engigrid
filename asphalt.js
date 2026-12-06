(function(){var U=UI;function run(){var r=EK.asphalt(U.val('len'),U.val('wid'),U.val('thk'),U.val('den'),U.val('waste'));
 if(!r)return U.show('res','err',null,'invalid');
 U.show('res','err',[['a_area',U.fmt(r.area,2)],['a_vol',U.fmt(r.volume)],['a_volw',U.fmt(r.volumeWithWaste)],['a_t',U.fmt(r.tonnes,2)],['a_tw',U.fmt(r.tonnesWithWaste,2)]])}
 U.$('go').onclick=run;U.$('clr').onclick=function(){['len','wid','thk'].forEach(function(i){U.$(i).value=''});U.$('waste').value=0;U.$('res').hidden=true;U.$('err').hidden=true};
 document.addEventListener('ek-lang',function(){if(!U.$('res').hidden)run()})})();
