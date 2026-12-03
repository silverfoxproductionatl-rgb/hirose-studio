CR='<span class="wd-cr">デザイン・制作：Silver Fox Production ATL, Inc.</span>'
S=[('hirosestudio.com','https://hirosestudio.com/','https://hirosestudio.com/','#f2f0ea','HIROSE STUDIO','株式会社ヒロセ・スタジオ 公式サイト','https://hirosestudio.com/'),
('silverfoxpro.com','https://silverfoxpro.com/?sfxintro','https://silverfoxpro.com/?nointro','#000','Silver Fox Production ATL, Inc.','アメリカの映像制作会社 公式サイト（英語・日本語）','https://silverfoxpro.com/'),
('hirosatophotography.com','https://hirosatophotography.com/?v=3','https://hirosatophotography.com/portrait-photography/?v=3','#000','hirosatophotography','ポートフォリオサイト（英語・日本語）','https://hirosatophotography.com/'),
('satomi-iida.com','https://satomi-iida.com/?v=3#commercial','https://satomi-iida.com/?v=3','#fff','Satomi Iida','ヘアメイクアーティストのポートフォリオサイト','https://satomi-iida.com/'),
('anaccelle.com','https://anaccelle.com/#music','https://anaccelle.com/?p=3#about','#000','anaccelle','シンガーソングライターの公式サイト','https://anaccelle.com/'),
('salonlihga.com','https://salonlihga.com/','https://salonlihga.com/','#000','LIHGA','アメリカの日本人経営ヘアサロンのサイト','https://salonlihga.com/')]
faces=''.join(f'<div class="wd-face"><div class="wd-pair"><div class="wd-frame"><div class="wd-bar"><i></i><i></i><i></i><span class="wd-url">{d}</span></div><div class="wd-view"><iframe loading="lazy" title="{d}" data-src="{a}"></iframe><div class="wd-shield"></div></div></div><div class="wd-phone"><span class="wd-notch"></span><div class="wd-pview" style="background:{bg}"><iframe loading="lazy" title="{d}（スマホ）" data-src="{m}"></iframe><div class="wd-shield"></div></div></div></div></div>' for d,a,m,bg,_,_,_ in S)
caps=''.join(f'<div class="wd-ccap"><span><strong>{n}</strong>{c}{CR}</span><a href="{u}" target="_blank" rel="noopener">サイトを見る ›</a></div>' for *_,n,c,u in S)
h=open('webs.html').read().replace('@@FACES@@',faces).replace('@@CAPS@@',caps)
h=h.replace("var sec=document.querySelector('.hs-webs');if(!sec||sec.dataset.init)return;sec.dataset.init='1';",
 "var sec=document.querySelector('.hs-webs');if(!sec||sec.dataset.init)return;sec.dataset.init='1';var framed=true;try{framed=window.top!==window.self&&!/elementor-preview/.test(location.search)}catch(e){}[].forEach.call(sec.querySelectorAll('iframe[data-src]'),function(f){if(framed){f.remove()}else if(/satomi-iida/.test(f.dataset.src)&&f.closest('.wd-view')){satJump(f,true)}else{f.src=f.dataset.src}});")
assert 'var framed' in h
open('/home/claude/hirose-studio/wp/webs_widget.txt','w').write(h); print(len(h))
