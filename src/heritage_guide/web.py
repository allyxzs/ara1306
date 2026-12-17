"""Trilingual page for ARA 1306 (EN default, PT, ES) — guided trail layout."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1306 — Cultural Heritage Guide</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#1d3a22,transparent),radial-gradient(820px 520px at 112% 108%,#3a2c14,transparent),#07130c;color:#f0f5e6}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(201,151,79,.35);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#e6ddc4;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#a8c256,#c9974f);color:#17220c}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px}.sub{color:#c4cfb2;max-width:760px;line-height:1.55}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(128px,1fr));gap:14px;margin:22px 0}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(201,151,79,.28);border-radius:20px;padding:16px;backdrop-filter:blur(12px)}
.kpi b{font-size:30px;display:block;color:#d9e8b8}.kpi span{color:#b7c49c;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.grid{display:grid;grid-template-columns:1.12fr .88fr;gap:18px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.13);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.trail{position:relative;margin-top:8px}.trail:before{content:"";position:absolute;left:27px;top:26px;bottom:26px;border-left:3px dashed rgba(168,194,86,.55)}
.stop{position:relative;display:flex;gap:16px;align-items:flex-start;margin:0 0 14px;cursor:pointer}
.num{flex:0 0 56px;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:20px;color:#1c1507;background:linear-gradient(145deg,#e0b25f,#c9974f);border:3px solid #22391f;z-index:1}
.stop.sel .num{background:linear-gradient(145deg,#cde89a,#a8c256);box-shadow:0 0 0 5px rgba(168,194,86,.25)}
.stopcard{flex:1;min-width:0;background:rgba(10,24,15,.55);border:1px solid rgba(255,255,255,.12);border-radius:18px;padding:14px 16px}
.stop.sel .stopcard{border-color:#a8c256}
.stopcard h3{margin:0 0 4px;font-size:19px;overflow-wrap:anywhere}
.meta{display:flex;flex-wrap:wrap;gap:6px 14px;color:#c4cfb2;font-size:14px}
.chip{display:inline-block;border:1px solid rgba(201,151,79,.5);color:#e8cf9f;border-radius:999px;padding:2px 10px;font-size:12px;font-weight:700}
.walk{margin:0 0 14px 72px;color:#9db98a;font-size:13px}
#narration{line-height:1.7;font-size:17px;color:#eef4df;overflow-wrap:anywhere}
.alert{border-left:4px solid #e0b25f;background:rgba(224,178,95,.1);border-radius:10px;padding:10px 14px;margin-top:10px;line-height:1.5;overflow-wrap:anywhere}
textarea{width:100%;min-height:150px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#0a1a10;color:#f0f5e6;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#a8c256,#c9974f);color:#17220c;cursor:pointer;margin-top:12px}
.note{color:#a9bc94;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1306</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="stops"></span><b id="k-stops">–</b></div>
<div class="kpi"><span data-i18n="total"></span><b id="k-total">–</b></div>
<div class="kpi"><span data-i18n="visit"></span><b id="k-visit">–</b></div>
<div class="kpi"><span data-i18n="transfer"></span><b id="k-transfer">–</b></div>
<div class="kpi"><span data-i18n="wait"></span><b id="k-wait">–</b></div>
<div class="kpi"><span data-i18n="remaining"></span><b id="k-remaining">–</b></div></div>
<div class="grid">
<section class="card"><h2 data-i18n="trail"></h2><p class="note" data-i18n="trailhint"></p><div class="trail" id="trail"></div></section>
<section class="card"><h2 data-i18n="narration"></h2><p id="narration"></p>
<h2 data-i18n="alerts"></h2><div id="alerts"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="build"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Cultural Heritage Guide",subtitle:"A guided trail through heritage stops: the itinerary respects your time budget and opening hours, estimates transfers, flags accessibility and writes a narration script for every stop — private and offline.",trail:"Guided trail",trailhint:"Follow the dashed path. Click a numbered stop to read its narration script.",stops:"Stops selected",total:"Total min",visit:"Visit min",transfer:"Transfer min",wait:"Wait min",remaining:"Minutes left",narration:"Narration script",alerts:"Alerts",try:"Build your own trail",tryhint:"Paste JSON with budget_minutes, start_time, transfer_minutes and stops (id, name, theme, duration_minutes, story, accessibility, opening_hours, priority) and build locally.",build:"Build itinerary",limits:"Honest limits: stories, hours and accessibility come from the data you provide; transfer time is a flat estimate per leg. Always confirm opening hours and accessibility with the site itself before visiting.",ok:"Itinerary updated.",err:"Invalid JSON or stops.",min:"min",walk:"walk",acc_full:"full access",acc_partial:"partial access",acc_limited:"limited access",acc_none:"no step-free access",hours:"hours",noalerts:"No alerts for this itinerary."},
pt:{title:"Guia de Patrimônio Cultural",subtitle:"Uma trilha guiada por paradas de patrimônio: o roteiro respeita seu orçamento de tempo e os horários de funcionamento, estima deslocamentos, sinaliza acessibilidade e escreve a narração de cada parada — privado e offline.",trail:"Trilha guiada",trailhint:"Siga o caminho tracejado. Clique numa parada numerada para ler a narração dela.",stops:"Paradas escolhidas",total:"Total min",visit:"Visita min",transfer:"Deslocamento min",wait:"Espera min",remaining:"Minutos restantes",narration:"Roteiro de narração",alerts:"Alertas",try:"Monte sua própria trilha",tryhint:"Cole JSON com budget_minutes, start_time, transfer_minutes e stops (id, name, theme, duration_minutes, story, accessibility, opening_hours, priority) e monte localmente.",build:"Montar roteiro",limits:"Limites honestos: histórias, horários e acessibilidade vêm dos dados que você fornece; o deslocamento é uma estimativa fixa por trecho. Confirme sempre horários e acessibilidade com o próprio local antes de visitar.",ok:"Roteiro atualizado.",err:"JSON ou paradas inválidos.",min:"min",walk:"a pé",acc_full:"acesso total",acc_partial:"acesso parcial",acc_limited:"acesso limitado",acc_none:"sem acesso sem degraus",hours:"horário",noalerts:"Sem alertas para este roteiro."},
es:{title:"Guía de Patrimonio Cultural",subtitle:"Una ruta guiada por paradas patrimoniales: el itinerario respeta tu presupuesto de tiempo y los horarios de apertura, estima traslados, señala la accesibilidad y escribe la narración de cada parada — privado y sin conexión.",trail:"Ruta guiada",trailhint:"Sigue el camino punteado. Haz clic en una parada numerada para leer su narración.",stops:"Paradas elegidas",total:"Total min",visit:"Visita min",transfer:"Traslado min",wait:"Espera min",remaining:"Minutos restantes",narration:"Guion de narración",alerts:"Alertas",try:"Crea tu propia ruta",tryhint:"Pega JSON con budget_minutes, start_time, transfer_minutes y stops (id, name, theme, duration_minutes, story, accessibility, opening_hours, priority) y créala localmente.",build:"Crear itinerario",limits:"Límites honestos: las historias, horarios y accesibilidad vienen de los datos que aportas; el traslado es una estimación fija por tramo. Confirma siempre horarios y accesibilidad con el propio sitio antes de visitarlo.",ok:"Itinerario actualizado.",err:"JSON o paradas no válidos.",min:"min",walk:"a pie",acc_full:"acceso total",acc_partial:"acceso parcial",acc_limited:"acceso limitado",acc_none:"sin acceso sin escalones",hours:"horario",noalerts:"Sin alertas para este itinerario."}};
let lang=localStorage.getItem("ara1306-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-stops").textContent=d.stops_selected+"/"+d.stops_total;
 document.getElementById("k-total").textContent=d.total_minutes+"/"+d.budget_minutes;
 document.getElementById("k-visit").textContent=d.visit_minutes;
 document.getElementById("k-transfer").textContent=d.transfer_minutes;
 document.getElementById("k-wait").textContent=d.wait_minutes;
 document.getElementById("k-remaining").textContent=d.remaining_minutes;
 document.getElementById("trail").innerHTML=d.itinerary.map((s,i)=>
  (s.transfer_before_minutes?'<p class="walk">↓ '+s.transfer_before_minutes+" "+t.min+" "+t.walk+"</p>":"")+
  '<div class="stop'+(i===sel?" sel":"")+'" data-i="'+i+'"><div class="num">'+s.number+'</div>'+
  '<div class="stopcard"><h3>'+esc(s.name)+'</h3><div class="meta"><span>'+s.start+"–"+s.end+"</span>"+
  "<span>"+s.duration_minutes+" "+t.min+"</span><span class='chip'>"+esc(s.theme)+"</span>"+
  "<span>"+t["acc_"+s.accessibility]+"</span><span>"+t.hours+" "+s.opening_hours+"</span></div></div></div>").join("");
 const cur=d.itinerary[Math.min(sel,d.itinerary.length-1)];
 document.getElementById("narration").textContent=cur?cur.narrations[lang]:"";
 document.getElementById("alerts").innerHTML=d.alerts.length?
  d.alerts.map(a=>'<div class="alert">'+esc(a.messages[lang])+"</div>").join(""):
  '<p class="note">'+t.noalerts+"</p>";
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1306-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/guide",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({budget_minutes:120,start_time:"09:00",transfer_minutes:8,stops:[{id:"gate",name:"Bronze Gate",theme:"architecture",duration_minutes:25,story:"Cast in 1912 by the foundry quarter.",accessibility:"full",opening_hours:"08:00-18:00",priority:5},{id:"tiles",name:"Tile Workshop",theme:"craft",duration_minutes:35,story:"Hand-painted tiles line the old town facades.",accessibility:"full",opening_hours:"09:30-16:30",priority:5}]},null,2);
apply();
</script></body></html>
"""
