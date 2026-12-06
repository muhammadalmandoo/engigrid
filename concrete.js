(function(){var U=UI;function sync(){var r=U.$('type').value==='round';U.$('boxf').hidden=r;U.$('roundf').hidden=!r}
 function run(){var t=U.$('type').value,d=t==='round'?{dia:U.val('dia'),h:U.val('h')}:{a:U.val('a'),b:U.val('b'),c:U.val('c')};
 var r=EK.concrete(t,d,U.val('cnt'),U.val('waste'));if(!r)return U.show('res','err',null,'invalid');
 U.show('res','err',[['c_single',U.fmt(r.single,4)],['c_total',U.fmt(r.total,3)],['c_totalw',U.fmt(r.totalWithWaste,3)]])}
 U.$('type').onchange=function(){sync();U.$('res').hidden=true};U.$('go').onclick=run;
 U.$('clr').onclick=function(){['a','b','c','dia','h'].forEach(function(i){U.$(i).value=''});U.$('cnt').value=1;U.$('waste').value=0;U.$('res').hidden=true;U.$('err').hidden=true};
 sync();document.addEventListener('ek-lang',function(){if(!U.$('res').hidden)run()})})();
