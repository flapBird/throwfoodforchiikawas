# -*- coding: utf-8 -*-
"""Shared CSS and JS for throwfoodforchiikawas.site"""

CSS = r"""
:root{
  --bg:#FFF9EF; --surface:#FFFFFF; --ink:#35322D; --muted:#6E6A61;
  --pink:#F27EA0; --pink-soft:#FDECF1; --blue:#5E9BD6; --blue-soft:#EAF3FB;
  --yellow:#F5C64F; --yellow-soft:#FDF6E3; --green:#4F9E6D; --green-soft:#EAF5EE;
  --border:#EFE6D6; --radius:16px; --maxw:1080px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0; background:var(--bg); color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP",Roboto,"Helvetica Neue",Arial,sans-serif;
  line-height:1.75; font-size:16px; -webkit-font-smoothing:antialiased;
}
a{color:var(--blue); text-decoration:none}
a:hover{text-decoration:underline}
img{max-width:100%}
.wrap{max-width:var(--maxw); margin:0 auto; padding:0 20px}

/* ---------- header ---------- */
header.site{
  position:sticky; top:0; z-index:50; background:rgba(255,249,239,.92);
  backdrop-filter:blur(8px); border-bottom:1px solid var(--border);
}
.nav{display:flex; align-items:center; gap:14px; max-width:var(--maxw); margin:0 auto; padding:10px 20px}
.brand{display:flex; align-items:center; gap:10px; font-weight:800; font-size:17px; color:var(--ink); white-space:nowrap}
.brand:hover{text-decoration:none}
.brand .logo{width:34px;height:34px;border-radius:10px;background:linear-gradient(135deg,var(--pink-soft),var(--blue-soft));display:flex;align-items:center;justify-content:center;font-size:20px}
.navlinks{display:flex; gap:1px; flex-wrap:wrap; margin-left:auto; align-items:center}
.navlinks a{padding:7px 8px; border-radius:10px; color:var(--ink); font-size:14px; font-weight:600}
.navlinks a:hover{background:var(--pink-soft); text-decoration:none}
.navlinks a.on{background:var(--ink); color:#fff}
.lang-switch{margin-left:6px}
.lang-switch a{font-weight:700; color:var(--blue); padding:6px 9px; border:1.5px solid var(--border); border-radius:999px; font-size:13px; background:#fff}
.lang-switch a:hover{text-decoration:none; border-color:var(--blue)}
header.site .btn{padding:7px 13px; font-size:13.5px; margin-left:4px}

/* ---------- native banner ad zone (soft tinted band, below header) ---------- */
.ad-native{
  width:100%; margin:0; padding:12px 20px 10px;
  min-height:210px; display:flex; flex-direction:column;
  align-items:center; justify-content:center; overflow:hidden;
  background:linear-gradient(180deg,
    rgba(242,126,160,.06) 0%,
    rgba(245,198,79,.05) 55%,
    rgba(255,249,239,0) 100%);
}
.ad-label{
  align-self:center; margin:0 0 6px; font-size:10.5px; letter-spacing:.14em;
  text-transform:uppercase; color:var(--muted); user-select:none;
}
.ad-native > div{width:100%; max-width:var(--maxw)}
.ad-native.empty{display:none}
@media (max-width:720px){
  .ad-native{min-height:260px; padding:8px 12px 6px}
}
.btn{display:inline-flex; align-items:center; gap:8px; background:var(--pink); color:#fff; font-weight:700;
  padding:10px 18px; border-radius:12px; font-size:15px; border:none; cursor:pointer}
.btn:hover{filter:brightness(1.06); text-decoration:none}
.btn.ghost{background:#fff; color:var(--ink); border:1.5px solid var(--border)}
.btn.big{padding:13px 24px; font-size:16px}
.nav-toggle{display:none}

/* ---------- hero ---------- */
.hero{padding:46px 0 30px}
.eyebrow{color:var(--muted); font-size:13.5px; font-weight:700; letter-spacing:.04em; text-transform:uppercase; margin:0 0 10px}
.hero h1{font-size:clamp(30px,5vw,44px); line-height:1.2; margin:0 0 14px; letter-spacing:-.01em}
.hero .lede{font-size:17.5px; color:var(--muted); max-width:760px; margin:0 0 22px}
.hero .lede strong{color:var(--ink)}
.cta-row{display:flex; gap:12px; flex-wrap:wrap; margin:6px 0 8px}

/* ---------- stats ---------- */
.stats{display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:12px; margin:26px 0 8px}
.stat{background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:14px 16px}
.stat b{display:block; font-size:22px; letter-spacing:-.01em}
.stat span{color:var(--muted); font-size:13px}
.stat-note{color:var(--muted); font-size:12.5px; margin:6px 0 0}

/* ---------- sections ---------- */
section.block{padding:26px 0}
h2{font-size:26px; line-height:1.3; margin:0 0 6px; letter-spacing:-.01em}
h3{font-size:19px; margin:26px 0 8px}
.sub{color:var(--muted); margin:0 0 18px; max-width:760px}
.card{background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:20px 22px; margin:14px 0}

/* hub cards */
.hubs{display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:14px; margin:16px 0}
.hub{display:flex; gap:14px; align-items:flex-start; background:var(--surface); border:1px solid var(--border);
  border-radius:var(--radius); padding:16px 18px; color:var(--ink)}
.hub:hover{text-decoration:none; border-color:var(--pink); box-shadow:0 4px 14px rgba(242,126,160,.12); transform:translateY(-1px)}
.hub .ico{width:44px; height:44px; border-radius:12px; display:flex; align-items:center; justify-content:center; font-size:23px; flex:none}
.hub b{display:block; font-size:15.5px}
.hub span{color:var(--muted); font-size:13.5px; line-height:1.5; display:block; margin-top:2px}
.ico.pink{background:var(--pink-soft)} .ico.blue{background:var(--blue-soft)}
.ico.yellow{background:var(--yellow-soft)} .ico.green{background:var(--green-soft)}

/* numbered steps */
.steps{counter-reset:step; margin:16px 0; padding:0; list-style:none}
.steps li{counter-increment:step; position:relative; padding:14px 16px 14px 62px; background:var(--surface);
  border:1px solid var(--border); border-radius:var(--radius); margin:10px 0}
.steps li::before{content:counter(step); position:absolute; left:16px; top:14px; width:32px; height:32px;
  background:var(--pink); color:#fff; border-radius:50%; display:flex; align-items:center; justify-content:center;
  font-weight:800; font-size:15px}
.steps li b{display:block; margin-bottom:2px}

/* callouts */
.callout{border-radius:var(--radius); padding:16px 20px; margin:16px 0; border:1px solid}
.callout.amber{background:var(--yellow-soft); border-color:#F0DDB0}
.callout.green{background:var(--green-soft); border-color:#CBE6D4}
.callout.blue{background:var(--blue-soft); border-color:#CBDFEF}
.callout b.tag{display:inline-block; font-size:12.5px; font-weight:800; letter-spacing:.05em; text-transform:uppercase;
  padding:3px 10px; border-radius:999px; margin-bottom:8px; background:#fff}
.callout.amber b.tag{color:#8a6d1a} .callout.green b.tag{color:var(--green)} .callout.blue b.tag{color:var(--blue)}
.callout p{margin:6px 0}

/* pills */
.pill{display:inline-block; font-size:12.5px; font-weight:800; padding:4px 12px; border-radius:999px}
.pill.green{background:var(--green-soft); color:var(--green)}
.pill.amber{background:var(--yellow-soft); color:#8a6d1a}
.pill.red{background:#FDEBEB; color:#C0392B}

/* tables */
.tablewrap{overflow-x:auto; margin:16px 0; border:1px solid var(--border); border-radius:var(--radius); background:var(--surface)}
table{width:100%; border-collapse:collapse; font-size:14.5px; min-width:520px}
th{background:#FBF4E8; text-align:left; padding:11px 14px; font-size:13px; letter-spacing:.03em; text-transform:uppercase; color:var(--muted)}
td{padding:11px 14px; border-top:1px solid var(--border); vertical-align:top}
tr:nth-child(even) td{background:#FFFCF5}
td b{white-space:nowrap}

/* faq */
details.faq{background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); margin:10px 0; padding:0}
details.faq summary{cursor:pointer; font-weight:700; padding:15px 20px; list-style:none; display:flex; justify-content:space-between; align-items:center; gap:10px}
details.faq summary::-webkit-details-marker{display:none}
details.faq summary::after{content:"+"; font-size:22px; color:var(--pink); font-weight:800; flex:none}
details.faq[open] summary::after{content:"–"}
details.faq .faq-body{padding:0 20px 16px; color:var(--muted)}

/* related + toc */
.related{display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:12px; margin:18px 0}
.toc{background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:16px 20px; margin:18px 0}
.toc b{display:block; margin-bottom:6px; font-size:14px; text-transform:uppercase; letter-spacing:.04em; color:var(--muted)}
.toc ol{margin:0; padding-left:20px; columns:2; column-gap:30px}
.toc li{margin:4px 0}

/* breadcrumb */
.crumbs{padding:16px 0 0; font-size:13.5px; color:var(--muted)}
.crumbs a{color:var(--muted)}
.crumbs .sep{margin:0 6px; opacity:.5}

/* footer */
footer.site{border-top:1px solid var(--border); margin-top:44px; background:#FFFDF8}
.foot{max-width:var(--maxw); margin:0 auto; padding:30px 20px 34px; display:grid; gap:24px; grid-template-columns:2fr 1fr 1fr; font-size:13.5px}
.foot h4{margin:0 0 8px; font-size:13px; text-transform:uppercase; letter-spacing:.05em; color:var(--muted)}
.foot ul{list-style:none; margin:0; padding:0}
.foot li{margin:5px 0}
.foot .legal{color:var(--muted); line-height:1.7}
.foot-bottom{border-top:1px solid var(--border); padding:14px 20px; text-align:center; color:var(--muted); font-size:12.5px}

/* misc */
.grid2{display:grid; grid-template-columns:1fr 1fr; gap:14px}
.checklist{padding-left:0; list-style:none; margin:12px 0}
.checklist li{padding:8px 0 8px 32px; position:relative; border-bottom:1px dashed var(--border)}
.checklist li::before{content:"✔"; position:absolute; left:4px; color:var(--green); font-weight:800}
.kicker{color:var(--pink); font-weight:800; font-size:13px; text-transform:uppercase; letter-spacing:.06em}
.page-title{font-size:clamp(28px,4.5vw,38px); line-height:1.22; margin:8px 0 12px; letter-spacing:-.01em}
.updated{color:var(--muted); font-size:13.5px; margin-bottom:18px}
.updated b{color:var(--ink)}
.langnote{font-size:13.5px; color:var(--muted); background:var(--surface); border:1px dashed var(--border); border-radius:12px; padding:10px 16px; margin:14px 0}

@media (max-width:820px){
  .foot{grid-template-columns:1fr}
  .toc ol{columns:1}
  .grid2{grid-template-columns:1fr}
  .navlinks{display:none; position:absolute; top:100%; left:0; right:0; background:var(--bg); border-bottom:1px solid var(--border);
    flex-direction:column; padding:10px 20px 16px; align-items:stretch}
  .navlinks a{padding:11px 12px}
  .nav-toggle{display:inline-flex; margin-left:auto; background:#fff; border:1.5px solid var(--border); border-radius:10px; padding:8px 12px; font-weight:700; cursor:pointer; font-size:15px}
  body.nav-open .navlinks{display:flex}
  body.nav-open .nav-toggle{background:var(--pink-soft)}
}
@media print{ header.site,.cta-row,.related,footer.site{display:none} }
"""

JS = r"""
(function(){
  // mobile nav
  var t=document.querySelector('.nav-toggle');
  if(t){t.addEventListener('click',function(){document.body.classList.toggle('nav-open');});}

  // footer year
  document.querySelectorAll('.yr').forEach(function(el){el.textContent=new Date().getFullYear();});

  // native banner zone: collapse while the ad container stays empty
  // (local dev guard or ad blocker) so pages show no permanent blank band
  document.querySelectorAll('.ad-native').forEach(function(zone){
    var box=zone.querySelector('[id^="container-"]');
    if(!box) return;
    var sync=function(){zone.classList.toggle('empty', box.children.length===0);};
    if(window.MutationObserver){new MutationObserver(sync).observe(box,{childList:true});}
    setTimeout(sync, 2500);
  });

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
"""
