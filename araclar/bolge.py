"""Bölge sayfalarını, index.html'deki bölge listesi ile haritayı ve sitemap.xml'i üretir.
Çalıştır: python3 araclar/bolge.py   (index.html ya da aşağıdaki metinler değişince)
Alan adı alınınca ADRES'i değiştirip yeniden çalıştır."""
import json, pathlib, re
from urllib.parse import quote

KOK = pathlib.Path(__file__).resolve().parent.parent
ADRES = 'https://bodrumhurdaciatmaca.com/'
X = (KOK / 'index.html').read_text()

# Boylam, enlem: OpenStreetMap
YER = {
 'Yalıkavak': (27.2931, 37.1056), 'Geriş': (27.2785, 37.0848), 'Dirmil': (27.3248, 37.1050), 'Küdür': (27.2688, 37.1181),
 'Gündoğan': (27.3468, 37.1294), 'Küçükbük': (27.3593, 37.1395), 'Gölköy': (27.3840, 37.1161), 'Türkbükü': (27.3758, 37.1305),
 'Torba': (27.4590, 37.0744), 'Kızılağaç': (27.4799, 37.0442), 'Güvercinlik': (27.5813, 37.1360), 'Konacık': (27.3945, 37.0493),
 'Gümbet': (27.4050, 37.0332), 'Bitez': (27.3786, 37.0420), 'Ortakent': (27.3475, 37.0482), 'Yahşi': (27.3316, 37.0423),
 'Gürece': (27.3224, 37.0395), 'Turgutreis': (27.2578, 37.0058), 'Akyarlar': (27.2907, 36.9675), 'Karaincir': (27.2992, 36.9745),
 'Karabağ': (27.2763, 37.0002), 'Kadıkalesi': (27.2496, 37.0353), 'Akçaalan': (27.2793, 37.0123), 'Gümüşlük': (27.2366, 37.0535),
 'Peksimet': (27.2737, 37.0411), 'Dereköy': (27.2831, 37.0426), 'Koyunbaba': (27.2455, 37.0722), 'Yalıçiftlik': (27.5267, 36.9932),
 'Çiftlik': (27.5750, 37.0322), 'Mumcular': (27.6656, 37.1062), 'Pınarlıbelen': (27.5997, 37.0775), 'Bodrum': (27.4305, 37.0344),
}
xy = lambda ad: (326 + (YER[ad][0] - 27.3468) * 2214, 258 + (37.1294 - YER[ad][1]) * 2780)

