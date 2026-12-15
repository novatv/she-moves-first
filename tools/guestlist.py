#!/usr/bin/env python3
"""Añade la guestlist (misma hoja que Fiesta y Perreo) a index.html y nl.html. Idempotente."""
API="https://script.google.com/macros/s/AKfycbxdINsl_jki9W-S4Poqc4QwKYZePbRM4VitIfh5ojUYjz_Jb1cX12OHZ9Lg0VIiARRqLQ/exec"
KEY="2026-12-19 Basement Amsterdam"
CSS=r'''
<style id="gl-css">
.gl{width:min(460px,calc(100vw - 28px));padding:0;border:1px solid rgba(255,255,255,.14);border-radius:24px;background:rgba(16,13,20,.92);color:#fff;backdrop-filter:blur(22px) saturate(1.4);-webkit-backdrop-filter:blur(22px) saturate(1.4);box-shadow:0 40px 120px -20px #000,var(--glow)}
.gl::backdrop{background:rgba(4,3,6,.72);backdrop-filter:blur(6px)}
.gl[open]{animation:glin .5s var(--ease)}
@keyframes glin{from{opacity:0;transform:translateY(24px) scale(.97)}}
.gl form,.gl .gl-done{padding:30px 26px 26px}
.gl h3{margin:0 0 6px;font-family:var(--display);font-variation-settings:var(--cond);font-weight:900;font-size:38px;line-height:.9;text-transform:uppercase}
.gl h3 em{font-style:normal;color:var(--pink)}
.gl .sub{margin:0 0 20px;font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.gl label{display:block;margin:0 0 14px;font-family:var(--mono);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
.gl input,.gl select{display:block;width:100%;margin-top:7px;padding:14px 15px;border:1px solid rgba(255,255,255,.16);border-radius:14px;background:rgba(255,255,255,.05);color:#fff;font:500 16px var(--sans,inherit);letter-spacing:0;text-transform:none;transition:border-color .3s,box-shadow .3s}
.gl select option{color:#000}
.gl input:focus,.gl select:focus{outline:0;border-color:var(--pink);box-shadow:0 0 0 4px rgba(224,18,47,.22)}
.gl .hp{position:absolute;left:-9999px}
.gl .btn{width:100%;justify-content:center;text-align:center;border:0;cursor:pointer;margin-top:6px}
.gl .btn[disabled]{opacity:.6;pointer-events:none}
.gl .small{margin:14px 0 0;font-size:12.5px;line-height:1.5;color:var(--muted)}
.gl .gl-x{position:absolute;right:14px;top:14px;width:36px;height:36px;border:1px solid rgba(255,255,255,.16);border-radius:50%;background:transparent;color:#fff;font:400 20px/1 Arial,sans-serif;cursor:pointer;transition:background .3s,transform .4s var(--ease)}
.gl .gl-x:hover{background:rgba(255,255,255,.1);transform:rotate(90deg)}
.gl .gl-done{display:none}.gl.sent form{display:none}.gl.sent .gl-done{display:block}
.gl .gl-msg{margin:0 0 18px;font-size:16px;line-height:1.5}
.gl .gl-msg.err{color:#ff8a98}
.mbar .mb-btns{display:flex;gap:6px}
.mbar .btn--ghost{padding:12px 16px;font-size:13px}
</style>
'''
T={False:dict(btn="Guestlist",h="Guest<em>list</em>",sub="Sat 19 Dec · Basement Amsterdam",n="Name",p="How many",c="WhatsApp or Instagram",send="Get on the list",sending="Sending…",
  small="Your request goes to the team. Once approved you get a QR code for the door.",
  ok="You are on the list. Your QR code:",wait="Request sent. Once you are approved, your QR code shows up here:",code="See my code",
  again="Add another person",tix="Buy a ticket instead",err="Something went wrong. Try again in a minute.",
  no=dict(repetido="That contact is already signed up. If you lost your code, message us on Instagram.",completa="The list is full. You can still buy a ticket.",cerrada="The list is closed. You can still buy a ticket.",datos="Check your name and contact and try again.")),
 True:dict(btn="Gastenlijst",h="Gasten<em>lijst</em>",sub="Za 19 dec · Basement Amsterdam",n="Naam",p="Aantal personen",c="WhatsApp of Instagram",send="Zet me op de lijst",sending="Versturen…",
  small="Je aanvraag gaat naar het team. Na goedkeuring krijg je een QR-code voor de deur.",
  ok="Je staat op de lijst. Je QR-code:",wait="Aanvraag verstuurd. Na goedkeuring vind je je QR-code hier:",code="Bekijk mijn code",
  again="Nog iemand aanmelden",tix="Koop liever een ticket",err="Er ging iets mis. Probeer het zo nog eens.",
  no=dict(repetido="Dit contact staat al op de lijst. Code kwijt? Stuur ons een bericht op Instagram.",completa="De lijst is vol. Je kunt nog een ticket kopen.",cerrada="De lijst is gesloten. Je kunt nog een ticket kopen.",datos="Controleer je naam en contact en probeer opnieuw."))}
