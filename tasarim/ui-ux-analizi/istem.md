Sen deneyimli bir UI/UX tasarımcısı ve eğitim teknolojisi uzmanısın. Aşağıdaki web oyununu tasarım ve kullanılabilirlik açısından incelemeni istiyorum.

## Ürün
**Zar ve Soru Oyunu** (https://zarsoruoyunu.github.io/): ortaokul öğrencilerinin (yaklaşık 12 yaş) kâğıtta tasarladığı kutu oyununu telefonda ve bilgisayarda oynanabilir hâle getiren bir web sitesi. Hesap, kurulum ya da şifre yok.
- **Öğrenciler** "Oyun Atölyesi"nde 6 adımda kendi oyunlarını kurar: Oyun bilgisi → Sorular (kategoriler, çizim simgeler, renkler, sorular) → Tahta (şekil ve kareler) → Şans kartları → Kurallar → Kaydet ve paylaş. Bitince "Oyunumu indir" ile tek bir dosya alıp öğretmene gönderirler.
- **Oyun:** 2–6 oyuncu (sınıfta takımlar) sırayla zar atar; geldikleri karede soru cevaplar ya da kartın dediğini yapar. Hedef armaya ilk ulaşan kazanır. Sınıfta tek bilgisayar ve projeksiyonla da oynanır.
- **Öğretmen** gelen oyunu "İncele" ekranında oynamadan kontrol eder; onayladıkları "Sınıfın oyunları" galerisine konur.
- Kullanıldığı yerler: öğrencinin telefonu, okul bilgisayarı, akıllı tahta ve projeksiyon.

## Değiştirilmeyecek kararlar
- Tasarım dili: krem zemin `#fef6e4`, mor vurgu `#7c3aed`, Nunito yazı tipi, 2 px sıcak çerçeveler, altı gölgeli "basılabilir" düğmeler, kategori renkleri. "Kurumsal panel" gibi görünmemeli; sıcak, oyun gibi kalmalı.
- Tek bir HTML dosyası; internetsiz de çalışır, dış adrese istek yapmaz. Ağır kütüphane ya da dış kaynak önerme.
- Kategori simgeleri yeni eklendi: aynı stilde çizilmiş 40 SVG simge (koyu çerçeveli, düz renkli). Öğrenci istersen emoji de yazabiliyor.

## Senden istediğim
Ekran görüntülerine (ve açabiliyorsan siteye) bakarak şu ekranları incele:
1. Ana ekran (Oyunlarım, Sınıfın oyunları galerisi, Örnek oyun, Kendi oyununu yap)
2. Oyun Atölyesi'nin 6 adımı, özellikle kategori ve simge seçimi ile tahta düzenleme
3. Oyun ekranı: tahta, zar, armalar paneli, "Kareler" listesi, soru penceresi, şans kartı
4. İnceleme ekranı ve kontrol listesi
5. Telefon (yaklaşık 390 px), dizüstü (1280 px) ve projeksiyon (1920 px) görünümleri

Her ekranda şunlara bak: görsel hiyerarşi ve okunabilirlik (12 yaş ve projeksiyonda uzaktan okuma), tutarlılık (simgeler, düğmeler, boşluklar, renkler), dokunma hedefleri ve telefonda kullanım, ilk kez kullanan bir öğrencinin takılabileceği yerler, metinlerin anlaşılırlığı (Türkçe, çocuk dili), erişilebilirlik (kontrast, renk körlüğü, klavye ile kullanım), boş ve hata durumları.

## Çıktı biçimi
- Önce 3–5 cümlelik genel değerlendirme: en güçlü yanlar ve en önemli 3 sorun.
- Sonra bir tablo: **Ekran | Sorun | Neden önemli | Öneri | Öncelik (Yüksek/Orta/Düşük) | Zahmet (Az/Orta/Çok)**. En önemliler üstte.
- Öneriler somut olsun: hangi öğe, ne değişsin (ölçü, renk kodu, metin önerisi gibi). "Daha modern yap" gibi genel ifadeler kullanma.
- Emin olmadığın yerleri "varsayım" diye işaretle; ekranda görmediğin bir şeyi görmüş gibi yazma.
- En sonda "hızlı kazanımlar" listesi: az zahmetle büyük fark yaratacak en fazla 5 madde.

Ekran görüntülerini aşağıya ekliyorum.