# de: "...'da", e: "...'a", etiket: ana haritada yazının yeri (dx, dy, hiza), az: dar ekranda yazısı gizli
B = [
 dict(ad='Yalıkavak', de='Yalıkavak’ta', e='Yalıkavak’a', etiket=(32, 8, 'start'), hero='hero', foto='tekne', cevre='Geriş Dirmil Küdür',
  giris='Marinadan villaya, Yalıkavak’ta çıkan hurdayı yerinden alıyoruz.', baslik='Marina, villa ve havuz tarafı',
  isler=[('Tekne bakımından', 'Çıkma motor, şaft, pervane, paslanmaz korkuluk. Pervane çoğu zaman sarı ya da bronzdur, demirle aynı yığına atmayın.'),
         ('Villa yenilemesinden', 'Alüminyum doğrama, bakır tesisat, kombi, petek. Usta sökerken ayrı köşelere koysun, tartı kolaylaşır.'),
         ('Havuz dairesinden', 'Pompa, filtre gövdesi, paslanmaz merdiven, eski pano.')],
  sss=[('Marinadan alım yapıyor musunuz?', 'Evet. Araç girişi için izin gerekiyorsa tekne sorumlusu önceden haber versin, saati ona göre ayarlayalım.'),
       ('Hurdayı ben getirebilir miyim?', 'Getirebilirsiniz, yerimiz Bodrum Caddesi No:5/5. Boşa gelmemek için önce arayın.')]),
 dict(ad='Gündoğan', de='Gündoğan’da', e='Gündoğan’a', etiket=(0, -14, 'middle'), az=1, hero='villa', foto='yukleme', cevre='Küçükbük Dirmil Türkbükü',
  giris='Yazlık, site ya da bahçe. Gündoğan’daki hurdanız için arayın, gelip alalım.', baslik='Yazlıkta biriken ne varsa',
  isler=[('Sezon açılırken', 'Kışın bozulan buzdolabı, şofben, klima. Yenisi gelmeden haber verin, eskisi kapıda beklemesin.'),
         ('Sitenin ortak alanından', 'Eski korkuluk, bahçe kapısı, direk, hidrofor. Yönetim tek listeyle ararsa hepsine birlikte bakarız.'),
         ('Yamaçtaki evden', 'Merdivenli yerde taşıma uzun sürer. Kapıya kadar aracın çıkıp çıkmadığını ararken söyleyin.')],
  sss=[('Küçükbük’e de geliyor musunuz?', 'Evet, Küçükbük Gündoğan’ın hemen yanında.'),
       ('Evde değilim, komşum gösterebilir mi?', 'Olur. Komşunuzun numarasını verin, tartıyı ve tutarı size telefonda bildirelim.')]),
 dict(ad='Türkbükü', de='Türkbükü’nde', e='Türkbükü’ne', etiket=(12, 8, 'start'), hero='otel', foto='kasalar', cevre='Gölköy Gündoğan Küçükbük',
  giris='Türkbükü ve Gölköy’de otel, plaj işletmesi ve yazlıklardan hurda alıyoruz.', baslik='Sahil toplanınca kalanlar',
  isler=[('Plaj işletmesinden', 'Şezlong ve şemsiye iskeleti, iskele profili, gölgelik borusu. Kumaşı ve minderi ayırırsanız tartı net olur.'),
         ('Otel mutfağından', 'Paslanmaz tezgâh, davlumbaz, fırın, soğutucu gövdesi.'),
         ('Gölköy’deki evlerden', 'Petek, su deposu, eski kapı ve pencere, bahçe borusu.')],
  sss=[('Yazın sahil yoluna araç girebiliyor mu?', 'Yoğun saatte zor olabilir. Yazın sabah erken bir saat konuşalım.'),
       ('Gölköy için ayrı mı aramam gerekir?', 'Hayır, aynı numara. Gölköy ile Türkbükü’ne aynı gün uğrayabiliriz.')]),
 dict(ad='Gümüşlük', de='Gümüşlük’te', e='Gümüşlük’e', etiket=(12, 8, 'start'), hero='yukleme', foto='villa', cevre='Koyunbaba Kadıkalesi Peksimet Dereköy',
  giris='Köy içi, sahil ve sitelerden, Gümüşlük’teki hurdanızı kapınızdan alıyoruz.', baslik='Eski ev, bahçe ve lokanta',
  isler=[('Eski evden', 'Demir pencere, soba, kazan, su borusu. Bakır kapları demirden ayrı tutun.'),
         ('Sahildeki lokantadan', 'Tuzlu havada çürüyen masa ve sandalye iskeleti, tezgâh, dolap.'),
         ('Bahçeden', 'Kuyu pompası, sulama borusu, tel çit, el arabası.')],
  sss=[('Kazıda eski bir metal parça bulursam?', 'Onu hurdaya vermeyin. Gümüşlük, antik Myndos’un üstünde; tarihi eser olabilecek parça müzeye ya da muhtara bildirilir. Biz de almayız.'),
       ('Peksimet ve Dereköy’e geliyor musunuz?', 'Evet, ikisine de geliyoruz. Köy içinde evi bulmak için konum göndermeniz yeter.')]),
 dict(ad='Turgutreis', de='Turgutreis’te', e='Turgutreis’e', etiket=(12, 8, 'start'), hero='tekne', foto='santiye', cevre='Kadıkalesi Akçaalan Karabağ',
  giris='Marina, çarşı ya da site. Turgutreis’te hurdanız nerede ise oradan alıyoruz.', baslik='Çarşıdan marinaya',
  isler=[('Dükkân kapanınca', 'Raf, tezgâh, tabela iskeleti, kepenk, klima. Dükkânı teslim edeceğiniz günü söyleyin, ona yetişelim.'),
         ('Tekneden', 'Zincir, çapa, alüminyum direk, çıkma motor parçası.'),
         ('Site tadilatından', 'Birkaç daire birden yenileniyorsa hurdayı tek noktada toplayın, bir seferde alalım.')],
  sss=[('Akçaalan, Karabağ ve Kadıkalesi’ne geliyor musunuz?', 'Evet, üçüne de geliyoruz.'),
       ('Kepenk ve tabelayı siz mi sökersiniz?', 'Fotoğrafını gönderin. Yüksekliğe ve bağlantısına bakıp sökümü kimin yapacağını baştan konuşuruz.')]),
 dict(ad='Akyarlar', de='Akyarlar’da', e='Akyarlar’a', etiket=(12, 8, 'start'), az=1, hero='villa', foto='hero', cevre='Karaincir Karabağ',
  giris='Akyarlar ve Karaincir’deki yazlık ve sitelerden hurda alıyoruz.', baslik='Rüzgârın ve tuzun bıraktığı',
  isler=[('Balkon ve terastan', 'Paslanan korkuluk, tente iskeleti, güneş enerjisi kazanı ve ayağı.'),
         ('Kapanan yazlıktan', 'Beyaz eşya, demir karyola, şofben, musluk. Kışa girmeden toplatmak isteyenler arasın.'),
         ('Kıyıdaki işletmeden', 'Şezlong iskeleti, sörf askısı, paslanmaz evye, bidon taşıma arabası.')],
  sss=[('Çürümüş demir para eder mi?', 'Paslı demiri de alırız. Eliniz kesilmesin diye dağılan parçayı kendiniz taşımayın.'),
       ('Güneş enerjisi kazanını çatıdan indirir misiniz?', 'Çatının ve kazanın fotoğrafını gönderin, inip inmeyeceğine bakıp söyleyelim. İçindeki suyu önceden boşaltın.')]),
 dict(ad='Ortakent', de='Ortakent’te', e='Ortakent’e', etiket=(-12, 8, 'end'), az=1, hero='hero', foto='santiye', cevre='Yahşi Gürece Bitez',
  giris='Ortakent, Yahşi ve Gürece’de ev, atölye ve şantiyeden hurda alıyoruz.', baslik='Atölye, inşaat ve bahçe',
  isler=[('Atölyeden', 'Profil ucu, sac artığı, alüminyum talaşı, bozuk kaynak makinesi. Talaşı türüne göre ayrı çuvala koyun.'),
         ('Biten inşaattan', 'Demir ucu, iskele borusu, kablo artığı. Betona gömülü demir ayrılmadan tartılmaz.'),
         ('Bahçeden', 'Sulama motoru, vana, boru, eski sera iskeleti.')],
  sss=[('Atölyeden düzenli alım olur mu?', 'Olur. Ne kadar sürede ne biriktiğini söyleyin, uğrama aralığını birlikte belirleyelim.'),
       ('Yahşi sahiline geliyor musunuz?', 'Evet, Yahşi’ye de Gürece’ye de geliyoruz.')]),
 dict(ad='Bitez', de='Bitez’de', e='Bitez’e', etiket=(-4, 27, 'middle'), az=1, hero='yukleme', foto='tarti', cevre='Ortakent Konacık Gümbet',
  giris='Bitez’de apart, ev ve bahçelerden çıkan hurdayı adresinizden alıyoruz.', baslik='Apart yenilemesi ve bahçe',
  isler=[('Apart odalarından', 'Klima, mini buzdolabı, karyola demiri, duş kabini profili. Oda oda çıkıyorsa bitince tek seferde alalım.'),
         ('Elektrik yenilemesinden', 'Kablo, pano, sigorta kutusu, aydınlatma gövdesi. Kabloyu kılıfıyla bırakın.'),
         ('Mandalina bahçesinden', 'Pompa, damlama hattının metal parçaları, demir kapı, çit direği.')],
  sss=[('Klimayı sökülmeden alır mısınız?', 'Klimayı önce klimacı sökmeli, içindeki gaz havaya bırakılmaz. Sökülmüşünü iç ve dış ünitesiyle alırız.'),
       ('Kabloyu soyarsam daha mı iyi?', 'Soyulmuş bakırın kilosu farklıdır ama uğraşınıza değmeyebilir. Bir parçasının fotoğrafını gönderin, söyleyelim.')]),
 dict(ad='Gümbet', de='Gümbet’te', e='Gümbet’e', etiket=(6, 30, 'middle'), az=1, hero='otel', foto='villa', cevre='Bitez Konacık Bodrum',
  giris='Gümbet’te otel, bar ve apartlardan çıkan hurdayı yerinden alıyoruz.', baslik='Otel ve bar yenilenirken',
  isler=[('Bardan', 'Paslanmaz tezgâh, bira soğutucusu, sahne iskeleti, tabure ayağı.'),
         ('Otelin teknik katından', 'Kazan, boyler, pompa, havalandırma kanalı, eski jeneratör. Ölçüsünü ve hangi katta olduğunu yazın.'),
         ('Çamaşırhaneden', 'Sanayi tipi yıkama ve kurutma makinesi, ütü, raf.')],
  sss=[('Misafir varken hurda alınır mı?', 'Yükleme ses çıkarır. Çıkış saatinden sonrasını ya da misafirin az olduğu günü seçelim.'),
       ('Otel adına fatura ya da belge gerekiyor, ne yapalım?', 'Ararken söyleyin. Hangi belgenin gerektiğini alımdan önce netleştirelim.')]),
 dict(ad='Konacık', de='Konacık’ta', e='Konacık’a', etiket=(0, -14, 'middle'), az=1, hero='santiye', foto='tarti', cevre='Bitez Gümbet Bodrum',
  giris='Konacık’ta dükkân, depo ve servislerden hurda alıyoruz.', baslik='Dükkân, depo ve servis',
  isler=[('Tesisatçı ve klimacıdan', 'Bakır boru ucu, çıkma petek, kombi, klima. Temiz bakırı lehimliden ayrı kutuda biriktirin.'),
         ('Depo boşaltırken', 'Çelik raf, dolap, palet arabası, eski makine. Rafı sökülmüş ve bağlanmış bulursak yükleme çabuk biter.'),
         ('Ofisten', 'Metal dolap, kasa, masa ayağı, kablo.')],
  sss=[('Usta olarak her hafta hurdam çıkıyor, nasıl yapalım?', 'Arayın, haftalık miktarı konuşalım. Belli bir gün uğramak ikimiz için de kolay olur.'),
       ('Cadde üstünde yükleme sorun olur mu?', 'Arka giriş ya da otopark varsa söyleyin. Yoksa trafiğin sakin olduğu saatte gelelim.')]),
 dict(ad='Torba', de='Torba’da', e='Torba’ya', etiket=(12, 8, 'start'), hero='otel', foto='yukleme', cevre='Kızılağaç Bodrum',
  giris='Torba ve Kızılağaç’ta otel, site ve evlerden hurda alıyoruz.', baslik='Tatil köyünden küçük eve',
  isler=[('Sezonu kapatan otelden', 'Bozuk oda kliması, mutfak ekipmanı, bahçe mobilyası iskeleti. Depoda bekletmek yerine kapanış haftasında arayın.'),
         ('Siteden', 'Yüzme havuzu pompası, sundurma demiri, eski su deposu.'),
         ('Kızılağaç’taki evden', 'Soba, tel örgü, demir kapı, tarım aleti.')],
  sss=[('Torba’ya az hurda için gelir misiniz?', 'Arayın, miktarı söyleyin. O tarafta başka işimiz varsa aynı güne koyarız.'),
       ('Güvenlikli siteye nasıl giriyorsunuz?', 'Araç plakasını gelmeden veririz, siz güvenliğe bildirirsiniz.')]),
 dict(ad='Güvercinlik', de='Güvercinlik’te', e='Güvercinlik’e', etiket=(12, 8, 'start'), hero='hero', foto='otel', cevre='Torba Pınarlıbelen', genis=1,
  giris='Milas yolu üstünde, Güvercinlik’teki ev ve işletmelerden hurda alıyoruz.', baslik='Yol üstü ve kıyı işletmeleri',
  isler=[('Yol kenarındaki işletmeden', 'Tabela direği, sundurma, tezgâh, soğutucu, kompresör.'),
         ('Kıyıdaki otelden', 'İskele demiri, şezlong, kazan dairesinden çıkan boru ve pompa.'),
         ('Evden', 'Beyaz eşya, petek, doğrama, bahçe demiri.')],
  sss=[('Güvercinlik Bodrum’a uzak, yine de geliyor musunuz?', 'Geliyoruz. Yol uzun olduğu için miktarı baştan konuşmak iki tarafın da işini kolaylaştırır.'),
       ('Kamyonet yol kenarında durabilir mi?', 'Ana yolda yükleme yapmayız. Aracın içeri girebileceği bir yer gösterin.')]),
 dict(ad='Yalıçiftlik', de='Yalıçiftlik’te', e='Yalıçiftlik’e', etiket=(12, 8, 'start'), hero='santiye', foto='otel', cevre='Kızılağaç Çiftlik', genis=1,
  giris='Yalıçiftlik’te tatil köyü, şantiye ve köy evlerinden hurda alıyoruz.', baslik='Büyük tesis, uzak koy',
  isler=[('Tatil köyünden', 'Klima santrali, mutfak hattı, boyler, çamaşırhane makinesi. Teknik müdür listeyi gönderirse doğru araçla geliriz.'),
         ('Şantiyeden', 'İnşaat demiri, kalıp sacı, profil, kablo makarası.'),
         ('Köy evinden', 'Su deposu, soba, zeytinlikten çıkan boru ve pompa.')],
  sss=[('Bir seferde çok hurda çıkacak, yetişir mi?', 'Fotoğraf ve yaklaşık miktar gönderin. Kaç sefer gerektiğini gelmeden söyleyelim.'),
       ('Telefon çekmeyen yerdeyim, nasıl buluşuruz?', 'WhatsApp’tan konumu önceden gönderin, buluşma saatini sabitleyelim.')]),
 dict(ad='Mumcular', de='Mumcular’da', e='Mumcular’a', etiket=(-24, -14, 'middle'), hero='kasalar', foto='santiye', cevre='Pınarlıbelen Çiftlik', genis=1,
  giris='Mumcular ve çevre köylerde tarla, ahır ve evden çıkan hurdayı alıyoruz.', baslik='Tarladan ve ahırdan',
  isler=[('Tarım aletinden', 'Pulluk, tırmık, römork şasisi, su tankeri. Hidrolik yağı varsa boşaltıp bidona alın.'),
         ('Ahır ve depodan', 'Süt güğümü, yemlik, çatı sacı, demir direk. Alüminyum güğümü demirden ayırın.'),
         ('Sulama hattından', 'Dalgıç pompa, galvaniz boru, vana, elektrik panosu.')],
  sss=[('Köylere de geliyor musunuz?', 'Evet. Köyün adını ve yolun kamyonete uygun olup olmadığını söyleyin.'),
       ('Komşularla birlikte versek olur mu?', 'Çok iyi olur. Herkesin hurdasını ayrı tartar, parasını ayrı hesaplarız.')]),
]

