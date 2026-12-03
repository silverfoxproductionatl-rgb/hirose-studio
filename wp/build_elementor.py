import json, random, base64
random.seed(7)
U = 'https://hirosestudio.com/wp-content/uploads/'
def nid(): return '%07x' % random.getrandbits(28)

def con(cls='', children=(), **s):
    st = {'content_width': 'full', 'css_classes': cls,
          'padding': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True},
          'flex_gap': {'column': '0', 'row': '0', 'isLinked': True, 'unit': 'px', 'size': 0}}
    st.update(s)
    return {'id': nid(), 'elType': 'container', 'isInner': False, 'settings': st, 'elements': list(children)}

def grid(cls, d, t, m, children, gap=20, gapm=12):
    return con('hs-grid ' + cls, children, container_type='grid',
               grid_columns_grid={'unit': 'fr', 'size': d, 'sizes': []},
               grid_columns_grid_tablet={'unit': 'fr', 'size': t, 'sizes': []},
               grid_columns_grid_mobile={'unit': 'fr', 'size': m, 'sizes': []},
               grid_rows_grid={'unit': 'fr', 'size': '', 'sizes': []},
               grid_gaps={'column': str(gap), 'row': str(gap), 'isLinked': True, 'unit': 'px'},
               grid_gaps_mobile={'column': str(gapm), 'row': str(gapm), 'isLinked': True, 'unit': 'px'},
               grid_auto_flow='row')

def w(wt, cls='', **s):
    s['_css_classes'] = cls
    return {'id': nid(), 'elType': 'widget', 'widgetType': wt, 'isInner': False, 'settings': s, 'elements': []}

def H(text, tag='h2', cls=''): return w('heading', cls, title=text, header_size=tag)
def T(html, cls=''): return w('text-editor', cls, editor=html)
def IMG(url, alt='', cls='hs-ph'): return w('image', cls, image={'url': url if url.startswith('http') else U + url, 'id': '', 'alt': alt, 'source': 'library'}, image_size='full')
def BTN(text, url, cls): return w('button', 'hs-btn ' + cls, text=text, link={'url': url, 'is_external': '', 'nofollow': ''})
def DET(html): return T(html, 'hs-detail')

def card(media, title, kicker='', summary='', detail='', cls=''):
    body = [T('<p>%s</p>' % kicker, 'hs-k')] if kicker else []
    body.append(H(title, 'h4', 'hs-h4'))
    if summary: body.append(T('<p>%s</p>' % summary, 'hs-sum'))
    ch = [media, con('hs-body', body)]
    if detail: ch.append(DET(detail))
    return con('hs-card ' + cls, ch)

def art(glyph, small='', tone='t-ink', jp=False):
    ch = [H(glyph, 'div', 'hs-gl' + (' jp' if jp else ''))]
    if small: ch.append(T('<p>%s</p>' % small, 'hs-gls'))
    return con('hs-art ' + tone, ch)

def head(kick, title, desc=None, h1=False):
    out = [T('<p>%s</p>' % kick, 'hs-kick'), H(title, 'h2', 'hs-h2')]
    if desc: out.append(T('<p>%s</p>' % desc, 'hs-desc'))
    else: out.append(T('<p></p>', 'hs-desc'))
    return out

def section(id_, children, tight=False):
    return con('hs-sec' + (' tight' if tight else ''), [con('hs-wrap', children)], _element_id=id_)

def sub(title, en=''):
    return H(title, 'h3', 'hs-h3')

def gallery(urls, cls=''):
    return w('image-gallery', 'hs-photos ' + cls, wp_gallery=[{'id': '', 'url': U + u} for u in urls],
             thumbnail_size='medium_large', gallery_columns='5', gallery_link='none', open_lightbox='no', gallery_display_caption='none')

# ---------------- system widget (nav + css + js) ----------------
css = open('/home/claude/wp/sys.css', encoding='utf-8').read()
js = open('/home/claude/wp/sys.js', encoding='utf-8').read()
b64 = base64.b64encode(js.encode()).decode()
nav = '''<header class="hs-nav"><div class="in"><a class="brand" href="#top" aria-label="株式会社ヒロセ・スタジオ トップへ"><svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18.2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M13.5 6.2v27.6M26.5 6.2v27.6M13.5 20h13" fill="none" stroke="currentColor" stroke-width="2"/></svg><span class="wm"><b>HIROSE</b> <span>STUDIO</span></span></a><ul><li><a href="#drone">ドローン撮影</a></li><li><a href="#movie">映像制作</a></li><li><a href="#photo">写真</a></li><li><a href="#graphic">グラフィック</a></li><li><a href="#ebook">電子ブック</a></li><li><a href="#company">会社概要</a></li></ul><div class="act"><a class="ib" href="tel:0429624868" aria-label="電話をかける 04-2962-4868"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg></a><a class="cta" href="#contact">お問い合わせ</a><button class="ib menu" aria-label="メニュー" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div></div></header><nav class="hs-drawer" aria-label="メニュー"><a href="#drone">ドローン撮影<small>DRONE</small></a><a href="#movie">映像制作<small>MOVIES</small></a><a href="#photo">写真<small>PHOTO</small></a><a href="#graphic">グラフィック<small>GRAPHIC</small></a><a href="#ebook">電子ブック<small>DIGITAL BOOKS</small></a><a href="#company">会社概要<small>COMPANY</small></a><a href="#contact">お問い合わせ<small>CONTACT</small></a></nav>'''
fonts = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600&family=Noto+Sans+JP:wght@400;500;700&family=Shippori+Mincho:wght@600;700&display=swap" rel="stylesheet">'
loader = '<script>(function(){function run(){var b=atob("' + b64 + '");var u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);(0,eval)(new TextDecoder().decode(u));}if(document.readyState!=="loading")run();else document.addEventListener("DOMContentLoaded",run);})();</script>'
sys_html = fonts + '<style>' + css.replace('\n', '') + '</style>' + nav + loader
system = con('hs-sys', [w('html', 'hs-sys-w', html=sys_html)])

