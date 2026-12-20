# Zar ve Soru Oyunu · Güncel görsel tasarım envanteri

20 Aralık 2026 · Yerel sürüm `182647d` · Oyun değişikliği `58f38dd`

**Özel kare ve arma seçimi tamamlandı.** İlk açık iş, şans kartı hikâyeleri için mevcut 21 çizimin değerlendirilmesi. Bu rapor [Claude’un karar notuyla](GUNCEL-DURUM.md) birlikte okunmalı. Önceki rapordaki yeniden arma seçme önerisi geçersiz.

## 1. Hangi işler kaldı?

| Öncelik | Konu | Güncel durum | Sonraki iş |
|---|---|---|---|
| 1 | [Şans kartları](../02-sans-kartlari/onizleme.html) | 21 konuya 21 taslak var. Tahta simgesi ve etki simgesi oyunda. Hikâye görseli hâlâ öğrenci emojisi. | Çizimleri değerlendir. Seçiciye çizim seçeneği ve emoji yedeği ekle. |
| 2 | [Oyun simgeleri](../04-oyun-kapaklari/onizleme.html) | 15 konuya 15 taslak var. Oyun kartları ve başlıklar emoji kullanıyor. | Oyun simgesi anahtarını Atölye, galeri, bağımsız dosya, inceleme ve baskıda birlikte taşı. |
| 2 | [Marka](../03-marka/onizleme.html) | Üç logo, sekme, zar ve tek renk baskı için altı taslak var. Ana işaret 🎲, özel sekme simgesi yok. | Logo seç. Sekme ve baskı sürümlerini seçime göre kesinleştir. Şu anki tek renk çizim ilk logoya ait. |
| 3 | [Soru ve maç sonuçları](../05-sonuclar/onizleme.html) | 11 taslak var. Doğru, yanlış, süre, cevap gösterme, kutlama, teşvik, kupa, üç derece ve beraberlik hâlâ emoji ağırlıklı. | Puan armasını koru. Sonuç simgelerini mevcut metin ve renklerle birlikte dene. |
| 3 | [Boş ekranlar](../07-bos-durumlar/onizleme.html) | Dört taslak var. Boş kitaplıkta yapboz emojisi, boş galeri, sonuçsuz arama ve bağlantı hatasında ağırlıkla metin var. | Gerekli görülen çizimleri ve açıklamaları birlikte kullan. |
| Koşullu | [Arayüz](../06-arayuz/onizleme.html) | 44 tek renk taslak mevcut. Ekip bu yaklaşımı oyun diline uygun bulmadı. | Toplu değişim yapma. Gerekirse önce birkaç renkli deneme ile değerlendir. |
| Kapsam dışı | 01-ozel-kareler | 13 dosyalık önceki öneri oyundaki seçimlerle çelişiyor. | Yeni çalışmaya kaynak olarak alma. |

Bu yedi klasördeki **114 SVG’nin 57’si** ilk beş satırdaki adaylar. 44 arayüz taslağı ve 13 eski özel kare önerisi bu sayıya dahil değil. Aday sayısı, yapılacak yeni çizim sayısı anlamına gelmiyor.

## 2. Seçimi ve uygulaması tamamlananlar

[Oyunda](../../../index.html) 40 kategori çizimi, 8 sabit özel kare ve 5 arma ailesinde 25 çizim var. Toplam 73 gömülü tablo kaydı. Arma ailelerinin her birinde yalın puan, kazanma, kaybetme, herkese verme ve herkesten alma bulunuyor.

| Özel kare | Seçilen dosya | Özel kare | Seçilen dosya |
|---|---|---|---|
| Başlangıç | baslangic-2 | Bitiş | bitis-1 |
| Şans | sans-2 | Bonus | bonus-6 |
| İleri | ileri-3 | Geri | geri-3 |
| Mola | mola-2 | Tekrar zar at | tekrar-1 |

Kaynaklar [Set 1](../../ozel-kareler/set-1/onizleme.html) ve [Set 2](../../ozel-kareler/set-2/onizleme.html). Seçilen şans simgesi kart destesi, bonus simgesi şimşek. Şans kartı hikâyesindeki hediye veya şimşek ayrı bir görsel seçimidir.

| Oyunun arması | Dosya anahtarı | Kaynak |
|---|---|---|
| Kanatlı Kalkan · varsayılan | kanat | [Genel aileler](../../ozel-kareler/armalar/karsilastirma.html) |
| İznik Lalesi | lale | [Türk motifleri](../../ozel-kareler/turk-armalari/karsilastirma.html) |
| Selçuklu Yıldızı | selcuklu | Türk motifleri |
| Koçboynuzu | kilim | Türk motifleri |
| Cevher | cevher | Genel aileler |

- 33 özel kare ve arma çizimi kaynak SVG’lerle boşluklar çıkarıldığında eşleşti. Beş geçerli anahtar ile eksik ve tanımsız anahtar için simge seçimi ayrı ayrı sınandı. Eksik ve tanımsız seçimde Kanatlı Kalkan geliyor.
- Seçim **Atölye → Kurallar → Oyunun arması** bölümünde. Ay yıldız, bayrak, Bozkurt ve Çift Başlı Kartal ekip kararıyla puan seçenekleri arasında yer almıyor. Bunlar eksik tasarım sayılmıyor.
- [Kategori seçimi](../../kategori-simgeleri/secim/SECIM.md) tamamlandı. Dört öğrenci oyununun 14 aktif kategorisi çizimli. Kutup Araştırmacısı’ndaki altıncı kategori boş ve kullanılmıyor.
- Zar, numaralı piyonlar, dört tahta şekli, hedef ve süre çubukları mevcut. Boş kare bilerek simgesiz.

