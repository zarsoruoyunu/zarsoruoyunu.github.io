# Oyun Atölyesi · Görsel kontrol

Yerel sürüm `07b082e` · [248 çizimi incele](OYUNDAKI-CIZIMLER.html) · [Toplu görünüm](cizimler.png)

Ana çizim listesi tamamlandı. Sınıf oyunlarında kullanılan konuların hepsi karşılanıyor. Yeni çizim için en iyi başlangıç ana sayfadaki “Kendi oyununu yap” düğmesi. Küçük boyutta ilk kontrol edilmesi gerekenler karşılıklı arma aktarım simgeleri.

## Oyunda bulunanlar

| Bölüm | Kontrol sonucu |
|---|---|
| Marka | Kalem taç, sekme tacı ve Zar ve Soru için kart + zar seçilmiş kaynaklarla eşleşti. |
| Kategoriler | 40 seçenek. Altı varsayılan kategori de çizimli. |
| Özel kareler | Başlangıç, Bitiş, Şans, Bonus, İleri, Geri, Bir tur bekle ve Tekrar. Bonus parıltılı soru işareti, bekleme işareti bariyer. |
| Armalar | Kanatlı Kalkan, İznik Lalesi, Selçuklu Yıldızı, Koçboynuzu ve Cevher. Her ailede ana arma ve dört işlem, toplam 25. |
| Şans kartları | Altı sekmede 81 farklı seçenek. Karta özgü 30 çizime 51 kategori ve oyun çizimi eşlik ediyor. Yeni konular arasında sakarlık, kırık eşya, saat, kilit, sihir, büyüteç, mektup, tren ve gemi var. |
| Oyun kapakları | Yedi sekmede 123 seçenek. Kodda ayrıca kartlarda kullanılan sirk ve pizza saklanıyor. 125 kaydın hepsi kapak seçicisinde sunulmuyor. |
| Soru ve maç sonuçları | 11 çizim seçilen SVG dosyalarıyla eşleşti. Doğru, yanlış, süre, cevabı göster, kutlama, teşvik, kupa, üç madalya, beraberlik. |
| Boş durumlar | Seçilen altı çizim kodla eşleşti. İlk oyun, boş galeri, sonuçsuz arama, yükleme hatası, boş soru ve kart listeleri. Bağlantı için Sahne setindeki üstü çizili kablosuz simgesi kullanılıyor. |

248 sayısı gömülü farklı SVG içeriklerini sayar. Aynı çizim birkaç seçicide yer alabilir. Kart ve kapak sekmelerinde tanımsız anahtar veya kendi listesi içinde tekrarlanan anahtar bulunmadı. Sonuç ve boş durum simgeleri seçicilere karışmıyor.

## Öncelik sırası

1. **Kendi oyununu yap.** Ana çağrıda 🛠️ var. Aynı işaret Atölye başlığında, Düzenle ve Atölyeye dön işlemlerinde de kullanılıyor. Oluşturma için kalemin çizdiği iki renkli oyun karesi, düzenleme için sade kalem denenebilir. Ana logonun taç biçimini ve oyun türünün zar + kart ikilisini bu düğmelere taşımayın. Kaynak satırları 475–476, 523, 538, 914, 1619, 2494 ve 2949.
2. **Herkese ver ve Herkesten al.** Beş ailede de dış hat aynı. Ayrım alt şeritteki küçük oklar ve renkle sağlanıyor. Arma seçiminde örnekler 20 px. Katalogda Arma bölümünü 20 px ve gri tonlarda açın. Öğrencilerden hangi işlemde kendi armalarının azaldığını seçmelerini isteyin. Karışıyorsa ilk denemeyi Kanatlı Kalkan üzerinde yapın. Verirken tek merkezden iki yana açılan, alırken iki yandan merkeze gelen büyük oklar deneyin. Önce mevcut simgeleri ölçün. Satırlar 661–667, 326 ve 2161.
3. **Cevap işaretleri.** Maçta özel tik ve çarpı var. Soru düzenleyicide ve incelemede ✅ ve ❌ duruyor. Aynı cevap anlamı için mevcut taş tik ve çarpıyı 16–20 px boyutunda deneyin. Genel kayıt ve kontrol listesi onayları ayrı bir işleve sahip. Satırlar 2004, 2007, 2503–2504 ve 2831–2833.
4. **Küçük renkli düğmeler.** İlk deneme için oluştur, düzenle, sil, dosyadan yükle, indir ve tekrar dene yeterli. Metinleri koruyun. Beyaz, mor ve açık lila üzerinde 16, 20 ve 24 px boyutlarında karşılaştırın. Yenileme oku tahtadaki Tekrar, silme işareti yanlış cevap, yükleme ve indirme birbirleriyle karışmamalı.