# ---------------- hero ----------------
hero = con('hs-hero', [con('hs-wrap', [
    T('<p>Convey through imagery</p>', 'hs-eyebrow'),
    H('イメージで<br>伝える。', 'h1', 'hs-h1'),
    T('<p>その人、その会社、その場所が持つ本来の魅力を見つけ、光や空気感まで丁寧にすくい取る。ヒロセスタジオは、写真と映像の力で、伝えたい価値をより鮮明に、より印象的に届けます。</p>', 'hs-lead'),
    con('hs-cta', [BTN('サービスを見る', '#works', 'hs-btn-light'), BTN('見積もり・ご相談', '#contact', 'hs-btn-gold')]),
])], _element_id='top', background_background='video',
    background_video_link=U + '2026/12/hero-sea-720p.mp4', background_video_fallback={'url': U + '2026/12/hero-sea-poster.jpg', 'id': 4333}, background_play_on_mobile='yes', flex_justify_content='flex-end')

# ---------------- works ----------------
def cat(img, en, jp, detail):
    return card(IMG(img, jp), jp, en, '', detail, 'hs-cat')
works = section('works', head('Works', 'ポテンシャルを120％伝える') + [grid('', 6, 3, 3, [
    cat('2021/01/o1.jpg', 'Drone', 'ドローン', '<p>ドローン撮影に関するご案内です。無人航空機操縦士 国家資格一等（基本・夜間・目視外・25kg以上の限定解除）を取得。2014年から空撮を手がけ、CMやTV番組など数々の実績があります。</p><p>料金は BASIC ¥50,000 から（交通費・消費税別途）。</p><p><a class="hs-vbtn" href="#drone">ドローン撮影の詳細を見る →</a></p>'),
    cat('2021/01/MUSE.jpg', 'Movies', '映像制作', '<p>通常撮影＋ドローンを使用して伝わる映像を。自治体のPR映像、企業紹介・求人動画、竣工動画、CMなどの制作実績をご覧いただけます。</p><p><a class="hs-vbtn" href="#movie">映像制作の詳細を見る →</a></p>'),
    cat('2025/03/IMGL8686-scaled.jpg', 'Photo', '写真', '<p>竣工写真や商品・人物撮影、あらゆる撮影に対応します。</p><p><a class="hs-vbtn" href="#photo">写真の詳細を見る →</a></p>'),
    cat('2024/06/honda1-724x1024.jpg', 'Graphic', 'グラフィック', '<p>ロゴデザインやポスターやページ物の印刷まで幅広く対応します。</p><p><a class="hs-vbtn" href="#graphic">グラフィックの詳細を見る →</a></p>'),
    cat('2026/06/20266月メニューめくる-1-215x300.jpg', 'Digital books', '電子ブック', '<p>PDFから電子ブックを制作します。あらゆるデバイスから、本をめくるような感覚で閲覧できます。1〜10ページ ¥2,750（税込）から。</p><p><a class="hs-vbtn" href="#ebook">電子ブックの詳細を見る →</a></p>'),
    card(art('✉', '', 't-ink'), 'お問い合わせ', 'Contact', '', '<p>見積もり依頼・制作依頼・その他のお問い合わせなど、まずはどんなことでもお気軽にご相談ください。</p><p>TEL <a href="tel:0429624868">04-2962-4868</a>　FAX 04-2965-0430<br>MAIL <a href="mailto:pshirose75@gmail.com">pshirose75@gmail.com</a></p><p><a class="hs-vbtn" href="#contact">お問い合わせフォームへ →</a></p>', 'hs-cat dark'),
])], tight=True)

