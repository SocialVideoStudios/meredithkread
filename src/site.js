(function(){
  // Mobile menu
  var menu=document.getElementById('menu');
  document.querySelectorAll('[data-menu-open]').forEach(function(b){b.addEventListener('click',function(){menu.classList.add('open');menu.querySelector('.close').focus();});});
  document.querySelectorAll('[data-menu-close]').forEach(function(b){b.addEventListener('click',function(){menu.classList.remove('open');});});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')menu.classList.remove('open');});

  // Dismissable announcement bar
  var bar=document.querySelector('.bar');
  try{if(bar&&sessionStorage.getItem('mkr-bar')==='x')bar.remove();}catch(e){}
  var bx=document.querySelector('.bar button');
  if(bx)bx.addEventListener('click',function(){bar.remove();try{sessionStorage.setItem('mkr-bar','x');}catch(e){}});

  // The Website Company identity: welcome returning visitors
  function onTWC(fn){
    if(window.TWC&&TWC.onReady){TWC.onReady(fn);}
    else{window.addEventListener('twc:ready',function(){fn();});}
  }
  onTWC(function(){
    var w=document.querySelector('.welcome');
    if(!w||!window.TWC||!TWC.isReturning)return;
    var name=TWC.identity&&TWC.identity.name?(', '+String(TWC.identity.name).split(' ')[0]):'';
    w.textContent='Welcome back'+name+'! '+(TWC.hasVisited&&!TWC.hasVisited('/dwell-gathering.html')?'Have you seen Dwell Gathering 2027 yet?':'So glad you are here again.');
    w.classList.add('show');
  });

  // Forms: identify the visitor, then hand off to email
  document.querySelectorAll('form[data-mkr-form]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      if(f.querySelector('.hp input')&&f.querySelector('.hp input').value)return;
      var d=new FormData(f), email=(d.get('email')||'').trim(), name=(d.get('name')||'').trim();
      try{if(window.TWC&&TWC.identify&&email)TWC.identify(email,name);}catch(err){}
      var subj=f.getAttribute('data-subject')||'Website message';
      var lines=[];
      d.forEach(function(v,k){if(k!=='website'&&v)lines.push(k.charAt(0).toUpperCase()+k.slice(1)+': '+v);});
      window.location.href='mailto:meredith.k.read@gmail.com?subject='+encodeURIComponent(subj+(name?' from '+name:''))+'&body='+encodeURIComponent(lines.join('\n'));
      var ok=f.querySelector('.sent'); if(ok){ok.hidden=false;}
    });
  });
})();