## 3. Şans kartı ve oyun simgesi kapsamı

**Kartın hikâyesi ile etkisi ayrı tutulmalı.** Örneğin “Hazine buldun!” bir oyunda arma kazanma, diğerinde herkesten arma alma etkisi taşıyor. Hikâye resmi değişmeden kalabilir.

| Oyun | Oyun simgesi | Aktif kategori | Kart | Hazır kart seçicisi dışındaki içerik |
|---|---|---:|---:|---|
| Doğa Dedektifi | 🌱 | 2 | 3 | Arı, yağmur |
| Kavram Yanılgısı | 🎲 | 3 | 5 | Yok |
| Kutup Araştırmacısı | 🌟 | 5 | 8 | Yok |
| Türkiye Turu | 🏝️ | 4 | 6 | Balon, nazar boncuğu, yağmur, otobüs, çay, bayram |

- 22 kartta 17 farklı emoji kullanılıyor. Seçicide 14 seçenek var. Yağmur iki oyunda ortak olduğu için seçici dışındaki yedi farklı konu ile birleşim 21 ediyor. Hepsi taslaklarda mevcut.
- Oyun simgesi seçicisinde 14 seçenek var. Doğa Dedektifi’nin filizi eklenince 15 oluyor. Hepsi taslaklarda mevcut.
- Önceki öğrenci dosyalarını değiştirmeden, yeni çizimler için izin verilen anahtarlar ve eski emoji yedeği kullanılmalı. Özel emojiler korunmalı. Görseli kartın etkisine bakarak otomatik değiştirme.
- Oyun tek HTML olarak çevrimdışı çalışmalı. Çizimler ana dosyaya gömülmeli. [Galeri betiğinde](../../../.github/scripts/galeri.py) listeye oyun simgesi için şimdilik yalnızca emoji aktarılıyor.

## 4. Küçük ekranda ve metinlerde kontrol edilecekler

1. **Herkese ver / Herkesten al.** Okların yönü ve şerit rengi küçük boyutta kolay karışabilir. Atölye önizlemesinde 20 piksel, küçük tahtada etiketsiz görünüm için dene. Beş aileyi baştan çizmek gerekmiyor.
2. **Açıklama ve kayıt.** Özel kare açıklamaları düz metin. Kategoriye dokununca `cellText` hâlâ `c.icon` kullanıyor. Tekrar zar kaydında 🔁 kaldı. Tamamen simgesiz metin hedefleniyorsa bu iki istisnayı ele al. Yerel seçim listelerine SVG eklemek gerekmiyor.
3. **İkincil düğmeler.** “Oyunu bitir” düğmesinde 🏁, Atölye ve incelemedeki şans kartı bölüm başlıklarında 🎁 var. Tahtanın kendisi güncel. Bu yerlerde mevcut çizimler yeniden kullanılabilir.
4. **Küçük renk farkları.** Arayüzün tamamını yenilemeden önce eylem işaretlerinin küçük boyutta ve renksiz de ayırt edilebildiğini kontrol et.

## 5. Teslim klasörü ve sürüm farkları

- [Taslak kataloğunda](../index.html) yedi ZIP indirme hedefi ve bir eşleştirme belgesi bulunmuyor. Bu sekiz bağlantı tasarım arşivine ait. Oyuncunun oyun indirme özelliğiyle ilgili bir arıza göstermiyor. Katalog ayrıca artık kullanılmayacak 01 setini öneri olarak tanıtıyor.
- [Tasarım dizini](../../README.md) özel kareleri hâlâ devam ediyor gösteriyor. Güncel seçim için oyun kodunu ve [Claude’un notunu](GUNCEL-DURUM.md) esas al.
- Ana dosya ve çevrimdışı kopyanın SHA-256 değerleri eşit. Dört bağımsız öğrenci HTML’sinde eski arayüz var. Galeri üretiminde yalnız oyun verisi çıkarıldığı için site sürümünde ana arayüz kullanılıyor. Bu dört oyunda kayıtlı arma anahtarı bulunmuyor, dolayısıyla güncel arayüz Kanatlı Kalkan kullanıyor.
- Öğrenci rehberinin 3. sayfasında arma seçimi güncel. Oyun simgesi seçimi değişirse 8. sayfadaki “Oyunun simgesi (bir emoji)” ifadesini tekrar kontrol et.
- [Sürüm notları](../../../SURUM-NOTLARI.md) ayrı sınıf platformuna aktarımı bekleyen işler arasında `settings.arma` alanını da sayıyor. Bu inceleme o ayrı uygulamayı doğrulamadı.

## Kodda başvuru noktaları

| Konu | index.html satırları |
|---|---|
| Kategori, özel kare ve arma tabloları | 580–659 |
| Arma anahtarının doğrulanması, kart ve oyun verisi | 864–911 |
| Kurallar, kare açıklaması ve tahta | 1151–1229 |
| Oyun ve kart seçicileri, arma ayarı | 1539, 1807–1817, 1835–1846 |
| Galeri, inceleme, kart hikâyesi ve etkisi | 1965, 2144–2208, 2576–2580 |
| Puan, soru ödülü ve sonuç | 2355–2377, 2492–2534, 2618–2625 |

İnceleme yerel dosyalar, SVG karşılaştırması, simge seçimi için yalıtılmış kod testi ve bağlantı kontrolüyle yapıldı. Canlı site, telefon ve sınıf projeksiyonunda kullanım doğrulanmadı.
