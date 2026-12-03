(function(){
  var ED=document.body.classList.contains('elementor-editor-active')||/elementor-preview/.test(location.search);
  var root=document.documentElement, nav=document.querySelector('.hs-nav');
  function setNav(){ if(nav) root.style.setProperty('--nav-h',nav.offsetHeight+'px'); }
  setNav(); if(window.ResizeObserver&&nav) new ResizeObserver(setNav).observe(nav);
  if(ED) return;

  // when this page is shown inside a website-sample screen, let the parent scroll it
  (function(){var fr=false;try{fr=window.top!==window.self}catch(e){fr=true}if(!fr)return;function info(src){try{src.postMessage({sfxInfo:{max:document.documentElement.scrollHeight-innerHeight,y:scrollY}},'*')}catch(e){}}
  addEventListener('message',function(e){var d=e.data;if(!d||!d.sfx)return;if(d.sfx==='to'&&typeof d.y==='number')scrollTo(0,d.y);info(e.source)});})();
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};

  // drawer
  var mb=document.querySelector('.hs-nav .menu'), dr=document.querySelector('.hs-drawer');
  function setDr(o){ if(!dr) return; dr.classList.toggle('open',o); mb&&mb.setAttribute('aria-expanded',o); }
  mb&&mb.addEventListener('click',function(){setDr(!dr.classList.contains('open'))});
  dr&&dr.addEventListener('click',function(e){if(e.target.closest('a'))setDr(false)});
  document.addEventListener('click',function(e){if(dr&&dr.classList.contains('open')&&!e.target.closest('.hs-drawer,.hs-nav .menu'))setDr(false)});

  // image retry (source server occasionally drops requests)
  document.addEventListener('error',function(e){var i=e.target;if(i.tagName!=='IMG'||i.dataset.retry)return;i.dataset.retry='1';setTimeout(function(){i.src=i.src.split('?')[0]+'?r='+Date.now()},900+Math.random()*900)},true);

  // reveal
  var secs=document.querySelectorAll('.hs-sec .hs-wrap > .e-con, .hs-sec .hs-wrap > .elementor-element');
  if('IntersectionObserver' in window){ var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -6% 0px'}); secs.forEach(function(el){el.classList.add('hs-reveal');io.observe(el)}); }

  // youtube helpers
  var YT=/(?:youtu\.be\/|youtube\.com\/(?:watch\?v=|embed\/|shorts\/))([\w-]{11})(?:[^\s<"]*?[?&]t=(\d+))?/;
  function ytOf(card){ var d=card.querySelector('.hs-detail'); if(!d) return null; var m=(d.innerHTML||'').match(YT); return m?{id:m[1],t:m[2]||''}:null; }
  // add play badges to video cards
  document.querySelectorAll('.hs-card').forEach(function(c){ if(ytOf(c)){ var ph=c.querySelector('.hs-ph'); if(ph&&!ph.querySelector('.hs-play')){ var s=document.createElement('span'); s.className='hs-play'; s.innerHTML='<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>'; ph.appendChild(s);} } if(c.tagName!=='A'){c.setAttribute('tabindex','0'); c.setAttribute('role','button');} });

  // gallery items act as cards; collapse long galleries
  document.querySelectorAll('.hs-photos').forEach(function(w){
    w.querySelectorAll('.gallery-item').forEach(function(it){ it.setAttribute('tabindex','0'); it.setAttribute('role','button'); var a=it.querySelector('a'); if(a){a.addEventListener('click',function(e){e.preventDefault()});} });
    var items=w.querySelectorAll('.gallery-item');
    if(w.classList.contains('hs-collapsed')&&items.length>15){ var bar=document.createElement('div'); bar.className='hs-morebar'; bar.innerHTML='<button type="button">すべての写真を見る（'+items.length+'枚）</button>'; w.after(bar); bar.querySelector('button').addEventListener('click',function(){w.classList.remove('hs-collapsed');bar.remove()}); }
    else w.classList.remove('hs-collapsed');
  });


  // ---- Works: cards spin in and land in place ----
  (function(){
    var wg=document.querySelector('#works .hs-grid'); if(!wg||reduce||!wg.animate) return;
    var cs=[].slice.call(wg.children).filter(function(c){return c.classList.contains('hs-card')});
    wg.classList.add('hs-pre');
    function play(){
      wg.classList.remove('hs-pre');
      var gb=wg.getBoundingClientRect(), cx=gb.left+gb.width/2, cy=gb.top+gb.height/2;
      cs.forEach(function(c,i){
        var r=c.getBoundingClientRect(), dx=cx-(r.left+r.width/2), dy=cy-(r.top+r.height/2)+80;
        var rz=(i%2?1:-1)*(360+Math.round(Math.random()*180)), ry=(Math.random()<.5?-1:1)*360;
        c.animate([
          {transform:'translate3d('+dx+'px,'+dy+'px,0) rotate('+rz+'deg) rotateY('+ry+'deg) scale(.25)',opacity:0},
          {opacity:1,offset:.35},
          {transform:'translate3d(0,0,0) rotate(0deg) rotateY(0deg) scale(1)',opacity:1}
        ],{duration:1300,delay:i*110,easing:'cubic-bezier(.2,.75,.2,1)',fill:'backwards'});
      });
    }
    if('IntersectionObserver' in window){var o=new IntersectionObserver(function(es){if(es[0].isIntersecting){o.disconnect();play()}},{threshold:.25});o.observe(wg)}else play();
  })();

  // ---- Movie / photo teasers: cards flip over to other works every 3 seconds ----
  function rotator(box,items,n){
    if(items.length<=n) return;
    items.forEach(function(it,i){it.classList.toggle('hs-off',i>=n)});
    var hover=false,vis=false,busy=false;
    box.addEventListener('mouseenter',function(){hover=true});box.addEventListener('mouseleave',function(){hover=false});
    box.addEventListener('focusin',function(){hover=true});box.addEventListener('focusout',function(){hover=false});
    if('IntersectionObserver' in window){new IntersectionObserver(function(es){vis=es[0].isIntersecting},{threshold:.2}).observe(box)}else vis=true;
    function load(el){var im=el.querySelector('img');if(!im)return Promise.resolve();im.loading='eager';var src=im.currentSrc||im.getAttribute('src');return new Promise(function(res){var p=new Image();p.onload=p.onerror=res;p.src=src;setTimeout(res,2500)})}
    function swap(a,b,delay){
      return new Promise(function(res){setTimeout(function(){
        var o=a.animate([{transform:'perspective(900px) rotateY(0deg)'},{transform:'perspective(900px) rotateY(90deg)'}],{duration:180,easing:'ease-in',fill:'forwards'});
        o.onfinish=function(){a.parentNode.insertBefore(b,a);a.parentNode.appendChild(a);a.classList.add('hs-off');b.classList.remove('hs-off');o.cancel();
          b.animate([{transform:'perspective(900px) rotateY(-90deg)'},{transform:'perspective(900px) rotateY(0deg)'}],{duration:260,easing:'cubic-bezier(.2,.8,.2,1)'}).onfinish=res;};
      },delay)});
    }
    setInterval(function(){
      if(busy||hover||!vis||document.hidden||(document.querySelector('.hs-viewer.on'))) return;
      var on=items.filter(function(x){return !x.classList.contains('hs-off')}), off=items.filter(function(x){return x.classList.contains('hs-off')});
      off.sort(function(){return Math.random()-.5}); var next=off.slice(0,on.length);
      busy=true;
      Promise.all(next.map(load)).then(function(){
        return Promise.all(on.map(function(a,i){return next[i]?swap(a,next[i],i*120):null}));
      }).then(function(){busy=false},function(){busy=false});
    },3000);
  }
  if(!reduce&&document.body.animate){
    document.querySelectorAll('.e-con.hs-rotator').forEach(function(g){rotator(g,[].slice.call(g.children).filter(function(c){return c.classList.contains('hs-card')}),4)});
    document.querySelectorAll('.hs-photos.hs-rotator').forEach(function(w){var gal=w.querySelector('.gallery');if(gal)rotator(gal,[].slice.call(gal.querySelectorAll('.gallery-item')),matchMedia('(max-width:767px)').matches?6:5)});
  }


  // pause the hero video while it is off screen
  (function tryHv(n){var hv=document.querySelector('.hs-hero video');if(!hv){if(n<8)setTimeout(function(){tryHv(n+1)},800);return}if(!('IntersectionObserver' in window))return;new IntersectionObserver(function(es){if(es[0].isIntersecting){var p=hv.play();p&&p.catch&&p.catch(function(){})}else hv.pause()}).observe(document.querySelector('.hs-hero'));})(0);

  // viewer markup
  var V=document.createElement('div'); V.className='hs-viewer'; V.setAttribute('aria-hidden','true');
  V.innerHTML='<div class="scrim"></div><button class="hs-arrow prev" aria-label="前のカード"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button><article class="hs-sheet" role="dialog" aria-modal="true" tabindex="-1"><div class="media"></div><div class="content"><span class="vk"></span><h3></h3><div class="vb"></div><div class="count"><span class="vc"></span><span class="dots"></span></div></div></article><button class="hs-arrow next" aria-label="次のカード"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></button>';
  document.body.appendChild(V);
  var sheet=V.querySelector('.hs-sheet'), scrim=V.querySelector('.scrim'), vMedia=V.querySelector('.media'), vK=V.querySelector('.vk'), vT=V.querySelector('h3'), vB=V.querySelector('.vb'), vC=V.querySelector('.vc'), vD=V.querySelector('.dots'), prevB=V.querySelector('.prev'), nextB=V.querySelector('.next');
  var xSvg='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  var list=[], idx=0, busy=false, lastFocus=null, savedY=0;

  function isGal(el){return el.classList.contains('gallery-item');}
  function groupOf(el){
    if(isGal(el)) return Array.prototype.slice.call(el.closest('.hs-photos').querySelectorAll('.gallery-item')).filter(function(x){return !x.classList.contains('hs-off')&&(x.offsetParent||el.closest('.hs-photos').classList.contains('hs-collapsed')===false)});
    var g=el.parentElement.closest('.e-con'); return Array.prototype.slice.call(g.querySelectorAll('.hs-card')).filter(function(c){return c.parentElement.closest('.e-con')===g&&!c.classList.contains('hs-off')});
  }
  function bestSrc(img){ var ss=img.getAttribute('srcset'); if(ss){ var best=null,w=0; ss.split(',').forEach(function(p){var a=p.trim().split(/\s+/);var n=parseInt(a[1])||0;if(n>w){w=n;best=a[0]}}); if(best) return best; } return img.currentSrc||img.src; }
  function galTitle(el){ var w=el.closest('.elementor-element.hs-photos'); var p=w&&w.previousElementSibling; while(p){ var h=p.querySelector('.elementor-heading-title'); if(h) return h.textContent.trim(); p=p.previousElementSibling; } return '写真'; }

  function fill(card){
    var gal=isGal(card), img=card.querySelector(gal?'img':'.hs-ph img'), art=card.querySelector('.hs-art'), yt=gal?null:ytOf(card);
    var photo=gal||card.classList.contains('hs-tile');
    sheet.classList.toggle('photo',photo); root.style.setProperty('--half',photo?'490px':'300px');
    vMedia.innerHTML='';
    if(yt){
      var fr=document.createElement('div'); fr.className='frame';
      if(img){ var ti=document.createElement('img'); ti.src=img.currentSrc||img.src; ti.alt=img.alt||''; fr.appendChild(ti); }
      var b=document.createElement('button'); b.className='bigplay'; b.setAttribute('aria-label','映像を再生'); b.innerHTML='<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>';
      b.addEventListener('click',function(ev){ev.stopPropagation(); fr.innerHTML='<iframe src="https://www.youtube.com/embed/'+yt.id+'?autoplay=1&rel=0&playsinline=1&origin='+encodeURIComponent(location.origin)+(yt.t?'&start='+yt.t:'')+'" title="video" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen" allowfullscreen></iframe>';});
      fr.appendChild(b); vMedia.appendChild(fr);
    } else if(img){ var i=document.createElement('img'); i.src=bestSrc(img); i.alt=img.alt||''; if(photo) i.className='fit'; vMedia.appendChild(i); }
    else if(art){ vMedia.appendChild(art.cloneNode(true)); }
    var x=document.createElement('button'); x.className='hs-x'; x.setAttribute('aria-label','閉じる'); x.innerHTML=xSvg; x.addEventListener('click',function(ev){ev.stopPropagation();close()}); vMedia.appendChild(x);
    if(matchMedia('(max-width:767px)').matches){ var g=document.createElement('span'); g.className='hs-grab'; vMedia.appendChild(g); }
    var k=card.querySelector('.hs-k'), h=card.querySelector('.hs-h4 .elementor-heading-title, .hs-gl .elementor-heading-title');
    vK.textContent=gal?'Photo':(k?k.textContent.trim():'');
    vT.textContent=gal?galTitle(card):(h?h.textContent.trim():'');
    var d=card.querySelector('.hs-detail .elementor-widget-container')||card.querySelector('.hs-detail');
    var html='';
    if(d){ var tmp=document.createElement('div'); tmp.innerHTML=d.innerHTML; tmp.querySelectorAll('p,li').forEach(function(p){ if(YT.test(p.textContent)&&p.textContent.replace(/https?:\/\/\S+/g,'').replace(/YouTube[:：]?/i,'').trim()==='') p.remove(); }); html=tmp.innerHTML; }
    if(yt) html+='<p><a class="hs-vbtn" href="https://www.youtube.com/watch?v='+yt.id+'" target="_blank" rel="noopener">YouTubeで見る</a></p>';
    vB.innerHTML=html;
    vB.querySelectorAll('a[href^="http"]').forEach(function(a){ if(a.hostname!==location.hostname){a.target='_blank';a.rel='noopener';} });
    vC.textContent=(idx+1)+' / '+list.length;
    vD.innerHTML=list.length<=24?list.map(function(_,n){return '<i class="'+(n===idx?'on':'')+'"></i>'}).join(''):'';
    prevB.disabled=idx===0; nextB.disabled=idx===list.length-1; sheet.scrollTop=0;
  }
  function flipFrom(r){ var b=sheet.getBoundingClientRect(); return 'translate('+(r.left-b.left)+'px,'+(r.top-b.top)+'px) scale('+(r.width/b.width)+','+(r.height/b.height)+')'; }
  function open(card){
    if(busy||V.classList.contains('on')) return;
    list=groupOf(card); idx=list.indexOf(card); if(idx<0){list=[card];idx=0;}
    lastFocus=document.activeElement; savedY=scrollY; fill(card);
    root.style.overflow='hidden'; V.classList.add('on'); V.setAttribute('aria-hidden','false');
    requestAnimationFrame(function(){V.classList.add('shown')});
    if(!reduce&&sheet.animate){ busy=true; sheet.animate([{transform:flipFrom(card.getBoundingClientRect()),opacity:.6},{transform:'none',opacity:1}],{duration:460,easing:'cubic-bezier(.2,.8,.2,1)'}).onfinish=function(){busy=false}; }
    sheet.focus({preventScroll:true});
  }
  function close(after){
    if(!V.classList.contains('on')) return; if(busy&&typeof after!=='function') return;
    var target=list[idx]; V.classList.remove('shown');
    function done(){ V.classList.remove('on'); V.setAttribute('aria-hidden','true'); root.style.overflow=''; sheet.style.transform=''; vMedia.innerHTML=''; busy=false;
      if(typeof after==='function'){after();return;}
      if(Math.abs(scrollY-savedY)>2) scrollTo({top:savedY,behavior:'instant'});
      target&&target.focus&&target.focus({preventScroll:true}); }
    if(reduce||!sheet.animate){done();return;}
    busy=true; var r=target.getBoundingClientRect(), on=r.bottom>0&&r.top<innerHeight;
    sheet.animate([{transform:'none',opacity:1},{transform:on&&typeof after!=='function'?flipFrom(r):'translateY(40px) scale(.94)',opacity:on?.35:0}],{duration:360,easing:'cubic-bezier(.4,0,.2,1)',fill:'forwards'}).onfinish=function(){this.cancel();done()};
  }
  function go(d){
    var n=idx+d; if(busy||n<0||n>=list.length){ if(!busy&&sheet.animate) sheet.animate([{transform:'none'},{transform:'translateX('+(-d*14)+'px)'},{transform:'none'}],{duration:260}); return; }
    if(!sheet.animate){idx=n;fill(list[idx]);return;}
    busy=true; var out=sheet.animate([{transform:'none',opacity:1},{transform:'translateX('+(-d*60)+'px)',opacity:0}],{duration:160,easing:'ease-in',fill:'forwards'});
    out.onfinish=function(){ idx=n; fill(list[idx]); out.cancel(); sheet.animate([{transform:'translateX('+(d*60)+'px)',opacity:0},{transform:'none',opacity:1}],{duration:250,easing:'cubic-bezier(.2,.8,.2,1)'}).onfinish=function(){busy=false}; };
  }
  document.addEventListener('click',function(e){
    if(V.contains(e.target)) return;
    var c=e.target.closest('.hs-card, .hs-photos .gallery-item'); if(!c||c.tagName==='A') return;
    if(e.target.closest('a')&&!e.target.closest('.gallery-item')) return;
    e.preventDefault(); open(c);
  });
  document.addEventListener('keydown',function(e){
    if(!V.classList.contains('on')){ var c=document.activeElement; if((e.key==='Enter'||e.key===' ')&&c&&c.matches&&c.matches('.hs-card, .hs-photos .gallery-item')){e.preventDefault();open(c);} return; }
    if(e.key==='Escape')close(); else if(e.key==='ArrowLeft')go(-1); else if(e.key==='ArrowRight')go(1);
  });
  V.addEventListener('click',function(e){ if(!e.target.isConnected) return;
    var a=e.target.closest('a[href^="#"]'); if(a){ e.preventDefault(); var h=a.getAttribute('href'); close(function(){var t=document.querySelector(h); t&&t.scrollIntoView({behavior:reduce?'auto':'smooth'})}); return; }
    if(!e.target.closest('.hs-sheet,.hs-arrow')) close(); });
  prevB.addEventListener('click',function(){go(-1)}); nextB.addEventListener('click',function(){go(1)});
  nav&&nav.addEventListener('click',function(e){var a=e.target.closest('a[href^="#"]'); if(a&&V.classList.contains('on')){e.preventDefault(); close(function(){var t=document.querySelector(a.getAttribute('href')); t&&t.scrollIntoView({behavior:reduce?'auto':'smooth'})});}});

  // touch: swipe left/right = next/prev, swipe down at top = close
  var sx=0,sy=0,axis=null,dx=0,dy=0,st=0,t0=0;
  sheet.addEventListener('touchstart',function(e){if(busy||e.touches.length>1)return;var t=e.touches[0];sx=t.clientX;sy=t.clientY;axis=null;dx=dy=0;st=sheet.scrollTop;t0=Date.now()},{passive:true});
  sheet.addEventListener('touchmove',function(e){
    if(busy||e.touches.length>1)return; var t=e.touches[0]; dx=t.clientX-sx; dy=t.clientY-sy;
    if(!axis){ if(Math.abs(dx)<8&&Math.abs(dy)<8)return; if(Math.abs(dx)>Math.abs(dy)*1.2)axis='x'; else if(dy>0&&st<=0&&sheet.scrollTop<=0)axis='y'; else axis='s'; }
    if(axis==='x'){e.preventDefault(); var edge=(idx===0&&dx>0)||(idx===list.length-1&&dx<0); sheet.style.transform='translateX('+(edge?dx*.25:dx)+'px) rotate('+(dx*.01)+'deg)';}
    else if(axis==='y'){e.preventDefault(); var y=Math.max(0,dy); sheet.style.transform='translateY('+y+'px) scale('+(1-Math.min(y,400)/2400)+')'; scrim.style.opacity=String(1-Math.min(y,400)/600);}
  },{passive:false});
  sheet.addEventListener('touchend',function(){
    var fast=Date.now()-t0<250;
    if(axis==='x'){ var d=dx<0?1:-1,n=idx+d;
      if((Math.abs(dx)>70||(fast&&Math.abs(dx)>30))&&n>=0&&n<list.length){ busy=true; var w=sheet.offsetWidth;
        sheet.animate([{transform:sheet.style.transform},{transform:'translateX('+(-d*w)+'px)',opacity:.3}],{duration:200,easing:'ease-in',fill:'forwards'}).onfinish=function(){ idx=n; fill(list[idx]); this.cancel(); sheet.style.transform=''; sheet.animate([{transform:'translateX('+(d*w*.6)+'px)',opacity:.3},{transform:'none',opacity:1}],{duration:300,easing:'cubic-bezier(.2,.8,.2,1)'}).onfinish=function(){busy=false}; };
      } else spring();
    } else if(axis==='y'){ scrim.style.opacity=''; if(dy>110||(fast&&dy>40)){sheet.style.transform='';close();} else spring(); }
    axis=null;
  });
  function spring(){ var f=sheet.style.transform; sheet.style.transform=''; if(f&&sheet.animate) sheet.animate([{transform:f},{transform:'none'}],{duration:320,easing:'cubic-bezier(.2,.8,.2,1)'}); }
})();
