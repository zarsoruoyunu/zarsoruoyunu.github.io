# Tematik oyun kapakları

index.html dosyasını aç. Konu seç, çizime dokun ve oyunun adını yazarak galeride nasıl duracağını dene. Başlık boşsa örnek oyun adı kullanılır. Listeme ekle düğmesi seçimini kaydeder. Seçtiklerim bölümünden listeyi indirebilirsin.

## Tasarım notu

Bu setteki adaylar kapak seçicisine yöneliktir. Özel kareler, armalar ve sonuç simgeleri ayrılmıştır. Küçük boyut önizlemesi kucuk-boyut.png dosyasındadır. Öğrencilerle tanıma testi yapılmadı.

Dört oyun için öneriler aşağıda. Diğer adlar hayalî örnekler. Öğrencilerin mevcut seçimleri korunur.

- Kavram Yanılgısı → [Işık prizması](svg/prizma.svg)
- Türkiye Turu → [Boğaz Köprüsü](svg/bogaz.svg)
- Kutup Araştırmacısı → [Kutup araştırmacısı](svg/kasif.svg)
- Doğa Dedektifi → [İzci dürbünü](svg/izci.svg)

## Claude için

katalog.json içinde id, name, example, cat ve file alanları bulunur. id kapak anahtarıdır. Yalnız doğrulanmış anahtara karşılık gelen sabit SVG kullanılmalı. Anahtar yoksa mevcut oyun emojisi korunmalı. Galeri ve çevrimdışı sürüm aynı anahtarı taşımalı. Örnek oyun adları otomatik atama için kullanılmamalı.
