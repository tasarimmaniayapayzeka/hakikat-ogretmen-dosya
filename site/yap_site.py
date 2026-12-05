# -*- coding: utf-8 -*-
"""hakikatleogren.com tasarım yönleri: 5 yön x 15 sayfa.
İçerik tek yerde (VERI), görünüş tema-X.css + ana sayfa parçası kaynak/ana-X.html.
Çalıştırma: python yap_site.py
"""
import os, re, html
KOK = os.path.dirname(os.path.abspath(__file__))
KAYNAK = os.path.join(KOK, 'kaynak')

YONLER = {
    'a': {'ad': 'Lacivert Sahne', 'cta': 'btn-altin'},
    'b': {'ad': 'Gün Işığı', 'cta': 'btn-lac'},
    'c': {'ad': 'Sınıf Kartları', 'cta': 'btn-altin'},
    'd': {'ad': 'Kolej', 'cta': 'btn-altin'},
    'e': {'ad': 'Butik Akademi', 'cta': 'btn-altin'},
}

# ---------- içerik (mevcut site, paket görselleri, MEB takvimi ve Aralık planlarından) ----------
PROGRAM = '21 Eylül 2026 - 5 Haziran 2027'
SINIFLAR = [
    {'no': 1, 'dersler': [], 'gunler': [], 'not': 'Program hazırlanıyor. Ön kayıt bırakın, açıldığında ilk siz haberdar olun.'},
    {'no': 2, 'dersler': ['Türkçe', 'Matematik', 'İngilizce'], 'gunler': [('Pazartesi', '18.50 - 19.30'), ('Çarşamba', '18.30 - 20.00'), ('Cumartesi', '10.00 - 11.30')]},
    {'no': 3, 'dersler': ['Türkçe', 'Matematik', 'İngilizce', 'Fen Bilimleri'], 'gunler': [('Pazartesi', '18.50 - 19.30'), ('Salı', '18.30 - 20.00'), ('Cuma', '18.30 - 20.00')]},
    {'no': 4, 'dersler': ['Türkçe', 'Matematik', 'Fen Bilimleri', 'Sosyal Bilgiler', 'İngilizce'], 'gunler': [('Pazartesi', '18.30 - 20.00'), ('Salı', '20.00 - 20.40'), ('Perşembe', '18.30 - 20.00')]},
    {'no': 5, 'dersler': ['Türkçe', 'Matematik'], 'gunler': [('Cumartesi', '17.00 - 18.30'), ('Pazar', '17.00 - 18.30')]},
]
KAMPLAR = [
    {'ad': 'Yarıyıl kampı', 'tarih': '25 Ocak - 5 Şubat 2027', 'gorsel': 'kis-pencere.jpg', 'alt': 'Kar yağarken masasında ders çalışan çocuk', 'ozet': 'Birinci dönemin konuları tekrar edilir, ikinci döneme hazır başlanır.'},
    {'ad': 'Ara tatil kampı', 'tarih': '8 - 12 Mart 2027', 'gorsel': 'defter-el.jpg', 'alt': 'Kareli deftere işlem yazan çocuk eli', 'ozet': 'Bir haftalık kısa ve yoğun tekrar.'},
    {'ad': 'Yaz kampı', 'tarih': 'Haziran - Temmuz 2027', 'gorsel': 'kiz-gunisigi.jpg', 'alt': 'Gün ışığında dizüstü bilgisayarla ders izleyen kız', 'ozet': 'Yeni yıla, bir üst sınıfa hazırlık.'},
]
KAYNAKLAR = [
    (5, 'Matematik', 'Genel tekrar', '50 soru'),
    (4, 'Matematik', 'Onluğa ve yüzlüğe yuvarlama', 'PDF'),
    (2, 'Matematik', 'Genel tekrar', '50 soru'),
    (4, 'Sosyal Bilgiler', 'Ünite tekrarı', 'PDF'),
    (2, 'Türkçe', 'Genel tekrar', 'PDF'),
    (3, 'Matematik', 'Kesirler', 'PDF'),
]
REHBER = [
    ('Dönem', 'Yarıyıl tatilinde ilkokul öğrencisi günde ne kadar çalışmalı?', 'kis-pencere.jpg'),
    ('Dönem', 'Karne günü çocuğunuza nasıl yaklaşırsınız?', 'anne-kiz.jpg'),
    ('Ders', 'Kesirler evde nasıl çalışılır?', 'defter-el.jpg'),
    ('Ders', '4. sınıf 2. dönem matematik konuları', 'kiz-laptop.jpg'),
    ('Okul', 'Çocuğumun şubesini nereden öğrenirim?', 'okul-yolu.jpg'),
    ('Okul', 'Okul değiştirmek isteyen veli için 5 adım', 'kitap-okuyan.jpg'),
    ('Okul', 'E-kayıtta belge teslimi', 'cocuk-oyun.jpg'),
    ('Hazırlık', "BİLSEM'e 5 adım", 'renkli-noktalar.jpg'),
]
SSS = [
    ('Dersler', [
        ('Dersler online mı?', 'Evet. Bütün dersler Zoom üzerinden canlı yapılır.'),
        ('Dersler nasıl işleniyor?', 'Konu anlatılır, ardından soru çözülür. Tekrar çalışmaları, PDF ödevler ve düzenli ölçme-değerlendirme ile öğrenme kalıcı hâle getirilir.'),
        ('Ders kaçarsa ne olur?', 'Bütün derslerin kayıtları izlenebilir.'),
    ]),
    ('Tanışma dersi', [
        ('Tanışma dersi ücretli mi?', 'Hayır, ücretsizdir. Çocuğunuz dersi bir kez deneyimler, sonra karar verirsiniz.'),
        ('Nasıl başvururum?', 'Tanışma dersi sayfasındaki kısa formu doldurmanız yeterli. Onay ve Zoom bağlantısı WhatsApp\'tan gelir.'),
    ]),
    ('Kamplar', [
        ('Hangi sınıfın kampına katılmalıyım?', 'Öğrenciniz şu an hangi sınıfa gidiyorsa o sınıfın kampına katılmalısınız.'),
    ]),
    ('Kayıt ve ödeme', [
        ('Kayıt nasıl yapılır?', 'Sınıf sayfasından online kayıt olabilir ya da WhatsApp\'tan yazabilirsiniz.'),
        ('Taksit yapılıyor mu?', 'Evet, kartla taksitli ödeme yapılabilir.'),
    ]),
    ('Teknik', [
        ('Derse katılmak için ne gerekir?', 'Bilgisayar ya da tablet, internet bağlantısı ve Zoom uygulaması yeterlidir.'),
    ]),
]
ILETISIM = {'tel': '0551 354 12 05', 'eposta': 'info@onlinedersevim.com', 'adres': 'Ataköy 7-8-9-10. Kısım Mah. Palmiye Sk. Mimarsinan L-3/B No:2 Bakırköy, İstanbul', 'saat': 'Hafta içi 09.00 - 19.00 · Cumartesi 10.00 - 17.00'}

