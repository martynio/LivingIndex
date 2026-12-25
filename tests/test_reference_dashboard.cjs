"use strict";
const assert = require("node:assert/strict");
const api = require("../web/assets/js/dashboard.js");
let count=0;
function eq(a,b){assert.deepEqual(a,b);count++;}
function rejects(fn){assert.throws(fn);count++;}
for(const [country,currency,net,hours,rate,equivalent] of [
  ["PL","PLN","50545.14","2021","25.01","4.00"],
  ["NL","EUR","39142.87","2070","18.91","5.29"]
]){
  const r=api.referenceWorker(country,currency,2020,"100");
  eq([r.annual_modeled_net,r.annual_proxy_paid_hours,r.modeled_net_per_paid_hour,r.equivalent_paid_hours],[net,hours,rate,equivalent]);
  eq([r.version_id,r.kind,r.country,r.currency,r.year],["reference-worker-01-pl-nl-2020-v1","source_backed_reference_scenario",country,currency,2020]);
  eq([r.population_matched,r.calculation_eligible,r.production_eligible],[false,false,false]);
  eq(api.referenceWorker(country,currency,2020).equivalent_paid_hours,null);
  eq(api.referenceWorker(country,currency,2020,"0").equivalent_paid_hours,"0.00");
  eq(api.referenceWorker(country,currency,2020,"12,34"),api.referenceWorker(country,currency,2020,"12.34"));
}
for(const args of [["DE","EUR",2020],["PL","EUR",2020],["NL","EUR",2021],["NL","EUR","2020"],["toString","EUR",2020],["__proto__","EUR",2020]])rejects(()=>api.referenceWorker(...args));
for(const v of ["","-1","1e3","NaN","Infinity","0.0000001","1234567890123",true,1])rejects(()=>api.referenceWorker("PL","PLN",2020,v));
for(const host of ["localhost","127.0.0.1","[::1]"])eq(api.isLocalReferenceHost(host),true);
for(const host of ["","martynio.github.io","localhost.example.com","192.168.1.1","127.0.0.2"])eq(api.isLocalReferenceHost(host),false);

function fixture(lang,enabled){
  const nodes=new Map();
  const get=id=>{
    if(!nodes.has(id))nodes.set(id,{value:"",textContent:"",hidden:true,disabled:true,dataset:{blank:"blank",invalid:"invalid",undefined:"undefined",sim:"simulation"},events:{},addEventListener(k,f){this.events[k]=f;}});
    return nodes.get(id);
  };
  const change=(id,v,event="change")=>{get(id).value=v;get(id).events[event]();};
  get("dashboard-mode").value="budget";
  for(const id of ["budget-country","time-country","reference-country"])get(id).value="PL";
  api.mount({getElementById:get,documentElement:{lang}},enabled);
  return {get,change};
}
for(const lang of ["en","pl","nl"]){
  const format=s=>lang==="en"?s:s.replace(".",",");
  let {get,change}=fixture(lang,true);
  eq([get("reference-mode-option").hidden,get("reference-mode-option").disabled,get("panel-reference").hidden],[false,false,true]);
  change("budget-income","2000","input");change("budget-expense","1500","input");
  change("dashboard-mode","reference");
  eq([get("panel-reference").hidden,get("panel-budget").hidden,get("panel-pps").hidden,get("panel-time").hidden],[false,true,true,true]);
  eq([get("reference-net").textContent,get("reference-hours").textContent,get("reference-rate").textContent],[format("50545.14")+" PLN","2021 h",format("25.01")+" PLN/h"]);
  eq(get("reference-results").hidden,true);
  change("reference-cost","100","input");eq(get("reference-equivalent").textContent,format("4.00")+" h");eq(get("reference-results").hidden,false);
  change("reference-country","NL");eq([get("reference-currency").textContent,get("reference-cost").value,get("reference-results").hidden],["EUR","",true]);
  eq([get("reference-net").textContent,get("reference-hours").textContent,get("reference-rate").textContent],[format("39142.87")+" EUR","2070 h",format("18.91")+" EUR/h"]);
  change("reference-cost","100","input");eq(get("reference-equivalent").textContent,format("5.29")+" h");
  change("reference-cost","-1","input");eq([get("reference-results").hidden,get("reference-equivalent").textContent,get("reference-message").textContent],[true,"—","invalid"]);
  change("reference-cost","0","input");eq(get("reference-equivalent").textContent,format("0.00")+" h");
  get("reference-clear").events.click();eq([get("reference-cost").value,get("reference-results").hidden],["",true]);
  change("reference-country","__proto__");eq([get("reference-rate").textContent,get("reference-message").textContent],["—","invalid"]);
  change("dashboard-mode","budget");eq([get("budget-balance").textContent,get("panel-reference").hidden],["500 PLN",true]);
  ({get,change}=fixture(lang,false));
  eq([get("reference-mode-option").hidden,get("reference-mode-option").disabled,get("panel-reference").hidden],[true,true,true]);
  change("dashboard-mode","reference");eq([get("dashboard-mode").value,get("panel-reference").hidden,get("panel-budget").hidden],["budget",true,false]);
}
console.log("Reference dashboard assertions PASS: "+count);
