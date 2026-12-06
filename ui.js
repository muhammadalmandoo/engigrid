window.UI={
 fmt:function(v,d){if(v===null||!isFinite(v))return '-';return Number(v.toFixed(d===undefined?3:d)).toLocaleString('en-US',{maximumFractionDigits:d===undefined?3:d})},
 $:function(id){return document.getElementById(id)},
 show:function(resId,errId,rows,err){var r=UI.$(resId),e=UI.$(errId);
  if(err){e.textContent=EKI.t(err);e.hidden=false;r.hidden=true;return}
  e.hidden=true;r.hidden=false;r.innerHTML='';
  rows.forEach(function(x){var d=document.createElement('div'),s=document.createElement('span'),b=document.createElement('strong');s.textContent=EKI.t(x[0]);b.textContent=x[1];d.appendChild(s);d.appendChild(b);r.appendChild(d)})},
 val:function(id){return EK.num(UI.$(id).value)},
 dms:function(deg){var d=Math.floor(deg),m=Math.floor((deg-d)*60),s=((deg-d)*60-m)*60;if(s>=59.995){s=0;m++}if(m>=60){m=0;d++}return d+'° '+m+"′ "+s.toFixed(2)+'″'}
};