MENU = [('siniflar.html', 'Sınıflar'), ('kamplar.html', 'Kamplar'), ('hakikat-ogretmen.html', 'Hakikat Öğretmen'), ('kaynaklar.html', 'Kaynaklar'), ('veli-rehberi.html', 'Veli Rehberi'), ('kayit-iletisim.html', 'İletişim')]
WA = '<img src="https://cdn.simpleicons.org/whatsapp/ffffff" alt="" width="28" height="28">'
LOGO = "<b>hakikat<i>'</i>le</b><b>öğren</b><span class=\"kalem\"></span>"

def e(t): return html.escape(t, quote=True)

def bas(y, baslik, aciklama, ek_stil=''):
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<title>{e(baslik)} · Yön {y.upper()} · hakikatleogren.com</title>
<meta name="description" content="{e(aciklama)}">
<link rel="icon" href="../../img/hakikat-logo-ig.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&family=Lexend:wght@300;400;500;600&display=swap">
<link rel="stylesheet" href="../site.css?v=4">
<link rel="stylesheet" href="../bilesen.css?v=6">
<link rel="stylesheet" href="../tema-{y}.css?v=3">
{ek_stil}
</head>
<body>
<div class="ornek-serit">Tasarım yönü {y.upper()} · {YONLER[y]['ad']} · örnek site · <a href="../index.html">Yönleri karşılaştır</a></div>
'''

def ust(y, aktif=''):
    cta = YONLER[y]['cta']
    util = ''
    if y == 'd':
        util = f'<div class="util"><div class="w"><span>{ILETISIM["tel"]}</span><a href="#">WhatsApp</a><span class="gizle">{ILETISIM["eposta"]}</span><span class="sp"></span><a href="#">Instagram</a><a href="#">YouTube</a><a href="#">TikTok</a></div></div>'
    linkler = []
    for href, ad in MENU:
        cur = ' aria-current="page"' if href == aktif else ''
        if y == 'd' and href == 'siniflar.html':
            mega = ''.join(f'<a class="s{s["no"]}" href="sinif-{s["no"]}.html"><b>{s["no"]}</b><span>{s["no"]}. sınıf</span></a>' for s in SINIFLAR)
            linkler.append(f'<span class="ac"><a href="{href}"{cur}>{ad}</a><span class="mega"><span class="mega-ic">{mega}</span></span></span>')
        else:
            linkler.append(f'<a href="{href}"{cur}>{ad}</a>')
    mp = ''.join(f'<a href="{h}">{a}</a>' for h, a in [('index.html', 'Ana sayfa')] + MENU + [('tanisma-dersi.html', 'Tanışma dersi'), ('veli-yorumlari.html', 'Veli yorumları'), ('sss.html', 'Sık sorulanlar')])
    return f'''{util}<header class="ust"><div class="w">
  <a class="logo" href="index.html" aria-label="hakikat'le öğren ana sayfa">{LOGO}</a>
  <nav aria-label="Ana menü">{''.join(linkler)}</nav>
  <span class="sp"></span>
  <a class="btn {cta}" href="tanisma-dersi.html">Tanışma dersine başvur</a>
  <button class="menu-dug" aria-label="Menüyü aç" aria-expanded="false">≡</button>
