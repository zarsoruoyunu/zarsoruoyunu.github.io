# Tasarım klasörü

Oyunun simge ve görünüm çalışmaları. Çizimler ChatGPT'den, değerlendirme ve oyuna yerleştirme Claude'dan.
**Bu klasör siteye gitmez:** site yalnız oyun, galeri ve öğrenci rehberinden kurulur (`.github/scripts/galeri.py`).
Oyuna giren simgeler `index.html`'in içine gömülüdür; buradaki dosyalar kaynak ve arşivdir.

## Simge kullanım kuralı (Derman ile kararlaştırıldı, 20 Aralık 2026)

1. **Anlamı sabit simgeler yalnız kendi yerinde kullanılır, hiçbir seçicide yer almaz.** Bunlar: özel kare çizimleri (Başlangıç, Bitiş, Şans destesi, Bonus şimşeği, İleri, Geri, Mola'nın duraklat işareti, Tekrar zar at) ve arma aileleri (arma, kazan, kaybet, herkese ver, herkesten al). Bir grup "Spor" kategorisine duraklat işaretini koyarsa, tahtada o kareyi gören öğrenci "burada bekleyeceğim" sanır; yazının gizlendiği küçük telefon karelerinde bu daha da kötü olur.
2. **Çizimler tek havuzda durur, ama her seçicinin listesi amacına göre seçilir.**
   - Kategori listesi: ders ve konu anlatan çizimler. Hediye, yonca, yıldız, zar gibi "olay" çizimleri girmez (tahtada özel kare sanılabilir).
   - Şans kartı listesi: olaylar ağırlıklı, konu çizimleri de olabilir (kart görseli tahtada değil, yalnız şans penceresinde görünür).
   - Oyun simgesi listesi: oyunu temsil eden kapak çizimleri.
3. Aynı çizimin bir oyunda hem kategori hem kart simgesi olması sorun değildir; ikisi aynı yerde görünmez.
4. Listede olmayan bir şey için öğrenci emoji yazabilir; tanınan emoji varsa aynı anlamdaki çizim gösterilir, dosya değişmez.
5. **Çizim konuları anlamına göre seçilir; emoji listesi ölçü değildir.** Öğrencilerin yazdığı oyunlar (şimdilik iki tane) bir ipucudur ama yeterli değildir; her zaman çocuklardan geri bildirim alamayız. Bu yüzden önceden düşünerek seçeriz. Bir çizim şu sorulara "evet" diyorsa kütüphaneye girer:
   - Ortaokul öğrencisi (yaklaşık 12 yaş) ne olduğunu hemen anlar mı, küçük boyutta da?
   - Sever mi; oyunu daha canlı, daha eğlenceli gösterir mi?
   - Şans kartlarına ve sınıfta yapılan oyunlara sık yazılabilecek bir hikâye türünü (iyi şans, kötü şans, kaza, yolculuk, keşif, gizem, doğa olayı, bilim…) karşılıyor mu?
   - Elimizdeki bir çizimle aynı işi görmüyor mu, anlamı sabit simgelere benzemiyor mu?

   Emoji eşlemesi yalnız eski oyunlar için köprüdür; neyin çizileceğini belirlemez (örnek: hapşıran yüz ve koşu ayakkabısı bu yüzden alınmadı).

## kategori-simgeleri/ (tamamlandı, oyunda)
Atölye'deki 40 çizim kategori simgesi (18 Aralık 2026, `c2b4f30`).
- `set-1` … `set-4`: ChatGPT'nin teslim ettiği setler (her birinde `svg/`, `simgeler.md`, zip, önizleme).
- `secim/`: seçilen 40 simge ve gerekçesi (`SECIM.md`), liste görselleri.

## ozel-kareler/ (tamamlandı, oyunda)
Tahtadaki özel kareler (Şans, Bonus, Arma kazan…) ve oyunun puanı "arma" için çizimler. Başlangıç sayfası: `karsilastirma.html`.
- `referanslar/`: ChatGPT'ye verilen istem (`istem.md`, PDF) ve ekleri.
- `set-1`, `set-2`: 12 özel kare, her biri 6 seçenek (1–3 ve 4–6).
- `armalar/`: arma için 6 aile (Zar Mührü, Cevher, Başarı Rozeti, Piyon Nişanı, Keşif Taşı, Kanatlı Kalkan); her ailede arma, kazan, kaybet, herkese ver, herkesten al.
- `degerlendirme/`: Claude'un karşılaştırma görselleri ve seçimlerin gerçek tahtadaki hâli.

## ui-ux-analizi/
ChatGPT'ye yaptırılan UI/UX incelemesinin istemi ve ekli PDF'i. Gelen rapor: `E:\Zar ve Soru Oyunu\Raporlar\`.

## gorsel-set/ (devam ediyor)
ChatGPT'nin eksik tasarımlar seti: şans kartı çizimleri (oyunda, kart simgesi kütüphanesi), oyun simgeleri, logo, sonuç simgeleri, boş ekranlar, arayüz taslakları. Güncel durum ve kararlar: `gorsel-set/00-rapor/GUNCEL-DURUM.md`.

Depoya bilerek konmayanlar: `ozel-kareler/ay-yildiz/` ve `ozel-kareler/turk-armalari/` (bayrak, ay-yıldız ve Bozkurt çizimleri içerir; kullanılmayacak). Kullanılan Lale, Selçuklu Yıldızı ve Koçboynuzu çizimleri oyunun içine gömülüdür.

