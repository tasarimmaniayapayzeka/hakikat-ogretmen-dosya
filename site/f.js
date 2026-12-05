/* F · Açık Sınıf: sınıf paneli, haftalık program, takvime ekleme, adımlı tanışma formu, okul yılı "bugün" işareti */
(function(){
  var vEl=document.getElementById('sinif-veri'); if(!vEl)return;
  var V=JSON.parse(vEl.textContent), S=V.siniflar;
  function sinif(n){for(var i=0;i<S.length;i++)if(S[i].no==n)return S[i];return null;}
  function tire(s){return s.replace(' - ','–');}
  function dk(s){var p=s.split(' - '),a=p[0].split('.'),b=p[1].split('.');return (+b[0]*60+ +b[1])-(+a[0]*60+ +a[1]);}

  /* takvime ekle (.ics): sınıfın bütün haftalık dersleri, program bitişine kadar tekrar */
  var GI={'Pazar':0,'Pazartesi':1,'Salı':2,'Çarşamba':3,'Perşembe':4,'Cuma':5,'Cumartesi':6};
  function p2(x){return (x<10?'0':'')+x;}
  function ics(n){
    var s=sinif(n); if(!s||!s.gunler.length)return;
    var L=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//hakikatleogren//ornek//TR','CALSCALE:GREGORIAN','METHOD:PUBLISH'];
    var b=V.bas.split('-'), son=V.son.replace(/-/g,'')+'T235959';
    s.gunler.forEach(function(g,i){
      var d=new Date(+b[0],+b[1]-1,+b[2]); while(d.getDay()!==GI[g[0]])d.setDate(d.getDate()+1);
      var t=g[1].split(' - '), gun=d.getFullYear()+p2(d.getMonth()+1)+p2(d.getDate());
      function sa(x){var q=x.split('.');return gun+'T'+p2(+q[0])+p2(+q[1])+'00';}
      L.push('BEGIN:VEVENT','UID:hakikatleogren-'+n+'-'+i+'@ornek','DTSTAMP:20261205T120000Z','DTSTART:'+sa(t[0]),'DTEND:'+sa(t[1]),'RRULE:FREQ=WEEKLY;UNTIL='+son,
        'SUMMARY:'+n+'. sınıf canlı ders · Hakikat Öğretmen','DESCRIPTION:Dersler: '+s.dersler.join(', ')+'. Zoom bağlantısı WhatsApp\'tan gelir. (Örnek takvim dosyası)','END:VEVENT');
    });
    L.push('END:VCALENDAR');
    var blob=new Blob([L.join('\r\n')],{type:'text/calendar;charset=utf-8'}), a=document.createElement('a');
    a.href=URL.createObjectURL(blob); a.download='hakikatleogren-'+n+'-sinif-dersleri.ics'; document.body.appendChild(a); a.click();
    setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},800);
  }
  document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.ics-dug');if(b){e.preventDefault();ics(b.getAttribute('data-sinif'));}});

  /* sınıf paneli */
  [].forEach.call(document.querySelectorAll('[data-panel]'),function(p){
    var tabs=[].slice.call(p.querySelectorAll('[role=tab]'));
    function sec(t,odak){tabs.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',on?'true':'false');x.tabIndex=on?0:-1;});
      [].forEach.call(p.querySelectorAll('.pi'),function(pi){pi.hidden=pi.getAttribute('data-pi')!==t.getAttribute('data-sinif');}); if(odak)t.focus();}
    tabs.forEach(function(t,i){
      t.addEventListener('click',function(){sec(t);});
      t.addEventListener('keydown',function(e){var k=e.key,j=-1;if(k==='ArrowRight')j=(i+1)%tabs.length;if(k==='ArrowLeft')j=(i-1+tabs.length)%tabs.length;if(k==='Home')j=0;if(k==='End')j=tabs.length-1;if(j>-1){e.preventDefault();sec(tabs[j],true);}});
    });
  });

  /* haftalık program */
  [].forEach.call(document.querySelectorAll('[data-hafta]'),function(h){
    var grid=h.querySelector('.hafta'), det=h.querySelector('.hf-detay'), fb=[].slice.call(h.querySelectorAll('.hf-filtre button'));
    function suz(n){grid.setAttribute('data-secili',n);fb.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-f')==n?'true':'false');});}
    fb.forEach(function(b){b.addEventListener('click',function(){suz(b.getAttribute('data-f'));});});
    [].forEach.call(h.querySelectorAll('.blok'),function(bl){
      bl.addEventListener('click',function(){
        var n=bl.getAttribute('data-sinif'), s=sinif(n), g=bl.getAttribute('data-g'), sa=bl.getAttribute('data-sa');
        [].forEach.call(h.querySelectorAll('.blok.sec'),function(x){x.classList.remove('sec');}); bl.classList.add('sec'); suz(n);
        var diger=s.gunler.filter(function(x){return !(x[0]===g&&x[1]===sa);}).map(function(x){return x[0]+' '+x[1].split(' - ')[0];});
        det.innerHTML='<div class="hd s'+n+'"><b>'+n+'. sınıf · '+g+' '+tire(sa)+'</b><span>'+dk(sa)+' dk canlı ders · Dersler: '+s.dersler.join(', ')+'</span>'+
          (diger.length?'<span>Bu grubun haftadaki diğer dersleri: '+diger.join(', ')+'</span>':'')+
          '<div class="hd-dug"><a class="btn btn-altin" href="tanisma-dersi.html?sinif='+n+'">Bu grup için tanışma dersi</a><button type="button" class="btn btn-cizgi ics-dug" data-sinif="'+n+'">Ders saatlerini takvime ekle</button><a class="sc-l" href="sinif-'+n+'.html">Sınıf sayfası</a></div></div>';
      });
    });
  });

  /* okul yılı: bugün işareti */
  [].forEach.call(document.querySelectorAll('.yil'),function(y){
    var bu=y.querySelector('.bugun'), iz=y.querySelector('.ys-iz'); if(!bu||!iz)return;
    var a=new Date(y.getAttribute('data-bas')+'T00:00:00'), z=new Date(y.getAttribute('data-son')+'T00:00:00'), n=new Date();
    if(n<a||n>z)return;
    function yer(){var r=y.getBoundingClientRect(), q=iz.getBoundingClientRect(); bu.style.left=(q.left-r.left+q.width*((n-a)/(z-a)))+'px';}
    bu.hidden=false; yer(); window.addEventListener('resize',yer);
  });

  /* adımlı tanışma formu */
  [].forEach.call(document.querySelectorAll('form[data-adimli]'),function(f){
    f.classList.add('js');
    var ad=[].slice.call(f.querySelectorAll('.adim')), il=[].slice.call(f.querySelectorAll('.ilerleme li')), k=0;
    var geri=f.querySelector('.geri'), ileri=f.querySelector('.ileri'), gonder=f.querySelector('.gonder'), bitti=f.querySelector('.bitti');
    function secili(){var r=f.querySelector('input[name=fs]:checked');return r?r.value:null;}
    function uyarla(){
      var n=secili(); if(!n)return;
      [].forEach.call(f.querySelectorAll('.ders-sec label, .ders-sec input'),function(x){var ok=(' '+x.getAttribute('data-siniflar')+' ').indexOf(' '+n+' ')>-1;x.hidden=!ok;if(!ok&&x.tagName==='INPUT')x.checked=false;});
      var bos=!sinif(n).dersler.length; f.querySelector('.ders-bos').hidden=!bos; f.querySelector('.ders-sec').hidden=bos;
      [].forEach.call(f.querySelectorAll('.saat-sec [data-sinif]'),function(x){var ok=x.getAttribute('data-sinif')===n;x.hidden=!ok;if(!ok&&x.tagName==='INPUT')x.checked=false;});
    }
    function goster(i){
      k=i; ad.forEach(function(a,j){a.classList.toggle('aktif',j===i);});
      il.forEach(function(l,j){l.classList.toggle('on',j===i);l.classList.toggle('bitti',j<i);});
      geri.hidden=i===0; ileri.hidden=i===ad.length-1; gonder.hidden=i!==ad.length-1;
      [].forEach.call(f.querySelectorAll('.hata'),function(h){h.hidden=true;});
    }
    function gecerli(){
      if(k===0&&!secili()){ad[0].querySelector('.hata').hidden=false;return false;}
      if(k===3){var t=f.querySelector('#ftel').value.replace(/\D/g,''),iz=f.querySelector('#fizin').checked;if(t.length<10||!iz){ad[3].querySelector('.hata').hidden=false;return false;}}
      return true;
    }
    ileri.addEventListener('click',function(){if(!gecerli())return;if(k===0)uyarla();goster(k+1);ad[k].querySelector('legend').scrollIntoView({block:'nearest'});});
    geri.addEventListener('click',function(){goster(k-1);});
    [].forEach.call(f.querySelectorAll('input[name=fs]'),function(r){r.addEventListener('change',function(){uyarla();});});
    f.addEventListener('submit',function(e){
      e.preventDefault(); if(!gecerli()){bitti.hidden=true;return;}
      var n=secili(), d=[].map.call(f.querySelectorAll('.ders-sec input:checked'),function(x){return x.value;}), h=f.querySelector('input[name=fh]:checked'), z=f.querySelector('input[name=fz]:checked');
      f.querySelector('.ozet').innerHTML='<li><b>Sınıf:</b> '+n+'. sınıf</li>'+(d.length?'<li><b>Dersler:</b> '+d.join(', ')+'</li>':'')+(h?'<li><b>Hedef:</b> '+h.value+'</li>':'')+(z?'<li><b>Ders saati:</b> '+z.value+'</li>':'');
      ad.forEach(function(a){a.classList.remove('aktif');}); f.querySelector('.ilerleme').hidden=true; f.querySelector('.adim-dug').hidden=true; bitti.hidden=false; bitti.scrollIntoView({block:'nearest'});
    });
    goster(0);
    var q=(location.search.match(/[?&]sinif=([1-5])/)||[])[1];
    if(q){var r=f.querySelector('#fs'+q); if(r){r.checked=true;uyarla();goster(1);}}
  });
})();