</div></header>
<div class="mpanel"><nav aria-label="Mobil menü"><button class="kapat" aria-label="Menüyü kapat">×</button>{mp}<a class="btn btn-altin" href="tanisma-dersi.html">Tanışma dersine başvur</a></nav></div>
'''

def alt(y):
    cta = YONLER[y]['cta']
    sin = ''.join(f'<li><a href="sinif-{s["no"]}.html">{s["no"]}. sınıf</a></li>' for s in SINIFLAR)
    yasal = '<p class="yasal"><a href="#">KVKK aydınlatma metni</a><a href="#">Çerez politikası</a><a href="#">Mesafeli satış sözleşmesi</a><a href="#">İade şartları</a></p>'
    return f'''<footer class="alt"><div class="w">
  <div><a class="logo{' acik' if y in 'ade' else ''}" href="index.html">{LOGO}</a><p style="margin-top:16px;max-width:30ch">1-5. sınıf canlı online dersler. Hakikat Öğretmen.</p></div>
  <div><p class="alt-bas">Sınıflar</p><ul>{sin}</ul></div>
  <div><p class="alt-bas">Site</p><ul><li><a href="kamplar.html">Kamplar</a></li><li><a href="tanisma-dersi.html">Tanışma dersi</a></li><li><a href="veli-yorumlari.html">Veli yorumları</a></li><li><a href="kaynaklar.html">Ücretsiz kaynaklar</a></li><li><a href="veli-rehberi.html">Veli rehberi</a></li><li><a href="sss.html">Sık sorulanlar</a></li></ul></div>
  <div><p class="alt-bas">İletişim</p><ul><li>{ILETISIM["tel"]}</li><li><a href="#">WhatsApp</a></li><li><a href="#">Instagram</a></li><li><a href="#">YouTube</a></li><li><a href="kayit-iletisim.html">Kayıt ve iletişim</a></li></ul></div>
  {yasal if y == 'd' else ''}
  <p class="not">Örnek tasarımdır. Öğretmen fotoğrafları kendi videolarından, çocuk ve veli fotoğrafları temsilî görsellerden alındı. Logo seçimi bekliyor (Öneri 4). Fiyat ve ders saatleri bugünkü siteden ve paket görsellerinden alındı, kurulumda teyit edilir.</p>
</div></footer>
<div class="alt-cta"><a class="wa-k" href="#" aria-label="WhatsApp'tan yazın">{WA}</a><a class="btn {cta}" href="tanisma-dersi.html">Tanışma dersine başvur</a></div>
<a class="wa-yuzen" href="#" aria-label="WhatsApp'tan yazın">{WA}</a>
<script src="../site.js?v=1"></script>
</body>
</html>
'''

def sb(baslik, giris, iz, gorsel=None, alt_metin='', dugmeler=''):
    g = f'<div class="gorsel"><img src="../g/{gorsel}" alt="{e(alt_metin)}" width="1200" height="900"></div>' if gorsel else ''
    return f'''<section class="sb"><div class="w sb-in{'' if gorsel else ' tek'}">
  <div><nav class="iz" aria-label="Konum"><a href="index.html">Ana sayfa</a> / {iz}</nav><h1>{baslik}</h1><p class="giris-p">{giris}</p>{dugmeler}</div>{g}
</div></section>
'''

def cagri(y, baslik='Önce bir dersi görün, sonra karar verin.', alt_='Ücretsiz tanışma dersi için yerinizi ayırın.'):
    return f'<section class="bl ince"><div class="w"><div class="cagri"><div><h2>{baslik}</h2><p>{alt_}</p></div><a class="btn btn-altin" href="tanisma-dersi.html">Tanışma dersine başvur</a></div></div></section>'

def seg5(isim, secili=4):
    return '<div class="seg5">' + ''.join(f'<input type="radio" name="{isim}" id="{isim}{n}" class="s{n}"{" checked" if n == secili else ""}><label for="{isim}{n}" class="s{n}">{n}</label>' for n in range(1, 6)) + '</div>'

def form_tanisma(isim='t', baslik='Ücretsiz tanışma dersi', secili=4):
    return f'''<form class="form-k" data-ornek novalidate>
  <h2>{baslik}</h2>
  <p style="margin:0;color:var(--soluk)">Onay ve Zoom bağlantısı WhatsApp'tan gelir.</p>
  <span class="lb">Çocuğunuz kaçıncı sınıfta?</span>{seg5(isim, secili)}
  <label for="{isim}ad">Adınız</label><input id="{isim}ad" type="text" autocomplete="off" placeholder="Veli adı soyadı">
  <label for="{isim}tel">Telefon</label><input id="{isim}tel" type="tel" autocomplete="off" placeholder="05xx xxx xx xx">
  <span class="lb">Size uygun zaman</span><div class="seg2"><input type="radio" name="{isim}z" id="{isim}z1" checked><label for="{isim}z1">Hafta içi</label><input type="radio" name="{isim}z" id="{isim}z2"><label for="{isim}z2">Hafta sonu</label></div>
  <label class="izin"><input type="checkbox"><span>Ders bilgisi için WhatsApp'tan yazılmasına izin veriyorum. Aydınlatma metnini okudum.</span></label>
  <button class="btn btn-altin" type="submit">Başvur</button>
  <p class="form-ok" hidden>Bu bir örnek formdur, bilgi gönderilmez.</p>
