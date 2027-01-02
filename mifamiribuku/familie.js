geschiedenis.then(all=>{if(!all)return;
'use strict';
(() => {
if(typeof all==='undefined'||typeof archiefTitels==='undefined'){
 document.querySelector('main').innerHTML='<div class="wrap page"><h1>De familieatlas kon niet laden</h1><p>Probeer het opnieuw of ga naar <a class="read" href="../stamboom/">het familieverhaal</a></p></div>';
 return;
}
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const main=$('main'), dialog=$('#panel'), body=$('#body'), menu=$('nav');
const html=s=>String(s??'').replace(/[<>"&']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const clean=s=>String(s??'').normalize('NFD').toLowerCase().replace(/[\u0300-\u036f]/g,'').replace(/[^\p{Letter}\p{Number}]+/gu,' ').trim();
const matches=(data,q)=>!q.trim()||!!clean(q)&&clean(q).split(' ').every(k=>data.includes(k));
const paths={
 tree:'M9 3h6v5H9zM12 8v4M5 16v-4h14v4M2 16h6v5H2zM16 16h6v5h-6z',
 book:'M12 6C9 4 5 4 2 5v14c3-1 7-1 10 1 3-2 7-2 10-1V5c-3-1-7-1-10 1Zm0 0v14',
 lock:'M5 10h14v11H5zM8 10V7a4 4 0 0 1 8 0v3M12 14v3',
 group:'M15 21v-2a5 5 0 0 0-5-5H7a5 5 0 0 0-5 5v2M12 7.5a3.5 3.5 0 1 1-7 0 3.5 3.5 0 0 1 7 0Zm4-3a3.5 3.5 0 0 1 0 6.7M22 21v-2a5 5 0 0 0-4-4.9',
 paper:'M13.5 2H5v20h14V7.5L13.5 2ZM13 2v6h6M8 12h8M8 16h6',
 next:'m9 6 6 6-6 6', close:'M6 6l12 12M18 6 6 18',
 search:'M18 10.5a7.5 7.5 0 1 1-15 0 7.5 7.5 0 0 1 15 0ZM16 16l5 5',
 fan:'M2 17a10 10 0 0 1 20 0H2ZM12 17V7m0 10 7-7m-7 7-7-7M9 21h6',
 expand:'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6',
 pin:'M12 22S4.5 14.5 4.5 9.5a7.5 7.5 0 0 1 15 0C19.5 14.5 12 22 12 22ZM15 9a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z',
 clock:'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0ZM12 7v5l3 2'
};
const ico=k=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${paths[k]}"/></svg>`;
const routes={start:'Start',stamboom:'Stamboom',verhalen:'Verhalen',tijdlijn:'Tijdlijn',plaatsen:'Plaatsen',archief:'Archief'};
const sides={V:'Vaderzijde',M:'Moederzijde'};
const maternalGrandfather=all.find(p=>p.status && p.a.includes(6))
const firstName=String(maternalGrandfather?.n || '').trim().split(/\s+/)[0]
const grandfatherLabel=firstName ? 'Opa '+firstName : 'Opa van moederskant'
const branchNames=['Vroom','Hasselbaïnk','Daniels','Sibelo'], kinNames=['Opa Brecht','Oma Marie',grandfatherLabel,'Oma Lygia'];
const line=k=>{while(k>7)k=Math.floor(k/2);return k;};
const people=all.filter(p=>p.status),pubIndex=new Map(people.map((v,i)=>[v,i]));
const by={},unique=arr=>[...new Set(arr)];
const records=people.map((p,j)=>{
 p.a.forEach(k=>by[k]=j);
 const branches=unique(p.a.map(line));
 const wings=unique(branches.map(k=>k===2||k===4||k===5?'V':'M'));
 const label=wings.map(k=>sides[k]).join(' en ');
 const search=clean([p.n,p.b,p.d,p.bp,p.dp,p.status,label,...branches.map(k=>kinNames[k-4])].join(' '));
 return {j,branches,wings,label,search};
});
const references=unique(people.flatMap(p=>p.links)).filter(url=>/^https:\/\/(service\.archief\.nl|www\.nationaalarchief\.nl)\//.test(url)).map((url,i)=>{
 const ids=records.filter(r=>people[r.j].links.includes(url)).map(r=>r.j);
 const title=archiefTitels[url]||'Archiefstuk '+(i+1);
 return {url,title,ids,search:clean([title,...ids.map(j=>people[j].n)].join(' '))};
}).sort((a,b)=>a.title.localeCompare(b.title,'nl',{numeric:true}));
const gens=Math.floor(Math.log2(Math.max(...Object.keys(by))))+1;
const dates=p=>p.d||p.z?[p.b||'?',p.d||'†'].join(' – '):p.b?'Geb. '+p.b:'Datum onbekend';
const initial=p=>p.n.trim().split(/\s+/).filter((v,i,a)=>i===0||i===a.length-1).map(s=>s[0]).join('').toUpperCase();
const avatar=j=>`<span class="avatar tone${Math.max(0,line(people[j].a[0]||4)-4)}">${html(initial(people[j]))}</span>`;
const row=(j,extra='')=>`<button class="linkrow" data-p="${j}">${avatar(j)}<span><b>${html(people[j].n)}</b><small>${html(extra||dates(people[j]))}</small></span>${ico('next')}</button>`;
const input=(id,ph,val='')=>`<label class="field">${ico('search')}<input id="${id}" aria-label="${html(ph)}" placeholder="${html(ph)}" autocomplete="off" spellcheck="false" type="search" value="${html(val)}"></label>`;
const select=(id,label,pairs,value='')=>`<select id="${id}" aria-label="${label}">${Object.entries(pairs).map(([v,t])=>`<option value="${html(v)}" ${v===value?'selected':''}>${html(t)}</option>`).join('')}</select>`;
const filters=()=>select('side','Familiezijde',{'':'Alle personen',...sides});
const nothing=`<div class="empty"><p>Geen resultaten gevonden. Probeer een andere spelling of pas de filters aan.</p><button class="btn soft" data-reset>Wis filters</button></div>`;
const seg=(set,cur,key,label)=>`<div class="seg" role="group" aria-label="${label}">${Object.entries(set).map(([v,t])=>`<button data-${key}="${v}" aria-pressed="${v===cur}">${t}</button>`).join('')}</div>`;
const header=(title,desc,buttons='')=>`<div class="lead wrap"><div><div class="eyebrow">Mi Famiri Buku</div><h1>${title}</h1><p>${desc}</p></div>${buttons}</div>`;
const family=(i)=>`<button class="family tone${i}" data-branch="${i+4}"><span class="tag">${i<2?'Vaderzijde':'Moederzijde'}</span><span class="surname">${branchNames[i]}</span><span class="kin">${html(kinNames[i])}</span><span class="read">Bekijk tak ${ico('next')}</span></button>`;
let active='start', familySide='', center=1, view='boom', place='';
const login=`<a href="../toegang/" class="btn">${ico('lock')}Inloggen voor familie</a>`;
const familyInfo=`<section class="wrap family-info"><div><h2>De volledige familieatlas</h2><p>Hier zie je alleen de openbare stamboom. Sta je op de toegangslijst? Met je e-mailadres en een eenmalige code kun je alle profielen bekijken.</p></div>${login}</section>`;
// Behoud het portret en de kop uit index.html bij laden en navigeren.
const opening=main.querySelector('.hero');
function start(){
 main.replaceChildren(opening);
 opening.querySelector('#laad').innerHTML=`
 <div class="actions"><a class="btn" href="#stamboom">${ico('tree')}Verken de stamboom</a><a class="btn soft" href="#verhalen">${ico('book')}Lees ons verhaal</a></div>
 <div class="stats"><button data-find>${ico('group')}<strong>${people.length}</strong> profielen</button><a href="#stamboom">${ico('tree')}<strong>${gens}</strong> generaties</a><a href="#archief">${ico('paper')}<strong>${references.length}</strong> bronnen</a></div>`;
 main.insertAdjacentHTML('beforeend',`<section class="wrap families" aria-label="Onze familietakken"><div class="bar"><h2>Onze familietakken</h2>${seg({'':'Alle',V:'Vaderzijde',M:'Moederzijde'},familySide,'side','Familietakken filteren')}</div><div class="four" aria-live="polite"></div></section>
 ${familyInfo}`);
 showBranches();
}
function showBranches(){
 $('.four').classList.toggle('filtered',!!familySide);
 $('.four').innerHTML=branchNames.map((_,i)=>!familySide||familySide===(i<2?'V':'M')?family(i):'').join('');
 $$('[data-side]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.side===familySide)));
}
function stories(){
 const chapters=[
 ['Suriname · Coronie · Paramaribo','Van een naam naar een verhaal',[
 'Mi Famiri Buku betekent ‘mijn familieboek’. Wi Rutu, Wi Tori staat voor onze wortels en ons verhaal. Ik begon hiermee om onze familiegeschiedenis vast te leggen en door te geven. Ik wil weten wie onze voorouders waren, hoe ze leefden en wat ze hebben achtergelaten.',
 'Coronie en Paramaribo zijn terugkerende plekken in het onderzoek. Familiepapieren, archiefakten en herinneringen helpen ons te begrijpen waar mensen vandaan kwamen en hoe hun levens met elkaar verbonden waren.'
 ],'#plaatsen','Bekijk de plaatsen'],
 ['Familienamen','Meer dan een familienaam',[
 'Dezelfde achternaam in de Surinaamse slaventijd of bij de emancipatie van 1863 is geen bewijs van biologische verwantschap.',
 'Door de geschiedenis van slavernij, kolonisatie en migratie dragen wij namen die niet altijd rechtstreeks onze biologische verwantschap weerspiegelen. Onze voorouders hebben deze namen gedragen, er betekenis aan gegeven en doorgegeven aan volgende generaties.',
 'Met Mi Famiri Buku zoek ik daarom verder dan namen alleen. Ik zoek naar de mensen achter die namen. Naar hun levens, hun verhalen, hun verbondenheid en hun nalatenschap.'
 ],'#stamboom','Bekijk de stamboom'],
 ['Genealogisch onderzoek','Van familieverhaal naar archiefstuk',[
 'Een familienaam kan in twee akten anders gespeld zijn. Daarom vergelijk ik ook plaatsen, datums en de namen van getuigen. Wat ik nog niet kan bevestigen, blijft een open vraag.',
 'Ik gebruik een index om de akte te vinden. Waar mogelijk lees ik daarna de oorspronkelijke akte zelf, ook de kantmeldingen.'
 ],'#archief','Zoek in het archief'],
 ['Het familieboek','Op papier voor later',[
 'In het boek staan verhalen naast stamboomschema’s en bronverwijzingen. Zo kun je lezen over familieleden én zelf terugvinden waar een gegeven vandaan komt.',
 'Een oude brief, foto, akte of herinnering kan een verhaal aanvullen. Noem liefst de datum, plaats en vindplaats, of van wie je het verhaal hoorde. Vermeld geen gevoelige gegevens in je eerste bericht.'
 ],'../contact/#erfgoed-contact','Deel een aanvulling of correctie']];
 main.innerHTML=header('Ons familieverhaal','Wi Rutu, Wi Tori — Onze wortels, ons verhaal. Door Fabian Vroom.')+`<section class="wrap page story">${chapters.map(([tag,title,pars,url,label],i)=>`<article class="storyrow tone${i}"><div class="painting"><span class="flower"></span></div><div><span class="tag">${tag}</span><h2>${title}</h2>${pars.map(p=>`<p>${p}</p>`).join('')}<a class="read" href="${url}">${label} ${ico('next')}</a></div></article>`).join('')}</section>`;
}
function tree(){
 main.innerHTML=header('Onze stamboom','Volg de openbare familielijnen. Een lege plek kan betekenen dat gegevens ontbreken of privé zijn.',login)+`<section class="wrap page"><div class="bar">${seg({boom:'Stamboom',lijst:'Namen',waaier:'Waaier'},view,'tree','Weergave')}<button class="read" data-find>${ico('search')}Zoek een persoon</button></div><div id="tree"></div>
 <p class="muted" id="atlas-stand">${people.length} openbare vermeldingen. <span id="atlas-code"></span> <button type="button" class="read" id="atlas-ververs">Atlas verversen</button></p>
 <p role="status" id="atlas-melding"></p></section>`;
 const label=$('#atlas-code');
 window.openbareLijstcode?.then(code=>{if(code)label.textContent='Versie van de getoonde namen en datums · '+code+'.'});
 $('#atlas-ververs').onclick=()=>location.reload();
 treeBody();
}
function treeBody(){
 $('#atlas-melding').textContent='';
 $$('[data-tree]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.tree===view)));
 if(view==='lijst'){
  $('#tree').innerHTML=`<div class="filters">${input('query','Zoek op naam, plaats of jaar')}${filters()}</div><div id="list"></div>`;
  personResults();return;
 }
 if(view==='waaier'){
  $('#tree').innerHTML=`<iframe id="atlas-waaier" class="fan" title="Historische waaier" src="../stamboom/waaier.html?v=71f7aea355" allowfullscreen></iframe><a class="read" href="../stamboom/waaier.html" target="_blank" rel="noopener noreferrer">${ico('expand')} Open in nieuw tabblad</a>`;
  const frame=$('#atlas-waaier');
  const compare=async()=>{
   const code=await window.openbareLijstcode;
   if(!frame.isConnected || !code || !frame.dataset.lijstcode)return;
   $('#atlas-melding').textContent=frame.dataset.lijstcode===code?'De waaier en de atlas tonen dezelfde namen en datums.':'De namen of datums verschillen. Ververs de atlas om de lijst opnieuw op te halen.';
  };
  frame.addEventListener('lijstklaar',compare);
  compare();
  return;
 }
 function node(k){
  if(k===1)return '<div class="node"><span class="name">Startpunt</span><small>Privé</small></div>';
  const j=by[k],p=people[j];
  if(!p)return '<div class="gap">'+(k===3?'Moederzijde · privé':'Geen openbaar profiel')+'</div>';
  return `<button class="node tone${Math.max(0,line(k)-4)}" data-p="${j}">${avatar(j)}<span class="name">${html(p.n)}</span><small>${html(dates(p))}</small><small class="proof">${html(p.status)}</small></button>`;
 }
 const pairs=[2*center,2*center+1].map((k,i)=>`<section class="wing"><h3>${center===1?(i?'Moederzijde':'Vaderzijde'):'Ouderlijn '+(i+1)}</h3><div class="ancestors">${node(k*2)}${node(k*2+1)}</div><div class="parent">${node(k)}</div></section>`).join('');
 $('#tree').innerHTML=`<div class="board"><div class="wings">${pairs}</div><div class="self">${node(center)}</div></div><div class="bar after"><p>De oudste generatie staat bovenaan. Een vermelding bewijst op zichzelf geen biologische band.</p>${center!==1?'<button class="read" data-center="1">Terug naar het begin</button>':'<a class="read" href="#verhalen">Lees ons verhaal '+ico('next')+'</a>'}</div>`;
}
function personResults(){
 const q=$('#query').value,s=$('#side').value;
 const all=records.filter(v=>(!s||v.wings.includes(s))&&matches(v.search,q));
 $('#list').innerHTML=`<p role="status" class="count">${all.length} van ${people.length} personen</p>`+(all.length?`<div class="columns">${all.map(({j})=>row(j,dates(people[j])+' · '+records[j].label)).join('')}</div>`:nothing);
}
const districts=['Nickerie','Coronie','Paramaribo','Commewijne'];
function region(text){
 const direct=districts.find(k=>clean(text).includes(clean(k)));
 if(direct)return direct;
 return 'Overig';
}
const events=people.flatMap((p,j)=>['b','d'].flatMap(k=>{
 const date=p[k],loc=p[k+'p'],year=(date.match(/\d{4}/)||[''])[0],type=k==='b'?'Geboren':'Overleden';
 const m=date.toLowerCase().match(/(?:(\d{1,2}) )?(jan|feb|maa|mrt|apr|mei|jun|jul|aug|sep|okt|nov|dec)/);
 const time=(+year||9999)*10000+(m?('janfebmrtaprmeijunjulaugsepoktnovdec'.indexOf(m[2].replace('maa','mrt'))/3+1)*100+(+m[1]||0):0);
 return date||loc?[{j,k,type,date,loc,year,time,area:region(loc),search:clean([p.n,type,date,loc].join(' '))}]:[];
})).sort((a,b)=>a.time-b.time);
function eventPage(){
 const isMap=active==='plaatsen';
 main.innerHTML=header(isMap?'Plaatsen in de stamboom':'Onze tijdlijn',isMap?'Bekijk waar familieleden zijn geboren of overleden. Kies een district of bekijk ook de vermeldingen buiten de kaart.':'Volg geboorten en overlijdens door de tijd. Kies een naam voor meer informatie.')+`<section class="wrap page">
 <div class="filters">${input('query','Zoek op naam, plaats of jaar')}${filters()}${isMap?'':select('event','Gebeurtenis',{'':'Alle gebeurtenissen',b:'Geboorten',d:'Overlijdens'})}${isMap?'':select('order','Volgorde',{oud:'Oudste eerst',nieuw:'Nieuwste eerst'})}</div>
 ${isMap?'<div id="map"></div>':''}<div id="list"></div></section>`;
 eventResults();
}
function mapArt(items){
 const total=k=>items.filter(e=>e.area===k).length;
 return `<div class="geo"><figure><div class="coast"><img class="map" src="../stamboom/kust.svg" alt="Districten langs de Surinaamse kust">${districts.map((k,i)=>`<button data-region="${k}" class="pin district d${i}" aria-pressed="${k===place}">${k}</button>`).join('')}</div>
 <figcaption>Ligging bij benadering. Kaart op basis van <a href="https://www.naturalearthdata.com/" target="_blank" rel="noopener noreferrer">Natural Earth</a> en <a rel="noopener noreferrer" target="_blank" href="https://github.com/hafen/geofacet-app/blob/12f8a44f8486dc10cc5c60cc1a41ccdaecdffd2c/data/geojson/province/SUR.geojson">districtsgrenzen</a>.</figcaption></figure>
 <div class="regions">${['',...districts,'Overig'].map(k=>`<button data-region="${k}" aria-pressed="${k===place}">${k||'Alle plaatsen'}<b>${k?total(k):items.length}</b></button>`).join('')}</div></div>`;
}
function eventResults(){
 const isMap=active==='plaatsen',s=$('#side').value,q=$('#query').value;
 let items=events.filter(r=>(isMap?r.loc:r.date)&&(!s||records[r.j].wings.includes(s))&&matches(r.search,q));
 if(isMap){
  $('#map').innerHTML=mapArt(items);
  if(place)items=items.filter(r=>r.area===place);
 }else{
  const k=$('#event').value;
  if(k)items=items.filter(r=>r.k===k);
  if($('#order').value==='nieuw')items.reverse();
 }
 $('#list').innerHTML=`<p role="status" class="count">${items.length} ${items.length===1?'vermelding':'vermeldingen'}${isMap&&place?' · '+place:''}</p>`+(items.length?items.map((r,i)=>`<div class="tline"><span class="year">${i&&items[i-1].year===r.year?'':r.year||'?'}</span><button class="linkrow" data-p="${r.j}"><span><b>${html(people[r.j].n)}</b><small>${html([r.type,r.date,r.loc].filter(Boolean).join(' · '))}</small></span>${ico('next')}</button></div>`).join(''):nothing);
}
const refRow=i=>`<button class="linkrow" data-ref="${i}"><span><small class="badge">Nationaal Archief</small><b>${html(references[i].title)}</b></span>${ico('next')}</button>`;
function archive(){
 main.innerHTML=header('Familiearchief','Zoek op naam, plaats of archiefstuk. Een verwijzing kan ook een mogelijke naamgenoot betreffen. Vergelijk daarom de vermelding met de oorspronkelijke bron.')+`<section class="wrap page">
 <div class="filters">${input('query','Zoek op bron, naam of plaats')}${filters()}</div><div id="list"></div></section>`;
 archiveResults();
}
function archiveResults(){
 const q=$('#query').value,s=$('#side').value;
 const found=references.map((r,i)=>matches(r.search,q)&&(!s||r.ids.some(j=>records[j].wings.includes(s)))?refRow(i):'').filter(Boolean);
 $('#list').innerHTML=`<p class="count" role="status">${found.length} van ${references.length} verwijzingen</p>`+(found.length?found.join(''):nothing);
}
let current,historyStack=[],lastFocus;
function show(type,id,q=''){
 if(current){current.scroll=body.scrollTop;current.pos=[...body.querySelectorAll('button,a,input')].indexOf(document.activeElement);historyStack.push(current)}
 else {lastFocus=document.activeElement}
 current={type,id,q};
 renderPanel();
}
function back(){
 if(!historyStack.length){dialog.close();return}
 current=historyStack.pop();renderPanel();
}
function renderPanel(){
 const {type,id,q,scroll}=current;
 const titles={search:'Persoon zoeken',profile:'Persoonsprofiel',branch:'Familietak',ref:'Bronvermelding'};
 $('#modalName').textContent=titles[type];
 $('#prev').hidden=!historyStack.length;
 dialog.className=type;
 body.innerHTML=panelContent(type,id,q);
 if(!dialog.open)dialog.showModal();
 if(type==='search'){
  searchResults();
  $('#lookup').focus();
 }else body.focus({preventScroll:true});
 body.scrollTop=scroll||0;
 if(current.pos>=0)body.querySelectorAll('button,a,input')[current.pos]?.focus({preventScroll:true});
}
function searchResults(){
 const q=$('#lookup').value;current.q=q;
 const found=records.filter(r=>matches(r.search,q));
 if(!q.trim())found.sort((a,b)=>(people[a.j].a[0]||Infinity)-(people[b.j].a[0]||Infinity));
 $('#matches').innerHTML=`<p class="count" role="status">${found.length} van ${people.length} personen</p>`+(found.length?found.map(({j})=>row(j,dates(people[j])+' · '+records[j].label)).join(''):nothing);
}
function panelContent(type,id,q){
 if(type==='search')return `<div class="sticky">${input('lookup','Naam, plaats of jaartal',q)}</div><div id="matches"></div>`;
 if(type==='branch'){
  const i=id-4,group=records.filter(r=>r.branches.includes(id)).sort((a,b)=>Math.min(...people[a.j].a)-Math.min(...people[b.j].a));
  return `<div class="intro tone${i}"><span class="tag">${i<2?'Vaderzijde':'Moederzijde'}</span><h2>${branchNames[i]}</h2><p>${html(kinNames[i])}</p><span class="flower"></span></div>
  ${by[id]==null?'':row(by[id])}<div class="actions"><button data-center="${id}" class="btn">${ico('tree')}Volg deze tak</button></div>
  <h3>Verder terug in de tijd</h3><p class="muted">De familielijn bevat ook mogelijke verwanten. Bekijk per profiel wat er bekend is.</p>${group.filter(r=>r.j!==by[id]).map(r=>row(r.j,dates(people[r.j])+' · '+people[r.j].status)).join('')}`;
 }
 if(type==='profile'){
  const p=people[id],links=references.map((r,i)=>r.ids.includes(id)?refRow(i):'').join('');
  const relation=(j,label)=>{
   const note=bewijsVoorBand(p,people[j]);
   return row(j,label)+(note?'<p data-evidence="scotland">'+html(note)+'</p>':'');
  };
  const group=(title,keys)=>{
   const ids=unique(keys.map(k=>by[k]).filter(j=>j!=null));
   return ids.length?`<h3>${title}</h3>${ids.map(j=>relation(j)).join('')}`:'';
  };
  return `<div class="identity">${avatar(id)}<div><div class="tag">${records[id].label}</div><h2>${html(p.n)}</h2></div></div>
  ${schotsePlaats(p)?'<p><strong>Schotse tak. Deze familiebanden zijn onzeker en nog te controleren.</strong></p>':''}
  <dl>${[['Geboorte',[p.b,p.bp].filter(Boolean).join(' · ')],['Overlijden',[p.d,p.dp].filter(Boolean).join(' · ')],['Vermelding',p.status]].map(([k,v])=>v?`<dt>${k}</dt><dd>${html(v)}</dd>`:'').join('')}</dl>
  <button ${p.a.length?'':'hidden'} class="btn" data-center="${p.a[0]}">${ico('tree')}Zet centraal in de stamboom</button>
  ${group('Vorige generatie',p.a.flatMap(n=>[n*2,n*2+1]))}
  ${group('Volgende generatie',p.a.map(n=>Math.floor(n/2)))}
  ${p.rel.filter(([t,m])=>!p.a.some(n=>[n*2,n*2+1,n>>1].some(q=>by[q]===pubIndex.get(all[m])))).map(([t,m])=>relation(pubIndex.get(all[m]),t)).join('')}
  ${links?'<h3>Archiefstukken</h3>'+links:''}
  <p class="muted">Een vermelding bewijst op zichzelf geen biologische band.</p>`;
 }
 if(type==='ref'){
  const r=references[id];
  return `<span class="tag">Nationaal Archief</span><h2>${html(r.title)}</h2><p>Vergelijk de naam, datum en plaats met het profiel. Ook een naamgenoot kan in een bron voorkomen.</p><a class="btn" target="_blank" rel="noopener noreferrer" href="${html(r.url)}">${ico('paper')}Open de bron</a><h3>Bijbehorende profielen</h3>${r.ids.map(j=>row(j)).join('')}`;
 }
}
function menus(which=''){
 menu.classList.toggle('open',which==='nav');
 $('#burger').setAttribute('aria-expanded',String(which==='nav'));
}
function render(){
 let part=location.hash.substring(1);
 if(part==='inhoud'){main.focus();if(main.children.length>1)return;part='start'}
 const ok=Object.hasOwn(routes,part)||!part;
 active=ok?(part||'start'):'';
 menu.innerHTML=Object.entries(routes).map(([v,t])=>`<a href="#${v}" ${active===v?'aria-current="page"':''}>${t}</a>`).join('');
 if(dialog.open)dialog.close();
 menus();
 document.title=active==='start'?'Mi Famiri Buku · Familieatlas van Suriname':(routes[active]||'Pagina niet gevonden')+' · Mi Famiri Buku';
 if(active==='start')start();
 else if(active==='stamboom')tree();
 else if(active==='verhalen')stories();
 else if(active==='archief')archive();
 else if(active==='tijdlijn'||active==='plaatsen')eventPage();
 else main.innerHTML=header('Pagina niet gevonden','Dit onderdeel bestaat niet.','<a class="btn" href="#start">Naar de startpagina</a>');
 window.scrollTo(0,0);
}
function refreshResults(){
 if(active==='stamboom')personResults();
 if(['plaatsen','tijdlijn'].includes(active))eventResults();
 if(active==='archief')archiveResults();
}
function reset(){
 if(dialog.open){
  $('#lookup').value='';searchResults();$('#lookup').focus();
 }else{
  place='';$$('.filters select').forEach(el=>el.selectedIndex=0);
  $('#query').value='';refreshResults();$('#query').focus();
 }
}
document.addEventListener('click',e=>{
 const target=e.target.closest('button,a,[data-region]');
 if(e.target===dialog){
  const r=dialog.getBoundingClientRect();
  if(e.x<r.left||e.x>r.right||e.y<r.top||e.y>r.bottom)dialog.close();
 }
 if(target?.id==='burger'){menus(menu.classList.contains('open')?'':'nav');if(menu.classList.contains('open'))menu.querySelector('a').focus();return}
 if(menu.classList.contains('open'))menus();
 if(!target)return;
 const d=target.dataset;
 if(target.classList.contains('skip')){e.preventDefault();main.focus();return}
 if(target.matches('a')){
  if(target.hash==='#stamboom')view='boom';
  if(target.getAttribute('href')==='#'+active){e.preventDefault();if(dialog.open)dialog.close();render();main.focus({preventScroll:true})}
  return;
 }
 if(target.id==='prev'){back();return}
 if(target.id==='shut'){dialog.close();return}
 if('side'in d){familySide=d.side;showBranches()}
 if('tree'in d){view=d.tree;treeBody()}
 if('region'in d){place=d.region;eventResults();$('.regions [data-region="'+place+'"]').focus({preventScroll:true})}
 if('p'in d)show('profile',+d.p);
 if('branch'in d)show('branch',+d.branch);
 if('ref'in d)show('ref',+d.ref);
 if('find'in d)show('search');
 if('reset'in d)reset();
 if('center'in d){
  center=+d.center;view='boom';if(dialog.open)dialog.close();
  if(active==='stamboom'){tree();main.focus();window.scrollTo(0,0)}
  else location.hash='stamboom';
 }
});
document.addEventListener('input',e=>{
 if(e.target.id==='lookup')searchResults();
 if(e.target.id==='query')refreshResults();
});
main.addEventListener('change',e=>{if(e.target.matches('select'))refreshResults()});
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&!dialog.open){
  if(menu.classList.contains('open'))$('#burger').focus();
  menus();
 }
 if(e.key==='/'&&!dialog.open&&!e.ctrlKey&&!e.metaKey&&!/INPUT|SELECT|TEXTAREA/.test(e.target.tagName)){
  e.preventDefault();menus();show('search');
 }
 if(e.key==='Enter'&&e.target.id==='lookup')$('#matches .linkrow')?.click();
});
dialog.addEventListener('close',()=>{
 if(dialog.open)return;
 current=null;historyStack=[];body.innerHTML='';
 if(lastFocus?.isConnected&&lastFocus.offsetWidth)lastFocus.focus({preventScroll:true});
});
window.addEventListener('hashchange',()=>{render();main.focus({preventScroll:true})});
document.addEventListener('focusin',e=>{if(!e.target.closest('.mast')||menu.classList.contains('open')&&!menu.contains(e.target)&&e.target.id!=='burger')menus()});
$('#lock').insertAdjacentHTML('afterbegin',ico('lock'));
$('#shut').innerHTML=ico('close');
render();
})();

});
