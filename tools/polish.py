#!/usr/bin/env python3
"""Capa de pulido 'nivel Ibiza' para index.html y nl.html (idempotente)."""
import re,sys
CSS = r'''
<style id="polish">
html{scroll-behavior:smooth;scroll-padding-top:72px}
:root{--ease:cubic-bezier(.22,1,.36,1);--r:20px;--glow:0 24px 70px -24px rgba(224,18,47,.55)}
::selection{background:var(--pink);color:#fff}
body{background:radial-gradient(120% 60% at 50% -10%,#1a0a10 0,var(--black) 55%) fixed,var(--black)}
body::after{content:"";position:fixed;inset:0;z-index:60;pointer-events:none;opacity:.07;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
.progress{position:fixed;left:0;top:0;height:2px;width:100%;z-index:70;background:linear-gradient(90deg,var(--pink),var(--pink-soft));transform-origin:0 50%;transform:scaleX(0)}
/* header */
.top{position:fixed;left:0;right:0;top:0;background:transparent;border-bottom-color:transparent;backdrop-filter:none;transition:background .5s var(--ease),border-color .5s var(--ease),padding .5s var(--ease),backdrop-filter .5s}
.top.is-stuck{background:rgba(8,7,10,.72);backdrop-filter:blur(18px) saturate(1.4);-webkit-backdrop-filter:blur(18px) saturate(1.4);border-bottom-color:rgba(255,255,255,.08);padding-block:9px}
.top nav a{position:relative;padding:6px 0;color:rgba(255,255,255,.72);transition:color .3s}
.top nav a::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--pink);transform:scaleX(0);transform-origin:100% 50%;transition:transform .45s var(--ease)}
.top nav a:hover::after,.top nav a.on::after{transform:scaleX(1);transform-origin:0 50%}
.top nav a.on{color:#fff}
/* botones */
.btn{position:relative;overflow:hidden;border-radius:100px;padding:15px 26px;transition:transform .5s var(--ease),box-shadow .5s var(--ease),background .35s,color .35s;box-shadow:0 10px 30px -12px rgba(224,18,47,.8)}
.btn::before{content:"";position:absolute;inset:0;background:linear-gradient(110deg,transparent 30%,rgba(255,255,255,.35) 50%,transparent 70%);transform:translateX(-120%);transition:transform .9s var(--ease)}
.btn:hover{transform:translateY(-3px);box-shadow:0 18px 44px -12px rgba(224,18,47,.9)}
.btn:hover::before{transform:translateX(120%)}
.btn:active{transform:translateY(0) scale(.98)}
.btn--ghost{box-shadow:inset 0 0 0 1px rgba(255,255,255,.22);backdrop-filter:blur(8px)}
.btn--ghost:hover{box-shadow:inset 0 0 0 1px #fff}
.lang-btn{border-color:rgba(255,255,255,.18);backdrop-filter:blur(8px)}
/* hero */
.hero{min-height:100svh;display:flex;align-items:flex-end;padding:clamp(110px,16vh,170px) 0 clamp(54px,8vh,90px);isolation:isolate}
.hero::before{display:none}
.hero .bgv{position:absolute;inset:-6% 0;z-index:-2;width:100%;height:112%;object-fit:cover;filter:saturate(1.15) contrast(1.05);will-change:transform}
.hero .veil{position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(8,7,10,.55) 0,rgba(8,7,10,.18) 32%,rgba(8,7,10,.78) 72%,var(--black) 100%),radial-gradient(70% 60% at 20% 70%,rgba(224,18,47,.28),transparent 70%)}
.hero .wrap{width:100%;grid-template-columns:1.15fr minmax(240px,380px);align-items:end}
.kicker{background:rgba(255,255,255,.08);color:#fff;border:1px solid rgba(255,255,255,.16);backdrop-filter:blur(10px);padding:8px 14px}
.dot{background:var(--pink);box-shadow:0 0 0 0 rgba(224,18,47,.7);animation:ping 2s var(--ease) infinite}
@keyframes ping{0%{box-shadow:0 0 0 0 rgba(224,18,47,.7)}100%{box-shadow:0 0 0 12px rgba(224,18,47,0)}}
h1{font-size:clamp(54px,11vw,150px);line-height:.84;letter-spacing:-.01em}
h1 em{color:transparent;-webkit-text-stroke:1.5px var(--pink);text-shadow:0 0 60px rgba(224,18,47,.45)}
.datebig{font-size:clamp(16px,1.9vw,24px);letter-spacing:.03em;text-wrap:balance}
.tag{color:rgba(255,255,255,.78)}
.chip{border-color:rgba(255,255,255,.18);color:rgba(255,255,255,.8);backdrop-filter:blur(8px);background:rgba(255,255,255,.04)}
.hero .poster-wrap{max-width:380px;perspective:1200px}
.hero .poster{border:0;border-radius:var(--r);box-shadow:0 40px 90px -30px #000,var(--glow);transform:rotate(2.5deg);transition:transform .9s var(--ease),box-shadow .9s var(--ease)}
.hero .poster-wrap:hover .poster{transform:rotate(0) scale(1.03)}
.cd{display:flex;gap:10px;margin-top:26px}
.cd div{min-width:68px;padding:12px 10px 10px;text-align:center;border:1px solid rgba(255,255,255,.14);border-radius:14px;background:rgba(8,7,10,.42);backdrop-filter:blur(12px)}
.cd b{display:block;font-family:var(--display);font-variation-settings:var(--cond);font-weight:900;font-size:clamp(24px,3.4vw,36px);line-height:1;font-variant-numeric:tabular-nums}
.cd span{display:block;margin-top:6px;font-family:var(--mono);font-size:9.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted)}
.scrollcue{position:absolute;left:50%;bottom:18px;width:1px;height:44px;background:linear-gradient(180deg,transparent,rgba(255,255,255,.7));transform-origin:50% 0;animation:cue 2.4s var(--ease) infinite}
@keyframes cue{0%{transform:scaleY(0)}55%{transform:scaleY(1);opacity:1}100%{transform:scaleY(1) translateY(16px);opacity:0}}
/* ticker */
.ticker{background:transparent;border-color:rgba(255,255,255,.1);padding:18px 0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent);mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent)}
.ticker-track{animation-duration:48s}
.ticker span{font-size:clamp(22px,3.4vw,40px);color:transparent;-webkit-text-stroke:1px rgba(255,255,255,.55)}
.ticker span:nth-child(4n+1){color:#fff;-webkit-text-stroke:0}
.ticker .sep{color:var(--pink);-webkit-text-stroke:0}
/* secciones y tarjetas */
.section{border-top:0;padding:clamp(72px,11vw,140px) 0}
.head{border-bottom-color:rgba(255,255,255,.14);padding-bottom:20px}
h2{font-size:clamp(40px,7.6vw,96px);letter-spacing:-.005em}
.eyebrow{display:inline-flex;align-items:center;gap:10px}
.eyebrow::before{content:"";width:28px;height:1px;background:var(--pink)}
.date,.lineup .dj,.pillar,.info div,.contact div,.note{border-radius:var(--r)}
.date{border-color:rgba(255,255,255,.09);background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.015));transition:transform .6s var(--ease),border-color .6s,box-shadow .6s var(--ease)}
.date:hover{transform:translateY(-4px);border-color:rgba(224,18,47,.6);box-shadow:var(--glow)}
.date--next{border-color:rgba(224,18,47,.7);box-shadow:var(--glow);background:linear-gradient(120deg,rgba(224,18,47,.16),rgba(255,255,255,.02) 55%)}
.lineup,.pillars,.info,.contact{background:none;border:0;gap:14px}
.lineup .dj,.pillar,.info div,.contact div{border:1px solid rgba(255,255,255,.09);background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.015));transition:transform .6s var(--ease),border-color .6s,box-shadow .6s var(--ease)}
.lineup .dj:hover,.pillar:hover,.info div:hover,.contact div:hover{transform:translateY(-6px);border-color:rgba(224,18,47,.55);box-shadow:var(--glow)}
.lineup .dj{min-height:220px;justify-content:flex-end}
.lineup .dj i{margin-bottom:auto}
.lineup .dj b{font-size:clamp(21px,2.15vw,30px);overflow-wrap:normal;letter-spacing:0}
.lineup .dj--more{background:transparent;border-style:dashed}
#noche .pillar{background:rgba(12,10,16,.55);backdrop-filter:blur(14px)}
#noche .bgv{opacity:.7}
.note{border-color:rgba(255,255,255,.14)}
.contact a{font-size:15px;letter-spacing:0}
.closer{border-top:0;text-align:left;background:radial-gradient(80% 90% at 50% 120%,rgba(224,18,47,.28),transparent 70%)}
.closer h2{max-width:none;font-size:clamp(44px,9vw,128px)}
footer{border-top-color:rgba(255,255,255,.08)}
/* aparición al hacer scroll */
.rv{opacity:0;transform:translateY(34px);filter:blur(6px);transition:opacity 1s var(--ease),transform 1.1s var(--ease),filter 1s var(--ease);transition-delay:var(--d,0ms)}
.rv.in{opacity:1;transform:none;filter:none}
/* barra de entradas en móvil */
.mbar{position:fixed;left:12px;right:12px;bottom:12px;z-index:40;display:none;align-items:center;justify-content:space-between;gap:12px;padding:10px 10px 10px 18px;border-radius:100px;background:rgba(14,12,18,.78);backdrop-filter:blur(18px) saturate(1.4);-webkit-backdrop-filter:blur(18px) saturate(1.4);border:1px solid rgba(255,255,255,.12);transform:translateY(140%);transition:transform .7s var(--ease)}
.mbar.show{transform:none}
.mbar p{margin:0;font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:#fff;line-height:1.4}
.mbar p b{display:block;color:var(--pink);font-weight:500}
.mbar .btn{padding:12px 20px;font-size:13px}
@media (max-width:760px){
 .mbar{display:flex}
 footer{padding-bottom:96px}
 .hero{align-items:flex-end;padding-top:96px}
 .hero .wrap{grid-template-columns:1fr}
 .hero .poster-wrap{display:none}
 .cd div{min-width:0;flex:1}
 .top .right .btn{display:none}
 .lineup .dj{min-height:170px}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.rv{opacity:1;transform:none;filter:none;transition:none}.hero .bgv{display:none}.hero{background:url(noche-poster.jpg) center/cover}.scrollcue,.dot{animation:none}.btn::before{display:none}}
</style>
'''
JS = r'''
<script id="polish-js">
(function(){
 var d=document,top=d.querySelector('.top'),bar=d.querySelector('.progress'),mbar=d.querySelector('.mbar'),bgv=d.querySelector('.hero .bgv'),hero=d.querySelector('.hero');
 var rm=matchMedia('(prefers-reduced-motion:reduce)').matches,tick=false;
 function onScroll(){
  var y=scrollY,h=d.documentElement.scrollHeight-innerHeight;
  top.classList.toggle('is-stuck',y>40);
  bar.style.transform='scaleX('+(h>0?y/h:0)+')';
  if(mbar)mbar.classList.toggle('show',y>innerHeight*.55&&y<h-140);
  if(bgv&&!rm&&y<innerHeight*1.2)bgv.style.transform='translate3d(0,'+(y*.18)+'px,0) scale('+(1+y/6000)+')';
  tick=false;
 }
 addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(onScroll)}},{passive:true});onScroll();
 // aparición
 var sel='.hero .kicker,.hero h1,.hero .datebig,.hero .tag,.hero .hero-meta,.hero .cd,.hero .cta,.hero .poster-wrap,.head,.eyebrow,.section h2,.closer h2,.lead,.date,.lineup .dj,.pillar,.info div,.contact div,.note,.resident .social';
 var els=[].slice.call(d.querySelectorAll(sel));
 els.forEach(function(el){el.classList.add('rv');var sib=[].slice.call(el.parentNode.children).filter(function(c){return c.classList.contains('rv')||els.indexOf(c)>-1});el.style.setProperty('--d',Math.min(sib.indexOf(el),6)*90+'ms')});
 if('IntersectionObserver' in window&&!rm){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});els.forEach(function(el){io.observe(el)})}else els.forEach(function(el){el.classList.add('in')});
 // cuenta atrás (22:00 hora de Ámsterdam = 21:00 UTC)
 var cd=d.querySelector('.cd');if(cd){var t=Date.UTC(2026,11,19,21,0,0),b=cd.querySelectorAll('b');(function f(){var s=Math.max(0,Math.floor((t-Date.now())/1000));var v=[Math.floor(s/86400),Math.floor(s%86400/3600),Math.floor(s%3600/60),s%60];for(var i=0;i<4;i++)b[i].textContent=('0'+v[i]).slice(-2);if(s<=0){cd.style.display='none';return}setTimeout(f,1000)})()}
 // sección activa en el menú
 var links=[].slice.call(d.querySelectorAll('.top nav a'));if('IntersectionObserver' in window){var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)links.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})})},{rootMargin:'-45% 0px -50% 0px'});links.forEach(function(a){var s=d.querySelector(a.getAttribute('href'));if(s)so.observe(s)})}
 // vídeos solo cuando se ven
 if('IntersectionObserver' in window){var vo=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(){})}else v.pause()})},{threshold:.05});[].forEach.call(d.querySelectorAll('video'),function(v){vo.observe(v)})}
})();
</script>
'''
def run(path, nl):
    s=open(path,encoding='utf-8').read()
    if 'id="polish"' in s: print(path,'ya pulido'); return
    # cabecera bien formada
    s=s.replace('<meta name="viewport" content="width=device-width,initial-scale=1"></head><body>\n','<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#08070A">\n',1)
    s=s.replace('<meta charset="utf-8">\n<title>','<title>',1)
    s=s.replace('</style>\n<header class="top">','</style>'+CSS+'</head><body>\n<div class="progress" aria-hidden="true"></div>\n<header class="top">',1)
    # géneros
    for a,b in [('Afrohouse, Latin house, Brasilian house and tech house','Afro house, Latin house and Latin tech'),
                ('Afrohouse, Latin house, Brasilian house en tech house','Afro house, Latin house en Latin tech'),
                ('an Afrohouse, Latin house','an Afro house, Latin house'),
                ('Afrohouse · Latin house · Brasilian house · Tech house','Afro house · Latin house · Latin tech'),
                ('<span>Latin house</span><span class="sep">/</span><span>Afrohouse</span><span class="sep">/</span><span>Tech house</span><span class="sep">/</span><span>Brasilian house</span>','<span>Afro house</span><span class="sep">/</span><span>Latin house</span><span class="sep">/</span><span>Latin tech</span>'),
                ('Four sounds blended','Three sounds blended'),('Vier stijlen gemixt','Drie stijlen gemixt'),
                ('Latin house · Afrohouse · Tech house.','Afro house · Latin house · Latin tech.'),
                ('Latin house and Brasilian house grooves.','Latin house grooves.'),('Afro-latin and tech house.','Afro-latin and Latin tech.')]:
        s=s.replace(a,b)
    s=re.sub(r'\s*<span class="chip">Latin house</span>\s*<span class="chip">Afrohouse</span>\s*<span class="chip">Tech house</span>\s*<span class="chip">Brasilian house</span>','\n        <span class="chip">Afro house</span>\n        <span class="chip">Latin house</span>\n        <span class="chip">Latin tech</span>',s)
    # pilares: 3 sonidos
    m=re.search(r'<div class="pillars">.*?</div>\n    </div>',s,re.S)
    if m:
        ps=re.findall(r'<div class="pillar"><i>\d+</i><b>(.*?)</b><p>(.*?)</p></div>',m.group(0))
        d={b:p for b,p in ps}
        lt=('Dry, percussive groove with Latin swing to hold the floor in the peak hours.' if not nl else 'Droge, percussieve groove met Latin swing voor de piekuren.')
        new='<div class="pillars">\n      <div class="pillar"><i>01</i><b>Afro house</b><p>%s</p></div>\n      <div class="pillar"><i>02</i><b>Latin house</b><p>%s</p></div>\n      <div class="pillar"><i>03</i><b>Latin tech</b><p>%s</p></div>\n    </div>'%(d.get('Afrohouse',''),d.get('Latin house',''),lt)
        s=s.replace(m.group(0),new+'\n    </div>' if False else new,1)
    # hero cinematográfico: fuera el banner, dentro vídeo + cuenta atrás
    s=re.sub(r'<section class="cue" id="top".*?</section>\n','',s,count=1,flags=re.S)
    s=s.replace('<section id="hero" class="hero">\n  <div class="wrap">','<section id="top" class="hero">\n  <video class="bgv" autoplay muted loop playsinline preload="metadata" poster="noche-poster.jpg" aria-hidden="true"><source src="noche-loop.mp4" type="video/mp4"></video>\n  <div class="veil" aria-hidden="true"></div>\n  <div class="wrap">',1)
    lab=('Days','Hrs','Min','Sec') if not nl else ('Dagen','Uur','Min','Sec')
    cd='<div class="cd" aria-hidden="true">'+''.join('<div><b>00</b><span>%s</span></div>'%l for l in lab)+'</div>\n      <div class="cta">'
    s=s.replace('<div class="cta">',cd,1)
    s=s.replace('src="flyer-19-12-2026.jpg" width="1575" height="1969"','src="flyer-19-12-2026-v2.jpg" width="1080" height="1350"').replace('href="flyer-19-12-2026.jpg"','href="flyer-19-12-2026-v2.jpg"')
    s=s.replace('</div>\n</section>\n<div class="ticker"','</div>\n  <span class="scrollcue" aria-hidden="true"></span>\n</section>\n<div class="ticker"',1)
    # vídeo de la sección «la noche»: público
    s=s.replace('poster="noche-poster.jpg" aria-hidden="true"><source src="noche-loop.mp4" type="video/mp4"></video>\n  <div class="wrap">\n    <p class="eyebrow">','poster="promo-poster.jpg" aria-hidden="true"><source src="promo-20s.mp4" type="video/mp4"></video>\n  <div class="wrap">\n    <p class="eyebrow">',1)
    # barra móvil + script
    mb='<div class="mbar"><p><b>%s 19.12</b>Basement Amsterdam</p><a class="btn" href="https://www.fourvenues.com/dale-reggaeton/W3TV" target="_blank" rel="noopener">Tickets</a></div>'%('Sat' if not nl else 'Za')
    s=s.replace('</body></html>',mb+JS+'</body></html>',1)
    open(path,'w',encoding='utf-8').write(s); print(path,'ok',s.count('Brasil'),'restos de Brasil')
run('index.html',False); run('nl.html',True)
