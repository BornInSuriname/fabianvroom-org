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
  const uri='mailto:f.vroom@amsterdam.nl?subject=Buurtsignaal%20Zuidoost&body='+encodeURIComponent(lines.filter(Boolean).join('\r\n\r\n'))
  if(uri.length>1900){
   status.textContent='Het bericht is te lang voor een maillink. Kort je tekst in of kopieer hem naar een mail aan f.vroom@amsterdam.nl.'
   return
  }
  status.textContent='Geen mailapp geopend? Kopieer je tekst dan naar een mail aan f.vroom@amsterdam.nl.'
  window.location.href=uri
 }
})()

;(() => {
  const planned = document.getElementById('zo-gepland')
  const archive = document.getElementById('zo-eerder')
  if (!planned || !archive) return
  // De hele vergaderdag blijft de link bovenaan staan, ook buiten de Nederlandse tijdzone.
  const day = new Intl.DateTimeFormat('sv-SE', {
    timeZone:'Europe/Amsterdam', year:'numeric', month:'2-digit', day:'2-digit'
  })
  function updateDates() {
    const today = day.format(new Date())
    for (const meeting of [...planned.children]) {
      const date = meeting.querySelector('time')?.dateTime.slice(0,10)
      if (date && date < today) archive.prepend(meeting)
    }
    planned.hidden = planned.childElementCount === 0
  }
  updateDates()
  window.addEventListener('pageshow', updateDates)
  document.addEventListener('visibilitychange', () => {
    if (!document.hidden) updateDates()
  })
})()
