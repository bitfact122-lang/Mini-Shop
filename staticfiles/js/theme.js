// theme.js
(function(){
  const body = document.querySelector('body');
  const toggle = document.getElementById('theme-toggle');

  function applyTheme(theme){
    if(theme === 'dark'){
      body.classList.add('dark');
      toggle.textContent = '☀️';
    } else {
      body.classList.remove('dark');
      toggle.textContent = '🌙';
    }
  }

  // init
  const saved = localStorage.getItem('site-theme') || 'light';
  applyTheme(saved);

  if(toggle){
    toggle.addEventListener('click', function(){
      const current = body.classList.contains('dark') ? 'dark' : 'light';
      const next = current === 'dark' ? 'light' : 'dark';
      localStorage.setItem('site-theme', next);
      applyTheme(next);
    });
  }

  // add fade animation to cards
  window.addEventListener('load', function(){
    document.querySelectorAll('.product-card').forEach((el, i)=>{
      el.style.animationDelay = (i * 60) + 'ms';
      el.classList.add('fade-up');
    });
  });
})();