WA = 'https://wa.me/905451573551?text='
dosya = lambda b: b['ad'].lower().translate(str.maketrans('ıüöşçğ', 'iuoscg')) + '-hurdaci.html'

def al(p):
    m = re.search(p, X, re.S)
    assert m, p
    return m.group(0)

land = al(r'<path class="land" d="[^"]+"/>')
ust = al(r'<svg class="ikonlar".*?</svg>\n')
surum = al(r'\?v=\d+')
adim = al(r'<section class="steps on-slate".*?</section>')
mesaj = al(r'<section class="sec" id="mesaj">.*?</section>')
alt = al(r'<footer class="end on-slate">.*?</footer>') + '\n' + al(r'<div class="mbar">.*?</div>')
RESIM = {n: a for n, a in re.findall(r'<img src="img/([\w-]+)\.webp" alt="([^"]*)"', X)}
GENEL = quote('Merhaba, elimde hurda var. Fotoğrafını gönderiyorum.', safe='')

def harita(b):
    adlar = [b['ad'], *b['cevre'].split()]
    x0, y0 = xy(b['ad'])
    en = 560 if b.get('genis') else 300
    boy = en * .68
    ort = lambda i, m: (m + sum(xy(a)[i] for a in adlar) / len(adlar)) / 2
    vx, vy = ort(0, x0) - en / 2, min(ort(1, y0) - boy / 2, 752 - boy)
    k = en / 300
    g, dolu = '', [(xy(a)[0] - 4 * k, xy(a)[1] - 4 * k, xy(a)[0] + 4 * k, xy(a)[1] + 4 * k) for a in adlar]
    for i, a in enumerate(adlar):
        x, y = xy(a)
        if not (vx + 10 * k < x < vx + en - 10 * k and vy + 10 * k < y < vy + boy - 18 * k): continue
        punto = (17 if not i else 12) * k          # dar ekrandaki yazı boyu, en geniş hal
        gen, yuk = len(a) * punto * .62, punto * .8
        # yazı için sağ, sol, üst, alt denenir; başka yazıya ya da noktaya değmeyen ilk yer alınır
        for hiza, tx, ty in (('start', x + 9 * k, y + yuk * .45), ('end', x - 9 * k, y + yuk * .45), ('middle', x, y - 9 * k), ('middle', x, y + 9 * k + yuk)):
            sol = tx - {'start': 0, 'end': gen, 'middle': gen / 2}[hiza]
            kutu = (sol, ty - yuk, sol + gen, ty)
            if vx < sol and sol + gen < vx + en and vy < ty - yuk and ty < vy + boy and not any(kutu[0] < d[2] and d[0] < kutu[2] and kutu[1] < d[3] and d[1] < kutu[3] for j, d in enumerate(dolu) if j != i): break
        else: raise SystemExit(f'{b["ad"]} haritasında {a} yazısına yer yok')
        dolu.append(kutu)
        g += (f'<circle class="pt" cx="{x:.0f}" cy="{y:.0f}" r="{(3 if i else 5) * k:.1f}"/>'
              f'<text{"" if i else ' class="big"'} x="{tx:.0f}" y="{ty:.0f}" text-anchor="{hiza}">{a}</text>')
    return f'<div class="map map-b{" genis" if b.get("genis") else ""}"><svg viewBox="{vx:.0f} {vy:.0f} {en} {boy:.0f}" role="img" aria-label="{b["ad"]} ve çevresinin haritası">{land}{g}</svg></div>'

