# Oyun dosyasının biçimi

İndirilen her oyun, sayfanın kendisi ile oyunun verisidir. Veri `<script id="game-data" type="application/json">` içinde durur; aynı veri `.json` dosyası olarak da açılabilir. Okunan her dosya `index.html` içindeki `normalizeGame()` işlevinden geçer: eksik alan varsayılanla dolar, uzun yazı kesilir, bilinmeyen alan ve anahtar atılır.

## Oyun

| Alan | İçerik | Sınır ve varsayılan |
|---|---|---|
| `format` | Biçim sürümü | `3` |
| `id` | Oyunun kimliği | en çok 40 karakter; yoksa üretilir |
| `updatedAt` | Son değişiklik zamanı | sayı, ms |
| `title` | Ad | 40 karakter |
| `emoji` | Yedek oyun simgesi | varsayılan 🎲 |
| `cover` | Oyun simgesi çizimi (isteğe bağlı) | yalnız `COVER_KEYS`; tanınmazsa atılır |
| `subtitle` | Açıklama | 80 karakter |
| `authors` | Hazırlayanlar | 120 karakter; soyadı yazılmaz |
| `shape` | Tahta: `square` (24 kare), `s` (25), `zigzag` (31), `spiral` (31) | varsayılan `square` |
| `categories` | Kategoriler | en çok 6 |
| `squares` | Kareler, sırayla | sayı tahtaya uymazsa uydurulur |
| `cards` | Şans kartları | en çok 24 |
| `extraRules` | Ekstra kurallar | 1000 karakter |
| `settings` | Kurallar | aşağıda |
| `origin` | Kopyalandığı oyunun kimliği (isteğe bağlı) | 40 karakter |

## Kategori ve soru
`{ name, icon, svg?, color, questions }`: ad 16 karakter, `icon` yedek emoji, `svg` yalnız `CAT_SVGS` anahtarı, `color` `#rrggbb`, en çok 80 soru.

Soru: `{ q, a, wrong, type? }`. Soru 300, cevap 120 karakter, en çok 3 yanlış cevap. **Yanlış cevap yoksa soru açık uçludur.**

`type` yalnız yarım kalmış soruda bulunur, çünkü tamamlanmış sorunun türü yanlış cevaplarından anlaşılır:
- `"mc"`: soru ve doğru cevap var, çoktan seçmeli seçilmiş ama yanlış cevap yok.
- `"open"`: açık uçlu seçilmiş ama soru ya da doğru cevap eksik.
- Öteki her durumda alan yazılmaz, okunurken de atılır. Alanı olmayan eski dosyalar eskisi gibi okunur.

**Hangi soru oyunda çıkar?** Soru ve doğru cevap dolu olmalı; çoktan seçmelide en az bir geçerli yanlış cevap olmalı. Doğru cevapla ya da başka bir yanlış cevapla aynı olan şık maçta gösterilmez (karşılaştırırken baş, son ve fazla boşluklar atılır, Türkçe küçük harfe çevrilir). Kodda `qValid()`, `qWrongs()`, `qProblem()`.

## Kare
- `{ "type": "q", "cat": 0 }`: kategori sorusu, `cat` kategorinin sırası.
- `start`, `finish`, `chance`, `empty`: başka alan almaz. İlk kare her zaman `start`; `square` dışındaki tahtalarda son kare `finish`.
- Etkiler: `bonusQ`, `skip`, `again` sayı almaz; `gain`, `lose`, `forward`, `back`, `giveEach`, `takeEach` `n` alır (1–6).
- Eski adlar okunur: `bonus` → `bonusQ`, `rest` → `skip`.

## Şans kartı
`{ icon, svg?, title, text, effect, n }`: başlık 40, hikâye 160 karakter, `effect` yukarıdaki etkilerden biri, `n` 1–6.
`svg` yalnız `CARD_GROUPS` içindeki anahtarlar: düz ad kart çizimi, `kat-` kategori çizimi, `oyun-` oyun çizimi.

## Kurallar (`settings`)

| Alan | Değerler | Varsayılan |
|---|---|---|
| `target` | 5, 8, 10, 12, 15, 20, 25, 30 | 10 |
| `reward` | 1–3 arma | 1 |
| `timer` | 0 (süresiz), 20, 30, 45, 60, 90 sn | 30 |
| `lapBonus` | 0–2 arma | 1 |
| `arma` | `kanat`, `lale`, `selcuklu`, `kilim`, `cevher` | `kanat` |
| `tema` (isteğe bağlı) | `buz`, `uzay`, `orman`, `deniz`, `harita`, `defter`, `gok`, `dino` | Klasik; Klasik'te alan hiç yazılmaz |

## Sunuculu sürüme aktarırken
Sunucu doğrulaması `cover`, kategori ve kart `svg`, yarım sorudaki `type`, `settings.arma` ve `settings.tema` alanlarını silmemeli, yalnız tablodaki anahtarlara izin vermeli. `icon` ve `emoji` yedek olarak kalmalı. `target` burada listedeki sayılardan biridir; sunucu 5–30 arasındaki her sayıyı kabul ediyorsa listeye uydurulmalı. `timer` eksikse 30 sayılır, `0` süresiz demektir; ikisi karıştırılmamalı. Bekleyenlerin listesi: [SURUM-NOTLARI.md](../SURUM-NOTLARI.md).
