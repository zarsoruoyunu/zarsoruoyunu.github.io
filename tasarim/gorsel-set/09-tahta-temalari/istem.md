Bu oyun için daha önce kategori, özel kare, arma, şans kartı ve arayüz çizimleri yaptın. Şimdi sıra **tahta temalarında**: oyunun konusuna göre tahtanın havasını değiştiren görünümler. Altı konu, **her konu için 2 seçenek** istiyorum.

Oyuncular 12 yaş civarı öğrenciler. Oyunu telefonda, bilgisayarda ve sınıfta projeksiyonda oynuyorlar.

Proje klasörüne erişebiliyorsan başlamadan önce `tasarim/README.md` ve `tasarim/gorsel-set/00-rapor/GUNCEL-DURUM.md` dosyalarını oku.

Ekler (`09-tahta-temalari/referanslar/`): **Ek 1** bugünkü tahta, bilgisayar (`bugun-bilgisayar.png`). **Ek 2** bugünkü tahta, telefon (`bugun-telefon.png`). İkisinde de dört tahta şekli var: Kare, S, Zikzak, Spiral.

## Konular

| Klasör adı | Konu | Hava |
|---|---|---|
| `buz-a`, `buz-b` | Buz ve kar | kutup, buzdağı, kar tanesi |
| `uzay-a`, `uzay-b` | Uzay | gece göğü, gezegen, yıldız |
| `orman-a`, `orman-b` | Orman | ağaç, yaprak, mantar |
| `deniz-a`, `deniz-b` | Deniz altı | balık, yosun, kabarcık |
| `harita-a`, `harita-b` | Eski harita | parşömen, pusula, kesik çizgili yol |
| `defter-a`, `defter-b` | Defter sayfası | kareli ya da çizgili kâğıt, karalama |

A ve B aynı fikrin iki rengi olmasın. Kompozisyonları ya da havaları gerçekten farklı olsun.

## Her tema üç dosyadır

`klasik/` klasörü örnektir. Her temanın klasöründe aynı adla şu üç dosya olur:

1. **`tema.css`**: yalnız yedi renk. Değişken adlarını değiştirme, yeni kural ekleme.

```css
.tema{
  --cerceve:#3b2f2f;      /* karelerin arası ve kenarı */
  --kare:#ffffff;         /* kategori karelerinin zemini */
  --kare-ozel:#fff7d6;    /* Başlangıç ve Bitiş karelerinin zemini */
  --orta-1:#fff7ed;       /* orta alan ve üst kutu: geçişin ilk rengi */
  --orta-2:#fde68a;       /* orta alan ve üst kutu: geçişin son rengi */
  --yazi:#1f2937;         /* "Sıra: Oyuncu 1" ve olay yazısı */
  --yazi-2:#6b7280;       /* küçük ipucu yazısı */
}
```

2. **`orta.svg`**, `viewBox="0 0 500 500"`: Kare tahtanın orta alanındaki çizim. Üstüne sıra yazısı, zar, "Zar at" düğmesi ve olay yazısı biner. Arka planı saydam bırak, renk geçişi CSS'ten gelir.
3. **`zemin.svg`**, `viewBox="0 0 700 700"`: S, Zikzak ve Spiral tahtada yolun arkasındaki zemin. Bunun arka planı dolu olsun.

## Değişmeyecekler

Kategori renk şeritleri, kare simgeleri, piyonlar, zar, mor "Zar at" düğmesi, yazı tipi ve sayfanın krem arka planı (`#fef6e4`). Bunlar temaların hepsinde aynı kalır.

## Kurallar

- **Yazı her zaman okunur.** `--yazi` ve `--yazi-2`, hem `--orta-1` ve `--orta-2` üzerinde hem de `orta.svg` içindeki **her renk** üzerinde en az 4.5:1 karşıtlık vermeli. Telefonda yazı neredeyse bütün orta alanı kaplar, "yazı oraya gelmez" diye düşünme. Bu yüzden `orta.svg` ton üstüne ton, sakin bir çizimdir. En belirgin parçalar köşelerde ve alt kenarda dursun.
- **Kareler açık renk kalır.** `--kare` beyaz ya da beyaza çok yakın olsun: üstünde `#1f2937` yazı, `#8a7a62` kare numarası ve renkli simgeler var. `--kare-ozel` ondan gözle ayrılsın.
- **Kareler zeminden ayrılır.** `--cerceve` hem kareden hem zeminden belirgin biçimde koyu ya da farklı olsun.
- **`zemin.svg` üç ayrı yolla çalışır.** Zemin 7×7 karelik bir ızgaradır, her kare 100×100. Yol bu karelerin çoğunu örter ve üç tahtada başka kareler açık kalır. Bu yüzden tek büyük manzara çizme. Küçük motifleri ızgara karelerinin ortasına (en çok 75×75), alana dengeli dağıt. Böylece her tahtada birkaçı bütün görünür.
- **Zemindeki motifler oyun simgesi sanılmasın.** Kare simgelerinin (Başlangıç ve Bitiş bayrağı, şans kartı, soru işareti, bariyer, oklar, kalkan arma) ve kategori simgelerinin benzerini koyma. Ok, bayrak ve soru işareti kullanma.
- **Tarz:** düz renk, yuvarlak ve basit biçimler. Zemin motiflerinde simgeler gibi kalın koyu kontur kullanma, yoksa kare simgeleriyle yarışırlar.
- **Teknik:** saf SVG şekilleri. `<text>`, `<image>`, `<style>`, `<script>`, `<filter>`, `<foreignObject>`, dış bağlantı ve animasyon yok. Dosya başına en çok 12 KB, çünkü hepsi tek oyun dosyasına gömülecek. `id` kullanırsan başına tema adını koy (`buz-a-...`).
- Din, siyaset, ülke bayrağı, marka ve bilinen karakter yok.

## Kendin dene

`deneme.html` oyunun gerçek tahtasını dört şekilde, bilgisayar ve telefon boyunda gösterir. Klasörleri `chatgpt/` altına koyup şöyle aç:

`deneme.html?tema=chatgpt/buz-a`

Her temayı burada aç, bak ve sorun gördüğün yeri düzelt. Tarayıcıda açamıyorsan bunu teslim notunda açıkça yaz.

## Teslim

Klasör: `tasarim/gorsel-set/09-tahta-temalari/chatgpt/`

1. 12 tema klasörü (`buz-a` … `defter-b`), her birinde `tema.css`, `orta.svg`, `zemin.svg`.
2. `karsilastirma.html`: 12 tema yan yana, Kare ve Spiral tahtada. Altında tema adı ve her konu için senin önerin.
3. `notlar.md`: her tema için bir cümle fikir ve ölçtüğün en düşük yazı karşıtlığı. Emin olmadığın yerleri de yaz.

Bu klasörün dışında hiçbir dosyayı değiştirme.