def yakin(b):
    x, y = xy(b['ad'])
    return sorted((d for d in B if d is not b), key=lambda d: (xy(d['ad'])[0] - x) ** 2 + (xy(d['ad'])[1] - y) ** 2)[:6]

def sayfa(b):
    ad, url = b['ad'], ADRES + dosya(b)
    wa = WA + quote(f'Merhaba, {b["de"]} hurda var. Fotoğrafını gönderiyorum.', safe='')
    yerel = lambda s: s.replace(WA + GENEL, wa)
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'Service', 'name': f'{ad} hurda alımı', 'serviceType': 'Hurda alımı', 'url': url,
        'areaServed': {'@type': 'Place', 'name': f'{ad}, Bodrum, Muğla'},
        'provider': {'@type': 'LocalBusiness', 'name': 'Bodrum Hurdacı Atmaca', 'telephone': '+905451573551', 'url': ADRES}}, ensure_ascii=False)
    form = mesaj.replace(f'<option>{ad}</option>', f'<option selected>{ad}</option>')
    assert form != mesaj, ad
    isler = ''.join(f'<div class="is"><h3>{h}</h3><p>{p}</p></div>' for h, p in b['isler'])
    sss = ''.join(f'<details{" open" if not i else ""}><summary>{s}</summary><p>{c}</p></details>' for i, (s, c) in enumerate(b['sss']))
    img = lambda n, ek: f'<img src="img/{n}.webp" alt="{RESIM[n]}" width="1280" height="720" {ek}>'
    foto = img(b['hero'], 'fetchpriority="high"')
    if b['hero'] == 'hero': foto = f'<picture><source media="(max-width: 860px)" srcset="img/hero-m.webp">{foto}</picture>'
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{ad} Hurdacı | Bodrum Hurdacı Atmaca | 0545 157 35 51</title>
<meta name="description" content="{ad} hurdacı: {b['giris']} Bakır, kablo, alüminyum, demir. 0545 157 35 51">
{ROBOTS}<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1d3142">
<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{ad} hurdacı: Atmaca">
<meta property="og:description" content="{b['giris']}">
<meta property="og:image" content="{ADRES}img/og.jpg">
<meta property="og:url" content="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/img/favicon-192.png" type="image/png" sizes="192x192">
<link rel="icon" href="img/favicon.svg{surum}" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="fonts/Archivo-latin.woff2" crossorigin>
<link rel="stylesheet" href="style.css{surum}">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{ust}<a class="skip" href="#cikan">İçeriğe geç</a>
<header class="top">
  <div class="wrap">
    <a class="mark" href="index.html" aria-label="Bodrum Hurdacı Atmaca, ana sayfa"><svg aria-hidden="true"><use href="#i-atmaca"/></svg><span><b>Atmaca</b><span>Bodrum hurdacı</span></span></a>
    <nav aria-label="Ana menü"><a href="index.html#nereden">Ne alıyoruz</a><a href="index.html#metaller">Metaller</a><a href="#mesaj">Mesaj hazırla</a><a href="index.html#yer">Bölgeler</a></nav>
    <a class="btn btn-tel" href="tel:+905451573551"><svg class="i" aria-hidden="true"><use href="#i-tel"/></svg>0545 157 35 51</a>
  </div>