# ---------------- drone ----------------
price = lambda p, en, k, title, summ, det, tone: card(art(p, en, tone), title, k, summ, det + '<p>交通費・消費税別途</p><p><a class="hs-vbtn" href="#contact">このコースで相談する →</a></p>')
drone = section('drone', head('Drone', 'ドローン撮影', '2014年よりドローン空撮を開始。CMやTV番組など数々の番組で実績を積んで来ました。') + [
    grid('', 3, 3, 2, [
        card(IMG('2026/06/mujin-1.png', '無人航空機操縦士 一等 技能証明'), '無人航空機操縦士 一等の資格を取得しました', 'News', '基本・目視外・夜間・25kg以上、すべての限定を解除の資格です。', '<p><b>基本・目視外・夜間・２５kg以上</b><br>すべての限定を解除の資格です。</p>'),
        card(IMG('2021/08/IMG_7730-768x1024.jpg', 'MATRICE600proにSONYα7Rを縦に設置した機体'), 'MATRICE600pro＋SONYα7Rで最高画質のスチル写真', 'Still photo', '約4200万画素。B全ポスターや展示会、マンションからの展望に。', '<p>ご要望にお応えして、SONYα7Rを縦に設置することに成功しました。これによりトリミング無しで高画質画像を提供させていただきます。</p><p>MATRICE600pro+SONYα7Rで最高画質のスチル写真を撮影します。画像解像度は約4200万画素（7952×5304pixel)。B全サイズのポスターや展示会やマンションのからの展望に最適の効果を発揮します。</p>'),
        card(IMG('2021/01/o1.jpg', 'ドローンで撮影したオーロラ（カナダ・イエローナイフ）'), '実績：日本人初、オーロラをドローンで撮影', 'Achievements', '2018年9月、カナダ・イエローナイフにて。NHK「いとしのオーロラ」', '<p>2014年よりドローン空撮を開始。CMやTV番組など数々の番組で実績を積んで来ました。2018年９月、カナダのイエローナイフでは、日本人では初めてのオーロラをドローンで撮影することに成功しました。</p><p>（2018年NHK放映「いとしのオーロラ」）</p>'),
        card(art('LICENSE', '所有ライセンス＆保険', 't-ink'), '所有ライセンス＆保険', 'License & insurance', '国家資格一等／DJIスペシャリスト／陸上特殊無線3級／損害賠償保険 5億円', '<ul><li>無人航空機操縦士　国家資格一等（基本・夜間・目視外・25Kg以上）</li><li>DJI スペシャリスト</li><li>陸上特殊無線3級</li><li>損害賠償保険　対人・対物　5億円</li></ul>'),
        card(art('AIRCRAFT', '所有機体', 't-sea'), '所有機体', 'Aircraft', 'DJI MATRICE600pro／MAVIC4pro／MAVIC3 pro／AVATA2', '<ul><li>DJI MATRICE600pro</li><li>DJI MAVIC4pro</li><li>DJI MAVIC3 pro</li><li>DJI AVATA2</li></ul>'),
        card(art('MEDIA', '主なTV CM ほかメディア履歴', 't-gold'), '主なTV CM ほかメディア履歴', 'Media', 'ぶらタモリ、所さんの大変ですよ、東京タワー60周年記念映像 ほか', '<ul><li>ぶらタモリ</li><li>所さんの大変ですよ</li><li>とんねるずの皆さんのおかげです</li><li>住友不動産CM</li><li>サマーランドCM</li><li>湘南の風ライブ</li><li>ヤクルトスワローズPR映像</li><li>addidas×NIGO</li><li>OKAMOTO’S　銀座屋上ライブ</li><li>東京タワー60周年記念映像</li><li>横浜マリンタワー100周年映像</li><li>東京都公園ライトアップイベント、他</li></ul>'),
    ]),
    sub('料金表'),
    grid('', 4, 2, 2, [
        price('¥50,000', 'BASIC', 'Basic course', '写真データのみ必要!', '撮影対象１箇所・静止画20カット程度・拘束2時間以内', '<p>撮影対象１箇所で、動画は編集無しで基本的な動画撮影（上昇・下降・旋回・進入・後進）となります。静止画で20カット程度撮影します。拘束時間（２時間以内）</p>', 't-sand'),
        price('¥80,000', 'STANDARD', 'Standard', '簡単なムービーを低料金で！', '撮影対象２箇所・静止画20カット程度・拘束3時間以内', '<p>撮影対象２箇所で、動画は編集無しで基本的な動画撮影（上昇・下降・旋回・進入・後進）となります。静止画で20カット程度撮影します。拘束時間（3時間以内）</p>', 't-sand'),
        price('¥100,000', 'ADVANCE', 'Advance', '写真も動画も撮りたい！', '半日（4時間）でディレクター様の指示通りに撮影', '<p>拘束時間　半日(4時間）の中で、ディレクター様の指示通り写真・動画を撮影します。</p>', 't-gold'),
        price('¥150,000', 'PREMIUM', 'Premium', 'たっぷり空撮！', '撮影現場１箇所・１日（8時間）でディレクター様の指示通りに撮影', '<p>撮影現場１箇所・拘束時間　１日(８時間）の中で、ディレクター様の指示通り写真・動画を撮影します。</p>', 't-ink'),
    ]),
    T('<p>（交通費・消費税別途）※使用する機体はDJI MAVIC4proまたはDJI MAVIC3を使用します。（DJI MATRICE600PROでの撮影は別途お見積りさせていただきます。）</p>', 'hs-note'),
    grid('hs-mt', 2, 2, 1, [
        T('<h4>料金に含まれるもの</h4><ul><li>国土交通省申請</li><li>地元警察への届け出、調整</li><li>ドローン情報基盤システム（DIPS)への届け出</li><li>地元航空局・空港などとの調整（調整不可能な場所もございます）</li></ul>', 'hs-panel'),
        T('<h4>撮影のキャンセルなどに関して</h4><p>通常（日程に余裕がある場合）は予定日を２日間おさえていただき、撮影２４時間前に決行するか延期するかを決定していただきます。（この時点でキャンセルの場合キャンセル料はかかりません）現場に到着してからのキャンセルは、撮影料金の30%を申し受けます。ただし現場に到着後強風などで弊社が飛行不可能と判断した場合キャンセル料はかかりません。</p>', 'hs-panel'),
    ]),
    sub('空撮ギャラリー'),
    gallery(['2021/01/o1.jpg', '2021/01/05.jpg', '2021/01/04.jpg', '2021/01/03.jpg', '2021/01/02.jpg', '2021/01/07.jpg', '2021/08/IMG_7729-1.jpg', '2021/08/IMG_7728.jpg']),
])

