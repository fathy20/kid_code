(function (){
  // Scroll reveal
  const observer = new IntersectionObserver((entries)=>{
    entries.forEach(e=>{
      if(e.isIntersecting){
        e.target.classList.add('show','revealed');
        observer.unobserve(e.target);
      }
    });
  }, {threshold:.15});
  document.querySelectorAll('.reveal, .card, .plan').forEach(el=>observer.observe(el));

  // Contact form AJAX
  window.sendContact = function(form){
    const data = new FormData(form);
    fetch(form.action,{method:"POST", body:data}).then(r=>r.json()).then(res=>{
      const el = document.getElementById("contact-result");
      if(res.ok){ el.textContent = res.msg; el.classList.add("ok"); form.reset(); }
      else{ el.textContent = "حدث خطأ. حاول مرة أخرى."; }
    }).catch(()=>{
      document.getElementById("contact-result").textContent="تعذر الإرسال حالياً.";
    });
    return false;
  };

  // Parallax-like hero motion
  const hero = document.querySelector('.hero');
  if(hero){
    hero.addEventListener('mousemove', (e)=>{
      const r = hero.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - .5;
      const y = (e.clientY - r.top) / r.height - .5;
      hero.style.setProperty('--mx', x);
      hero.style.setProperty('--my', y);
    });
  }
})();

// Typewriter rotating words
(function(){
  const el = document.getElementById('tw');
  if(!el) return;
  const words = ["البرمجة","الذكاء الاصطناعي","تطوير الألعاب","تطبيقات الموبايل"];
  let idx = 0, pos = 0, dir = 1;
  function tick(){
    const word = words[idx];
    pos += dir;
    el.textContent = word.slice(0,pos);
    if(pos === word.length){ dir = -1; setTimeout(tick, 900); return; }
    if(pos === 0){ dir = 1; idx = (idx+1)%words.length; }
    setTimeout(tick, 60);
  }
  tick();
})();