</header>

<main>
<section class="hero on-slate">
  <div class="hero-t">
    <h1>{ad} hurdacı</h1>
    <p class="lead">{b['giris']}</p>
    <div class="acts"><a class="btn btn-tel" href="tel:+905451573551"><svg class="i" aria-hidden="true"><use href="#i-tel"/></svg>0545 157 35 51</a><a class="btn btn-wa" href="{wa}" rel="noopener"><svg class="i" aria-hidden="true"><use href="#i-wa"/></svg>Ara ve fotoğraf gönder</a></div>
  </div>
  <div class="hero-p">{foto}</div>
</section>
{adim}

<section class="sec" id="cikan">
  <div class="wrap bolge">
    <div class="fr">{img(b['foto'], 'loading="lazy"')}</div>
    <div><h2>{b['baslik']}</h2>{isler}</div>
  </div>
</section>

{yerel(form)}

<section class="sec faq-sec">
  <div class="wrap faq"><h2>{b['de']} hurda verirken</h2><div>{sss}</div></div>
</section>

<section class="sec map-sec">
  <div class="wrap map-g">
    <div>
      <h2>{ad} ve çevresi</h2>
      <p class="lead">Yakındaki diğer bölgelere de bakın ya da <a href="index.html#yer">bütün Bodrum’u görün</a>.</p>
      <ul class="places">{''.join(f'<li><a href="{dosya(d)}">{d["ad"]} hurdacı</a></li>' for d in yakin(b))}</ul>
    </div>
    {harita(b)}
  </div>
