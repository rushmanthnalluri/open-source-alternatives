'use strict';
const $ = id => document.getElementById(id);
const labels = {app:'Open-source app',service:'Free-tier service lead',api:'Public API',directory:'Reference directory'};
let all = [], limit = 24;
const e = (tag, text, cls) => {const el=document.createElement(tag);if(text!==undefined)el.textContent=text;if(cls)el.className=cls;return el;};
function safeLink(url,text,cls) {
  try {const u=new URL(url);if(u.protocol!=='https:'||u.username||u.password)return e('span',text,cls);
    const a=e('a',text,cls);a.href=u.href;a.rel='noopener noreferrer';return a;
  } catch {return e('span',text,cls);}
}
function categories() {
  const kind=$('kind').value, prev=$('category').value;
  const options=Array.from(new Set(all.filter(r=>!kind||r.kind===kind).map(r=>r.category))).sort((a,b)=>a.localeCompare(b));
  $('category').replaceChildren(new Option('All categories',''),...options.map(c=>new Option(c,c)));
  if(options.includes(prev))$('category').value=prev;
  const disabled=kind!==''&&kind!=='api';
  for(const id of ['noauth','https','cors']) {if(disabled)$(id).checked=false;$(id).disabled=disabled;}
}
function filtered() {
  const terms=$('q').value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  const kind=$('kind').value, cat=$('category').value;
  const no=$('noauth').checked, https=$('https').checked, cors=$('cors').checked;
  return all.filter(r=>(!kind||r.kind===kind)&&(!cat||r.category===cat)&&(!(no||https||cors)||r.kind==='api')&&(!no||r.auth==='No')&&(!https||r.https==='Yes')&&(!cors||r.cors==='Yes')&&terms.every(t=>Object.values(r).join(' ').toLowerCase().includes(t)));
}
function render(reset=true) {
  if(reset)limit=24;
  const matches=filtered();
  $('status').textContent=`Showing ${Math.min(limit,matches.length)} of ${matches.length.toLocaleString()} matches`;
  const cards = matches.slice(0,limit).map(r=>{
    const card=e('article',undefined,'card');
    card.append(e('span',labels[r.kind]+' · '+r.category,'kicker'));
    const title=e('h3');title.append(safeLink(r.url,r.name));card.append(title,e('p',r.description));
    if(r.kind==='api') card.append(e('p',`Auth: ${r.auth} · HTTPS: ${r.https} · CORS: ${r.cors}`,'meta'));
    if(r.license)card.append(e('p','License: '+r.license,'meta'));
    if(r.platform)card.append(e('p',r.platform,'meta'));
    if(r.caution)card.append(e('p',r.caution,'caution'));
    if(r.evidence)card.append(safeLink(r.evidence,r.auth_checked?'Auth docs checked '+r.auth_checked:(r.kind==='app'?'License evidence':r.status||'Source evidence'),'evidence'));
    return card;
  });
  if(!cards.length)cards.push(e('p','No matches. Try a broader query or reset the filters.'));
  $('results').replaceChildren(...cards);$('more').hidden=matches.length<=limit;
}
for(const id of ['q','category','noauth','https','cors'])$(id).addEventListener(id==='q'?'input':'change',()=>render());
$('kind').addEventListener('change',()=>{categories();render();});
$('example').addEventListener('click',()=>{$('q').value='open-meteo';$('kind').value='api';categories();$('category').value='Weather';$('noauth').checked=true;$('https').checked=false;$('cors').checked=false;render();});
$('clear').addEventListener('click',()=>{$('q').value='';$('kind').value='';$('category').value='';for(const id of ['noauth','https','cors'])$(id).checked=false;categories();render();});
$('more').addEventListener('click',()=>{limit+=24;render(false);});
fetch('catalog.json').then(r=>{if(!r.ok)throw Error('Catalog unavailable');return r.json();}).then(data=>{
  if(!Array.isArray(data))throw Error('Invalid catalog');all=data;
  $('summary').replaceChildren(...Object.keys(labels).map(k=>e('span',all.filter(r=>r.kind===k).length.toLocaleString()+' '+({app:'open-source apps',service:'service leads',api:'API listings',directory:'directories'}[k]),'stat')));
  categories();render();
}).catch(()=>{$('status').textContent='Catalog unavailable. Try refreshing or browse GitHub.';});
