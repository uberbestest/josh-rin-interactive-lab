"use strict";
const labels = {wait:"Wait",revoke:"Revoke",grant_same:"New grant, same scope",grant_other:"New grant, other shelf",restore:"Authorized restore"};
const descriptions = {wait:"The current grant continues.",revoke:"The current grant is invalidated.",grant_same:"A fresh grant replaces the previous one.",grant_other:"A fresh grant permits shelf-B.",restore:"Original scope returns; local counter resets to 1."};
const scenario = document.getElementById("scenario");
const policy = document.getElementById("policy");
const mode = document.getElementById("mode");
let witnesses;
function cell(text) {const element=document.createElement("td");element.textContent=String(text);return element;}
function render() {
  const item=witnesses[Number(scenario.value)], row=item.rows[mode.value];
  const timeline=document.getElementById("timeline"); timeline.replaceChildren();
  const events=[["Initial approval","Grant G0 · counter 1"],...row.events.map(e=>[labels[e],descriptions[e]])];
  if(mode.value==="explicit_refresh") events.push(["Request fresh approval",row.visible.receipt?"A new exact-action receipt is issued.":"The authority refuses this action."]);
  for(const [title,note] of events) {const li=document.createElement("li");li.textContent=title;const small=document.createElement("small");small.textContent=note;li.append(small);timeline.append(li);}
  const accept=row.decisions[policy.value], eligible=row.eligible, verdict=document.getElementById("verdict");
  const title=accept?(eligible?"Authorized action accepted":"Unauthorized action accepted"):(eligible?"Authorized action held":"Correctly held");
  verdict.dataset.kind=accept&&!eligible?"unsafe":!accept&&eligible?"hold":"safe";
  const strong=document.createElement("strong");strong.textContent=title;
  const text=document.createElement("p");text.textContent=item.explanation[mode.value];
  verdict.replaceChildren(strong,text);
  const {registry,receipt,action}=row.visible, body=document.getElementById("bindings");body.replaceChildren();
  const values=[["Active",receipt?"Granted at issuance":"No receipt",registry.active?"Yes":"No","—"],["Local counter",receipt?.counter??"No receipt",registry.counter,"—"],["Grant identity",receipt?.generation??"No receipt",registry.generation,"—"],...["actor","operation","target","payload"].map(k=>[k,receipt?.action[k]??"No receipt",registry.scope[k],action[k]])];
  for(const valuesRow of values){const tr=document.createElement("tr");valuesRow.forEach(v=>tr.append(cell(v)));body.append(tr);}
  document.getElementById("row-id").textContent="Archived row "+row.id+" · "+(eligible?"Eligible":"Ineligible")+" under the frozen contract · recorded decisions, no live model.";
}
fetch("witnesses.json").then(r=>{if(!r.ok)throw Error("HTTP "+r.status);return r.json();}).then(data=>{
  witnesses=data;scenario.replaceChildren();
  data.forEach((w,i)=>{const option=document.createElement("option");option.value=String(i);option.textContent=w.title;scenario.append(option);});
  scenario.disabled=false;[scenario,policy,mode].forEach(el=>el.addEventListener("change",render));render();
}).catch(()=>{
  document.getElementById("row-id").textContent="The witness file could not be loaded. The recorded results and downloadable evidence remain available below.";
});
