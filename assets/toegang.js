'use strict';
(()=>{
const $=id=>document.getElementById(id),pack=$('pakket'),key=$('sleutel'),open=$('openen'),info=$('status'),viewer=$('lezer'),end=$('sluiten');
let url='',timer,serial=0;
function lock(){
 serial++;clearTimeout(timer);
 $('venster').replaceChildren();viewer.hidden=true;
 if(url)URL.revokeObjectURL(url);
 url='';key.value='';pack.value='';open.disabled=false;
 document.body.classList.remove('ontsloten');
 info.textContent='De stamboom is gesloten.';pack.focus({preventScroll:true})
}
window.addEventListener('pagehide',lock);
window.addEventListener('keydown',e=>{if(e.key==='Escape'&&url)lock()});
end.onclick=lock;
open.onclick=async()=>{
 const a=pack.files[0],b=key.files[0],attempt=++serial;
 if(!a||!b){info.textContent='Kies beide bestanden om verder te gaan.';return}
 if(!window.crypto?.subtle){info.textContent='Open deze pagina in een recente browser via https.';return}
 open.disabled=true;info.textContent='De stamboom wordt gecontroleerd…';
 try{
 if(a.size>16000000||a.size<29||b.size>128)throw Error();
 const bytes=new Uint8Array(await a.arrayBuffer());
 const cred=Uint8Array.from(atob((await b.text()).trim()),c=>c.charCodeAt(0));
 if(cred.length!==32)throw Error();
 const k=await crypto.subtle.importKey('raw',cred,'AES-GCM',false,['decrypt']);cred.fill(0);
 const src=await crypto.subtle.decrypt({name:'AES-GCM',iv:bytes.slice(0,12),additionalData:new TextEncoder().encode('FV5')},k,bytes.slice(12));
 const digest=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',src)),b=>b.toString(16).padStart(2,'0')).join('');
 if(digest!=='6083f1eabbd3a1587e189e008b785f9806dda7101b4a3b8adc2bff9b6925405c')throw Error();
 if(attempt!==serial)return;
 const frame=document.createElement('iframe');frame.title='Volledige familieatlas';
 frame.setAttribute('sandbox','allow-scripts allow-popups allow-popups-to-escape-sandbox');
 url=URL.createObjectURL(new Blob([src],{type:'text/html;charset=utf-8'}));frame.src=url;
 $('venster').replaceChildren(frame);viewer.hidden=false;document.body.classList.add('ontsloten');
 info.textContent='';pack.value='';key.value='';end.focus();
 timer=setTimeout(lock,30*60*1000)
 }catch{info.textContent='Openen mislukt. Controleer of het stamboombestand en de sleutel bij elkaar horen.';key.value=''}
 finally{open.disabled=false}
};
})();
