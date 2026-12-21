# Oyun Atölyesi · Sınıf seti

Her aile bir site, oyun türü ve sekme simgesi içerir. İsimler yalnızca HTML önizlemesinde gösterilir.

## atolye-defter

Spiralli bir defterin kapağındaki piyon, öğrencinin kendi oyununu yazmasını anlatıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect transform="rotate(-7 32 32)" x="12" y="10" width="41" height="45" rx="8" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path transform="rotate(-7 32 32)" d="M39 12H46V22L42 19L39 22Z" fill="#ffc435"/>
<path transform="rotate(-7 32 32)" d="M9 21H18M9 32H18M9 43H18" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path transform="rotate(-7 32 32)" d="M24 43Q30 38 30 32A7 7 0 1 1 38 32Q38 38 44 43ZM23 45H45V49H23Z" fill="#fffaf0"/>
</svg>
```

## zar-soru-defter

Aynı defterde piyonun yerini üç noktalı zar alıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect transform="rotate(-7 32 32)" x="12" y="10" width="41" height="45" rx="8" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path transform="rotate(-7 32 32)" d="M39 12H46V22L42 19L39 22Z" fill="#ffc435"/>
<path transform="rotate(-7 32 32)" d="M9 21H18M9 32H18M9 43H18" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect transform="rotate(9 36 35)" x="25" y="24" width="22" height="22" rx="5" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle transform="rotate(9 36 35)" cx="31" cy="30" r="2.2" fill="#1f2937"/>
<circle transform="rotate(9 36 35)" cx="36" cy="35" r="2.2" fill="#1f2937"/>
<circle transform="rotate(9 36 35)" cx="41" cy="40" r="2.2" fill="#1f2937"/>
</svg>
```

## sekme-defter

Defterin spirali ile piyon, küçük boyutta iki ayrı renk olarak kalıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="9" y="4" width="50" height="56" rx="13" fill="#7c3aed"/>
<path d="M4 16H20V23H4ZM4 30H20V37H4ZM4 44H20V51H4Z" fill="#ffc435"/>
<path d="M24 43L31 30A9 9 0 1 1 41 30L49 43ZM23 46H50V51H23Z" fill="#fffaf0"/>
</svg>
```

## atolye-deney

Oyun parçaları bir deney şişesinde karışıyor. Kuralları kurup denemek de oyunun parçası.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M24 11H40V26L56 48Q60 56 49 56H15Q4 56 8 48L24 26Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M17 36Q24 32 32 36T47 36L56 48Q60 56 49 56H15Q4 56 8 48Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="21" y="8" width="22" height="7" rx="3" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect transform="rotate(19 25 45)" x="19" y="39" width="12" height="12" rx="2" fill="#ffc435"/>
<circle cx="40" cy="47" r="4.5" fill="#99efe9"/>
<circle cx="25" cy="45" r="2.4" fill="#7c3aed"/>
<circle cx="32" cy="25" r="4" fill="#7c3aed"/>
<circle cx="12" cy="19" r="4" fill="#7c3aed"/>
</svg>
```

## zar-soru-deney

Mor sıvının içinden çıkan zar, tasarlanan oyunun deneme turunu simgeliyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M24 11H40V26L56 48Q60 56 49 56H15Q4 56 8 48L24 26Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M17 36Q24 32 32 36T47 36L56 48Q60 56 49 56H15Q4 56 8 48Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="21" y="8" width="22" height="7" rx="3" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect transform="rotate(-12 32 39)" x="21" y="28" width="22" height="22" rx="5" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle transform="rotate(-12 32 39)" cx="27" cy="34" r="2.2" fill="#1f2937"/>
<circle transform="rotate(-12 32 39)" cx="32" cy="39" r="2.2" fill="#1f2937"/>
<circle transform="rotate(-12 32 39)" cx="37" cy="44" r="2.2" fill="#1f2937"/>
</svg>
```

## sekme-deney

Sarı şişe ağzı ve beyaz gövde, mor zeminde deney fikrini koruyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="4" width="56" height="56" rx="14" fill="#7c3aed"/>
<path d="M25 15H39V27L52 46Q54 51 47 51H17Q10 51 12 46L25 27Z" fill="#fffaf0"/>
<rect x="20" y="11" width="24" height="7" rx="3" fill="#ffc435"/>
<rect transform="rotate(15 32 39)" x="26" y="33" width="12" height="12" rx="2" fill="#7c3aed"/>
</svg>
```

## atolye-masa

İki farklı piyon aynı masayı paylaşıyor. Bu işaret oyunu birlikte kuran sınıfı temsil ediyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M7 41L32 29L57 41V48L32 57L7 48Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M7 41L32 29L57 41L32 50Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M32 50V57" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M9 40Q21 25 15 23A9 9 0 1 1 27 23Q21 25 33 40Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M31 40Q43 25 37 23A9 9 0 1 1 49 23Q43 25 55 40Z" fill="#ff5d68" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## zar-soru-masa

Oyuncunun hemen yanına yerleşen zar, oyunun türünü gösteriyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M7 41L32 29L57 41V48L32 57L7 48Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M7 41L32 29L57 41L32 50Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M32 50V57" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M9 40Q21 25 15 23A9 9 0 1 1 27 23Q21 25 33 40Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect transform="rotate(13 43 26)" x="32" y="15" width="22" height="22" rx="5" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle transform="rotate(13 43 26)" cx="38" cy="21" r="2.2" fill="#fffaf0"/>
<circle transform="rotate(13 43 26)" cx="43" cy="26" r="2.2" fill="#fffaf0"/>
<circle transform="rotate(13 43 26)" cx="48" cy="31" r="2.2" fill="#fffaf0"/>
</svg>
```

## sekme-masa

Masanın ortak tabanı ve iki piyon, sekmede üç düz şekle dönüşüyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="4" width="56" height="56" rx="14" fill="#7c3aed"/>
<path d="M10 39L17 27A8 8 0 1 1 25 27L31 39Z" fill="#ffc435"/>
<path d="M33 39L39 27A8 8 0 1 1 47 27L54 39Z" fill="#99efe9"/>
<rect x="13" y="43" width="38" height="7" rx="3" fill="#fffaf0"/>
</svg>
```