</form>'''

def sinif_karti(s):
    alt_ = ' · '.join(s['dersler']) if s['dersler'] else 'Program hazırlanıyor'
    gun = ', '.join(g for g, _ in s['gunler']) if s['gunler'] else 'Ön kayıt açık'
    return f'<a class="sk s{s["no"]}" href="sinif-{s["no"]}.html"><span class="no">{s["no"]}</span><b>{s["no"]}. sınıf</b><small>{alt_}<br>{gun}</small><span class="git">Programı gör →</span></a>'

# ---------- iç sayfalar ----------
def p_siniflar(y):
    return sb('Sınıflar', '1-5. sınıf için yıllık canlı online programlar. Her sınıfın kendi grubu, kendi ders günleri var.', 'Sınıflar') + f'''
<section class="bl"><div class="w"><div class="izgara i5">{''.join(sinif_karti(s) for s in SINIFLAR)}</div></div></section>
<section class="bl koyu-b"><div class="w">
  <div class="bl-bas"><h2>Her sınıfta neler var</h2><p>Program boyunca konular yalnızca anlatılmaz; soru çözümü, tekrar, PDF ödev ve düzenli değerlendirmeyle pekiştirilir.</p></div>
  <div class="izgara i4">
    <div class="kart"><h3>Canlı Zoom dersleri</h3><p>Haftada 2-3 gün, akşam ya da hafta sonu.</p></div>
    <div class="kart"><h3>Haftalık PDF ders notları</h3><p>Her derse soru seti ve ödev.</p></div>
    <div class="kart"><h3>Düzenli değerlendirme</h3><p>Ölçme-değerlendirme ile ilerleme takip edilir.</p></div>
    <div class="kart"><h3>Kayıttan izleme</h3><p>Kaçırılan dersin kaydı izlenir.</p></div>
  </div>
</div></section>
''' + cagri(y)

def p_sinif(y, s):
    n = s['no']
    if not s['dersler']:
        return sb(f'{n}. Sınıf', s['not'], f'<a href="siniflar.html">Sınıflar</a> / {n}. sınıf') + f'''
<section class="bl"><div class="w ikili-b"><div class="metin"><h2 style="font-size:2rem">Ön kayıt</h2><p>1. sınıf programının ders günleri ve içeriği hazırlanıyor. Bilgilerinizi bırakın, program açıldığında size ilk biz haber verelim.</p></div>{form_tanisma('o', '1. sınıf ön kayıt', 1)}</div></section>'''
    satir = ''.join(f'<tr><td>{g}</td><td>{saat}</td></tr>' for g, saat in s['gunler'])
    dersler = ''.join(f'<span class="etk">{d}</span>' for d in s['dersler'])
    return f'''<section class="sb renkli s{n}"><div class="w sb-in tek"><div><nav class="iz" aria-label="Konum"><a href="index.html">Ana sayfa</a> / <a href="siniflar.html">Sınıflar</a> / {n}. sınıf</nav><h1>{n}. Sınıf Yıllık Program</h1><p class="giris-p">Hakikat Öğretmen ile {n}. sınıfın temellerini sağlam atmak, düzenli çalışma alışkanlığı kazanmak için yıl boyu canlı program.</p></div></div></section>
