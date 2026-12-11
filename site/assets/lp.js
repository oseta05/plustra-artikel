/* Landing page iklan Plus 'Tra: tombol WA + form sampel + pelacakan konversi.
   Untuk Google Ads: isi ADS_ID dan label konversi di bawah (dari akun Google Ads), atau impor
   event GA4 'klik_whatsapp' dan 'kirim_form_sampel' sebagai konversi. */
var ADS_ID = '';            // contoh: 'AW-123456789'
var ADS_LABEL_WA = '';      // contoh: 'AbCdEfGhIj'
var ADS_LABEL_FORM = '';
(function(){
 var b=document.querySelector('[data-lp]');if(!b)return;var lp=b.getAttribute('data-lp'), produk=b.getAttribute('data-produk');
 var q=new URLSearchParams(location.search), src=q.get('gclid')||q.get('gbraid')||q.get('wbraid')?'Google Ads':(q.get('utm_source')||'');
 if(window.gtag&&ADS_ID){gtag('config',ADS_ID);}
 function conv(label){if(window.gtag&&ADS_ID&&label)gtag('event','conversion',{send_to:ADS_ID+'/'+label});}
 var tag=' [LP: '+lp+(src?' | '+src:'')+']';
 document.querySelectorAll('a.lp-wa').forEach(function(a){
  var u=new URL(a.href);u.searchParams.set('text',(u.searchParams.get('text')||'')+tag);a.href=u.toString();
  var niat=a.getAttribute('data-niat')||(a.closest('.lp-bar')?'Bar bawah':(a.closest('.lp-top')?'Header':'Lainnya'));
  a.addEventListener('click',function(){if(window.gtag)gtag('event','klik_whatsapp',{halaman:location.pathname,lp:lp,niat:niat});conv(ADS_LABEL_WA);});
 });
 var s=document.getElementById('f-send');
 s&&s.addEventListener('click',function(){
  var v=function(i){return (document.getElementById(i).value||'').trim()};
  if(!v('f-n')||!v('f-k')){document.getElementById('f-err').style.display='block';return;}
  document.getElementById('f-err').style.display='none';
  var m='Halo Plus \'Tra, saya ingin minta sampel / mock-up.\n\nProduk: '+produk+'\nNama: '+v('f-n')+(v('f-c')?'\nPerusahaan: '+v('f-c'):'')+'\nKota: '+v('f-k')+'\nMaterial: '+v('f-m')+(v('f-v')?'\nKebutuhan: '+v('f-v'):'')+(v('f-a')?'\nAlamat kirim: '+v('f-a'):'')+'\n'+tag;
  if(window.gtag){gtag('event','kirim_form_sampel',{metode:'whatsapp',halaman:location.pathname,lp:lp});gtag('event','generate_lead',{lp:lp});}
  conv(ADS_LABEL_FORM);
  window.open('https://wa.me/6285186061710?text='+encodeURIComponent(m),'_blank','noopener');
 });
})();
