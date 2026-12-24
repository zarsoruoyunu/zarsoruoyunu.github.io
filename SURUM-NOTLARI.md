# Sürüm notları

Oyunda (index.html) kullanıcının göreceği değişiklikler, en yenisi üstte. Ayrıntı her satırdaki commit'te.
Sınıf platformundaki kopya (`sinif-platformu/src/zar-ve-soru.html`) **0e2da53** sürümündedir; o sürümden sonraki
değişiklikler aşağıda "Platforma henüz aktarılmadı" başlığındadır. Aktarınca başlığı güncelleyin.

Yeni bir değişiklik yapınca buraya bir satır ekleyin.

## Platforma henüz aktarılmadı (0e2da53 sonrası)

### 24 Aralık 2026
- **"6 atan kurtulur" kuralı** (test `Araclar/testler/paket8.mjs`): "Bir tur bekle" karesine ya da kartına gelen oyuncu, sırası gelince zar atar. 6 gelirse kurtulur, 6 kare ilerler ve geldiği kare işler. Gelmezse o tur bekler, sonraki turda normal oynar. Eskiden sırası atlanıyordu. Yeni Bekle karesine düşerse yeniden bekler; 6 atamayan sayfayı yenileyip bir daha atamaz. Kural sunucuda (`src/board.mjs`) da değişmeli. Oyun dosyası biçimi değişmedi.

## Platforma aktarıldı (0adf52c sonrası, 0e2da53'e kadar)

### 23 Aralık 2026
- **İkinci derin analiz, Paket 4** (test `Araclar/testler/paket7.mjs`):
  - **Yan tutulan telefonda soru:** kısa ve geniş ekranda (yükseklik en çok 560, genişlik en az 560 px) şıklar ikişerli dizilir, soru penceresi genişler; dört şık kaydırmadan görünür.
  - **Soru açıkken yenileme:** aynı soru, aynı şık sırasıyla geri gelir; süre bu arada işlemeye devam eder. Cevap verildikten sonra yenilenirse tur biter, arma iki kez yazılmaz. Açık şans kartı da geri gelir (`G.ask`, `saveAsk`, `resumeTurn`, `finishTurn`). Platformda da soru açıkken yenileme denenmeli.
  - **Kayıt:** Atölye'de kutudan çıkınca beklemeden kaydedilir (`saveNow`).
  - **İndirme etiketi:** "Son indirmeden beri değişiklik yok"; öğretmen rehberi de güncellendi. Oyun dosyası biçimi değişmedi.
- **Aynı maç iki sekmede** (tekrar kontrol raporu B-21; test `Araclar/testler/paket6.mjs`): maç başka sekmede ilerlediyse eski sekme kaydı silemez ve üstüne yazamaz; "Bu maç başka sekmede ilerledi" der ve son hâli açar. Maç öteki sekmede bittiyse ana ekrana döner. "Devam edilsin mi?" sorusu da son hâli açar. Her maçın kaydı ayrıdır, iki sekmedeki iki maç birbirini silmez (en çok 5 maç, 12 saat). Kodda `syncMatch`, `endMatch`, `matchKeys`. Yalnız tarayıcı kaydıyla ilgili; platformda maçı sunucu tuttuğu için aktarmak gerekmez. Oyun dosyası biçimi değişmedi.
- **Derin analiz, Paket 2** (test `Araclar/testler/paket5.mjs`):
  - **Yan tutulan telefon:** kısa ve geniş ekranda (yükseklik en çok 560, genişlik en az 560 px) tahta solda bütün görünür ve yerinde kalır; zar, son hamle ve armalar sağdadır (`YATAY`, `placeCtrl`, `.game.yatay`). Maç sırasında telefon çevrilince düzen kendiliğinden değişir. Dik telefon ve bilgisayar düzeni aynı.
  - **Yanlış dosya:** içinde oyun olmayan dosya artık boş oyun olarak eklenmez, "Bu dosyada oyun yok" denir (`isGame`); 10 MB üstü dosya okunmaz.
  - **İndirme etiketi:** "Son hâli indirildi" yerine "İndirmeden sonra değişmedi"; tarayıcı dosyanın gerçekten kaydedildiğini bildirmez.
  - **Karelerde klavye:** maçta ve İnceleme'de Tab tahtaya gelir, oklar kareleri gezer, Enter ya da Boşluk kareyi ve üzerindeki oyuncuları okur (`roveCells`).
  - Rehberler: gelen dosya önce sitede "Dosyadan oyun yükle" ile açılır; "Paylaş" ve "Linki kopyala" cihaza göre değil, düğmedeki yazıya göre anlatılır. Oyun dosyası biçimi değişmedi.