<section class="bl"><div class="w sinif-duzen">
  <div style="display:grid;grid-template-columns:minmax(0,1fr);gap:40px">
    <div class="olgu"><div><b>{PROGRAM.split(' - ')[0]}</b><span>başlangıç</span></div><div><b>{PROGRAM.split(' - ')[1]}</b><span>bitiş</span></div><div><b>32 hafta</b><span>yıllık program</span></div><div><b>Zoom</b><span>canlı ders</span></div></div>
    <div><h2 style="font-size:1.6rem;margin-bottom:14px">Dersler</h2>{dersler}</div>
    <div><h2 style="font-size:1.6rem;margin-bottom:14px">Ders gün ve saatleri</h2><div class="tablo"><table><thead><tr><th>Gün</th><th>Saat</th></tr></thead><tbody>{satir}</tbody></table></div></div>
    <div><h2 style="font-size:1.6rem;margin-bottom:14px">Bir hafta nasıl geçer</h2><ol class="adim-l"><li><div><h3>Canlı ders</h3><p>Konu anlatılır, birlikte soru çözülür.</p></div></li><li><div><h3>PDF ödev</h3><p>Dersten sonra soru seti gelir.</p></div></li><li><div><h3>Kayıttan tekrar</h3><p>Kaçırılan ya da tekrar edilmek istenen ders izlenir.</p></div></li></ol></div>
    <div class="vid"><img src="../g/ogretmen-3.jpg" alt="Hakikat Öğretmen bir videoda ders anlatıyor" width="1006" height="822" loading="lazy"><span><i></i>Bir dersten 60 saniye</span></div>
    <div class="sss"><h2 style="font-size:1.6rem;margin-bottom:6px">Sık sorulanlar</h2><details open><summary>Ders kaçarsa ne olur?</summary><p>Bütün derslerin kayıtları izlenebilir.</p></details><details><summary>Derse katılmak için ne gerekir?</summary><p>Bilgisayar ya da tablet, internet bağlantısı ve Zoom uygulaması yeterlidir.</p></details><details><summary>Önce deneyebilir miyiz?</summary><p>Evet. Ücretsiz tanışma dersine başvurabilirsiniz.</p></details></div>
  </div>
  <aside class="kayit-k"><small>{n}. sınıf yıllık sınırsız ders grubu</small><span class="fiyat">17.900 TL</span><small>1.491,67 TL'den başlayan taksitlerle</small><a class="btn btn-altin" href="kayit-iletisim.html">Kayıt ol</a><a class="btn btn-cizgi" href="tanisma-dersi.html">Önce tanışma dersi</a><small>Fiyat bugünkü siteden alındı.</small></aside>
</div></section>
''' + cagri(y)

def p_kamplar(y):
    bloklar = ''.join(f'''<article class="kamp-b"><img src="../g/{k['gorsel']}" alt="{e(k['alt'])}" width="1200" height="900" loading="lazy"><div class="ic"><span class="tarih">{k['tarih']}</span><h2>{k['ad']}</h2><p style="color:var(--yazi-2)">{k['ozet']}</p><ul><li>1-5. sınıf, her sınıfa ayrı grup</li><li>Canlı ders, soru çözümü ve PDF tekrar seti</li><li>Kaçırılan ders kayıttan izlenir</li></ul><a class="btn btn-altin" href="tanisma-dersi.html">Ön kayıt bırak</a></div></article>''' for k in KAMPLAR)
    return sb('Kamplar', 'Okul takvimine göre kısa, yoğun tekrar kampları. Tatilde konular unutulmasın.', 'Kamplar') + f'''
<section class="bl"><div class="w" style="display:grid;gap:28px">{bloklar}<p class="not-k">Tarihler MEB 2026-2027 çalışma takvimine göredir. Kamp programı ve saatleri kamp öncesinde duyurulur.</p></div></section>''' + cagri(y, 'Kamp kayıtları açılınca ilk siz duyun.', 'Ön kayıt bırakın, duyuru WhatsApp\'tan gelsin.')

def p_ogretmen(y):
    return sb('Hakikat Öğretmen', 'Meslekte 18. yılında bir öğretmen. 1-5. sınıf öğrencilerine Matematik ve Türkçe başta olmak üzere canlı ders veriyor.', 'Hakikat Öğretmen', 'ogretmen-1.jpg', 'Hakikat Öğretmen çalışma odasında') + f'''
<section class="bl"><div class="w ikili-b">
  <div class="metin"><h2 style="font-size:2rem;margin-bottom:14px">Ders anlatma yöntemi</h2><p>Hakikat Öğretmen'in derslerinde konular yalnızca anlatılmaz. Soru çözümleri, tekrar çalışmaları, PDF ödevlendirmeler ve düzenli ölçme-değerlendirmeyle öğrenme kalıcı hâle getirilir.</p><ul><li>Konuyu somut örnekle kurar</li><li>Yeni nesil sorularla pekiştirir</li><li>Velisini düzenli bilgilendirir</li></ul><p class="not-k">Hikâye ve yöntem metni Hakikat Öğretmen'le birlikte yazılacak.</p></div>
  <div class="vid"><img src="../g/ogretmen-3.jpg" alt="Hakikat Öğretmen velilere sesleniyor" width="1006" height="822" loading="lazy"><span><i></i>Hakikat Öğretmen'den 1 dakika</span></div>
</div></section>
<section class="bl koyu-b"><div class="w">
  <div class="olgu"><div><b>18 yıl</b><span>öğretmenlik</span></div><div><b>31,6 B</b><span>Instagram takipçisi</span></div><div><b>1-5. sınıf</b><span>canlı online ders</span></div><div><b>Soru Atölyesi</b><span>ücretsiz PDF</span></div></div>
  <div class="bl-bas" style="margin:44px 0 0"><h2>"İnanırsan başarırsın."</h2><p>Hakikat Öğretmen'in bütün kanallarındaki sözü.</p></div>