# ---------------- movies ----------------
MOV = [
 ('所沢市の保全緑地','2023/06/YOTUBEタイトル.jpg','https://www.youtube.com/watch?v=fPOamSWCsA8',['クライアント：所沢市・みどり自然課','公開：2023年5月','撮影（地上・ドローン）・編集']),
 ('所沢市民文化センター　MUSE','2021/01/MUSE.jpg','https://youtu.be/afxvW80Pmig',['クライアント：公益財団法人所沢市文化振興事業団','公開：2020年8月　更新2023年３月','撮影（地上・ドローン）・編集']),
 ('きてみて狭山丘陵','2020/11/kitemite.jpg','https://youtu.be/P9eykP9sRpw',[]),
 ('所沢市紹介映像','2021/01/cool.jpg','https://www.youtube.com/watch?v=WHUfXtnDzaI',['クライアント：KADOKAWA/所沢市','リリース：2017年12月','映像・ドローン・編集：広瀬 欣也（株式会社ヒロセ・スタジオ)']),
 ('山梨県　昇仙峡　PR動画','2021/01/スクリーンショット-2021-01-02-13.17.29.jpg','https://www.youtube.com/watch?v=pFLTEjJYbuw',['クライアント：英雅堂グループ','公開：2015年3月','映像・ドローン・編集：広瀬 欣也（株式会社ヒロセ・スタジオ)']),
 ('カントーカセイ株式会社','2024/11/kantokasei.jpg','https://youtu.be/r_QoAeEmMcc',[]),
 ('秩父機械電気工業会','2023/06/スクリーンショット-2023-06-23-14.34.27.png','https://youtu.be/WRHGVwNdkvc',[]),
 ('長青寺PR動画','2021/08/choseiji.jpg','https://www.youtube.com/watch?v=K_H5QL_C-2Y',[]),
 ('株式会社タカヤマ　求人動画','2021/01/スクリーンショット-2021-01-02-13.16.13.jpg','https://www.youtube.com/watch?v=lDyNvAGxhiM',['クライアント：株式会社タカヤマ','公開：2019年3月','映像・ドローン・編集']),
 ('関越病院　新棟　竣工動画','2021/01/kanetu.jpg','https://www.youtube.com/watch?v=QJr6q_UE9mY',['クライアント：関越病院','リリース：2019年8月','ディレクター：細井 刀志也 (株式会社アグイジェ)','映像・ドローン・編集：広瀬 欣也（株式会社ヒロセ・スタジオ)','音楽：細井 刀志也 (株式会社アグイジェ)']),
 ('入間ハートセンター　竣工動画','2021/01/スクリーンショット-2021-01-02-13.40.17.jpg','https://www.youtube.com/watch?v=lDyNvAGxhiM&t=99',['クライアント：株式会社タカヤマ','公開：2018年3月','映像・ドローン・編集：広瀬 欣也（株式会社ヒロセ・スタジオ)']),
 ('所沢自動車学校2022年賀','2022/02/nenga.jpg','https://youtu.be/fNCGOE-SIEM',[]),
 ('K-CARS in TOKOROZAWA','2021/05/KCARS.jpg','https://www.youtube.com/watch?v=hpZoGejxwkU',[]),
 ('クラシックカーフェスティバル','2021/01/スクリーンショット-2021-01-02-13.46.07.jpg','https://www.youtube.com/watch?v=NbWzfowCI4M',['クライアント：㈱ところざわ自動車学校','公開：2015年4月','映像・ドローン・編集：広瀬 欣也（株式会社ヒロセ・スタジオ)']),
 ('スズキ自販栃木 15秒 CM','2021/01/suzuki2.jpg','https://www.youtube.com/watch?v=LrXltzwX8Kg',['クライアント：株式会社スズキ自販栃木','リリース：2020年8月','ディレクター：松山優太(株式会社エクセレントフラッシュ）','映像・ドローン・編集：広瀬 欣也（株式会社ヒロセ・スタジオ)','音楽：松山優太(株式会社エクセレントフラッシュ）']),
 ('狭山茶テリーヌショコラ','2023/06/テリヌショコラ.jpg','https://youtu.be/s2SN_e5a-8M',['クライアント：株式会社エミール','公開：2022年12月','撮影・編集']),
]
def mcard(t, img, yt, cr):
    client = cr[0].replace('クライアント：', '') if cr else '映像制作'
    det = ('<ul>' + ''.join('<li>%s</li>' % c for c in cr) + '</ul>' if cr else '') + '<p>YouTube：%s</p>' % yt
    return card(IMG(img, t + ' サムネイル'), t, 'Movie', client, det)
movie = section('movie', head('Movies', '映像制作', '通常撮影＋ドローンを使用して伝わる映像を。カードを開くとその場で映像をご覧いただけます。') + [
    BTN('HIROSE STUDIO YOUTUBE CHANNEL　こちらもご覧ください', 'https://www.youtube.com/channel/UCRNEsJGvAHX1CzIWx7i1UGw', 'hs-yt'),
    grid('', 4, 3, 2, [mcard(*m) for m in MOV]),
])

# ---------------- photo ----------------
GOLF = ['2025/03/IMGL%s-scaled.jpg' % n for n in ['8650','8651','8669','8670','8686','8687','8751','8837','8838','8865','9004','9120','9229','9440','9545']]
GAL = ['2021/03/DSC05689.jpg','2021/03/mein.jpg','2020/12/bill2.jpg','2021/03/tokyotawer-scaled.jpg','2020/12/bill.jpg','2020/12/aki.jpg','2020/12/C1.jpg','2020/12/danchis.jpg','2020/12/HANAs.jpg','2020/12/hikoki.jpg','2020/12/hikoki2.jpg','2020/12/kabana.jpg','2020/12/jurinn.jpg','2020/12/jukai3.jpg','2020/12/jukai2.jpg','2020/12/jet-scaled.jpg','2020/12/hutou.jpg','2020/12/kabe.jpg','2020/12/KIRI.jpg','2020/12/koi.jpg','2020/12/kouryou-scaled.jpg','2020/12/kukai.jpg','2020/12/kumo.jpg','2020/12/osaka.jpg','2020/12/odawara.jpg','2020/12/nakasu.jpg','2020/12/moss.jpg','2020/12/meijikinen-scaled.jpg','2020/12/mado.jpg','2020/12/kumo2.jpg','2020/12/osaka2.jpg','2020/12/paras.jpg','2020/12/red.jpg','2020/12/sagis.jpg','2020/12/sayama.jpg','2020/12/sensuikan.jpg','2020/12/shichigahama.jpg','2020/12/sky.jpg','2020/12/sora.jpg','2020/12/soras3.jpg','2020/12/sugi.jpg','2020/12/tamako.jpg','2020/12/tekkyou.jpg','2020/12/yakei.jpg','2020/12/yakei3.jpg','2020/12/tekkyou2.jpg','2020/12/tokyo2.jpg','2020/12/yakei2.jpg','2020/12/yasi.jpg','2020/12/yellow.jpg']
photo = section('photo', head('Photo', '写真撮影', '竣工写真や商品・人物撮影、あらゆる撮影に対応します。') + [
    sub('SPORTS (GOLF)'), gallery(GOLF),
    sub('GALLERY (private)'), gallery(GAL, 'hs-collapsed'),
])

