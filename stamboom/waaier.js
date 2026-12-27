;(()=>{
const portret='fabian.webp',esc=s=>String(s??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;'),norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,''),stamp=v=>[v.b,v.d].filter(Boolean).join(' – '),displayName=j=>esc(all[j].n)+'<small>'+esc(stamp(all[j]))+'</small>',choice=(n,t)=>'<option value="'+n+'">'+t+'</option>'
const el=id=>document.getElementById(id),sky=el('sky'),field=el('field'),wheel=el('wheel'),sheet=el('sheetx'),book=el('book'),light=el('light'),hint=el('hint'),home=all.findIndex(v=>v.a.includes(1)),by={},tabs=['Boom','Documenten','Tijdlijn','Plaatsen','Verhaal'];
all.forEach((v,j)=>v.a.forEach(k=>by[k]=j))
let focus=home,depth=12,tab=0,x=0,y=0,z=1,fit=1,sideX='',current=home,back=[],zone='',filter='',last=0
const button=(t,d,c='')=>'<button class="'+c+'" '+d+'>'+t+'</button>',person=j=>button(displayName(j),'data-j="'+j+'"','line'),initials=v=>v.n.split(' ').filter((a,i,r)=>!i||i===r.length-1).map(a=>a[0]).join(''),panel=(t,h)=>{sheet.hidden=false;sheet.innerHTML='<div class="rowx end">'+t+button('✕','data-close aria-label="Sluiten"')+'</div>'+h;sheet.scrollTop=0;hint.hidden=true}
function close(){wheel.querySelectorAll('.mark').forEach(t=>t.classList.remove('mark'));sheet.hidden=true;hint.hidden=true;back=[]}
function show(j){
 const v=all[j],k=v.a[0],links=(v.links||[]).map((u,i)=>'<a class="line" rel="noopener noreferrer" target="_blank" href="'+esc(u)+'">Archiefstuk '+(i+1)+' ↗</a>').join('')
 const group=(title,nums)=>{const a=[...new Set(nums.map(n=>by[n]).filter(m=>m!=null))];return a.length?'<h3>'+title+'</h3>'+a.map(person).join(''):''}
 panel(k===1?'Startpunt':(Math.floor(Math.log2(k))+' generaties vanaf Fabian'),'<h2>'+esc(v.n)+'</h2>'+(v.status?'<small>'+esc(v.status)+'</small>':'')+[['Geboren',v.b,v.bp],['Overleden',v.d,v.dp]].map(([l,...xs])=>xs.some(Boolean)?'<p>'+l+' · '+esc(xs.filter(Boolean).join(' · '))+'</p>':'').join('')+links+group('Vorige generatie',v.a.flatMap(n=>[n*2,n*2+1]))+group('Volgende generatie',v.a.map(n=>n>>1)))
 sheet.querySelector('button').focus()
}
function indexList(type){
 const title=['Namen','Tijdlijn','Plaatsen'][type]
 panel(title,'<input type="search" aria-label="Zoeken" placeholder="Zoek een naam, plaats of jaar"><div id="results"></div>')
 const input=sheet.querySelector('input')
 let entries=all.flatMap((v,j)=>!v.status?[]:type===0?[[v.n,j,'']]:['b','d'].flatMap(t=>{let year=(v[t].match(/\d{4}/)||[])[0],loc=v[t+'p'];return (type===1?year:loc)?[[type===1?year:loc,j,(t==='b'?'Geboorte':'Overlijden')+' · '+[v[t],loc].filter(Boolean).join(' · ')]]:[]})).sort((a,b)=>a[0].localeCompare(b[0],'nl'))
 input.oninput=()=>{el('results').innerHTML=entries.filter(([a,j,b])=>norm([a,all[j].n,b].join(' ')).includes(norm(input.value))).map(([a,j,b])=>type===0?person(j):button(esc(all[j].n)+'<small>'+esc(b)+'</small>','data-j="'+j+'"','line')).join('')||'<p>Geen resultaten gevonden.</p>'}
 input.oninput();input.focus()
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
 let root=node(focus,1,0,[]),r=74+max*108,wide=innerWidth>1000,ht=innerHeight-(wide?160:235)
 fit=Math.max(.08,Math.min((innerWidth-24)/(2*r),ht/(1.26*r+40)));z=fit;x=innerWidth/2;y=(wide?70:96)+(ht+fit*(.74*r-40))/2
 const point=(a,r)=>[Math.sin(a)*r,-Math.cos(a)*r].join(' ')
 function arc(n,a,b,color){
 let {g,k,j,kids}=n,v=all[j],lo=74+(g-1)*108,hi=lo+108,m=(a+b)/2
 if(g){
 let path='M'+point(a,lo)+'L'+point(a,hi)+'A'+hi+' '+hi+' 0 '+(b-a>Math.PI?1:0)+' 1 '+point(b,hi)+'L'+point(b,lo)+'A'+lo+' '+lo+' 0 '+(b-a>Math.PI?1:0)+' 0 '+point(a,lo)+'Z'
 let label=v.n.split(' '),t=label.length>1?[label[0],label.slice(-1)[0]]:label,d=v.status,sz=Math.min(g<3?17:14,(b-a)*lo*.40,148/Math.max(...t.map(l=>l.length))),deg=m*180/Math.PI-90+(m<0?180:0)
 items.push('<g role="button" tabindex="0" aria-label="'+esc(v.n)+'" data-j="'+j+'"><path d="'+path+'" fill="'+color+'" fill-opacity="'+Math.max(.45,1-g*.045)+'" stroke="#fff9" stroke-width="1" '+(['Mogelijk','Onzeker'].includes(d)?'class="gap"':'')+'/><text transform="translate('+point(m,lo+54)+') rotate('+deg+')" text-anchor="middle" font-family="Fraunces" font-size="'+sz+'" fill="#292b23">'+t.map((s,i)=>'<tspan x="0" y="'+((i-(t.length-1)/2)*1.12+.32)+'em">'+esc(s)+'</tspan>').join('')+'</text></g>')
 }
 let start=a;kids.forEach((c,i)=>{let end=kids.length===1?b:i?b:a+(b-a)*(g<2?.5:.22+.56*c.w/n.w);arc(c,start,end,g===0?(c.k===2?'#d9cebb':'#d6cccb'):g===1?['#dbcebb','#bfe0be','#b8d4e2','#e1bebe'][c.k-4]:color);start=end})
 }
 arc(root,-1.79,1.79,'')
 wheel.innerHTML=items.join('')+'<g role="button" tabindex="0" data-j="'+focus+'"><circle r="49" fill="#fff" stroke="#deded3"/>'+(focus===home?'<defs><clipPath id="fvFoto"><circle r="47"/></clipPath></defs><image x="-47" y="-47" width="94" height="94" href="'+portret+'" clip-path="url(#fvFoto)" aria-label="Fabian Vroom"/>':'<text text-anchor="middle" y="12" font-family="Fraunces" font-size="35">'+esc(initials(all[focus]))+'</text>')+'</g>'
 el('keyx').hidden=!prec;el('keyx').querySelectorAll('button').forEach(b=>{b.classList.toggle('on',sideX===b.dataset.side);b.setAttribute('aria-pressed',String(sideX===b.dataset.side))})
 let bbox=wheel.getBBox()
 fit=Math.min(1.25,(innerWidth-(wide?84:22))/bbox.width,(ht-20)/bbox.height);z=fit
 x=innerWidth/2-(bbox.x+bbox.width/2)*z;y=(wide?78:99)+ht/2-(bbox.y+bbox.height/2)*z
 el('depthx').value=depth;place()
 if(!max)show(focus,false)
}
let fingers=new Map(),dist=()=>{let [a,b]=[...fingers.values()];return Math.hypot(a.x-b.x,a.y-b.y)},moved=0
field.onpointerleave=()=>hint.hidden=true;field.onpointerdown=e=>{if(!sheet.hidden){close();return}if(!fingers.size)moved=0;fingers.set(e.pointerId,e);field.setPointerCapture(e.pointerId);hint.hidden=true}
field.onpointermove=e=>{
 let a=fingers.get(e.pointerId)
 if(!a){let t=e.target.closest('[data-j]');hint.hidden=!t;if(t){let v=all[t.dataset.j];hint.textContent=v.n+' · '+stamp(v);hint.style.left=Math.max(2,Math.min(innerWidth-hint.offsetWidth-5,e.x+12))+'px';hint.style.top=Math.max(0,e.y-44)+'px'}return}
 if(e.pointerType==='touch'&&!field.classList.contains('drag'))return;let d=fingers.size===2?dist():0;fingers.set(e.pointerId,e)
 if(d){let [u,v]=fingers.values();zoom(dist()/d,(u.x+v.x)/2,(u.y+v.y)/2);moved=99}else{x+=e.x-a.x;y+=e.y-a.y;moved+=Math.hypot(e.x-a.x,e.y-a.y);place()}
}
field.onpointerup=e=>{if(fingers.has(e.pointerId)&&moved<6){let t=document.elementFromPoint(e.x,e.y)?.closest('[data-j]');if(t)show(+t.dataset.j)}fingers.delete(e.pointerId)}
field.onpointercancel=e=>fingers.delete(e.pointerId)
field.onwheel=e=>{if(!field.classList.contains("drag")&&!document.fullscreenElement)return;e.preventDefault();hint.hidden=true;zoom(Math.exp(-e.deltaY*.0018),e.x,e.y)}
el('depthx').innerHTML=Array.from({length:12},(_,i)=>choice(i+1,(i+2)+' generaties',12)).join('')
el('depthx').onchange=e=>{depth=+e.target.value;fan()}
el('morex').onclick=()=>zoom(1.5);el('lessx').onclick=()=>zoom(1/1.5);el('fitx').onclick=fan
el('homex').onclick=()=>{focus=home;sideX='';depth=12;close();fan()}
el('fullx').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen?.().catch(()=>{})
el('morex').innerHTML='+'
el('fullx').innerHTML='<svg width="16" height="16" viewBox="0 0 16 16" stroke="currentColor" fill="none"><path d="M1 6V1H6 M10 1H15V6 M1 10V15H6 M10 15H15V10"/></svg>'
el('homex').innerHTML='<svg width="16" height="16" viewBox="0 0 16 16" stroke="currentColor" fill="none"><path d="M1 7L8 1L15 7 M3 6V15H13V6"/></svg>'

sky.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b)return
 const d=b.dataset
 if('side'in d){sideX=sideX===d.side?'':d.side;close();fan()}
 if('list'in d)indexList(+d.list)
 if('j'in d)show(+d.j)
 if('close'in d){close();el('titlex').focus()}
})
el('drag').onclick=()=>el('drag').setAttribute('aria-pressed',field.classList.toggle('drag'))
el('help').onclick=()=>panel('De waaier lezen','<p>Mijn portret staat in het midden. Elke ring brengt je een generatie verder terug. Kies een familiezijde en tik nogmaals om beide kanten te zien.</p><p>Met + en − zoom je in en uit. Druk op het percentage voor het overzicht. Kies Slepen om met twee vingers te zoomen en de boom te verplaatsen. Zet Slepen weer uit om door de pagina te scrollen.</p><p>De lijst bevat alleen overleden voorouders. Bij een open plek kunnen gegevens ontbreken of privé zijn. Vermeldingen komen uit de familiestamboom. Een archiefstuk kan ook alleen een deel van de gegevens bevestigen.</p>')
window.addEventListener('keydown',e=>{if(e.key==='Escape'){close();el('titlex').focus()}if(['Enter',' '].includes(e.key)&&e.target.matches('g[data-j]')){e.preventDefault();show(+e.target.dataset.j)}})
window.addEventListener('resize',fan);fan()
})()