</div></section>''' + cagri(y)

def p_tanisma(y):
    return sb('Ücretsiz tanışma dersi', 'Çocuğunuz dersi bir kez deneyimlesin, siz de yanında izleyin. Sonra karar sizin.', 'Tanışma dersi') + f'''
<section class="bl"><div class="w ikili-b" style="align-items:start">
  <div style="display:grid;gap:30px"><div><h2 style="font-size:1.8rem;margin-bottom:14px">Üç adımda tanışma dersi</h2><ol class="adim-l"><li><div><h3>Başvurun</h3><p>Sınıfı seçin, adınızı ve telefonunuzu yazın. Bir dakika sürer.</p></div></li><li><div><h3>Onay WhatsApp'a gelsin</h3><p>Ders günü ve Zoom bağlantısı mesajla gelir, bir gün önce hatırlatılır.</p></div></li><li><div><h3>Derse katılın</h3><p>Çocuğunuz canlı derse katılır, ardından sorularınızı sorarsınız.</p></div></li></ol></div>
  <div class="kart"><h3>Derste ne göreceksiniz</h3><p>Bir konunun nasıl anlatıldığını, çocukların derse nasıl katıldığını ve dersten sonra gelen PDF ödevi.</p></div></div>
  {form_tanisma()}
</div></section>'''

def p_yorumlar(y):
    vy = ''.join(f'<div class="vy"><i></i><span>Veli video yorumu {i}<br><small style="opacity:.8">izinle eklenecek</small></span></div>' for i in range(1, 4))
    yk = ''.join('<div class="yorum-k"><span class="rz">Örnek yorum alanı</span><q>Gerçek veli yorumu, yazılı izinle burada yer alacak.</q><small>Veli adı · sınıfı</small></div>' for _ in range(3))
    return sb('Veli yorumları', 'Velilerin kendi sözleriyle Hakikat Öğretmen. Bütün yorumlar yazılı izinle yayınlanır.', 'Veli yorumları') + f'''
<section class="bl"><div class="w"><div class="bl-bas"><h2>Video yorumlar</h2></div><div class="izgara i3">{vy}</div></div></section>
<section class="bl koyu-b"><div class="w"><div class="bl-bas"><h2>Yazılı yorumlar</h2></div><div class="izgara i3">{yk}</div><p class="not-k">Çocukların yüzü, adı ve okulu paylaşılmaz.</p></div></section>''' + cagri(y, 'Siz de yorum bırakın.', 'Kayıtlı velilere dönem sonunda yorum bağlantısı gönderilir.')

def p_kaynaklar(y):
    kart = ''.join(f'<a class="pdf s{n}" href="#"><small>{n}. sınıf · {ders}</small><b>{konu}</b><span class="say">{say.split()[0]}</span><span class="git">PDF\'i indir →</span></a>' for n, ders, konu, say in KAYNAKLAR)
    return sb('Ücretsiz kaynaklar', "Instagram'daki Soru Atölyesi PDF'leri burada, sınıfa ve derse göre.", 'Ücretsiz kaynaklar') + f'''
<section class="bl"><div class="w"><div class="filtre"><span class="on">Hepsi</span><span>1. sınıf</span><span>2. sınıf</span><span>3. sınıf</span><span>4. sınıf</span><span>5. sınıf</span><span>Matematik</span><span>Türkçe</span></div><div class="izgara i3">{kart}</div><p class="not-k">PDF, e-posta ya da WhatsApp izniyle gönderilir. Konu adları Instagram paylaşımlarından alındı.</p></div></section>''' + cagri(y)

def p_rehber(y):
    kart = ''.join(f'<a class="rh" href="#"><img src="../g/{g}" alt="{e(b)}" width="1200" height="750" loading="lazy"><div><span class="kat">{k}</span><b>{b}</b></div></a>' for k, b, g in REHBER)
    return sb('Veli rehberi', 'Okul takvimi, ders çalışma düzeni ve dönem soruları üzerine kısa rehberler.', 'Veli rehberi') + f'''
<section class="bl"><div class="w"><div class="filtre"><span class="on">Hepsi</span><span>Dönem</span><span>Ders</span><span>Okul</span><span>Hazırlık</span></div><div class="izgara i4">{kart}</div><p class="not-k">Yazı başlıkları örnektir; her yazı ölçülmüş bir arama kelimesine göre yazılacak.</p></div></section>''' + cagri(y)

def p_sss(y):
    gruplar = ''.join(f'<div style="margin-bottom:36px"><h2 style="font-size:1.4rem;margin-bottom:6px">{g}</h2>' + ''.join(f'<details><summary>{s}</summary><p>{c}</p></details>' for s, c in liste) + '</div>' for g, liste in SSS)
    return sb('Sık sorulanlar', 'Dersler, tanışma dersi, kamplar, kayıt ve teknik sorular.', 'Sık sorulanlar') + f'<section class="bl"><div class="w sss" style="max-width:860px">{gruplar}</div></section>' + cagri(y, 'Sorunuzun cevabı burada yok mu?', 'WhatsApp\'tan yazın ya da tanışma dersine başvurun.')

def p_kayit(y):
    kartlar = ''.join(f'<a class="sk s{s["no"]}" href="sinif-{s["no"]}.html"><span class="no">{s["no"]}</span><b>{s["no"]}. sınıf</b><small>{"17.900 TL · taksitli" if s["dersler"] else "Ön kayıt"}</small><span class="git">{"Kayıt ol →" if s["dersler"] else "Bilgi al →"}</span></a>' for s in SINIFLAR)
    return sb('Kayıt ve iletişim', 'Sınıfınızı seçip online kayıt olabilir ya da bize WhatsApp\'tan yazabilirsiniz.', 'Kayıt ve iletişim') + f'''
