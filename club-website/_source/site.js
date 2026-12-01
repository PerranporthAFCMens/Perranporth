(function(){
  var b=document.querySelector('.burger'),n=document.getElementById('mainnav');
  if(b)b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
  document.querySelectorAll('.dd-btn').forEach(function(btn){
    btn.addEventListener('click',function(e){
      var li=btn.parentNode,o=!li.classList.contains('open');
      document.querySelectorAll('.has-dd.open').forEach(function(x){x.classList.remove('open');x.firstChild.setAttribute('aria-expanded','false')});
      if(o){li.classList.add('open');btn.setAttribute('aria-expanded','true')}
      e.stopPropagation();
    });
  });
  document.addEventListener('click',function(e){if(!e.target.closest('.has-dd'))document.querySelectorAll('.has-dd.open').forEach(function(x){x.classList.remove('open')})});
  var lb=document.querySelector('.lb');
  if(lb){var im=lb.querySelector('img');
    document.querySelectorAll('.gi').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();im.src=a.href;lb.hidden=false})});
    lb.addEventListener('click',function(e){if(e.target!==im)lb.hidden=true});
    document.addEventListener('keydown',function(e){if(e.key==='Escape')lb.hidden=true});
  }
})();