- **Derin analiz, Paket 1** (ChatGPT raporu, `Raporlar/`; test `Araclar/testler/paket4.mjs`):
  - **Aynı cevaplar:** doğru cevapla ya da başka bir şıkla aynı olan yanlış cevap maçta gösterilmez; soru kartı, kontrol listesi ve İnceleme "Aynı cevap var" der. Hiç geçerli şıkkı kalmayan çoktan seçmeli soru oyunda çıkmaz. Kural tek yerde (`qValid`, `qWrongs`, `qProblem`).
  - **Yarım soru türünü unutmuyor:** şıkkı yazılmamış çoktan seçmeli soru yenileyince açık uçluya dönmez. **Oyun dosyası biçimi:** soruya isteğe bağlı `type` (`mc` ya da `open`, yalnız yarım soruda) eklendi; sunucu bu alanı silmemeli.
  - **Birlikte kazanma:** aynı hamlede hedefe ulaşanlardan arması en çok olan, eşitse hepsi kazanır (`checkWin`, `showRanking`). Eskiden listede önde olan kazanıyordu.
  - **"Herkese arma ver":** arma yetmezse sıradaki oyuncudan başlayıp birer birer dağıtılır. Bu iki kural sunucuda (`src/board.mjs`) da değişmeli.
  - **İki sekme:** aynı oyun başka sekmede değişince boştaki sekme yeni hâli açar; ikisinde de yazılmışsa buradaki hâl "(2)" ekiyle ayrı oyun olarak saklanır (`mergeStored`, `BASE`, `showClash`).
  - **Maç kaydı:** tarayıcıda yer kalmayınca tahtanın altında "Bu maç kaydedilemiyor" uyarısı çıkar.
