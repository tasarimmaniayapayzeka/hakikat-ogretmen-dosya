(function(){
  // mobil menü
  var dug=document.querySelector('.menu-dug'), pan=document.querySelector('.mpanel');
  if(dug&&pan){
    var kap=pan.querySelector('.kapat');
    function ac(){pan.classList.add('acik');dug.setAttribute('aria-expanded','true');var a=pan.querySelector('a');a&&a.focus();}
    function kapa(){pan.classList.remove('acik');dug.setAttribute('aria-expanded','false');dug.focus();}
    dug.addEventListener('click',ac); kap&&kap.addEventListener('click',kapa);
    pan.addEventListener('click',function(e){if(e.target===pan)kapa();});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&pan.classList.contains('acik'))kapa();});
  }
  // örnek formlar
  [].forEach.call(document.querySelectorAll('form[data-ornek]'),function(f){
    f.addEventListener('submit',function(e){e.preventDefault();var o=f.querySelector('.form-ok');if(o)o.hidden=false;});
  });
  // kamp sayacı
  var h=new Date('2027-01-25T00:00:00+03:00')-new Date();
  [].forEach.call(document.querySelectorAll('[data-gun]'),function(el){el.textContent=h>0?Math.floor(h/864e5):'0';});
  [].forEach.call(document.querySelectorAll('[data-saat]'),function(el){el.textContent=h>0?Math.floor(h%864e5/36e5):'0';});
})();
