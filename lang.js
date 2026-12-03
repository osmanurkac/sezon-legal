// İngilizce varsayılan; ?lang=tr ya da Türkçe tarayıcı Türkçe gösterir
(function(){
  var q=new URLSearchParams(location.search).get('lang');
  var nav=(navigator.languages&&navigator.languages[0])||navigator.language||'en';
  var l=q==='tr'||q==='en'?q:(nav.toLowerCase().indexOf('tr')===0?'tr':'en');
  document.body.className=l;document.documentElement.lang=l;
  document.querySelectorAll('.lang a').forEach(function(a){if(a.dataset.l===l)a.className='on'});
})();