- **Kare numaraları (telefon):** dar tahtada çizimler biraz küçüldü ve yukarı alındı (`.board.compact .cell .ic`); piyonlu karede çizim biraz sola kayar. Çizim artık kare numarasının üstüne binmiyor; dört tahta şeklinde de geçerli. Oyun dosyası biçimi değişmedi.
- **Hızlı başlangıç kâğıdı:** ana ekranın altında "Hızlı başlangıç (PDF)" düğmesi; altı adımı gerçek ekranlarla anlatan tek sayfa A4, karekodlu (`rehberler/hizli-baslangic.pdf`, resimler `tasarim/hizli-baslangic/`). Atölye adımlarının adı ya da görünüşü değişirse kâğıt da yenilenmeli. Oyun dosyası biçimi değişmedi.
- **Tahta temaları:** Atölye > Tahta'da "Tahtanın teması" bölümü: Klasik (bugünkü görünüş) ve 8 tema (Buz ve kar, Uzay, Orman, Deniz altı, Eski harita, Defter, Gökyüzü, Dinozorlar). Tema çerçeveyi, tahtanın ortasını, zemini ve üstteki "Sıra" kutusunu değiştirir; kategori renkleri, simgeler, piyonlar ve düğmeler aynı kalır. Zemin tahtanın dışına taşar, tahta küçülmez; yer dar olunca kenar ince ve düz renkli olur (`temaHalka()`). İnceleme'de tema görünür ve adı özette yazar; kâğıda Klasik basılır. Kodda `TEMALAR`, `temaUygula()`, `temaMini()`; çizimler `tasarim/gorsel-set/09-tahta-temalari/secilen`.
  - **Oyun dosyası biçimi:** `settings.tema` eklendi (isteğe bağlı; yalnız `buz|uzay|orman|deniz|harita|defter|gok|dino`, bilinmeyen ya da eksik değer Klasik; Klasik'te alan hiç yazılmaz). Platforma aktarırken sunucu doğrulaması bu alanı silmemeli, yalnız bu anahtarlara izin vermeli.

### 22 Aralık 2026
- **Telefonda piyon karenin çizimini kapatmıyor:** piyonlar karenin sağ üstünde, renkli şeridin üzerinde durur; altındaki çizim biraz küçülüp aşağı iner, sayı da kaçar (`pawnSpot()`, `markFilled()`, `.cell.dolu`). Yalnız dar (sade) tahtada; bilgisayarda, Başlangıç ve Bitiş karelerinde yer değişmedi. Oyun dosyası biçimi değişmedi.
- **Düğme ve başlık simgeleri:** ana ekran, Atölye, İnceleme, pencereler ve maç ekranındaki sabit emojiler yerine renkli çizimler (36 çizim: 32'si ChatGPT "Renkli baskı" ve ekleri; `sinif`, `kurallar`, `oyunlarim`, `soru` Claude; `tasarim/gorsel-set/06-arayuz/claude/renkli-baski-tamam/svg`; ayrıca şans kartı, oyun zarı ve kupa çizimleri yeniden kullanıldı). Kontrol listesindeki ✅ ⚠️ 💡 de çizim oldu; ekran okuyucu "Tamam", "Düzelt", "Öneri" diye okur. Kodda `UI_SVGS`, `uiIc()`, `uiT()`, sabit HTML'de `data-ui`; seçicilerde yer almaz. Yazı olarak kalanlar: ✕ ✔ ✓, oklar, sondaki ▶, kısa bildirimler ve öğrencinin kendi emojileri. Telefonda "Kategori ayarları" ve oyun kartı düğmeleri taşmıyor. Dosya biçimi değişmedi. Rehberler ve PDF'leri güncel.
- **Soru yazarken ve İnceleme'de tik ve çarpı:** "Doğru cevap" ve "Yanlış cevap" başlıklarında, İnceleme'deki (ve çıktısındaki) cevaplarda ✅ ❌ yerine maçtaki yeşil tik ve kırmızı çarpı çizimleri (`RES_SVGS.dogru`, `RES_SVGS.yanlis`; `ansLab()`, `rvAns()`). Ekran okuyucu İnceleme'de "Doğru cevap" / "Yanlış cevap" diye okur. Kontrol listesindeki ✅ ⚠️ 💡 sonraki adımda çizim oldu.
- **"Herkese arma ver" ve "Herkesten arma al" çizimleri:** beş arma ailesinde de yenilendi (10 çizim, `tasarim/ozel-kareler/armalar/ver-al/secilen/`). Verirken sarı oklar armanın altından çıkıyor, alırken mavi oklar üstünden giriyor. Eskiden ikisi yalnız şeridin rengi ve küçük okların yönüyle ayrılıyordu. Fikir ChatGPT'nin "Akış" adayından, çizim Claude. Kurallar ve öteki arma çizimleri değişmedi.
- **"Kendi oyununu yap" düğmesi:** 🛠️ yerine "Yolunu çiz" çizimi (kalem oyunun karelerini çiziyor; ChatGPT, kalemini Claude açığa aldı: `tasarim/gorsel-set/06-arayuz/claude/ana-dugme/yolunu-ciz.svg`). Yalnız bu düğmede kullanılır; Atölye başlığı ve Düzenle değişmedi.
- **Boş ekran çizimleri:** Oyunlarım boş (açık kutu), Sınıfın oyunları boş (üç renkli kutu), arama sonuçsuz (üç noktalı büyüteç, dışında kesik soru işareti), bağlantı hatası (üstü çizili kablosuz), soru yok (krem soru kartı) ve şans kartı yok (mor kart, arkası sarı) artık çizimli kutu; yapboz ve ⚠️ emojileri kalktı (kodda `BOS_SVGS`, `bosBox()`, seçicilerde yer almaz; `tasarim/gorsel-set/07-bos-durumlar/secilen/svg`; bağlantı çizimi ChatGPT, ötekiler Claude). Yazı: "Henüz galeride oyun yok." yerine "Henüz burada oyun yok.". Dosya biçimi değişmedi.

### 21 Aralık 2026
- **Soru ve maç sonucu çizimleri:** doğru, yanlış, süre doldu, cevabı göster, kutlama, bir dahaki sefere, kupa, madalyalar ve beraberlik emoji yerine çizim (kodda `RES_SVGS`, seçicilerde yer almaz; `tasarim/gorsel-set/05-sonuclar/secilen/svg`; ChatGPT ve Claude setlerinden seçildi, hareketsiz). Cevaptan sonra doğru şıkta yeşil tik, seçilen yanlış şıkta kırmızı çarpı (yalnız renge bağlı değil). **Maç sonu sırası:** aynı sayıda arması olanlar aynı sırayı ve madalyayı paylaşır (1, 1, 3); hedefe ulaşıp kazanan her zaman tek birincidir. Dosya biçimi değişmedi. Platforma aktarırken sıralama kuralı da taşınmalı.
- **Sitenin adı "Oyun Atölyesi", yeni logo ve sekme simgesi:** ad prototip adıdır; oyun türünün adı "Zar ve Soru". Ana ekranda 🎲 yerine Kalem taç, sekmede taç (dosyaya gömülü `data:` SVG, dış istek yok; indirilen oyun dosyalarında da var). Oyun hazırlama ekranının adı "Oyun Atölyesi" yerine kısaca "Atölye". Örnek oyunun adı ve site adresi aynı; çevrimdışı dosyanın adı değişmedi. Çizimler: `tasarim/gorsel-set/03-marka/atolye/claude-seti/svg/atolye-tac.svg` ve `sekme-tac.svg`; oyun türünün simgesi soru kartı + zar (`tasarim/gorsel-set/03-marka/set-3/svg/ikili-3.svg`: ana ekranda "Zar ve Soru · Örnek oyun" kartında ve "Yeni oyun" penceresindeki "Oyun türü: Zar ve Soru" satırında; kodda `TUR_SVG`, seçicilerde yer almaz). Oyun dosyası biçimi değişmedi. Rehberler ve PDF'leri güncel.
- **"Mola" karesi "Bekle" oldu:** kare artık bir tur beklemeyi anlatan kapanan bariyer (`tasarim/ozel-kareler/mola-set-3/mola-10`, Claude kalınlaştırdı: `mola-claude/bekle-bariyer-kalin.svg`). Tahtada "Bekle", listelerde "Bir tur bekle"; bekleyen oyuncunun yanında "bekliyor". Etki anahtarı aynı (`skip`), dosya biçimi değişmedi. Kart kütüphanesindeki uykulu yüz (Mola) kart hikâyesi olarak kaldı.
- **Oyun simgesi (kapak) kütüphanesi:** Atölye > Oyun bilgisi'nde oyun simgesi 7 sekmeli kütüphaneden seçilir (115 tematik kapak, `tasarim/gorsel-set/04-oyun-kapaklari/tematik*`; kupa, soru kartları, daktilo, işlemci, parmak izi bilerek yok). Simge Oyunlarım, galeri, örnek oyun kartı, Atölye başlığı, Oyna penceresi, İnceleme ve çıktıda çizim. Eski emojiler (🎲 🚀 🏝️ 🌱 …) aynı anlamdaki çizimle gösterilir (`COVER_BY_EMO`), dosya değişmez. Kart kütüphanesindeki `oyun-` çizimleri kapaklarla aynı. Örnek oyun ve boş yeni oyun `cover:'oyun-zari'`, örnek kartlarda açık `svg` anahtarları. Bizim galeri oyunlarımız: Doğa Dedektifi → yaprak büyüteci, Türkiye Turu → Kapadokya (kartlara da `svg`); çocukların oyunlarına dokunulmadı.
  - **Oyun dosyası biçimi:** oyuna isteğe bağlı `cover` alanı (yalnız `COVER_KEYS`), `emoji` yedek. Galeri betiği `liste.json`'a `cover` yazar. Platforma aktarırken sunucu bu alanı silmemeli, yalnız bu anahtarlara izin vermeli.
- **Bonus karesi** soru işareti (mor, parıltılı; `tasarim/gorsel-set/08-ek-cizimler/bonus/bonus-a`), şimşek yerine. **Kart kütüphanesine 9 yeni çizim:** sakarlık, kırık, geç kalma (saat), kilit ve anahtar, sihir, büyüteç, mektup (Olaylar); tren, gemi (Yolculuk); otobüs yenilendi (durakta otobüs). Kütüphane 81 çizim. Yeni kart anahtarları: `kaza, kirik, saat, kilit, sihir, buyutec, mektup, tren, gemi`. Simge kullanım kuralına konu seçimi ilkesi eklendi (`tasarim/README.md` madde 5).

### 20 Aralık 2026
- **Şans kartı simge kütüphanesi:** kart simgesi 72 çizimden seçilir (21 şans kartı çizimi + kategori + oyun simgesi; sekmeler Olaylar, Doğa, Yolculuk, Hayvanlar, Bilim, Eğlence; "Simgeyi değiştir" ile açılır, en altta emoji kutusu). Şans penceresi, Atölye kart listesi ve İnceleme çizim gösterir. Anahtarsız eski kartlarda tanınan emoji (💰, 🐝, 🧿…) çizimle gösterilir, dosya değişmez; tanınmayan emoji olduğu gibi kalır. Özel kare ve arma çizimleri seçicide yok (simge kullanım kuralı, `tasarim/README.md`).
  - **Oyun dosyası biçimi:** karta isteğe bağlı `svg` alanı eklendi (`hazine` gibi kart çizimi, `kat-…` kategori çizimi, `oyun-…` oyun simgesi; yalnız `CARD_GROUPS` içindekiler). `icon` yedek emojidir. Platforma aktarırken sunucu doğrulaması bu alanı silmemeli, yalnız bu anahtarlara izin vermeli.
- **Özel kare çizimleri ve arma seçimi:** tahtadaki özel kareler (Başlangıç, Bitiş, Şans, Bonus, İleri, Geri, Mola, Tekrar zar at) ve arma kareleri emoji yerine çizim (ChatGPT, `tasarim/ozel-kareler`; tablolar `SQ_SVGS`, `ARMA_SETS`, çizim `sqIc()` / `armaIc()`). Arma (puan) her yerde aynı çizim; öğrencinin şans kartı simgesi değişmedi. Atölye > Kurallar'da "Oyunun arması": Kanatlı Kalkan (varsayılan), İznik Lalesi, Selçuklu Yıldızı, Koçboynuzu, Cevher.
  - **Oyun dosyası biçimi:** `settings.arma` eklendi (isteğe bağlı; yalnız `kanat|lale|selcuklu|kilim|cevher`, bilinmeyen ya da eksik değer `kanat`). Platforma aktarırken sunucu doğrulaması (`src/board.mjs`) bu alanı silmemeli, yalnız bu anahtarlara izin vermeli.
- **UI/UX Paket 3, metin ve erişilebilirlik:** galeri düğmesi "🔗 Linki kopyala" / telefonda "📤 Paylaş"; telefonda "Sınıfın oyunlarına git ↓" kısayolu (adres çubuğunu değiştirmez); şans kartı düğmesi etkiyi söylüyor ("2 armayı al", "3 kare ilerle", "Soruya geç"…, `chanceBtn`); son 5 saniyede "N sn kaldı!" ve tek ekran okuyucu duyurusu; soru başlığında ödül bölünmez; kareler listesi 15 px (1500 px üstü 18); tahta yönergesi büyük; Kurallar'da "N arma için M doğru cevap" özeti ve ekstra kuralları oyuncuların takip ettiği notu; aynı simge+renkteki kategoriler ve "Benim Oyunum" adı için 💡 öneri (engellemez, `catTwin`); simge listeleri tek Tab durağı, oklarla gezinme (`rovePicks`).
- **UI/UX Paket 3, şans kartları:** Atölye'de şans kartları sorular gibi açılır-kapanır (oklu başlık: numara, simge, başlık, etki etiketi; başlıksız kartta "⚠️ Başlık yok"); üstte Kart ekle, Hepsini aç/kapat ve sayım; yeni kart açık gelir; açık kartlar oturumda `C_OPEN`'da.

### 19 Aralık 2026
- **UI/UX Paket 3, soru türü:** soru kartında "Çoktan seçmeli / Açık uçlu" seçimi; açık uçluda yanlış cevap kutuları gizli ve "cevap kısa ve tek olsun" notu; yeni soru çoktan seçmeli başlar; şıksız çoktan seçmeli "⚠️ Şık yok" ve kontrol listesinde Düzelt ile; açık uçluya geçerken yazılı yanlış cevaplar için onay, geri dönünce yerine gelir. **Dosya biçimi değişmedi:** tür yanlış cevap olup olmamasından çıkar; seçim yalnız oturumda (`QTYPE`), bu yüzden şıksız uyarısı yenileyince kaybolur.
- **UI/UX Paket 3 (ilk parça):** kontrol listesi sorunlu soruları tek tek, yeriyle yazıyor ("Matematik, 7. soru: doğru cevap yazılmamış"; en fazla 6 satır, fazlası "N soru daha"); her satırda **Düzelt** soruyu Atölye'de açıp boş ya da hatalı kutuya götürüyor (yalnız "Oyunlarım"daki oyunlarda). İnceleme'de **⚠️ Düzeltilecek sorular (N)** düğmesi yalnız o soruları gösteriyor (sıra numaraları korunur; yazdırılmaz). Kural tek yerde: `qProblem()`.
- **UI/UX Paket 2:** Sorular adımında ad, simge, renk "Kategori ayarları" altında açılır-kapanır (hazırlanmamış kategoride açık; telefonda ilk soru 1433→781 px); simge listesi "Simgeyi değiştir" ile açılır; piyonlarda, puan satırlarında ve sıra göstergesinde oyuncu numarası, piyon boyu karedeki piyon sayısına göre; kareye dokununca oradaki oyuncular. Öğrenci rehberi ve PDF'i güncel.

### 18 Aralık 2026
- **UI/UX Paket 1** (ChatGPT raporu, `Raporlar/`): tahta şekli küçülürken silinecek kare sayısı söylenip onay soruluyor (yazılan sorular silinmez); "Bitti" yerine "Kaydet ve çık" / "İncelemeye dön"; adım sayacı; indirme kontrol listesinin altında; 1500 px üstünde büyük soru ve şans kartı penceresi; "Hedef: N arma" ve puan N/hedef; "Kaç arma?" / "Kaç kare?"; renk adları ve ✓; dokunmatikte 44 px düğmeler; kontrol listesi açıklaması telefonda görünür. Rehberler ve PDF'leri güncel.
- Tahta: kareye sığmayan uzun tek kelime ("Buharlaşma") ortadan bölünmüyor, o karenin yazısı biraz küçülüyor (`fitLabels`).
- Galeri: Kutup Araştırmacısı eklendi; Kavram Yanılgısı çizim simgelerle (öğrenci oyunlarında yalnız simgeler değişti, sorular aynı).
- Tahta: çizim simge emoji kadar yer kaplıyor, iki satırlık kare adları kesilmiyor; orta boy karelerde (62–92 px) simge küçülüyor (tablet boyunda eskiden de kesiliyordu). Oyun tahtası geniş ekranda 880 px'e kadar büyüyor (eskiden 680), yan panele yer bırakıyor.
- Galeri: sıralama ve "yeni" etiketi ilk ekleme tarihine göre; düzeltilip yeniden yüklenen oyun yerinde kalır (`.github/scripts/galeri.py`). Öğretmen rehberi güncel.
- Örnek oyunun kategorileri çizim simgelerle (hesap makinesi, kitap, atom, toplum). Galerideki Doğa Dedektifi ve Türkiye Turu da çizim simgelerle yeniden üretildi (içerik aynı). Platformdaki demo kopyaları (`src/demo/*.json`, `ornek-oyun.json`) güncellenmedi.
- **c2b4f30** Atölye: kategoriler için 40 çizim simge (SVG). Kategori simgesi listesi artık çizim simgeler; kutuya
  emoji yazmak eskisi gibi çalışır. Yeni oyun ve yeni kategori varsayılan olarak çizim simgeyle gelir.
  - **Oyun dosyası biçimi:** kategoriye isteğe bağlı `svg` alanı eklendi (örnek: `{"name":"Fen","icon":"⚛️","svg":"atom",...}`).
    `icon` yedek emojidir; bu alanı bilmeyen sürümler emojiyi gösterir. Simgeler `CAT_SVGS` tablosunda, çizim `catIc()` ile.
  - Platforma aktarırken: sunucu tarafı doğrulama (`src/board.mjs`) `svg` alanını silmemeli, yalnız tablodaki anahtarlara izin vermeli.
- **6f0cbaa** Atölye: kayıt yazısı değişince başlık artık zıplamıyor.
- **4ab1173** Kategori simge listesine kutup ve doğa emojileri eklendi (c2b4f30 ile yerini çizim simgeler aldı).

### 9 Aralık 2026
- **d24b6a2** Oyunumu test et: tahtada karesi olan boş kategori varsa önce uyarır.
- **d012e85** Maç yenilemede kaybolmuyor: açılışta "Yarım kalan maç — devam edilsin mi?" (12 saat).
- **975d764** Oyunu bitir onay soruyor; iptalde maç yerinde kalıyor.
- **c3a6401** Ana sayfa altına öğrenci rehberi (PDF) bağlantısı.
- **7a2fa17** Açılış dış yazı tipini beklemiyor; Yeni oyun: varsayılan "Kendi oyunumu yazacağım", örnek kopyası ikinci seçenek.

## Önceki sürümler (platformda var)

### 3–5 Aralık 2026
- İlk yayın, Sınıfın oyunları galerisi, İnceleme ekranı, geri tuşu.
- Yeni ana ekran, klavye kısayolları, telefonda sade tahta, akıcı piyonlar.
- Atölye'de açılır-kapanır soru kartları, Oyunumu test et, harf sayacı, kayıt uyarıları.
- İki sekme birleşmesi, kontrast düzeltmeleri, galeri yüklenemezse "Tekrar dene".
