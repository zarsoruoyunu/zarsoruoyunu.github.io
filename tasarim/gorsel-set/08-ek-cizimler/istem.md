Bu oyun için daha önce kategori simgeleri, özel kare simgeleri, arma aileleri ve şans kartı çizimleri çizdin. Şimdi aynı elden, aynı tarzda **üç küçük iş** istiyorum. Başlamadan önce `tasarim/README.md` (özellikle "Simge kullanım kuralı") ve `tasarim/gorsel-set/00-rapor/GUNCEL-DURUM.md` dosyalarını oku.

Ekler (`08-ek-cizimler/referanslar/`): **Ek 1** bugünkü tahta (`tahta-bugun.png`), **Ek 2** anlamı sabit simgeler: özel kareler ve arma (`ayrilmis-simgeler.png`), **Ek 3** bugünkü şans kartı simgesi kütüphanesi (`kart-kutuphanesi.png`).

## 1. Bonus soru karesi için yeni simge · 4 seçenek

Bonus karesine gelen oyuncu rastgele bir kategoriden soru cevaplar; doğru bilirse **2 kat arma** kazanır. Bugün bu karede şimşek var (Ek 2); anlamı tam anlatmıyor. Yeni simgede **soru işareti** olmalı.

Dikkat:
- **"Bonus" duygusu şart.** Tahtadaki her renkli kare zaten bir soru karesi. Yalnız "?" çizersen sıradan soru karesi gibi okunur. Soru işaretine ekstra ödül fikri ekle: parıltı, "2 kat" duygusu veren ikinci bir işaret ya da sıçrayan bir enerji. "2" ya da "x2" gibi rakam ve yazı koyma.
- **Şans karesiyle karışmasın:** Şans karesi yıldızlı iki kart (Ek 2). Yıldızı ana öğe yapma, kart biçimi kullanma.
- **Logoyla karışmasın:** Logo adaylarında da soru işareti var (`03-marka`: soru balonu, soru köşesi). Konuşma balonu ve köşeli kutu içinde soru işareti kullanma.
- Tahtada 24 px'te de tanınmalı.

Dosya adları: `bonus-a.svg`, `bonus-b.svg`, `bonus-c.svg`, `bonus-d.svg`.

## 2. Şans kartı kütüphanesinde eksik genel konular · her biri 2 seçenek

Kart başlığını öğrenci kendisi yazıyor ("Deney patladı!", "Buzul çatladı!", "Treni kaçırdın!"). Kart simgesi başlığın resmi değil, hikâyenin havasını veren bir görsel. Bugünkü 72 çizimlik kütüphane Ek 3'te. Şans kartlarına sık yazılan ama kütüphanede karşılığı olmayan konular:

| Dosya adı | Konu | Fikir |
|---|---|---|
| kaza | Sakarlık, düşme | muz kabuğu |
| kirik | Bir şey kırıldı | çatlak tabak ya da kırık vazo |
| saat | Geç kalma, zaman | çalan çalar saat |
| kilit | Gizem, kapalı kapı, sır | kilit ve anahtar |
| sihir | Sihir, dilek | sihirli değnek ve parıltı |
| buyutec | Aramak, kaybetmek, bulmak | büyüteç |
| tren | Yolculuk | önden ya da yandan tren |
| ucak | Yolculuk, uçuş | uçak |
| gemi | Deniz yolculuğu | gemi ya da yelkenli |
| yemek | Sofra, ziyafet | dolu tabak ya da çorba kâsesi |
| dondurma | Küçük ödül, sevindirici | külah dondurma |
| hapsirik | Hastalık, soğuk algınlığı | mendil ve hapşırık |
| ayakkabi | Koşu, yarış | koşu ayakkabısı |
| mektup | Haber, mesaj | mühürlü mektup |

Dosya adları: `kaza-a.svg`, `kaza-b.svg` … (14 konu × 2 = 28 dosya).

## 3. Otobüs için yeni seçenekler · 3 seçenek

"Otobüsü kaçırdın" kartı için önceki üç çizim beğenilmedi (`02-sans-kartlari`: önden otobüs, yandan otobüs, uzaklaşan otobüs). Daha sevimli, küçükte net bir otobüs dene. Örneğin durakta bekleyen otobüs ya da okul otobüsü gibi.

Dosya adları: `otobus-a.svg`, `otobus-b.svg`, `otobus-c.svg`.

## Kurallar (hepsi için)

- **Tarz:** kategori ve kart çizimleriyle birebir aynı. `viewBox="0 0 64 64"`, şekiller 4–60 aralığında, bütün konturlar `stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"`, düz renk dolgu. Renkler: `#f59e0b #ffc435 #3b82f6 #2955df #91e5ff #99efe9 #ec4899 #ff5d68 #22c55e #7c3aed #fef6e4 #fffaf0 #1f2937`.
- Gradyan, gölge, filtre, `<text>`, `<image>`, `<style>`, dış bağlantı yok. Dosya başına 2 KB'tan küçük.
- **Anlamı sabit simgelere benzeme** (Ek 2): özel kareler (Başlangıç bayrağı, Bitiş bayrağı, Şans kartları, İleri ve Geri okları, Mola'nın duraklat işareti, Tekrar zar at) ve arma aileleri. Kart çizimleri bunların hiçbirine benzememeli; örneğin saat çizimi duraklat işaretine, tren çizimi İleri okuna dönüşmesin.
- Sonuç simgeleri (doğru ✓, yanlış ✗, kupa, madalya) soru ve maç sonucu için ayrıldı; kart konularında kullanma.
- 24 px'te de tanınmalı: az parça, kalın çizgi.

## Teslim

Klasör: `tasarim/gorsel-set/08-ek-cizimler/`
1. `bonus/svg/` (4 dosya), `kartlar/svg/` (28 dosya), `otobus/svg/` (3 dosya).
2. Her alt klasörde `simgeler.md` (her çizim `## dosya-adi` başlığı ve altında svg kod bloğu).
3. `karsilastirma.html`: her çizim 24, 40 ve 64 px'te, beyaz ve `#fff7d6` zeminde. Bonus seçenekleri bugünkü Şans karesi ve logo adaylarının yanında; kart konuları bugünkü kütüphanenin yanında görünsün. Altında dosya adı ve her konuda senin önerin.
4. Hepsi tek zip: `ek-cizimler.zip`.

Teslimden önce kendin kontrol et: her dosya `viewBox="0 0 64 64"`, her kontur 3.8, `<text>` yok, dış bağlantı yok, palet dışı renk yok. Emin olmadığın seçenekleri bir cümleyle belirt.
