(function(){
  var items=document.querySelectorAll('.has-sub');
  function set(li,open){li.classList.toggle('open',open);li.querySelector('button').setAttribute('aria-expanded',open);}
  function closeAll(except){items.forEach(function(li){if(li!==except)set(li,false);});}
  items.forEach(function(li){
    li.querySelector('button').addEventListener('click',function(){
      var open=!li.classList.contains('open');closeAll(li);set(li,open);
    });
  });
  document.addEventListener('click',function(e){if(!e.target.closest('.has-sub'))closeAll();});
  document.addEventListener('keydown',function(e){
    if(e.key!=='Escape')return;
    var li=document.querySelector('.has-sub.open');
    if(li){set(li,false);li.querySelector('button').focus();}
  });
})();
