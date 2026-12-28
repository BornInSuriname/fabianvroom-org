'use strict';
// Alleen op de openbare plaatsen van deze tak. Gegevens en verwantschappen blijven intact.
const schotsePlaatsen=new Map([
 [4392,/william mackay/i],[4393,/elizabeth corbet/i],[4394,/patrick dunbar/i],[4395,/mary harris/i],
 [2196,/hugh mackay/i],[2197,/jane dunbar/i],[1098,/patrick mackay/i],[549,/jane mackay/i]
]);
const schotsePlaats=p=>p?.status&&p.a.find(n=>schotsePlaatsen.get(n)?.test(p.n));
function bewijsVoorBand(a,b){
 if(!a?.status||!b?.status)return '';
 for(const [ouder,kind] of [[a,b],[b,a]]){
  const n=schotsePlaats(ouder);
  if(!n||!kind.a.includes(n>>1))continue;
  if(n===549?!/alexander .*gordon/i.test(kind.n):schotsePlaats(kind)!==(n>>1))continue;
  const vraag='Onzeker. Ik zoek een doopinschrijving of een testament waarin '+kind.n+' als kind van '+ouder.n+' staat.';
  if(n===1098)return vraag+' Welk document laat zien om welke Patrick MacKay het gaat?';
  if(n===2197)return vraag+' Ook de geboortejaren van moeder en zoon moeten nog worden gecontroleerd.';
  return vraag;
 }
 return '';
}

const geschiedenis=(async()=>{
 const node=document.createElement('p');
 node.setAttribute('role','status');
 node.style.cssText='position:fixed;left:50%;top:43%;transform:translateX(-50%);border-radius:16px;background:#fcfaf4;color:#173c32;padding:20px;z-index:1000;text-align:center;max-width:90vw';
 node.textContent='Historische stamboom laden…';
 const spot=document.querySelector('#laad');if(spot){node.style.cssText='';spot.append(node)}else document.body.append(node);
 const abort=new AbortController(),timer=setTimeout(()=>abort.abort(),35000);
 try{
  const r=await fetch('https://script.google.com/macros/s/AKfycbxSyi0zU5Gt7bqS4_Y-Eh86opcvO8mcS9wfFKfEQjNd5rsmo_Yff_1Dxd7PEXWDSY4f/exec',{credentials:'omit',cache:'no-store',referrerPolicy:'no-referrer',signal:abort.signal});
  if(!r.ok)throw Error();
  const data=await r.json();
  if(data.ok!==true||!Array.isArray(data.people)||!data.people.some(p=>p.a.includes(1)))throw Error();
  const list=data.people;
  for(const v of list){
   if(!Array.isArray(v.a)||v.a.some(n=>!Number.isInteger(n)||n<1||n>8191))throw Error();
   if(!v.status){if(Object.keys(v).some(k=>!['a','n'].includes(k)))throw Error();continue}
   if(!v.n||!Array.isArray(v.links)||!Array.isArray(v.rel)||v.rel.some(([k,i])=>!list[i]?.status||!['ouder','kind','partner','broer of zus'].includes(k)))throw Error()
  }
  node.remove();return list
 }catch{
  node.textContent='De actuele stamboom is niet beschikbaar. ';
  let a=document.createElement('a');a.textContent='Opnieuw laden';a.href=location.href;a.onclick=e=>{e.preventDefault();location.reload()};node.append(a);return null
 }finally{clearTimeout(timer)}
})();
