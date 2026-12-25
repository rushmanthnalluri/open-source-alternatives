'use strict';
// Exercise the production search implementation with a lightweight DOM test double.
// Actual browser layout and accessibility must also be checked independently.
const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const data=JSON.parse(fs.readFileSync(process.argv[2]));
class El {
  constructor(){this.value='';this.checked=false;this.disabled=false;this.children=[];this.handlers={};this.textContent='';this.hidden=false;}
  addEventListener(k,f){this.handlers[k]=f;}
  replaceChildren(...items){this.children=items;}
  append(...items){this.children.push(...items);}
}
const els=new Map(), $=id=>{if(!els.has(id))els.set(id,new El());return els.get(id);};
const ctx=vm.createContext({document:{getElementById:$,createElement:()=>new El()},URL,Option:class{constructor(label,value){this.label=label;this.value=value;}},fetch:async path=>{assert.equal(path,'catalog.json');return {ok:true,json:async()=>data};}});
vm.runInContext(fs.readFileSync('site/app.js','utf8'),ctx);
setImmediate(()=>{
  assert.equal($('status').textContent,`Showing 24 of ${data.length.toLocaleString('en-US')} matches`);
  $('example').handlers.click();assert.equal($('status').textContent,'Showing 2 of 2 matches');
  $('q').value='pirate weather';$('q').handlers.input();assert.equal($('status').textContent,'Showing 0 of 0 matches');
  $('noauth').checked=false;$('noauth').handlers.change();assert.equal($('status').textContent,'Showing 1 of 1 matches');
  $('clear').handlers.click();$('more').handlers.click();assert.equal($('status').textContent,`Showing 48 of ${data.length.toLocaleString('en-US')} matches`);
  $('kind').value='app';$('kind').handlers.change();assert.equal($('status').textContent,`Showing 24 of ${data.filter(r=>r.kind==='app').length.toLocaleString('en-US')} matches`);assert($('noauth').disabled);
  console.log('Catalog load, query, auth filter, preset, reset, pagination and app filters passed.');
});