import json
def run(path,nl):
    s=open(path,encoding='utf-8').read()
    if 'id="gl-css"' in s: print(path,'ya tiene guestlist'); return
    t=T[nl]; tk='https://www.fourvenues.com/dale-reggaeton/W3TV'
    b='<a class="btn btn--ghost" href="#guestlist" data-gl>%s</a>'%t['btn']
    n0=s.count('data-gl')
    s=s.replace('<a class="btn btn--ghost" href="https://www.instagram.com/shemovesfirst/" target="_blank" rel="noopener">@shemovesfirst</a>',b,1)
    s=s.replace('<div class="act"><a class="btn" href="%s" target="_blank" rel="noopener">Tickets</a>'%tk,'<div class="act"><a class="btn" href="%s" target="_blank" rel="noopener">Tickets</a>'%tk,1)
    s=s.replace('Basement Amsterdam</p><a class="btn" href="%s" target="_blank" rel="noopener">Tickets</a></div>'%tk,'Basement Amsterdam</p><span class="mb-btns"><a class="btn btn--ghost" href="#guestlist" data-gl>%s</a><a class="btn" href="%s" target="_blank" rel="noopener">Tickets</a></span></div>'%(t['btn'],tk),1)
    s=s.replace('</head><body>',CSS+'</head><body>',1)
    opts=''.join('<option>%d</option>'%i for i in range(1,11))
    dlg='''<dialog class="gl" id="gl" aria-labelledby="gl-h"><button class="gl-x" type="button" aria-label="Close">×</button>
<form id="gl-form"><h3 id="gl-h">%(h)s</h3><p class="sub">%(sub)s</p>
<label>%(n)s<input name="name" required maxlength="60" autocomplete="name"></label>
<label>%(p)s<select name="people">__O__</select></label>
<label>%(c)s<input name="contact" required minlength="3" maxlength="80" autocomplete="tel"></label>
<input class="hp" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
<button class="btn" type="submit">%(send)s</button><p class="small">%(small)s</p></form>
<div class="gl-done"><h3>%(h)s</h3><p class="gl-msg" role="status"></p><a class="btn gl-code" target="_blank" rel="noopener" hidden>%(code)s</a><button class="btn btn--ghost gl-again" type="button">%(again)s</button><a class="btn btn--ghost gl-tix" href="__TK__" target="_blank" rel="noopener" hidden>%(tix)s</a></div></dialog>'''%t
    dlg=dlg.replace('__O__',opts).replace('__TK__',tk)
    js='''<script id="gl-js">
(function(){var API=%s,KEY=%s,T=%s,d=document,gl=d.getElementById('gl'),f=d.getElementById('gl-form'),msg=gl.querySelector('.gl-msg'),code=gl.querySelector('.gl-code'),tix=gl.querySelector('.gl-tix'),btn=f.querySelector('[type=submit]');
function show(m,bad,ref,sold){msg.textContent=m;msg.classList.toggle('err',!!bad);code.hidden=!ref;if(ref)code.href='https://novatv.github.io/eventos/#t='+ref;tix.hidden=!sold;gl.classList.add('sent')}
function open(e){if(e)e.preventDefault();gl.classList.remove('sent');if(gl.showModal)gl.showModal();else gl.setAttribute('open','')}
[].forEach.call(d.querySelectorAll('[data-gl]'),function(a){a.addEventListener('click',open)});
function h(){if(location.hash==='#guestlist')open()}h();addEventListener('hashchange',h);
gl.querySelector('.gl-x').addEventListener('click',function(){gl.close()});
gl.addEventListener('click',function(e){if(e.target===gl)gl.close()});
gl.querySelector('.gl-again').addEventListener('click',function(){gl.classList.remove('sent')});
f.addEventListener('submit',function(e){e.preventDefault();var v=new FormData(f);btn.disabled=true;btn.textContent=T.sending;
 fetch(API,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({event:KEY,name:v.get('name'),people:parseInt(v.get('people'),10),contact:v.get('contact'),web:v.get('web')})})
 .then(function(r){return r.json()}).then(function(j){if(!j.ok){if(T.no[j.error])return show(T.no[j.error],true,null,j.error!=='datos'&&j.error!=='repetido');throw 0}
  f.reset();if(j.pending)show(T.wait,false,j.ref);else show(T.ok,false,j.code)})
 .catch(function(){show(T.err,true)}).then(function(){btn.disabled=false;btn.textContent=T.send})});
})();
</script>'''%(json.dumps(API),json.dumps(KEY),json.dumps({k:t[k] for k in('send','sending','ok','wait','err','no')},ensure_ascii=False))
    s=s.replace('<div class="mbar">',dlg+'\n<div class="mbar">',1).replace('</body></html>',js+'</body></html>',1)
    open(path,'w',encoding='utf-8').write(s); print(path,'ok, botones:',s.count('data-gl')-n0)
run('index.html',False); run('nl.html',True)
