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

;(() => {
  const panel = document.getElementById('zo-filter')
  const main = document.getElementById('maatschappij')
  if (!panel || !main) return
  const fields = [...panel.querySelectorAll('select[data-keuze]')]
  const items = [...main.querySelectorAll('.zo-dossier')]
  const count = document.getElementById('zo-aantal')
  const clear = document.getElementById('zo-herstel')
  if (!items.length || !count || !clear || fields.length !== 3) return
  const sections = [...new Set(items.map(item => item.closest('section')))]
  // Bij ontbrekende metadata blijven de volledige bijdragen en bronlinks leesbaar.
  if (sections.includes(null) || items.some(item => fields.some(field => !item.dataset[field.dataset.keuze]))) return

  for (const field of fields) {
    const choices = new Set(items.map(item => item.dataset[field.dataset.keuze]))
    for (const value of choices) field.add(new Option(value, value))
    field.addEventListener('change', filter)
  }

  function filter() {
    const visible = items.filter(item => {
      item.hidden = fields.some(field => field.value && item.dataset[field.dataset.keuze] !== field.value)
      return !item.hidden
    })
    for (const section of sections) section.hidden = !section.querySelector('.zo-dossier:not([hidden])')
    const n = visible.length
    count.textContent = n ? n + (n === 1 ? ' bericht' : ' berichten') : 'Geen berichten bij deze combinatie. Verander je keuze of wis de filters.'
    clear.disabled = !fields.some(field => field.value)
  }
  function reset() {
    for (const field of fields) field.value = ''
    filter()
  }
  clear.addEventListener('click', () => {
    reset()
    fields[0].focus()
  })

  // Houd alle bestaande links bruikbaar, ook wanneer een filter een doel verbergt.
  function reveal(hash) {
    const target = document.getElementById(hash.slice(1))
    if (!target || !main.contains(target)) return
    const hide = target.closest('[hidden]')
    if (hide && (items.includes(hide) || sections.includes(hide))) {
      reset()
      return target
    }
  }
  main.addEventListener('click', event => {
    const link = event.target.closest('a[href^="#"]')
    if (link && !event.defaultPrevented && !event.ctrlKey && !event.metaKey && !event.altKey && !event.shiftKey) reveal(link.hash)
  })
  window.addEventListener('hashchange', () => {
    const target = reveal(location.hash)
    if (target) {
      target.focus({preventScroll:true})
      target.scrollIntoView()
    }
  })
  panel.hidden = false
  reset()
})()
