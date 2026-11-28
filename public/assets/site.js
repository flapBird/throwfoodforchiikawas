
(function(){
  // mobile nav
  var t=document.querySelector('.nav-toggle');
  if(t){t.addEventListener('click',function(){document.body.classList.toggle('nav-open');});}

  // footer year
  document.querySelectorAll('.yr').forEach(function(el){el.textContent=new Date().getFullYear();});

  // live playing count (progressive enhancement; falls back to snapshot)
  var el=document.getElementById('live-playing');
  if(!el) return;
  var loc=el.getAttribute('data-locale')||'en-US';
  fetch('https://games.roproxy.com/v1/games?universeIds=10775429387',{cache:'no-store'})
    .then(function(r){return r.json();})
    .then(function(j){
      var p=j&&j.data&&j.data[0]&&j.data[0].playing;
      if(typeof p==='number'){
        el.textContent=p.toLocaleString(loc);
        var note=document.getElementById('live-note');
        if(note){note.textContent=loc.indexOf('ja')===0
          ?'※ 在庫なしではなく、Roblox API から取得した現在の実数値です'
          :'Live value fetched directly from the Roblox API just now';}
      }
    }).catch(function(){/* keep snapshot value */});
})();