## Sonraki tur için arayüz envanteri

| Alan | Hâlen emoji veya metin işareti kullanan örnekler | Kod satırları |
|---|---|---|
| Ana sayfa ve galeri | Kitaplık, sınıf, dosya açma, arama, rehber, klavye, incele, oyna, paylaş, bağlantı kopyala, tekrar dene | 479–516, 1618–1628, 2257, 2282 |
| Atölye | Oyunun kimliği, kategori ayarları, sorular, açıklama, tahta, otomatik dağıtım, boş kare, kartlar, test, sil | 1853–1924, 2004–2069, 2093–2204 |
| Kayıt ve güven | Kaydediliyor, kaydedildi, kaydedilemedi, indirilmedi, değişiklik uyarısı, kontrol listesi, ipucu | 524–527, 1260–1281, 2426 |
| İnceleme ve yazdırma | İnceleme, indir, yazdır, özet, cevaplar, öğretmen notu | 537–542, 2469–2531 |
| Maç | Zar at, kurallar, klavye, oyunu bitir, yarım kalan maç | 554–570, 2600 |

Özel kare ve arma simgeleri kendi anlamlarına ayrılmış durumda. Boş kare bilinçli olarak işaretsiz. Öğrencinin elle seçtiği emoji, eski oyunların yedek alanları, salt metin bildirimleri ve günlükler otomatik değiştirilmemeli. Örnek oyun kartındaki başlangıç zarı sayfa hazırlanırken oyun türü çizimiyle değiştiriliyor.

## Dört galeri dosyası

| Oyun | Kapak anahtarı | Sorusu olan kategoriler | Çizimle karşılanan kartlar |
|---|---|---:|---:|
| Doğa Dedektifi | yaprak-izi | 2/2 | 3/3 |
| Kavram Yanılgısı | oyun-zari | 3/3 | 5/5 |
| Kutup Araştırmacısı | yildiz | 5/5 | 8/8 |
| Türkiye Turu | kapadokya | 4/4 | 6/6 |

Kutup Araştırmacısı dosyasındaki “Kategori 6” müzik emojisi taşıyor. Sorusu ve tahtada karesi yok. Öğrenci dosyasına müdahale gerekmez.

## Sürüm ve teslim

- Ana HTML ile çevrimdışı v4 dosyası aynı. Dört eski oyun HTML dosyası doğrudan açılırsa kendi eski arayüzünü kullanır. Site galerisi `.github/scripts/galeri.py` ile çıkarılan JSON verisini güncel arayüzde oynatır. Eski dosyaların içeriği korunmalı.
- Sürüm notlarına göre sınıf platformu 0adf52c sürümünde. O kopya ayrıca kontrol edilmeli. Tasarım aktarımında son arma, kart ve kapak anahtarlarının yanında logo, sekme, sonuçlar, eşit sıralama ve boş durumlar da doğrulanmalı.
- Öğrenci ve öğretmen PDF’lerinin onar sayfalık genel görünümlerinde Oyun Atölyesi başlığı var. Rehberler metin ve tablolardan oluşuyor. Düğme görselleri değişirse metin içinde tarif edilen işaretleri kontrol edin.
- Eski TASARIM-EKSIKLERI.md ve GUNCEL-DURUM.md içindeki 72 kart, eski Bonus ve Mola bilgileri tarihsel. Güncel karar için bu rapordaki sürüm ve index.html esas alınmalı.

**Yöntem ve sınır** — Yerel kaynak, SVG dosyaları ve dört oyunun gömülü verileri incelendi. 248 çizim 36 px boyutunda işlendi ve her birinde görünür piksel bulundu. Katalogdaki boyut ve gri ton kontrolleri görsel karşılaştırma içindir. Canlı site, ayrı sınıf sunucusu ve öğrenci kullanım testi bu incelemeye dahil edilmedi.