</section>
</main>

{yerel(alt)}
<script src="site.js{surum}"></script>
</body>
</html>
'''

# index.html: bölge listesi, harita ve form seçenekleri
liste = ''.join(f'<li data-y="{b["ad"]}"><a href="{dosya(b)}">{b["ad"]}</a></li>' for b in B)
g = ''
for b in B:
    x, y = xy(b['ad']); dx, dy, hiza = b['etiket']
    isaret = (f'<rect x="{x - 24:.0f}" y="{y - 24:.0f}" width="48" height="48" rx="4" fill="var(--slate)"/><use href="#i-atmaca" x="{x - 19:.0f}" y="{y - 14:.0f}" width="38" height="27.600"/>'
              if b['ad'] == 'Yalıkavak' else f'<circle class="pt" cx="{x:.0f}" cy="{y:.0f}" r="7"/>')
    g += (f'<a class="y{" az" if b.get("az") else ""}" data-y="{b["ad"]}" href="{dosya(b)}" tabindex="-1">{isaret}'
          f'<text x="{x + dx:.0f}" y="{y + dy:.0f}" text-anchor="{hiza}">{b["ad"]}</text></a>')
x, y = xy('Bodrum')
g += f'<g class="y"><circle class="pt" cx="{x:.0f}" cy="{y:.0f}" r="9"/><text class="big" x="{x + 15:.0f}" y="{y + 9:.0f}">Bodrum</text></g>'
sec = '<option value="">Seçin</option><option>Bodrum merkez</option>' + ''.join(f'<option>{b["ad"]}</option>' for b in B) + '<option value="-">Başka bir yer</option>'
def koy(p, yeni):
    global X
    X, n = re.subn(p, lambda m: m.group(1) + yeni + m.group(2), X, count=1, flags=re.S)
    assert n == 1, p
koy(r'(<ul class="places">).*?(</ul>)', liste)
koy(r'(<g class="yerler">).*?(</g></svg>)', g)
koy(r'(<select id="nerede"[^>]*>).*?(</select>)', sec)
koy(r'("areaServed":)\[.*?\]()', json.dumps(['Bodrum', *(b['ad'] for b in B)], ensure_ascii=False))
(KOK / 'index.html').write_text(X)
mesaj = al(r'<section class="sec" id="mesaj">.*?</section>')
# Demo sürerken index'teki noindex satırı bölge sayfalarına da geçer; index'ten silinince hepsinden kalkar
ROBOTS = (re.search(r'<meta name="robots"[^>]*>\n', X) or [''])[0]

for b in B:
    (KOK / dosya(b)).write_text(sayfa(b))
(KOK / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'<url><loc>{ADRES}{d}</loc></url>\n' for d in ['', *map(dosya, B)]) + '</urlset>\n')
print(len(B), 'sayfa:', *map(dosya, B))