# ---------------- graphic ----------------
def poster(img, t, size, link):
    return card(IMG(img, t + ' 表紙'), t, '', size, '<p>%s</p><p><a class="hs-vbtn" href="%s" target="_blank" rel="noopener">電子ブックで見る →</a></p>' % (size, link), 'hs-poster')
graphic = section('graphic', head('Graphic', 'グラフィック', 'パンフレットやポスターなど印刷物の制作も行っております。カードを開くと、内容を電子ブックでご覧になれます。') + [
    grid('', 3, 3, 3, [
        poster('2024/06/honda1-724x1024.jpg', 'ホンダフライングクラブ様', 'A4サイズ　観音開き', 'https://saas.actibookone.com/content/detail?param=eyJjb250ZW50TnVtIjo0NTMxNTl9&detailFlg=1&pNo=1'),
        poster('2024/06/menu-e1789825994469-705x1024.jpg', 'tea break.M様', 'A4サイズ　8ページ', 'https://saas.actibookone.com/content/detail?param=eyJjb250ZW50TnVtIjozMzM2MTd9&detailFlg=1&pNo=1'),
        poster('2024/06/10.30企業支援ハンドブック1-722x1024.jpg', '所沢市様', 'A5サイズ　24ページ', 'https://saas.actibookone.com/content/detail?param=eyJjb250ZW50TnVtIjozNzM1MTF9&detailFlg=1&pNo=1'),
    ]),
])

# ---------------- ebook ----------------
ABOUT = 'PDFやjpgから作成した電子BOOKは、あらゆるデバイスからアクセス可能、まるで本をめくっている様な感覚で閲覧できます。さらにページ内に画像・映像などのリンクを貼り付けたり、PDFではできないアクセス解析による分析が可能、自治体様・会社のカタログや飲食店のメニュー、学校案内、個人の作品集などで使える便利なツールです。'
flow = lambda n, t, d, tone: card(art(n, '', tone), t, '', '', '<p>%s</p>' % d, 'hs-nomore')
ebook = section('ebook', head('Digital books', '電子ブックで課題解決！', 'ペーパーレス化したい！　コストを削減したい！　業務を効率化させたい！　にお応えします。') + [
    card(IMG('2026/06/20266月メニューめくる-1-215x300.jpg', '電子ブックのサンプル（メニュー表紙）'), '電子ブックとは？', 'About book', ABOUT, '<p>%s</p><p><a class="hs-vbtn" href="http://pshirose75.hippy.jp/teabreak.mmenu/" target="_blank" rel="noopener">実際の電子ブックを見る →</a></p>' % ABOUT, 'hs-feature'),
    sub('製作の流れ'),
    grid('', 6, 3, 3, [
        flow('01', '問い合わせ', '問い合わせフォームより、ページ数などご相談ください。無料サンプルもお作りします。', 't-sand'),
        flow('02', 'お見積り', 'お見積書を送付させていただきます。', 't-sand'),
        flow('03', 'PDF送信', 'PDFをご用意いただき、ファイル便などでお送りください。', 't-sand'),
        flow('04', '納品', '一式が収められたホルダーをZIP形式で納品させて頂きます。', 't-gold'),
        flow('05', 'ご使用', 'URLをホームページに貼り付けたり、QRコードで共有したり。ご活用ください。', 't-gold'),
        flow('06', '更新', '内容の改定があったときにURLをそのままで低料金で更新できます。', 't-ink'),
    ]),
    sub('料金表'),
    grid('', 2, 2, 1, [
        T('<h4>電子ブック 基本料金</h4><table><thead><tr><th>ページ数</th><th>価格（税込み料金）</th></tr></thead><tbody><tr><td>1〜10P</td><td><b>¥2,500</b>（¥2,750）</td></tr><tr><td>11〜20P</td><td><b>¥3,000</b>（¥3,500）</td></tr><tr><td>21〜30P</td><td><b>¥3,500</b>（¥3,850）</td></tr><tr><td>31〜50P</td><td><b>¥4,000</b>（¥4,400）</td></tr><tr><td>51〜100P</td><td><b>¥8,000</b>（¥8,800）</td></tr><tr><td>101〜200P</td><td><b>¥15,000</b>（¥16,500）</td></tr></tbody></table><p class="hs-note">※HTML５で作成いたします。指定のサーバーにて運用することを前提としております。<br>※弊社サーバーで運用するアクセスログを管理することも可能ですのでお問い合わせください。<br>※文字情報が埋め込まれたPDFでの入稿をお願いします。</p>', 'hs-panel'),
        T('<h4>電子ブック（ACTIBOOK） オプション料金</h4><table><thead><tr><th>オプション項目</th><th>価格（税込み）</th><th>概要</th></tr></thead><tbody><tr><td>目次設定（１箇所）</td><td><b>¥200</b>（¥220）</td><td>新たに文字情報を目次項目として追加します。</td></tr><tr><td>リンク設定（１箇所）</td><td><b>¥800</b>（¥880）</td><td>任意の場所に動画や、音声ファイルをリンク、画面上で再生されます。※リンクファイルの合計は300MBまでとなります。</td></tr><tr><td>アクセスログ解析</td><td><b>¥10,000</b>（¥11,000）</td><td>公開したブックのアクセス数やログを解析して今後の活動に役立てます。</td></tr><tr><td>最初から作成</td><td><b>¥10,000〜</b></td><td>作成の仕方がわからない、作成からお願いしたいなど、お任せください。</td></tr></tbody></table>', 'hs-panel'),
    ]),
])

