"""Trilingual dark copper-glass UI: sliders left, scenario cards right."""
HTML = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1294 — Local Marketing Simulator</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 500px at 15% 0,#3a2418,transparent),#14100e;color:#f7ece3}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;justify-content:space-between;align-items:center}
h1{margin:0;font-size:clamp(26px,4vw,42px)}h1 span{color:#f0b285}.sub{color:#cdb2a1;max-width:640px}
.pills{display:flex;gap:6px;flex-wrap:wrap}.pills button,.btn{background:#2a1e18;color:#f7ece3;border:1px solid #7a523c;border-radius:999px;padding:8px 16px;cursor:pointer}
.pills button.on{background:#e8a87c;color:#241611;font-weight:700}.grid{display:grid;grid-template-columns:minmax(260px,360px) 1fr;gap:18px;margin-top:18px}
@media(max-width:760px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,235,220,.06);border:1px solid rgba(240,178,133,.35);border-radius:20px;padding:18px;backdrop-filter:blur(8px)}
.ctl{margin:16px 0}.ctl label{display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px;color:#e8cfbc}
.ctl output{color:#f0b285;font-weight:700;font-size:18px}input[type=range]{width:100%;accent-color:#e8a87c;height:28px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px}
.big{font-size:34px;font-weight:800;color:#f0b285}.row{display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px;padding:4px 0;border-bottom:1px solid rgba(255,255,255,.07)}
.mut{color:#cdb2a1}.warn{color:#f2c94c}.btn{background:#e8a87c;color:#241611;font-weight:700;margin-top:10px}
</style></head><body><div class="wrap">
<header><div><h1>ARA 1294 · <span data-i18n="title"></span></h1><p class="sub" data-i18n="subtitle"></p></div>
<nav class="pills" aria-label="language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<div class="grid">
<section class="card"><h2 data-i18n="sliders"></h2><div id="ctls"></div>
<button class="btn" id="demoBtn" data-i18n="demo"></button><p class="warn" data-i18n="disclaimer"></p></section>
<section><div class="cards" id="cards"></div>
<div class="card" style="margin-top:14px"><h2 data-i18n="ranking"></h2><p id="ranking" class="big" style="font-size:22px"></p>
<h3 data-i18n="sensitivity"></h3><div id="sens"></div></div></section>
</div></div>
<script>
const I18N={
en:{title:"Local Marketing Simulator",subtitle:"Test local campaign scenarios and costs — sliders on the left, scenario cards on the right, all on your machine.",sliders:"Campaign sliders",budget:"Monthly budget",cpc:"CPC (cost per click)",conversion:"Conversion rate %",close:"Close rate %",ticket:"Average ticket",margin:"Margin %",months:"Months",demo:"Load demo scenarios",disclaimer:"Simulation only: it does not guarantee results and is not financial advice.",ranking:"Ranking by ROI",sensitivity:"Sensitivity",cpcUp:"CPC +20%",convDown:"Conversion −20%",clicks:"Clicks / month",leads:"Leads / month",sales:"Sales / month",revenue:"Revenue / month",gross:"Gross profit",net:"Net profit / month",roi:"ROI",cac:"CAC",breakeven:"Break-even sales",totalNet:"Net over period",custom:"Your scenario",error:"Could not simulate. Check the values."},
pt:{title:"Simulador de Marketing Local",subtitle:"Teste cenários e custos de campanhas locais — sliders à esquerda, cartões de cenário à direita, tudo na sua máquina.",sliders:"Sliders da campanha",budget:"Orçamento mensal",cpc:"CPC (custo por clique)",conversion:"Taxa de conversão %",close:"Taxa de fechamento %",ticket:"Ticket médio",margin:"Margem %",months:"Meses",demo:"Carregar cenários da demo",disclaimer:"Apenas simulação: não garante resultado e não é aconselhamento financeiro.",ranking:"Ranking por ROI",sensitivity:"Sensibilidade",cpcUp:"CPC +20%",convDown:"Conversão −20%",clicks:"Cliques / mês",leads:"Leads / mês",sales:"Vendas / mês",revenue:"Receita / mês",gross:"Lucro bruto",net:"Lucro líquido / mês",roi:"ROI",cac:"CAC",breakeven:"Vendas de break-even",totalNet:"Líquido no período",custom:"Seu cenário",error:"Não foi possível simular. Confira os valores."},
es:{title:"Simulador de Marketing Local",subtitle:"Prueba escenarios y costos de campañas locales: controles a la izquierda, tarjetas de escenario a la derecha, todo en tu máquina.",sliders:"Controles de campaña",budget:"Presupuesto mensual",cpc:"CPC (costo por clic)",conversion:"Tasa de conversión %",close:"Tasa de cierre %",ticket:"Ticket promedio",margin:"Margen %",months:"Meses",demo:"Cargar escenarios de la demo",disclaimer:"Solo simulación: no garantiza resultados y no es asesoramiento financiero.",ranking:"Ranking por ROI",sensitivity:"Sensibilidad",cpcUp:"CPC +20%",convDown:"Conversión −20%",clicks:"Clics / mes",leads:"Leads / mes",sales:"Ventas / mes",revenue:"Ingresos / mes",gross:"Beneficio bruto",net:"Beneficio neto / mes",roi:"ROI",cac:"CAC",breakeven:"Ventas de equilibrio",totalNet:"Neto en el período",custom:"Tu escenario",error:"No se pudo simular. Revisa los valores."}
};
let lang=localStorage.getItem("ara1294-lang")||"en"; if(!I18N[lang])lang="en";
const F=[["budget",100,6000,50,1500],["cpc",0.5,8,0.1,2.5],["conversion",1,30,0.5,8],["close",5,90,1,35],["ticket",20,800,5,220],["margin",5,90,1,45],["months",1,12,1,3]];
const ctls=document.getElementById("ctls");
F.forEach(([k,min,max,step,val])=>{const d=document.createElement("div");d.className="ctl";
 d.innerHTML=`<label><span data-i18n="${k}"></span><output id="o-${k}"></output></label><input type="range" id="i-${k}" min="${min}" max="${max}" step="${step}" value="${val}">`;
 ctls.appendChild(d);});
let last=null;
const fmt=n=>n==null?"—":Number(n).toLocaleString(lang==="en"?"en-US":lang==="pt"?"pt-BR":"es-ES",{maximumFractionDigits:2});
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;localStorage.setItem("ara1294-lang",lang);
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]||e.dataset.i18n);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 F.forEach(([k])=>document.getElementById("o-"+k).textContent=document.getElementById("i-"+k).value);
 if(last)render(last);}
function render(r){last=r;const t=I18N[lang];
 document.getElementById("cards").innerHTML=r.scenarios.map(s=>`<article class="card"><h3>${s.name==="Custom"?t.custom:s.name}</h3>
 <div class="big">${fmt(s.net_profit)}</div><div class="mut">${t.net} · ${t.roi} ${(s.roi*100).toFixed(1)}%</div>
 ${[["clicks",s.clicks],["leads",s.leads],["sales",s.sales],["revenue",s.revenue],["gross",s.gross_profit],["cac",s.cac],["breakeven",s.breakeven_sales],["totalNet",s.totals.net_profit]].map(([k,v])=>`<div class="row"><span>${t[k]}</span><b>${fmt(v)}</b></div>`).join("")}</article>`).join("");
 document.getElementById("ranking").textContent=r.ranking_by_roi.join(" › ");
 const s=r.scenarios[0];
 document.getElementById("sens").innerHTML=[["cpcUp",s.sensitivity.cpc_plus_20],["convDown",s.sensitivity.conversion_minus_20]]
  .map(([k,v])=>`<div class="row"><span>${t[k]}</span><b>${t.net}: ${fmt(v.net)} (${fmt(v.net_delta)})</b></div>`).join("");}
async function post(payload){const r=await fetch("/api/simulate",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
 if(!r.ok)throw new Error();render(await r.json());}
async function run(){const v=k=>parseFloat(document.getElementById("i-"+k).value);
 F.forEach(([k])=>document.getElementById("o-"+k).textContent=document.getElementById("i-"+k).value);
 try{await post({scenarios:[{name:"Custom",budget:v("budget"),cpc:v("cpc"),conversion_rate:v("conversion")/100,close_rate:v("close")/100,ticket:v("ticket"),margin:v("margin")/100,months:parseInt(v("months"))}]});}
 catch(e){document.getElementById("ranking").textContent=I18N[lang].error;}}
F.forEach(([k])=>document.getElementById("i-"+k).addEventListener("input",run));
document.getElementById("demoBtn").onclick=async()=>{const r=await fetch("/api/demo");render(await r.json());};
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;apply();});
apply();run();
</script></body></html>
"""
