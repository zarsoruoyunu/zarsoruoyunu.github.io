# Tasarım klasörü

Oyunun simge ve görünüm çalışmaları. Çizimler ChatGPT'den, değerlendirme ve oyuna yerleştirme Claude'dan.
**Bu klasör siteye gitmez:** site yalnız oyun, galeri ve öğrenci rehberinden kurulur (`.github/scripts/galeri.py`).
Oyuna giren simgeler `index.html`'in içine gömülüdür; buradaki dosyalar kaynak ve arşivdir.

## kategori-simgeleri/ (tamamlandı, oyunda)
Atölye'deki 40 çizim kategori simgesi (18 Aralık 2026, `c2b4f30`).
- `set-1` … `set-4`: ChatGPT'nin teslim ettiği setler (her birinde `svg/`, `simgeler.md`, zip, önizleme).
- `secim/`: seçilen 40 simge ve gerekçesi (`SECIM.md`), liste görselleri.

## ozel-kareler/ (devam ediyor)
Tahtadaki özel kareler (Şans, Bonus, Arma kazan…) ve oyunun puanı "arma" için çizimler. Başlangıç sayfası: `karsilastirma.html`.
- `referanslar/`: ChatGPT'ye verilen istem (`istem.md`, PDF) ve ekleri.
- `set-1`, `set-2`: 12 özel kare, her biri 6 seçenek (1–3 ve 4–6).
- `armalar/`: arma için 6 aile (Zar Mührü, Cevher, Başarı Rozeti, Piyon Nişanı, Keşif Taşı, Kanatlı Kalkan); her ailede arma, kazan, kaybet, herkese ver, herkesten al.
- `degerlendirme/`: Claude'un karşılaştırma görselleri ve seçimlerin gerçek tahtadaki hâli.

## ui-ux-analizi/
ChatGPT'ye yaptırılan UI/UX incelemesinin istemi ve ekli PDF'i. Gelen rapor: `E:\Zar ve Soru Oyunu\Raporlar\`.