# ---------------- company ----------------
MSG1 = 'ただ綺麗に撮るだけでなく、その写真を見た人がどう感じるか、どう行動するか。私たちは、常に「目的を達成するためのビジュアル制作」を大切にしています。'
company = section('company', head('Company', '会社概要') + [
    card(IMG('elementor/thumbs/HIROSE-scaled-p0rcchekoa2fyqwzkgcuiqh4dklla006wqqe0turn4.jpg', '代表取締役 広瀬 欣也'), '「一枚の写真」が持つ可能性を信じて', 'Message', MSG1, '<p>%s</p><p>企業・個人のブランディング、Webサイトリニューアルに伴う撮影など、まずはどんなことでもお気軽にご相談ください。皆様のビジネスと想いに、確かな撮影技術でお応えいたします。</p>' % MSG1, 'hs-feature'),
    grid('hs-mt', 3, 3, 2, [
        card(art('1963', '会社履歴', 't-ink'), '会社履歴', 'History', '1963年 入間市で写真店を創業。2014年 ドローン空撮業務を開始。', '<p>1963年　元陸上自衛隊　写真中隊所属の広瀬 学（先代）が入間市下藤沢（現在の東藤沢）にて写真店を創業、その後スタジオを併設し記念写真撮影業務を開始。</p><p>90年代前半DPEの機械を導入し現像〜プリント業務を開始。現代表取締役の広瀬欣也が入社、４×５カメラでの建築竣工写真業務をはじめ企業案件が徐々に増え始める。</p><p>90年代後半、MACを大型プリンターを導入しDTP業務を本格的に始める。</p><p>2014年　小型無人航空機（ドローン）を導入し空撮業務を始める。</p>'),
        card(art('概要', 'COMPANY', 't-gold', True), '会社概要', 'Overview', '2015年 株式会社ヒロセ・スタジオ創立。資本金 1,000,000円', '<ul><li>1963年　写真スタジオひろせ開業（先代：広瀬 学）</li><li>2015年　株式会社ヒロセ・スタジオ創立（代表取締役：広瀬 欣也）</li><li>資本金　1,000,000円</li><li>本社　〒359-1141 埼玉県所沢市小手指町1-25-1-1008</li><li>IRUMA STUDIO　〒358-0012 埼玉県入間市東藤沢3-14-3</li></ul>'),
        card(art('代表', 'PROFILE', 't-sea', True), '代表者プロフィール', 'Profile', '広瀬 欣也（ひろせ きんや）　無人航空機１等（限定解除）・２級船舶免許', '<ul><li>名前：広瀬 欣也（ひろせ きんや）</li><li>生年月日：1964.7.5</li><li>最終学歴：東京工芸大学短期大学部 写真応用課</li><li>趣味：ゴルフ（元研修生）</li><li>資格：無人航空機 １等（限定解除）・２級船舶免許</li></ul>'),
    ]),
])

# ---------------- contact ----------------
form = w('form', 'hs-form', form_name='お問い合わせ', show_labels='yes', mark_required='yes',
    form_fields=[
        {'_id': nid(), 'custom_id': 'type', 'field_type': 'radio', 'field_label': 'お問い合わせ内容', 'field_options': '見積もり依頼\n制作依頼\nその他お問い合わせ', 'inline_list': 'elementor-subgroup-inline', 'width': '100'},
        {'_id': nid(), 'custom_id': 'org', 'field_type': 'text', 'field_label': '会社・組織名', 'placeholder': '', 'width': '100'},
        {'_id': nid(), 'custom_id': 'name', 'field_type': 'text', 'field_label': 'ご担当者様', 'placeholder': 'お名前', 'required': 'true', 'width': '100'},
        {'_id': nid(), 'custom_id': 'email', 'field_type': 'email', 'field_label': 'メールアドレス', 'placeholder': 'MAIL', 'required': 'true', 'width': '100'},
        {'_id': nid(), 'custom_id': 'tel', 'field_type': 'tel', 'field_label': 'お電話番号', 'placeholder': 'TEL', 'width': '100'},
        {'_id': nid(), 'custom_id': 'message', 'field_type': 'textarea', 'field_label': 'ご相談内容', 'placeholder': 'ご相談内容をご記入ください', 'required': 'true', 'rows': 5, 'width': '100'},
    ],
    button_text='メッセージを送る', button_width='100', submit_actions=['email'],
    email_to='pshirose75@gmail.com', email_subject='【HPお問い合わせ】ヒロセ・スタジオ', email_content='[all-fields]',
    email_from_name='株式会社ヒロセ・スタジオ HP', email_reply_to='email', email_content_type='plain',
    success_message='送信しました。内容を確認のうえ、ご連絡いたします。', error_message='送信できませんでした。お手数ですがお電話（04-2962-4868）またはメールでご連絡ください。',
    required_field_message='この項目は必須です。', invalid_message='入力内容をご確認ください。')
