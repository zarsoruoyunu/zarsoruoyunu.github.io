Sen çocuklara yönelik oyunlar için simge çizen deneyimli bir illüstratörsün. Daha önce bu oyun için 40 kategori simgesi çizdin (ekteki "40 simge" görseli). Şimdi aynı elden, aynı tarzda **özel kare simgeleri** çizmeni istiyorum.

## Oyun
**Zar ve Soru Oyunu** (https://zarsoruoyunu.github.io/): ortaokul öğrencilerinin (yaklaşık 12 yaş) kendi kutu oyununu kurduğu bir web oyunu. Oyuncular zar atar, tahtada ilerler. Renkli karelerde soru cevaplanır; **özel karelerde** bir şey olur (arma kazanma, geri gitme, mola gibi). "Arma", oyunun puanıdır: kalkan biçiminde bir rozet. Hedef armaya ilk ulaşan kazanır. Telefonda, bilgisayarda ve sınıfta projeksiyonda oynanır.

Ekteki tahta görüntülerinde durum şu: kategori kareleri senin çizdiğin simgeleri kullanıyor, özel kareler ise hâlâ sistem emojisi (🎁 ⭐ 🛡️ 🕳️ 💨 🧭 😴 🔁 🤝 🎂 🚩 🏁). Emojiler cihaza göre farklı görünüyor ve çizimlerle uyumsuz. Bunları değiştireceğiz.

## Çizilecek 12 simge
Her biri için **3 seçenek** çiz. Ad ve açıklama oyundaki anlamıdır; "fikir" sütunu yalnız öneridir, daha iyisini bulursan onu çiz.

| Dosya adı | Kare | Oyunda ne olur | Fikir | Şimdiki emoji |
|---|---|---|---|---|
| baslangic | Başlangıç | Oyuncuların başladığı kare | bayrak, start çizgisi | 🚩 |
| bitis | Bitiş | Yolun son karesi | damalı bayrak, kupa | 🏁 |
| sans | Şans kartı | Rastgele bir şans kartı çekilir | hediye kutusu, soru işaretli kart, kart destesi | 🎁 |
| bonus | Bonus soru | Rastgele soru; doğru cevap 2 kat arma | yıldız, parlayan soru balonu | ⭐ |
| arma-kazan | Arma kazan | Oyuncu arma kazanır | arma (kalkan) + artı ya da yukarı ok | 🛡️ |
| arma-kaybet | Arma kaybet | Oyuncu arma kaybeder | çatlak arma + eksi ya da aşağı ok, delik | 🕳️ |
| ileri | İleri git | Birkaç kare ileri gider | hızlı çift ok, rüzgâr, roket | 💨 |
| geri | Geri git | Birkaç kare geri gider | dönüş oku, geri çift ok | 🧭 |
| mola | Mola | Bir tur bekler | uyuyan yüz, Zzz, kum saati, bank | 😴 |
| tekrar | Tekrar zar at | Bir kez daha zar atar | zar + dönen ok | 🔁 |
| herkese-ver | Herkese arma ver | Diğer her oyuncuya arma verir | eller arasında arma, dağılan armalar | 🤝 |
| herkesten-al | Herkesten arma al | Diğer her oyuncudan arma alır | ortada toplanan armalar, pasta/kutlama | 🎂 |

"Boş kare" için simge istemiyorum; boş kalacak.

## Tarz (kategori simgeleriyle birebir aynı olmalı)
- `viewBox="0 0 64 64"`, şekiller 4–60 aralığında kalsın.
- Bütün konturlar `stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"`.
- Düz renk dolgu; gradyan, gölge, filtre, desen, `<text>`, `<image>`, dış bağlantı yok.
- Renkler senin 40 simgede kullandığın paletten: `#f59e0b #ffc435 #3b82f6 #2955df #91e5ff #99efe9 #ec4899 #ff5d68 #22c55e #7c3aed #fef6e4 #fffaf0 #1f2937`.
- Az parça, kalın çizgi: simge **24 px** boyutunda da tanınmalı (telefonda kareler küçük).
- Örnek olarak iki eski simgen:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<circle cx="32" cy="32" r="28" fill="#fef6e4" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path fill="none" d="M32 5V10M32 54V59M5 32H10M54 32H59" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path fill="#ec4899" d="M15 49L25 25L49 15L39 39Z" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path fill="#3b82f6" d="M15 49L25 25L39 39Z" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path fill="#99efe9" d="M13 10H51Q51 24 37 32Q51 40 51 54H13Q13 40 27 32Q13 24 13 10Z" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path fill="#f59e0b" d="M18 19H46L32 32ZM16 53L32 40L48 53Z" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="9" y="4" width="46" height="8" rx="3" fill="#f59e0b" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="9" y="52" width="46" height="8" rx="3" fill="#f59e0b" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## Dikkat edilecekler
- **Aile birliği:** "arma" dört simgede geçiyor (kazan, kaybet, herkese ver, herkesten al). Dördünde de aynı arma (kalkan) çizimini kullan; fark yalnız eklenen işarette olsun. İleri ve geri de birbirinin eşi gibi dursun.
- **Sayı ve yazı koyma.** Kaç arma ya da kaç kare olduğu karenin altında zaten yazıyor ("+2 arma", "3 ileri"). Artı (+) ve eksi (−) gibi işaretler serbest.
- **Yalnız renge güvenme:** kazan ve kaybet, renk körü bir çocuk için de biçimden ayırt edilmeli (artı/eksi, yukarı/aşağı ok, sağlam/çatlak).
- **Yön:** tahtada yol bazen sağa, bazen sola, yukarı ya da aşağı gidiyor. Bu yüzden ileri ve geri simgeleri tahtadaki yönü değil "ileri sar / geri sar" fikrini anlatsın.
- **Zemin:** özel kareler beyaz bir karenin üstünde, karenin tepesinde mor bir şerit (`#a855f7`) var. Başlangıç ve bitiş daha büyük, açık sarı (`#fff7d6`) bir kare. Simgeler iki zeminde de net görünmeli; simgenin kendisini mor yapmana gerek yok.
- **Kategori simgeleriyle karışmasın:** tahtada yan yana duracaklar. Özel kare simgeleri "bir şey olur" duygusu versin, bir ders konusu gibi görünmesin.

## Teslim
Daha önceki setlerde olduğu gibi:
1. Her seçenek ayrı dosya: `sans-1.svg`, `sans-2.svg`, `sans-3.svg` … (yukarıdaki dosya adlarıyla; 12 × 3 = 36 dosya).
2. Hepsini tek dosyada toplayan `simgeler.md` (her biri `## sans-1` başlığı ve altında svg kod bloğu).
3. `karsilastirma.html`: her simge yan yana, **24, 40 ve 64 px** boyutlarında, beyaz ve `#fff7d6` zemin üzerinde. Altında dosya adı yazsın.
4. Hepsi tek bir zip: `ozel-kare-simgeleri.zip`.

Teslimden önce kendin kontrol et: her dosya `viewBox="0 0 64 64"`, her kontur 3.8, `<text>` yok, dış bağlantı yok, dosya başına 2 KB'tan küçük. Emin olmadığın bir seçenek varsa bir cümleyle belirt.
