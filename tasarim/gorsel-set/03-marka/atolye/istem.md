Bu oyun için daha önce kategori simgeleri, özel kare simgeleri, arma aileleri, şans kartı çizimleri, oyun kapakları ve ilk logo adaylarını çizdin. Şimdi aynı elden, aynı tarzda **sitenin logosu ve sekme simgesi** için yeni bir set istiyorum. Başlamadan önce `tasarim/README.md` (özellikle "Simge kullanım kuralı") ve `tasarim/gorsel-set/00-rapor/GUNCEL-DURUM.md` dosyalarını oku.

## Ne değişti: sitenin adı

Site bugüne kadar "Zar ve Soru Oyunu" adını taşıyordu. Ama bu sitede çocuklar (yaklaşık 12 yaş) oyun oynamaktan çok **kendi oyunlarını tasarlıyor**: soruları yazıyor, tahtayı kuruyor, şans kartlarını hazırlıyor, sonra sınıfça oynuyor. Bu yüzden ad iki katmana ayrıldı:

- **Sitenin adı: Oyun Atölyesi.** Bu bir **prototip adı**, nihai değil. Ürün de henüz nihai değil; ad ileride değişebilir.
- **Oyun türünün adı: Zar ve Soru.** Bugün sitede tek tür var: zarla ilerlenen, karelerde soru cevaplanan tahta oyunu. İleride başka türler eklenebilir.

Sitede oyun hazırlanan bölümün adı zaten "Atölye".

## Logo ne anlatmalı

- **Ana fikir: "kendi oyununu yap".** Logoda yapma, tasarlama duygusu olmalı. Zar, oyunun bugünkü türünü hatırlatan ikinci öğe olarak kalabilir.
- **Logoda yazı ya da harf olmasın.** Ad prototip olduğu için işaret adın kelimelerine bağlı kalmamalı; ad değişse de logo kullanılabilmeli. "O", "A" gibi baş harf oyunları yapma.
- Çocuklara sıcak, oyuncaklı görünmeli. Kurumsal ya da teknik görünmemeli.

Denenebilecek yönler (her yönden 2 seçenek, toplam 6):

| Yön | Dosya adları | Fikir |
|---|---|---|
| A · Yapan el | `atolye-a1`, `atolye-a2` | zar + kalem ya da boya fırçası (zarı çizip boyuyor gibi) |
| B · Yarım tahta | `atolye-b1`, `atolye-b2` | yarısı çizilmiş kıvrımlı bir oyun yolu, ucunda kalem; yanında küçük bir zar |
| C · Masa üstü | `atolye-c1`, `atolye-c2` | zar ile bir soru kartı ve bir kalem/cetvel, birlikte "hazırlanan oyun" |

Bu yönler öneri; daha iyi bir fikrin varsa bir yönün yerine onu koy ve nedenini bir cümleyle yaz.

## Sekme simgesi (favicon) · 3 seçenek

- Tarayıcı sekmesinde **16 px'te** görünecek. Logonun sadeleştirilmiş hâli olmalı: en fazla 2–3 parça.
- Dolu, yuvarlak köşeli bir zemin (mor `#7c3aed` ya da sarı `#ffc435`) küçükte iyi çalışıyor (önceki `sekme-2` ve `sekme-3`, Ek 3). Hem açık hem koyu sekme çubuğunda seçilmeli.
- Dosya adları: `sekme-a.svg`, `sekme-b.svg`, `sekme-c.svg`. Hangi logo seçeneğinden türediğini `simgeler.md`'de yaz.

## Kaçınılacaklar

- **Tek başına soru işareti kullanma.** Bonus soru karesi artık soru işareti (Ek 2). Logoda ya da sekmede ana öğe "?" olursa bonus karesiyle karışır. Soru işareti yalnız küçük bir yan ayrıntı olabilir (örneğin soru kartının üstünde).
- **Anlamı sabit simgelere benzeme** (Ek 2): Başlangıç ve Bitiş bayrakları, Şans kartı (yıldızlı iki kart), Bonus soru, İleri ve Geri okları, Bir tur bekle (kapanan bariyer), Tekrar zar at (dönen oklu zar) ve arma aileleri.
- **Dişli çark kullanma**; "ayarlar" simgesi gibi okunur. Çekiç, anahtar gibi tamirhane aletleri de atölyeyi değil tamiri anlatır.
- Sonuç simgeleri (doğru ✓, yanlış ✗, kupa, madalya) soru ve maç sonucu için ayrıldı; kullanma.
- Bilinen bir oyunun ya da markanın logosuna benzeme.

## Kurallar

- **Tarz:** önceki çizimlerle birebir aynı. `viewBox="0 0 64 64"`, şekiller 4–60 aralığında, bütün konturlar `stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"`, düz renk dolgu. Sekme simgesinde zemin konturlu ya da kontursuz olabilir.
- Renkler: `#f59e0b #ffc435 #3b82f6 #2955df #91e5ff #99efe9 #ec4899 #ff5d68 #22c55e #7c3aed #fef6e4 #fffaf0 #1f2937`. Sitenin ana rengi mor `#7c3aed`, zemin krem `#fef6e4`; logo bu ikisiyle uyumlu olmalı.
- Gradyan, gölge, filtre, `<text>`, `<image>`, `<style>`, dış bağlantı yok. Logo dosyası 3 KB'tan, sekme dosyası 1.5 KB'tan küçük.
- Logo 64 px'te ana sayfada, 24 px'te de tanınabilmeli.

## Ekler

`tasarim/gorsel-set/03-marka/atolye/referanslar/`:
- **Ek 1** `ana-sayfa-bugun.png`: bugünkü ana sayfa (logo yerinde şu an 🎲 emoji var).
- **Ek 2** `ayrilmis-simgeler.png`: anlamı sabit simgeler, özel kareler ve arma aileleri (güncel).
- **Ek 3** `onceki-adaylar.png`: önceki logo ve sekme adayları; neden yeniden istendiği yukarıda (yalnız soru + zar anlatıyorlar, "yapma" fikri yok).

## Teslim

Klasör: `tasarim/gorsel-set/03-marka/atolye/`
1. `svg/`: 6 logo (`atolye-a1.svg` … `atolye-c2.svg`) ve 3 sekme simgesi (`sekme-a.svg` … `sekme-c.svg`).
2. `simgeler.md`: her çizim `## dosya-adi` başlığı, bir cümle açıklama ve svg kod bloğu.
3. `karsilastirma.html`:
   - Her logo **ana sayfa başlığı içinde**: krem `#fef6e4` zeminde 64 px logo, altında kalın "Oyun Atölyesi" başlığı, onun altında küçük "Kendi zar ve soru oyununu yap" satırı (yazı HTML'de olsun, SVG'de değil).
   - Her logo 24, 40 ve 64 px'te, beyaz ve `#fff7d6` zeminde.
   - Her sekme simgesi gerçek boyutta (16 px), açık (`#dee1e6`) ve koyu (`#202124`) bir sekme çubuğunda "Oyun Atölyesi" sekme yazısıyla; yanında 32 px büyütülmüş hâli.
   - Altında dosya adı ve her yön için senin önerin; en iyi logo + sekme eşleşmesini ayrıca belirt.
4. Hepsi tek zip: `atolye.zip`.

Teslimden önce kendin kontrol et: her dosya `viewBox="0 0 64 64"`, her kontur 3.8, `<text>` yok, dış bağlantı yok, palet dışı renk yok, boyut sınırları içinde. Emin olmadığın seçenekleri bir cümleyle belirt.
