# Güncel durum (22 Aralık 2026) · eksikleri çıkarmadan önce oku

`TASARIM-EKSIKLERI.md` bu notun öncesinde yazıldı. Satır numaraları artık geçerli değil; `index.html`'i yeniden oku.

## Yayında olanlar (yeniden planlama)
- **Özel kareler** çizim: Başlangıç `set-1/baslangic-2`, Bitiş `set-1/bitis-1`, Şans `set-1/sans-2`, Bonus `gorsel-set/08-ek-cizimler/bonus/bonus-a` (soru işareti), İleri `set-1/ileri-3`, Geri `set-1/geri-3`, Bekle `mola-claude/bekle-bariyer-kalin`, Tekrar `set-1/tekrar-1` (klasör: `tasarim/ozel-kareler`). Kodda `SQ_SVGS`, çizim `sqIc()`.
- **Arma (puan)** her yerde aynı çizim: puan satırı, Armalar başlığı, soru ödülü, uçan yazı, maç sonu sıralaması, kurallar listesi, Atölye kare seçimi ve sayımı, inceleme. Kodda `ARMA_SETS`, `armaIc()`.
- **Arma seçimi:** Atölye > Kurallar > "Oyunun arması". Aileler: Kanatlı Kalkan (`armalar/kanat`, varsayılan), İznik Lalesi (`turk-armalari/lale`), Selçuklu Yıldızı (`turk-armalari/selcuklu`), Koçboynuzu (`turk-armalari/kilim`), Cevher (`armalar/cevher`). Dosyada `settings.arma` anahtarı; bilinmeyen değer `kanat`.
- Metin olarak kalan yerler bilerek simgesiz: `<option>`, bildirim (toast), kayıt (log), kareye dokununca çıkan açıklama.
- Öğrencinin şans kartına yazdığı/seçtiği emoji (`card.icon`) **değişmedi**; şans penceresindeki büyük kart görseli öğrencinindir.

## Kararlar (değiştirme)
- **Simge kullanım kuralı** (ayrıntı: `tasarim/README.md`): özel kare ve arma çizimleri yalnız kendi yerinde kullanılır, hiçbir seçicide yer almaz. Çizimler tek havuzda, her seçicinin (kategori, şans kartı, oyun simgesi) listesi amacına göre seçilir; kategori listesine olay çizimleri (hediye, yonca, yıldız, zar) girmez.
- **Konu seçimi:** çizim konuları anlamına göre seçilir, emoji listesi ölçü değildir. Öğrenci oyunları (şimdilik iki) ipucudur, yeterli değildir; önceden düşünerek seç: 12 yaşındaki bir çocuk hemen anlar mı (küçükte de), sever mi, sık yazılabilecek bir hikâye türünü karşılıyor mu, elimizdekiyle aynı işi görmüyor mu? Ayrıntı `tasarim/README.md` madde 5. Uçak, yemek, dondurma şimdilik alınmadı (yolculuk için tren, gemi, otobüs; ödül için hazine, hediye var).
- `gorsel-set/01-ozel-kareler` kullanılmayacak (yukarıdaki seçimlerle çelişiyor: Zar Mührü arması, hediye kutusu şans).
- **Kullanılmayacak simgeler:** Türk bayrağı ve ay-yıldız (`ay-yildiz` seti, `turk-armalari/ay-yildiz`), Bozkurt, Çift Başlı Kartal. Gerekçe: resmî/siyasi simge, okul platformu, puan olarak kazanılıp kaybedilmesi uygunsuz.
- **Tarz:** kategori simgeleriyle aynı (64×64, kontur `#1f2937` 3.8, düz renk, palet). İnce tek renk çizgi simgeler (`06-arayuz`) sıcak/oyun gibi tasarım dilinden uzaklaşıp "kurumsal panel" görünümüne kayıyor; arayüz düğmeleri için önerilmedi.
- Öğrenci oyunlarının içeriği (soru, metin, öğrencinin seçtiği emoji) öğretmen onayı olmadan değiştirilmez. Çizim gösterimi dosyayı değiştirmeden yapılmalı (doğrulanmış anahtar + emoji yedeği, kategori `svg` alanı gibi).
- **Ad (21 Aralık):** sitenin adı **Oyun Atölyesi** (prototip adı, nihai değil; ürün de nihai değil), oyun türünün adı **Zar ve Soru**. Logoda yazı/harf yok, ad değişse de kullanılabilmeli. Oyun hazırlama ekranının adı "Atölye". Logo: **Kalem taç** (`03-marka/atolye/claude-seti`), Zar ve Soru simgesi: **soru kartı + zar** (`03-marka/set-3/svg/ikili-3.svg`; ikisi de sabit anlamlı, seçicilerde yer almaz); yeni logo seti istenmeyecek.
- Oyun tek HTML dosyası, internetsiz çalışır; çizimler dosyaya gömülür, dış istek yok.

