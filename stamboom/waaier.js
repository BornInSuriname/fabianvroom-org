geschiedenis.then(all=>{if(!all)return;
;(()=>{
const portret='fabian.webp',esc=s=>String(s??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;'),norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,''),stamp=v=>[v.b,v.d].filter(Boolean).join(' – '),displayName=j=>esc(all[j].n)+'<small>'+esc([stamp(all[j]),all[j].status && (all[j].bp || all[j].dp)].filter(Boolean).join(' · '))+'</small>',choice=(n,t)=>'<option value="'+n+'">'+t+'</option>'
const el=id=>document.getElementById(id),sky=el('sky'),field=el('field'),wheel=el('wheel'),sheet=el('sheetx'),hint=el('hint'),home=all.findIndex(v=>v.a.includes(1)),by={},defaultDepth=()=>innerWidth<600?2:innerWidth<960?3:4;
all.forEach((v,j)=>v.a.forEach(k=>by[k]=j))
let focus=home,depth=defaultDepth(),x=0,y=0,z=1,fit=1,sideX='',historyStack=[],view=null
const button=(t,d,c='')=>'<button class="'+c+'" '+d+'>'+t+'</button>',person=j=>button(displayName(j),'data-j="'+j+'"','line'),initials=v=>v.n.split(' ').filter((a,i,r)=>!i||i===r.length-1).map(a=>a[0]).join(''), panel=(t,h)=>{
 const back=historyStack.length?button('← Terug','data-back'):''
 sheet.innerHTML='<div class="sheetbar">'+back+'<b>'+esc(t)+'</b>'+button('✕','data-close aria-label="Sluiten"')+'</div>'+h
 if(!sheet.open)sheet.showModal()
 sheet.scrollTop=0;hint.hidden=true
 sheet.querySelector('[data-close]').focus({preventScroll:true})
}
function close(){if(sheet.open)sheet.close();hint.hidden=true;view=null;historyStack=[]}
sheet.addEventListener('cancel',()=>close())
sheet.addEventListener('click',e=>{if(e.target===sheet){let r=sheet.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)close()}})
function link(u){return '<a class="line" rel="noopener noreferrer" target="_blank" href="'+esc(u)+'">'+esc(archiefTitels[u])+' ↗</a>'}
const maternalGrandfather=all.find(p=>p.status && p.a.includes(6))
const firstName=String(maternalGrandfather?.n || '').trim().split(/\s+/)[0]
const grandfatherLabel=firstName ? 'Opa '+firstName : 'Opa van moederskant'
const kinNames=['Opa Brecht','Oma Marie',grandfatherLabel,'Oma Lygia']
const family=k=>k===1?'Startpunt':k===2?'Vaderzijde':k===3?'Moederzijde':kinNames[Math.floor(k/2**(Math.floor(Math.log2(k))-2))-4]
function show(j,restore=false){
 if(!restore&&view)historyStack.push({...view,scroll:sheet.scrollTop})
 view={type:'person',j}
 const v=all[j],k=v.a[0],links=(v.links||[]).map(link).join('')
 const relation=m=>{
  const note=bewijsVoorBand(v,all[m]);
  return person(m)+(note?'<p data-evidence="scotland">'+esc(note)+'</p>':'')
 }
 const group=(title,nums)=>{const a=[...new Set(nums.map(n=>by[n]).filter(m=>m!=null))];return a.length?'<h3>'+title+'</h3>'+a.map(relation).join(''):''}
 const g=Math.floor(Math.log2(k))
 panel(!k?'Familielid':!g?'Startpunt':g+' generatie'+(g===1?'':'s')+' terug','<h2>'+esc(v.n)+'</h2>'+(g>1?'<p>'+[...new Set(v.a.map(x=>(x.toString(2)[1]==='0'?'Vaderzijde':'Moederzijde')+' · '+esc(family(x))))].join('<br>')+'</p>':'')+(v.status?'<small>'+esc(v.status)+'</small>'+(schotsePlaats(v)?'<p><strong>Schotse tak. Deze familiebanden zijn onzeker en nog te controleren.</strong></p>':''):g?'<p>Geen openbare persoonsgegevens op deze plaats.</p>':'<p>Persoonsgegevens blijven privé.</p>')+[['Geboren',v.b,v.bp],['Overleden',v.d,v.dp]].map(([l,...xs])=>xs.some(Boolean)?'<p>'+l+' · '+esc(xs.filter(Boolean).join(' · '))+'</p>':'').join('')+group('Vorige generatie',v.a.flatMap(n=>[n*2,n*2+1]))+group('Volgende generatie',v.a.map(n=>n>>1))+(v.rel||[]).filter(([t,m])=>!v.a.some(n=>[n*2,n*2+1,n>>1].some(q=>by[q]===m))).map(([t,m])=>'<h3>'+esc(t)+'</h3>'+relation(m)).join('')+(links?'<h3>Archiefstukken</h3><p>Een bron kan ook een mogelijke naamgenoot noemen. Open een stuk om de vermelding te vergelijken.</p>'+links:''))
}
const areas=['Nickerie','Coronie','Paramaribo','Commewijne']
function mapView(entries,region){
 return '<h2>De kust van Suriname</h2><p>Kies een district. De getallen tellen vermeldingen van geboorten en overlijdens, geen afzonderlijke personen.</p><div class="kaart">'+areas.map((a,i)=>button(esc(a)+'<br>'+entries.filter(e=>e[3]===a).length,'data-region="'+a+'" aria-pressed="'+(a===region)+'"','district d'+i)).join('')+'</div>'+button('Alle plaatsen','data-region="" aria-pressed="'+(!region)+'"')+'<small>Huidige ligging, bij benadering. De lijst bevat ook vermeldingen buiten de kaart. Kaart op basis van <a href="https://www.naturalearthdata.com/" target="_blank" rel="noopener noreferrer">Natural Earth</a> en <a rel="noopener noreferrer" target="_blank" href="https://github.com/hafen/geofacet-app/blob/12f8a44f8486dc10cc5c60cc1a41ccdaecdffd2c/data/geojson/province/SUR.geojson">districtsgrenzen</a>.</small>'
}
function indexList(type,query='',region=''){
 view={type,query,region}
 const title=['Namen','Tijdlijn','Kaart','Archiefbronnen'][type]+(sideX?' · '+(sideX==='V'?'Vaderzijde':'Moederzijde'):'')
 let entries=all.flatMap((v,j)=>!v.status||sideX&&!v.a.some(n=>n.toString(2)[1]===(sideX==='V'?'0':'1'))?[]:type===0?[[v.n,j,'']]:type===3?(v.links||[]).map(u=>[archiefTitels[u],j,u]):['b','d'].flatMap(t=>{let year=(v[t].match(/\d{4}/)||[])[0],loc=v[t+'p'];return (type===1?year:loc)?[[type===1?year:loc,j,(t==='b'?'Geboorte':'Overlijden')+' · '+[v[t],loc].filter(Boolean).join(' · '),areas.find(a=>norm(loc).includes(norm(a)))]]:[]})).sort((a,b)=>a[0].localeCompare(b[0],'nl'))
 panel(title,(type===2?mapView(entries,region):'')+'<input type="search" aria-label="Zoeken" placeholder="Zoek een naam, plaats of jaar"><small id="count" role="status"></small><div id="results"></div>')
 const input=sheet.querySelector('input');input.value=query
 input.oninput=()=>{
  view.query=input.value
  const hits=entries.filter(([a,j,b,c])=>(!region||region===c)&&norm([a,all[j].n,b,stamp(all[j]),all[j].bp,all[j].dp].join(' ')).includes(norm(input.value.trim())))
  el('count').textContent=hits.length+(hits.length===1?' vermelding':' vermeldingen')+(region?' · '+region:'')
  el('results').innerHTML=hits.map(([a,j,b])=>type===0?person(j):type===3?'<article>'+button(esc(all[j].n),'data-j="'+j+'"')+link(b)+'</article>':button(esc(all[j].n)+'<small>'+esc(b)+'</small>','data-j="'+j+'"','line')).join('')||'<p>Geen resultaten gevonden.</p>'
 }
 input.oninput()
}
function place(){wheel.setAttribute('transform','translate('+x+' '+y+') scale('+z+')');el('fitx').textContent=Math.round(z/fit*100)+'%'}
function zoom(f,a=innerWidth/2,b=innerHeight/2){let n=Math.max(.4*fit,Math.min(32*fit,z*f));x=a+(x-a)*n/z;y=b+(y-b)*n/z;z=n;place()}
function fan(){
 let max=0,items=[],prec=focus===home
 function node(j,k,g,seen){
 if(j==null||seen.includes(j))return null
 max=Math.max(max,g)
 let next=g>=depth?[]:prec?[by[k*2],by[k*2+1]]:all[j].l.ouder||[]
 let kids=next.map((q,r)=>g===0&&sideX&&r!==(sideX==='V'?0:1)?null:node(q,2*k+r,g+1,[...seen,j])).filter(Boolean)
 return {j,k,g,kids,w:Math.max(1,kids.reduce((a,b)=>a+b.w,0))}
 }
 let root=node(focus,1,0,[]),r=74+max*108,wide=innerWidth>800,ht=Math.max(88,innerHeight-(wide?222:324))
 fit=Math.max(.08,Math.min((innerWidth-24)/(2*r),ht/(1.26*r+40)));z=fit;x=innerWidth/2;y=(wide?70:96)+(ht+fit*(.74*r-40))/2
 const point=(a,r)=>[Math.sin(a)*r,-Math.cos(a)*r].join(' ')
 function arc(n,a,b,color){
 let {g,k,j,kids}=n,v=all[j],lo=74+(g-1)*108,hi=lo+108,m=(a+b)/2
 if(g){
 let path='M'+point(a,lo)+'L'+point(a,hi)+'A'+hi+' '+hi+' 0 '+(b-a>Math.PI?1:0)+' 1 '+point(b,hi)+'L'+point(b,lo)+'A'+lo+' '+lo+' 0 '+(b-a>Math.PI?1:0)+' 0 '+point(a,lo)+'Z'
 let label=v.n.split(' '),t=label.length>1?[label[0],label.slice(-2).join(' ').startsWith('Mac ')?label.slice(-2).join(' '):label.at(-1)]:label,d=v.status,sz=Math.min(g<3?21:17,(b-a)*lo*.4,154/Math.max(...t.map(l=>l.length))),deg=m*180/Math.PI-90+(m<0?180:0)
 items.push('<g role="button" tabindex="0" aria-label="'+esc(v.n)+'" data-j="'+j+'"><path d="'+path+'" fill="'+color+'" fill-opacity="'+Math.max(.45,1-g*.045)+'" stroke="#fff9" stroke-width="1" '+(['Mogelijk','Onzeker'].includes(d)?'class="gap"':'')+'/><text transform="translate('+point(m,lo+54)+') rotate('+deg+')" text-anchor="middle" font-family="DM" font-size="'+sz+'" fill="#292b23">'+t.map((s,i)=>'<tspan x="0" y="'+((i-(t.length-1)/2)*1.12+.32)+'em">'+esc(s)+'</tspan>').join('')+'</text></g>')
 }
 let start=a;kids.forEach((c,i)=>{let end=kids.length===1?b:i?b:a+(b-a)*(g<2?.5:.22+.56*c.w/n.w);arc(c,start,end,g===0?(c.k===2?'#d9cebb':'#d6cccb'):g===1?['#dbcebb','#bfe0be','#b8d4e2','#e1bebe'][c.k-4]:color);start=end})
 }
 arc(root,-1.79,1.79,'')
 wheel.innerHTML=items.join('')+'<g role="button" tabindex="0" aria-label="Startpunt" data-j="'+focus+'"><circle r="49" fill="#fff" stroke="#deded3"/>'+'<text text-anchor="middle" y="6" font-family="Fraunces" font-size="17">Start</text></g>' 
 for(const t of wheel.querySelectorAll('text')){let m=Math.max(...Array.from(t.children,v=>v.getComputedTextLength()));if(m>99)t.setAttribute('font-size',Number(t.getAttribute('font-size'))*99/m)}
 el('keyx').hidden=!prec;el('keyx').querySelectorAll('button').forEach(b=>{b.classList.toggle('on',sideX===b.dataset.side);b.setAttribute('aria-pressed',String(sideX===b.dataset.side))})
 let bbox=wheel.getBBox()
 fit=Math.min(2.3,(innerWidth-(wide?42:16))/bbox.width,(ht-10)/bbox.height);z=fit
 x=innerWidth/2-(bbox.x+bbox.width/2)*z;y=(wide?73:108)+ht/2-(bbox.y+bbox.height/2)*z
 el('depthx').value=depth;place()
 el('families').innerHTML=[4,5,6,7].filter(k=>all[by[k]]?.status&&(!sideX||((k<6)===(sideX==='V')))).map(k=>button(esc(kinNames[k-4]),'data-j="'+by[k]+'" title="'+esc(all[by[k]].n)+'"','lineage c'+k)).join('')
 
}
let fingers=new Map(),dist=()=>{let [a,b]=[...fingers.values()];return Math.hypot(a.x-b.x,a.y-b.y)},moved=0
field.onpointerleave=()=>hint.hidden=true;field.onpointerdown=e=>{if(sheet.open)return;if(!fingers.size)moved=0;fingers.set(e.pointerId,e);field.setPointerCapture(e.pointerId);hint.hidden=true}
field.onpointermove=e=>{
 let a=fingers.get(e.pointerId)
 if(!a){let t=e.target.closest('[data-j]');hint.hidden=!t;if(t){let v=all[t.dataset.j];hint.textContent=v.n+' · '+stamp(v);hint.style.left=Math.max(2,Math.min(innerWidth-hint.offsetWidth-5,e.x+12))+'px';hint.style.top=Math.max(0,e.y-44)+'px'}return}
 if(e.pointerType==='touch'&&!field.classList.contains('drag')){if(Math.hypot(e.x-a.x,e.y-a.y)>5)moved=99;return}let d=fingers.size===2?dist():0;fingers.set(e.pointerId,e)
 if(d){let [u,v]=fingers.values();zoom(dist()/d,(u.x+v.x)/2,(u.y+v.y)/2);moved=99}else{x+=e.x-a.x;y+=e.y-a.y;moved+=Math.hypot(e.x-a.x,e.y-a.y);place()}
}
field.onpointerup=e=>{if(fingers.has(e.pointerId)&&moved<6){let t=document.elementFromPoint(e.x,e.y)?.closest('[data-j]');if(t)show(+t.dataset.j)}fingers.delete(e.pointerId)}
field.onpointercancel=e=>fingers.delete(e.pointerId)
field.onwheel=e=>{if(!field.classList.contains("drag")&&!document.fullscreenElement)return;e.preventDefault();hint.hidden=true;zoom(Math.exp(-e.deltaY*.0018),e.x,e.y)}
el('depthx').innerHTML=Array.from({length:12},(_,i)=>choice(i+1,(i+2)+' generaties',12)).join('')
el('depthx').onchange=e=>{depth=+e.target.value;fan()}
el('morex').onclick=()=>zoom(1.5);el('lessx').onclick=()=>zoom(1/1.5);el('fitx').onclick=fan
el('homex').onclick=()=>{focus=home;sideX='';depth=defaultDepth();close();fan()}
el('fullx').onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}catch{window.open('waaier.html','_blank','noopener,noreferrer')}}
document.onfullscreenchange=()=>el('fullx').setAttribute('aria-label',document.fullscreenElement?'Volledig scherm sluiten':'Volledig scherm')
el('morex').innerHTML='+'
el('fullx').innerHTML='<svg width="16" height="16" viewBox="0 0 16 16" stroke="currentColor" fill="none"><path d="M1 6V1H6 M10 1H15V6 M1 10V15H6 M10 15H15V10"/></svg>'
el('homex').innerHTML='<svg width="16" height="16" viewBox="0 0 16 16" stroke="currentColor" fill="none"><path d="M1 7L8 1L15 7 M3 6V15H13V6"/></svg>'

sky.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b)return
 const d=b.dataset
 if('side'in d){sideX=sideX===d.side?'':d.side;close();fan()}
 if('list'in d)indexList(+d.list)
 if('region'in d)indexList(2,'',d.region)
 if('back'in d){const prev=historyStack.pop();if(prev.type==='person')show(prev.j,true);else indexList(prev.type,prev.query,prev.region);sheet.scrollTop=prev.scroll||0}
 
 if('j'in d)show(+d.j)
 if('close'in d)close()
})
el('drag').onclick=()=>el('drag').setAttribute('aria-pressed',field.classList.toggle('drag'))
el('help').onclick=()=>panel('De waaier lezen','<p>Bij Start in het midden begint de waaier. Elke ring brengt je een generatie verder terug. Kies een familiezijde om ook de namen, tijdlijn, kaart en bronnen te filteren. Tik nogmaals om beide kanten te zien.</p><p>Met + en − zoom je in en uit. Gebruik het generatiemenu om meer ringen te tonen. Druk op het percentage voor het overzicht. Kies Slepen om met twee vingers te zoomen en de boom te verplaatsen. Zet Slepen weer uit om door de pagina te scrollen.</p><p>De lijst bevat alleen overleden voorouders. Bij een open plek kunnen gegevens ontbreken of privé zijn. Vermeldingen komen uit de familiestamboom. Een archiefstuk kan ook alleen een deel van de gegevens bevestigen.</p>')
window.addEventListener('keydown',e=>{
 if(!sheet.open&&!e.target.matches('select,input')){
  if(e.key==='+'||e.key==='-'){e.preventDefault();zoom(e.key==='+'?1.5:1/1.5);return}
  if(e.key.startsWith('Arrow')&&field.contains(e.target)){e.preventDefault();x+=e.key==='ArrowLeft'?40:e.key==='ArrowRight'?-40:0;y+=e.key==='ArrowUp'?40:e.key==='ArrowDown'?-40:0;place();return}
 }
 if(e.key==='Escape'&&sheet.open){e.preventDefault();close();return}if(['Enter',' '].includes(e.key)&&e.target.matches('g[data-j]')){e.preventDefault();show(+e.target.dataset.j)}})
window.addEventListener('resize',()=>{if(!sheet.open)fan()});fan();document.fonts.ready.then(fan)
})()

});