<section class="bl"><div class="w"><div class="bl-bas"><h2>Kayıt</h2><p>Kartla ve taksitle güvenli ödeme. Önce tanışmak isterseniz ücretsiz tanışma dersine başvurun.</p></div><div class="izgara i5">{kartlar}</div></div></section>
<section class="bl koyu-b"><div class="w ikili-b" style="align-items:start">
  <div class="kart ilet"><div><b>Telefon</b><span>{ILETISIM['tel']}</span></div><div><b>WhatsApp</b><span>{ILETISIM['tel']}</span></div><div><b>E-posta</b><span>{ILETISIM['eposta']}</span></div><div><b>Adres</b><span>{ILETISIM['adres']}</span></div><div><b>Saatler</b><span>{ILETISIM['saat']}</span></div></div>
  {form_tanisma('k', 'Size dönelim')}
</div></section>'''

SAYFALAR = [
    ('siniflar.html', 'Sınıflar', p_siniflar),
    ('kamplar.html', 'Kamplar', p_kamplar),
    ('hakikat-ogretmen.html', 'Hakikat Öğretmen', p_ogretmen),
    ('tanisma-dersi.html', 'Tanışma dersi', p_tanisma),
    ('veli-yorumlari.html', 'Veli yorumları', p_yorumlar),
    ('kaynaklar.html', 'Ücretsiz kaynaklar', p_kaynaklar),
    ('veli-rehberi.html', 'Veli rehberi', p_rehber),
    ('sss.html', 'Sık sorulanlar', p_sss),
    ('kayit-iletisim.html', 'Kayıt ve iletişim', p_kayit),
]

# ---------- ana sayfa parçaları ----------
def parca_cikar(y):
    """İlk kurulum: eski tek sayfa a/b/c.html'den ana sayfa parçasını çıkarır."""
    t = open(os.path.join(KOK, f'{y}.html'), encoding='utf-8').read()
    stil = re.search(r'<style>.*?</style>', t, re.S).group(0)
    govde = t.split('</header>', 1)[1].split('<footer', 1)[0]
    govde = govde.replace('src="g/', 'src="../g/')
    rep = {'#siniflar': 'siniflar.html', '#kamplar': 'kamplar.html', '#kamp': 'kamplar.html', '#ogretmen': 'hakikat-ogretmen.html', '#neden': 'hakikat-ogretmen.html', '#kaynaklar': 'kaynaklar.html', '#sss': 'sss.html', '#rehber': 'veli-rehberi.html'}
    for a, b in rep.items():
        govde = govde.replace(f'href="{a}"', f'href="{b}"')
    if y == 'a':
        govde = govde.replace('href="#tanisma"', 'href="tanisma-dersi.html"')
    govde = re.sub(r'class="(s[1-5])" href="#"', lambda m: f'class="{m.group(1)}" href="sinif-{m.group(1)[1]}.html"', govde)
    govde = re.sub(r'class="(kaynak|kagit[^"]*)" href="#"', lambda m: f'class="{m.group(1)}" href="kaynaklar.html"', govde)
    govde = govde.replace('<form id="f" novalidate>', '<form id="f" data-ornek novalidate>').replace('<form class="kutu k-form gir d3" id="tanisma" novalidate>', '<form class="kutu k-form gir d3" id="tanisma" data-ornek novalidate>')
    govde = govde.replace('<small id="ok" hidden', '<small class="form-ok" hidden')
    govde = govde.replace('<span>Dersleri kendisi anlatıyor</span>', "<span>Zoom'dan canlı ders veriyor</span>")
    govde = re.sub(r'<script>.*?</script>', '', govde, flags=re.S)
    govde = govde.replace('id="g">--', 'data-gun>--').replace('id="s">--', 'data-saat>--')
    os.makedirs(KAYNAK, exist_ok=True)
    open(os.path.join(KAYNAK, f'ana-{y}.html'), 'w', encoding='utf-8', newline='\n').write(stil + '\n' + govde.strip() + '\n')

def program_tablo():
    bas_ = '<div class="pt-bas"><span>Sınıf</span><span>Dersler</span><span>Ders günleri</span><span></span></div>'
    sat = ''
    for s in SINIFLAR:
        ders = ' · '.join(s['dersler']) if s['dersler'] else 'Program hazırlanıyor'
        gun = ', '.join(f'{g} {saat.split(" - ")[0]}' for g, saat in s['gunler']) if s['gunler'] else 'Ön kayıt açık'
        sat += f'<a class="pt-satir s{s["no"]}" href="sinif-{s["no"]}.html"><span class="pt-no"><b>{s["no"]}</b>. sınıf</span><span class="pt-ders">{ders}</span><span class="pt-gun">{gun}</span><span class="pt-ok">Program →</span></a>'
    return f'<div class="ptablo">{bas_}{sat}</div>'

def program_liste():
    sat = ''
    for s in SINIFLAR:
        ders = ', '.join(s['dersler']) if s['dersler'] else 'Program hazırlanıyor, ön kayıt açık'
        gun = '<br>'.join(f'{g} {saat}' for g, saat in s['gunler']) if s['gunler'] else 'Ders günleri yakında'
        sat += f'<a class="psatir s{s["no"]}" href="sinif-{s["no"]}.html"><span class="pn">{s["no"]}</span><span class="pa"><b>{s["no"]}. sınıf</b><small>{ders}</small></span><span class="pg">{gun}</span><span class="po" aria-hidden="true">→</span></a>'
    return f'<div class="plist">{sat}</div>'

def rehber3():
    return '<div class="izgara i3">' + ''.join(f'<a class="rh" href="veli-rehberi.html"><img src="../g/{g}" alt="{e(b)}" width="1200" height="750" loading="lazy"><div><span class="kat">{k}</span><b>{b}</b></div></a>' for k, b, g in [REHBER[0], REHBER[2], REHBER[4]]) + '</div>'

def sss4():
    secim = [SSS[0][1][0], SSS[0][1][2], SSS[1][1][0], SSS[2][1][0]]
    return ''.join(f'<details{" open" if i == 0 else ""}><summary>{s}</summary><p>{c}</p></details>' for i, (s, c) in enumerate(secim))

def kaynak3_liste():
    return '<div class="liste">' + ''.join(f'<a class="sat" href="kaynaklar.html"><span><small>{n}. sınıf · {ders}</small>{konu}</span><span aria-hidden="true">PDF ↓</span></a>' for n, ders, konu, _ in KAYNAKLAR[:3]) + '</div>'

def rehber3_liste():
    return '<div class="liste">' + ''.join(f'<a class="sat" href="veli-rehberi.html"><span><small>{k}</small>{b}</span><span aria-hidden="true">→</span></a>' for k, b, _ in REHBER[:3]) + '</div>'

def jetonlar(t):
    for j, fn in {'{{FORM}}': lambda: form_tanisma('ana', 'Ücretsiz tanışma dersi'), '{{PROGRAM_TABLO}}': program_tablo, '{{PROGRAM_LISTE}}': program_liste,
                  '{{REHBER3}}': rehber3, '{{SSS4}}': sss4, '{{KAYNAK3_LISTE}}': kaynak3_liste, '{{REHBER3_LISTE}}': rehber3_liste}.items():
        if j in t:
            t = t.replace(j, fn())
    return t

def ana_sayfa(y):
    yol = os.path.join(KAYNAK, f'ana-{y}.html')
    if not os.path.exists(yol) and y in 'abc':
        parca_cikar(y)
    t = jetonlar(open(yol, encoding='utf-8').read())
    m = re.search(r'<style>.*?</style>', t, re.S)
    stil = m.group(0) if m else ''
    govde = t.replace(stil, '', 1) if m else t
    return bas(y, 'Ana sayfa', '1-5. sınıf canlı online dersler. Hakikat Öğretmen ile önce tanışma dersi, sonra karar.', stil) + ust(y, 'index.html') + govde + alt(y)

def kur():
    toplam = 0
    for y in YONLER:
        if not os.path.exists(os.path.join(KAYNAK, f'ana-{y}.html')) and y not in 'abc':
            print('  ana sayfa parçası yok:', y); continue
        klasor = os.path.join(KOK, y); os.makedirs(klasor, exist_ok=True)
        open(os.path.join(klasor, 'index.html'), 'w', encoding='utf-8', newline='\n').write(ana_sayfa(y)); toplam += 1
        for dosya, ad, fn in SAYFALAR:
            open(os.path.join(klasor, dosya), 'w', encoding='utf-8', newline='\n').write(bas(y, ad, f'{ad} · Hakikat Öğretmen 1-5. sınıf canlı online dersler.') + ust(y, dosya) + fn(y) + alt(y)); toplam += 1
        for s in SINIFLAR:
            open(os.path.join(klasor, f'sinif-{s["no"]}.html'), 'w', encoding='utf-8', newline='\n').write(bas(y, f'{s["no"]}. Sınıf', f'{s["no"]}. sınıf yıllık canlı online program · Hakikat Öğretmen') + ust(y, 'siniflar.html') + p_sinif(y, s) + alt(y)); toplam += 1
    print('yazılan sayfa:', toplam)

if __name__ == '__main__':
    kur()