contact = section('contact', head('Contact', 'どうぞお気軽に<br>お問い合わせ・ご相談ください') + [
    grid('', 2, 1, 1, [
        T('<p>お電話でのお問い合わせ</p><p class="big"><a href="tel:0429624868">04-2962-4868</a></p><p>タップで発信できます</p><ul><li>FAX　04-2965-0430</li><li>MAIL　<a href="mailto:pshirose75@gmail.com">pshirose75@gmail.com</a></li><li>本社　〒359-1141 埼玉県所沢市小手指町1-25-1-1008　<a href="https://www.google.com/maps/search/?api=1&amp;query=%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%89%80%E6%B2%A2%E5%B8%82%E5%B0%8F%E6%89%8B%E6%8C%87%E7%94%BA1-25-1" target="_blank" rel="noopener">地図を開く</a></li><li>IRUMA STUDIO　〒358-0012 埼玉県入間市東藤沢3-14-3　<a href="https://www.google.com/maps/search/?api=1&amp;query=%E5%9F%BC%E7%8E%89%E7%9C%8C%E5%85%A5%E9%96%93%E5%B8%82%E6%9D%B1%E8%97%A4%E6%B2%A23-14-3" target="_blank" rel="noopener">地図を開く</a></li></ul>', 'hs-panel dark'),
        form,
    ]),
])

# ---------------- footer ----------------
footer = con('hs-footer', [con('hs-wrap', [
    grid('', 3, 3, 2, [
        T('<p><b style="color:#fff">株式会社ヒロセ・スタジオ</b><br>〒359-1141 埼玉県所沢市小手指町1-25-1-1008<br><b style="color:#fff">IRUMA STUDIO</b><br>〒358-0012 埼玉県入間市東藤沢3-14-3<br>TEL <a href="tel:0429624868">04-2962-4868</a>　FAX 04-2965-0430<br>MAIL <a href="mailto:pshirose75@gmail.com">pshirose75@gmail.com</a></p>'),
        T('<h5>MENU</h5><ul><li><a href="#top">HOME</a></li><li><a href="#drone">ドローン撮影</a></li><li><a href="#movie">映像制作</a></li><li><a href="#photo">写真</a></li><li><a href="#graphic">グラフィック</a></li><li><a href="#ebook">電子ブック</a></li><li><a href="#company">会社概要＆お問い合わせ</a></li></ul>'),
        T('<h5>SNS</h5><ul><li><a href="https://www.instagram.com/kinya.hirose/?hl=ja" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/kinya.hirose.1?locale=ja_JP" target="_blank" rel="noopener">Facebook</a></li><li><a href="https://www.youtube.com/channel/UCRNEsJGvAHX1CzIWx7i1UGw" target="_blank" rel="noopener">YouTube</a></li></ul>'),
    ]),
    T('<p>2026 hirosestudio © All Rights Reserved.<br>Website designed by <a href="https://silverfoxpro.com/" target="_blank" rel="noopener">Silver Fox Production ATL, Inc.</a></p>', 'hs-copy'),
])])

# ================= multi-page assembly =================
import copy, re
TOP = '/'
SLUG = {'drone':'drone','movie':'movie','web':'web','photo':'photo','graphic':'graphic','ebook':'actibook','company':'company'}
def P(k): return '/' + SLUG[k] + '/'

def relink(obj, here):
    """rewrite in-page anchors to page URLs for this page"""
    s = json.dumps(obj, ensure_ascii=False)
    for k in SLUG:
        s = s.replace('href=\\"#%s\\"' % k, 'href=\\"%s\\"' % P(k))
        s = s.replace('"url": "#%s"' % k, '"url": "%s"' % P(k))
    if here != 'top':
        s = s.replace('href=\\"#contact\\"', 'href=\\"%s#contact\\"' % TOP).replace('"url": "#contact"', '"url": "%s#contact"' % TOP)
        s = s.replace('href=\\"#top\\"', 'href=\\"%s\\"' % TOP).replace('"url": "#works"', '"url": "%s#works"' % TOP)
    return json.loads(s)

def fresh(obj):
    s = json.dumps(obj, ensure_ascii=False)
    s = re.sub(r'"(id|_id)": "[0-9a-f]{7}"', lambda m: '"%s": "%s"' % (m.group(1), nid()), s)
    return json.loads(s)

# nav with web link
NAVL = [('drone','ドローン撮影','DRONE'),('movie','映像制作','MOVIES'),('web','ウェブ制作','WEB DESIGN'),('photo','写真','PHOTO'),('graphic','グラフィック','GRAPHIC'),('ebook','電子ブック','DIGITAL BOOKS'),('company','会社概要','COMPANY')]
def sys_for(here):
    h = sys_html
    ul = ''.join('<li><a href="#%s"%s>%s</a></li>' % (k, ' class="cur"' if k == here else '', jp) for k, jp, en in NAVL)
    h = re.sub(r'<ul>.*?</ul>', '<ul>' + ul + '</ul>', h, count=1, flags=re.S)
    dr = ''.join('<a href="#%s">%s<small>%s</small></a>' % (k, jp, en) for k, jp, en in NAVL) + '<a href="#contact">お問い合わせ<small>CONTACT</small></a>'
    h = re.sub(r'(<nav class="hs-drawer"[^>]*>).*?(</nav>)', lambda m: m.group(1) + dr + m.group(2), h, count=1, flags=re.S)
    return con('hs-sys', [w('html', 'hs-sys-w', html=h)])

FOOT_MENU = '<h5>MENU</h5><ul><li><a href="#top">HOME</a></li>' + ''.join('<li><a href="#%s">%s</a></li>' % (k, jp) for k, jp, en in NAVL) + '<li><a href="#contact">お問い合わせ</a></li></ul>'
footer['elements'][0]['elements'][0]['elements'][1]['settings']['editor'] = FOOT_MENU

def wrap_of(sec): return sec['elements'][0]['elements']

# --- web section (from widget file) ---
WEBS = open('/home/claude/hirose-studio/wp/webs_widget.txt', encoding='utf-8').read().replace(
    "framed=window.top!==window.self}catch(e){}", "framed=window.top!==window.self&&!/elementor-preview/.test(location.search)}catch(e){}")
