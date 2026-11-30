"use strict";
function parseDecimal(v) {
  if(typeof v!=="string"||!/^[0-9]{1,12}(?:[.,][0-9]{1,6})?$/.test(v)) throw Error("invalid");
  const [a,b=""]=v.replace(",",".").split(".");
  return BigInt(a)*1000000n+BigInt(b.padEnd(6,"0"));
}

function decimalText(n,d) {
  const s=(n<0n?-n:n).toString().padStart(d+1,"0");
  return (n<0n?"-":"")+s.slice(0,-d)+"."+s.slice(-d);
}

function ratio2(n,d) {
  if(d<=0n||n<0n)throw Error("invalid");
  return decimalText((n*200n+d)/(2n*d),2);
}

function budget(income,expense) {
  const i=parseDecimal(income),e=parseDecimal(expense);
  return {balance:decimalText(i-e,6).replace(/0+$/,"").replace(/\.$/,""),share:i===0n?null:ratio2(e*100n,i)};
}

function work(net,hours,cost) {
  const n=parseDecimal(net),h=parseDecimal(hours),c=parseDecimal(cost);
  return {rate:ratio2(n,h),equivalent:ratio2(c*h,n*1000000n)};
}

// LI-006E: frozen research inputs from the pinned TSV replay; not production data.
const REFERENCE_VERSION="reference-worker-01-pl-nl-2020-v1";
const REFERENCE_ROWS=Object.freeze({
  PL:Object.freeze({currency:"PLN",net:"50545.14",hours:"2021"}),
  NL:Object.freeze({currency:"EUR",net:"39142.87",hours:"2070"})
});

function referenceWorker(country,currency,year,cost=null) {
  if(typeof country!=="string"||!Object.hasOwn(REFERENCE_ROWS,country)||year!==2020)throw Error("invalid context");
  const row=REFERENCE_ROWS[country];
  if(currency!==row.currency)throw Error("invalid currency");
  const rate=ratio2(parseDecimal(row.net),parseDecimal(row.hours));
  const equivalent=cost===null?null:work(row.net,row.hours,cost).equivalent;
  return {version_id:REFERENCE_VERSION,kind:"source_backed_reference_scenario",
    country,currency,year,annual_modeled_net:row.net,annual_proxy_paid_hours:row.hours,
    modeled_net_per_paid_hour:rate,equivalent_paid_hours:equivalent,
    population_matched:false,calculation_eligible:false,production_eligible:false};
}

function isLocalReferenceHost(host) {
  return ["localhost","127.0.0.1","[::1]"].includes(host);
}

function mountReference(doc) {
  const el=id=>doc.getElementById(id), panel=el("panel-reference");
  const country=el("reference-country"),cost=el("reference-cost");
  const localized=v=>doc.documentElement.lang==="en"?v:v.replace(".",",");
  function refresh() {
    const row=Object.hasOwn(REFERENCE_ROWS,country.value)?REFERENCE_ROWS[country.value]:null;
    el("reference-results").hidden=true;
    for(const id of ["reference-net","reference-hours","reference-rate","reference-equivalent"])el(id).textContent="—";
    if(!row){el("reference-message").textContent=panel.dataset.invalid;return;}
    el("reference-currency").textContent=row.currency;
    const base=referenceWorker(country.value,row.currency,2020);
    el("reference-net").textContent=localized(base.annual_modeled_net)+" "+row.currency;
    el("reference-hours").textContent=base.annual_proxy_paid_hours+" h";
    el("reference-rate").textContent=localized(base.modeled_net_per_paid_hour)+" "+row.currency+"/h";
    if(cost.value===""){el("reference-message").textContent=panel.dataset.blank;return;}
    try {
      const result=referenceWorker(country.value,row.currency,2020,cost.value);
      el("reference-equivalent").textContent=localized(result.equivalent_paid_hours)+" h";
      el("reference-results").hidden=false;
      el("reference-message").textContent=panel.dataset.sim;
    } catch(_){el("reference-message").textContent=panel.dataset.invalid;}
  }
  function clear(){cost.value="";refresh();}
  country.addEventListener("change",clear);
  cost.addEventListener("input",refresh);
  el("reference-clear").addEventListener("click",clear);
  refresh();
}

function mount(doc, enableReference=false) {
  const el=id=>doc.getElementById(id);
  if(!el("dashboard-mode"))return;
  const fields={budget:["income","expense"],time:["net","hours","cost"]};
  const results={budget:["balance","share"],time:["rate","equivalent"]};
  function show() {
    const mode=el("dashboard-mode");
    const allowed=enableReference?["budget","pps","time","reference"]:["budget","pps","time"];
    if(!allowed.includes(mode.value))mode.value="budget";
    for(const m of ["budget","pps","time","reference"]){
      const panel=el("panel-"+m);
      if(panel)panel.hidden=mode.value!==m;
    }
  }
  function refresh(m) {
    const p=el("panel-"+m),currency=el(m+"-country").value==="PL"?"PLN":"EUR";
    el(m+"-currency").textContent=currency;
    el(m+"-results").hidden=true;
    for(const k of results[m])el(m+"-"+k).textContent="—";
    const v=fields[m].map(k=>el(m+"-"+k).value),msg=el(m+"-message");
    if(v.some(x=>x==="")){msg.textContent=p.dataset.blank;return;}
    try {
      const r=m==="budget"?budget(...v):work(...v);
      for(const k of results[m]){
        const unit=k==="share"?"%":k==="equivalent"?"h":k==="rate"?currency+"/h":currency;
        el(m+"-"+k).textContent=r[k]===null?p.dataset.undefined:(doc.documentElement.lang==="en"?r[k]:r[k].replace(".",","))+" "+unit;
      }
      msg.textContent=p.dataset.sim;el(m+"-results").hidden=false;
    }catch(_){msg.textContent=p.dataset.invalid;}
  }
  function clear(m){for(const k of fields[m])el(m+"-"+k).value="";refresh(m);}
  el("dashboard-controls").hidden=false;el("dashboard-mode").addEventListener("change",show);
  for(const m of ["budget","time"]){
    el(m+"-controls").hidden=false;
    for(const k of fields[m])el(m+"-"+k).addEventListener("input",()=>refresh(m));
    for(const k of (m==="budget"?["country","period","basis"]:["country","period"]))el(m+"-"+k).addEventListener("change",()=>clear(m));
    el(m+"-clear").addEventListener("click",()=>clear(m));refresh(m);
  }
  el("pps-category").addEventListener("change",()=>{el("pps-selected").textContent=el("pps-category").value;});
  el("pps-controls").hidden=false;
  const option=el("reference-mode-option");
  if(option){option.hidden=!enableReference;option.disabled=!enableReference;}
  if(enableReference&&option)mountReference(doc);
  show();
}

if (typeof module !== "undefined" && module.exports) module.exports = {parseDecimal,budget,work,mount,referenceWorker,isLocalReferenceHost};
if (typeof document !== "undefined") mount(document,isLocalReferenceHost(typeof location==="undefined"?"":location.hostname));
