(function(){
  // Leads are delivered by FormSubmit (formsubmit.co). After activation, the email
  // below can be swapped for the private alias FormSubmit provides.
  var FORM_ENDPOINT = "https://formsubmit.co/ajax/richrosaesq@gmail.com";
  var PHONE = "(305) 735-1709";
  var ES = document.documentElement.lang === 'es';
  var T = ES ? {
    open: 'Abrir menú', close: 'Cerrar menú',
    step1: '<b>Paso 1 de 2</b> &middot; La propiedad', step2: '<b>Paso 2 de 2</b> &middot; ¿Dónde le enviamos su oferta?',
    needAddr: 'Por favor, escriba la dirección de la propiedad.',
    needContact: 'Por favor, escriba su nombre, teléfono y un correo válido para poder contactarlo.',
    ok: 'Recibido. Nuestro equipo de adquisiciones lo llamará muy pronto.',
    fail: 'Hubo un problema al enviar su solicitud. Por favor, llámenos al '
  } : {
    open: 'Open menu', close: 'Close menu',
    step1: '<b>Step 1 of 2</b> &middot; The property', step2: '<b>Step 2 of 2</b> &middot; Where should we send your offer?',
    needAddr: 'Please enter the property address.',
    needContact: 'Please add your name, phone, and a valid email so we can reach you.',
    ok: 'Got it. Our acquisitions team will call you shortly.',
    fail: 'Something went wrong sending your request. Please call us at '
  };

  var btn = document.getElementById('menuBtn'), links = document.getElementById('links');
  function setMenu(o){ links.classList.toggle('open',o); btn.setAttribute('aria-expanded',o); btn.setAttribute('aria-label',o?T.close:T.open); document.body.style.overflow=o?'hidden':''; }
  btn.addEventListener('click', function(){ setMenu(!links.classList.contains('open')); });
  links.addEventListener('click', function(e){ if(e.target.closest('a')) setMenu(false); });

  function pick(id, val){ var s=document.getElementById(id); if(!s) return; for (var i=0;i<s.options.length;i++){ if(s.options[i].text===val){ s.selectedIndex=i; } } }
  document.querySelectorAll('[data-goal]').forEach(function(a){ a.addEventListener('click', function(){ pick('o-goal', a.dataset.goal); }); });
  document.querySelectorAll('[data-type]').forEach(function(a){ a.addEventListener('click', function(){ pick('o-type', a.dataset.type); }); });
  document.querySelectorAll('a[href="#offer"]').forEach(function(a){ a.addEventListener('click', function(){ setTimeout(function(){ document.getElementById('o-addr').focus({preventScroll:true}); }, 500); }); });

  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function(en){ en.forEach(function(x){ if(x.isIntersecting){ x.target.classList.add('in'); io.unobserve(x.target); } }); }, {threshold:.1, rootMargin:'0px 0px -30px 0px'});
    els.forEach(function(el){ io.observe(el); });
  } else { els.forEach(function(el){ el.classList.add('in'); }); }

  document.getElementById('yr').textContent = new Date().getFullYear();

  var form = document.getElementById('offerForm'), msg = document.getElementById('formMsg');
  if (!form) return; // pages without the offer form (e.g. guides)
  function say(t, bad){ msg.style.display='block'; msg.style.color = bad ? '#B33A2B' : '#16845A'; msg.textContent=t; }
  // Two-step form: property first, then contact details
  var note = document.getElementById('stepNote');
  function step(n){
    form.classList.remove('s1','s2'); form.classList.add('s'+n);
    if (note) note.innerHTML = n===1 ? T.step1 : T.step2;
  }
  step(1);
  document.getElementById('nextBtn').addEventListener('click', function(){
    if (!document.getElementById('o-addr').value.trim()) { say(T.needAddr, true); document.getElementById('o-addr').focus(); return; }
    msg.style.display='none'; step(2); document.getElementById('o-name').focus();
  });
  document.getElementById('backBtn').addEventListener('click', function(){ msg.style.display='none'; step(1); document.getElementById('o-addr').focus(); });

  form.addEventListener('submit', function(e){
    e.preventDefault();
    if (form.classList.contains('s1')) { document.getElementById('nextBtn').click(); return; }
    var d = new FormData(form);
    if (!d.get('address') || !d.get('name') || !d.get('phone') || !/^\S+@\S+\.\S+$/.test(d.get('email')||'')) {
      say(T.needContact, true); return;
    }
    if (d.get('_honey')) { form.reset(); say(T.ok); return; }
    var btn = document.getElementById('offerBtn'); btn.disabled = true; btn.style.opacity = .7;
    var payload = {
      _subject: 'New Vend\u00ed lead' + (d.get('topic') ? ' (' + d.get('topic') + ')' : '') + ': ' + d.get('address'),
      _template: 'table',
      _captcha: 'false',
      'Topic': d.get('topic') || 'General',
      'Language': ES ? 'Español' : 'English',
      'Property address': d.get('address'),
      'Property type': d.get('type'),
      'Wants to': d.get('goal'),
      'Name': d.get('name'),
      'Phone': d.get('phone'),
      'Email': d.get('email'),
      _replyto: d.get('email'),
      'Submitted from': location.href
    };
    fetch(FORM_ENDPOINT, {method:'POST', headers:{'Content-Type':'application/json', Accept:'application/json'}, body: JSON.stringify(payload)})
      .then(function(r){ return r.json().catch(function(){ return {}; }).then(function(j){ if(!r.ok || String(j.success) === 'false') throw 0; }); })
      .then(function(){ form.reset(); step(1); say(T.ok); })
      .catch(function(){ say(T.fail + PHONE + '.', true); })
      .then(function(){ btn.disabled = false; btn.style.opacity = ''; });
  });
})();