web = section('web', head('Web design', 'ウェブサイト制作', '撮影・映像はヒロセ・スタジオが、サイトの設計・制作は提携先の Silver Fox Production ATL, Inc.（米国）が担当します。ご相談・お見積もりの窓口はヒロセ・スタジオが承ります。下のサンプルはすべて Silver Fox Production ATL, Inc. の制作です。') + [w('html', 'hs-webs-w', html=WEBS)])

# --- top: service cards linking to pages ---
def svc(k, img, en, jp, art_=None):
    media = IMG(img, jp) if img else art_
    c = card(media, jp, en, '', '', 'hs-cat' + (' dark' if not img else ''))
    c['settings'].update({'html_tag': 'a', 'link': {'url': '#' + k, 'is_external': '', 'nofollow': ''}})
    return c
services = section('works', head('Works', 'ポテンシャルを120％伝える') + [grid('', 4, 4, 3, [
    svc('drone', '2021/01/o1.jpg', 'Drone', 'ドローン撮影'),
    svc('movie', '2021/01/MUSE.jpg', 'Movies', '映像制作'),
    svc('web', '2026/12/web-mockup.jpg', 'Web design', 'ウェブ制作'),
    svc('photo', '2025/03/IMGL8686-scaled.jpg', 'Photo', '写真撮影'),
    svc('graphic', '2024/06/honda1-724x1024.jpg', 'Graphic', 'グラフィック'),
    svc('ebook', '2026/06/20266月メニューめくる-1-215x300.jpg', 'Digital books', '電子ブック'),
    svc('company', 'elementor/thumbs/HIROSE-scaled-p0rcchekoa2fyqwzkgcuiqh4dklla006wqqe0turn4.jpg', 'Company', '会社概要'),
    svc('contact', None, 'Contact', 'お問い合わせ', con('hs-art hs-logo-art', [w('html', 'hs-logo-w', html='<div class="hs-logo"><svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18.2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M13.5 6.2v27.6M26.5 6.2v27.6M13.5 20h13" fill="none" stroke="currentColor" stroke-width="1.6"/></svg><span><b>HIROSE</b> STUDIO</span></div>')])),
])], tight=True)

def more(text, k): return BTN(text, '#' + k, 'hs-more')
def teaser(k, kick, title, desc, body, btn):
    return section(k + '-t', head(kick, title, desc) + body + [more(btn, k)])

drone_cards = wrap_of(drone)[3]['elements']
movie_cards = wrap_of(movie)[4]['elements']
t_drone = teaser('drone', 'Drone', 'ドローン撮影', '2014年よりドローン空撮を開始。CMやTV番組など数々の番組で実績を積んで来ました。',
                 [grid('hs-strip', 3, 3, 2, copy.deepcopy(drone_cards[:3]))], 'ドローン撮影の詳細・料金を見る ›')
t_movie = teaser('movie', 'Movies', '映像制作', '通常撮影＋ドローンを使用して伝わる映像を。カードを開くとその場で映像をご覧いただけます。',
                 [grid('hs-rotator', 4, 3, 2, copy.deepcopy(movie_cards))], 'すべての映像を見る（%d本）›' % len(movie_cards))
t_web = teaser('web', 'Web design', 'ウェブサイト制作', '撮影・映像はヒロセ・スタジオが、サイトの設計・制作は提携先の Silver Fox Production ATL, Inc.（米国）が担当します。ご相談・お見積もりの窓口はヒロセ・スタジオが承ります。下のサンプルはすべて Silver Fox Production ATL, Inc. の制作です。',
               [w('html', 'hs-webs-w', html=WEBS)], 'ウェブ制作の詳細を見る ›')
t_photo = teaser('photo', 'Photo', '写真撮影', '竣工写真や商品・人物撮影、あらゆる撮影に対応します。',
                 [gallery(GOLF + GAL, 'hs-rotator')], 'ギャラリーをすべて見る ›')

def first(sec):
    sec = copy.deepcopy(sec); sec['settings']['css_classes'] += ' hs-first'; return sec
cta = section('cta', [con('hs-cta-band', [T('<p>どうぞお気軽にお問い合わせ・ご相談ください</p>', 'hs-ct'),
    T('<p>見積もり依頼・制作依頼・その他のお問い合わせなど、まずはどんなことでもお気軽にご相談ください。</p>', 'hs-cd'),
    con('hs-cta', [BTN('お問い合わせ', '#contact', 'hs-btn-gold'), BTN('04-2962-4868', 'tel:0429624868', 'hs-btn-light')])])])

PAGES = {
  'top': [sys_for('top'), hero, services, t_movie, t_web, t_drone, t_photo, contact, footer],
  'drone': [sys_for('drone'), first(drone), cta, footer],
  'movie': [sys_for('movie'), first(movie), cta, footer],
  'web': [sys_for('web'), first(web), cta, footer],
  'photo': [sys_for('photo'), first(photo), cta, footer],
  'graphic': [sys_for('graphic'), first(graphic), cta, footer],
  'ebook': [sys_for('ebook'), first(ebook), cta, footer],
  'company': [sys_for('company'), first(company), cta, footer],
}
TITLES = {'drone':'ドローン撮影','movie':'映像制作','web':'ウェブ制作','photo':'写真撮影','graphic':'グラフィック','ebook':'電子ブック','company':'会社概要'}
out = {k: relink(fresh(v), k) for k, v in PAGES.items()}
json.dump({'pages': out, 'titles': TITLES, 'slugs': SLUG}, open('/home/claude/hirose-studio/wp/pages.json', 'w', encoding='utf-8'), ensure_ascii=False)
print({k: len(json.dumps(v, ensure_ascii=False)) for k, v in out.items()})
