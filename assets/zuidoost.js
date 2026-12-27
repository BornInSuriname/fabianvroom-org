(()=>{
 const byId=id=>document.getElementById('zo-'+id)
 const box=byId('concept')
 if(!box)return
 const fields=['waar','wat','idee'].map(byId)
 const status=byId('status')
 box.hidden=false
 box.addEventListener('input',()=>{status.textContent=''})
 byId('wis').onclick=()=>{
  fields.forEach(input=>input.value='')
  fields[0].focus()
  status.textContent='Je tekst is gewist.'
 }
 byId('open').onclick=()=>{
  const [place,notice,idea]=fields.map(field=>field.value.trim())
  if(!notice){
   status.textContent='Vertel eerst kort wat je merkt in je buurt.'
   fields[1].focus()
   return
  }
  const lines=['Beste Fabian,',place&&'Plek in Zuidoost · '+place,notice,idea&&'Mijn idee · '+idea,'Met vriendelijke groet,']
  const uri='mailto:fabian@bij1.org?subject=Buurtsignaal%20Zuidoost&body='+encodeURIComponent(lines.filter(Boolean).join('\r\n\r\n'))
  if(uri.length>1900){
   status.textContent='Het bericht is te lang voor een maillink. Kort je tekst in of kopieer hem naar een mail aan fabian@bij1.org.'
   return
  }
  status.textContent='Geen mailapp geopend? Kopieer je tekst dan naar een mail aan fabian@bij1.org.'
  window.location.href=uri
 }
})()