## Açık kalanlar (öneri sırası)
1. ~~Şans kartı simgeleri~~ yayında: kart simgesi kütüphanesi (`CARD_GROUPS`, 81 çizim: 30 kart çizimi + kategori + oyun simgesi, 6 sekme). Kartta `svg` anahtarı (`kat-`/`oyun-` ön ekli olabilir) + `icon` yedek emoji; anahtarsız eski kartlarda tanınan emoji çizimle gösterilir. Seçilen 21: hazine-2, gunes-1, delik-cep-3, ruzgar-3, pusula-3, bilgi-1, paylas-2, pasta-1, ari-2, yagmur-1, balon-3, nazar-3, otobus-3 (sonra durakta otobüsle yenilendi), cay-1, bayram-2, tekrar-1, mola-1, simsek-2, yonca-3, hortum-2, hediye-1. Eksik genel konular (kaza, saat, sihir, gizem, yolculuk, yemek) için yeni çizim istenecek.
2. ~~Oyun simgesi~~ yayında (kapak kütüphanesi). Marka: ilk adaylar (`03-marka`, set-2, set-3) yalnız soru + zar anlattığı için bırakıldı; "Oyun Atölyesi" için **Kalem taç** seçildi (21 Aralık), yayında (21 Aralık).
3. Soru ve maç sonuçları (`05-sonuclar`): yayında (21 Aralık). Seçilen 11 çizim `05-sonuclar/secilen/svg`: taş tik/çarpı, kalem roket, kâğıt uçak, kalemli kupa, iki yıldızlı basamak, çalan mor saat (Claude); göz ve Turnuva madalyaları (ChatGPT). Animasyon yok: verilecekse hepsine birlikte verilir.
   Boş ekranlar (`07-bos-durumlar`): yayında (22 Aralık). Seçilen 6 çizim `07-bos-durumlar/secilen/svg`: açık kutu, üç renkli kutu, üç noktalı büyüteç + dışında kesik soru işareti, krem soru kartı, mor-sarı şans kartları (Claude); üstü çizili kablosuz (ChatGPT, Sahne). Kesik çizgi "eksik", yeşil + "ekle" demek. Yeni set istenmeyecek.
4. "Kendi oyununu yap" düğmesi: yayında (22 Aralık), "Yolunu çiz" (`06-arayuz/claude/ana-dugme/yolunu-ciz.svg`; aslı `06-arayuz/oyun-yolu/svg/yeni.svg`). Soru yazarken ve İnceleme'de maçtaki tik ve çarpı da yayında (22 Aralık).
5. Arayüz simgeleri: yayında (22 Aralık), kontrol listesinin üç işaretiyle birlikte. Seçilen 36 çizim `06-arayuz/claude/renkli-baski-tamam/svg`: ChatGPT "Renkli baskı" ve ekleri; "Sınıfın oyunları", Kurallar, Oyunlarım ve Sorular simgeleri Claude. Kodda `UI_SVGS`. Yeni set istenmeyecek. İlk set ince çizgili olduğu için alınmadı.
- "Herkese ver / Herkesten al": 22 Aralık'ta beş ailede yenilendi ("Akış", `tasarim/ozel-kareler/armalar/ver-al/secilen/`). Bilinen sınır: telefonda piyon karedeyken "ver" okları piyonun arkasında kalır.
