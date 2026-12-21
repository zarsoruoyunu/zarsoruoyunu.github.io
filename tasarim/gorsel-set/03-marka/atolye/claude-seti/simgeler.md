# Oyun Atölyesi · Claude seti

Her ailede site (`atolye-`), oyun türü (`zar-soru-`) ve sekme (`sekme-`) simgesi var. Karşılaştırma: `onizleme.html`.

# Ben yaptım!

Oyuncu kendi kalemini başının üstüne kaldırıyor; oyun türünde kalemin yerini zar alıyor.

## atolye-kahraman

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M18 5H54Q58 5 58 9V14Q58 18 54 18H18L6 11.5Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M18 5L6 11.5L18 18Z" fill="#fffaf0"/>
<path d="M18 5L6 11.5L18 18Z" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M48 5V18" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M10 22Q10 18 14.5 18T19 22L22 39Q32 45 42 39L45 22Q45 18 49.5 18T54 22L49 47V55Q49 59 45 59H38L32 53L26 59H19Q15 59 15 55V47Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="32" cy="31" r="8" fill="#91e5ff" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## zar-soru-kahraman

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="21" y="5" width="22" height="20" rx="5" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="27" cy="10.5" r="2.5" fill="#1f2937"/>
<circle cx="32" cy="15" r="2.5" fill="#1f2937"/>
<circle cx="37" cy="19.5" r="2.5" fill="#1f2937"/>
<path d="M8 20Q8 15 12.5 15T17.5 19L21 42Q32 48 43 42L46.5 19Q47 15 51.5 15T56 20L49 49V55Q49 59 45 59H38L32 54L26 59H19Q15 59 15 55V49Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="32" cy="34.5" r="7.5" fill="#91e5ff" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## sekme-kahraman

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="4" width="56" height="56" rx="14" fill="#7c3aed"/>
<circle cx="32" cy="20" r="8" fill="#fffaf0"/>
<path d="M9 17Q13 9 19 15L23 31Q32 36 41 31L45 15Q51 9 55 17L47 42L49 55H38L32 48L26 55H15L17 42Z" fill="#ffc435"/>
</svg>
```

# Taslaktan oyuna

Taşın yarısı kâğıttaki taslak, yarısı boyanmış oyun parçası; oyun türünde aynı şey zara oluyor.

## atolye-taslak

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M25 6A10 10 0 0 0 17.5 22H14Q10.5 22 10.5 25.5T14 29H18Q18 42 11 46Q6 48.5 6 53V58H25Z" fill="#fffaf0" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M25 6A10 10 0 0 1 32.5 22H36Q39.5 22 39.5 25.5T36 29H32Q32 42 39 46Q44 48.5 44 53V58H25Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M31 53L33 41L49 13Q51 10 54 12L58 14.5Q61 16.5 59 19.5L42 46Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M31 53L33 41L42 46Z" fill="#fffaf0" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M46 19L55 25" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## zar-soru-taslak

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M27 10H14Q6 10 6 18V46Q6 54 14 54H27Z" fill="#fffaf0" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M27 10H40Q48 10 48 18V46Q48 54 40 54H27Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="17" cy="21" r="3.6" fill="#1f2937"/>
<circle cx="17" cy="43" r="3.6" fill="#1f2937"/>
<circle cx="38" cy="21" r="3.6" fill="#fffaf0"/>
<path d="M31 55L33 43L47 20Q49 17 52 19L56 21.5Q59 23.5 57 26.5L42 48Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M31 55L33 43L42 48Z" fill="#fffaf0" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44 25L53 31" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## sekme-taslak

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="4" width="56" height="56" rx="14" fill="#7c3aed"/>
<path d="M32 9A9.5 9.5 0 0 0 24.5 24H20V31H26Q26 42 13 47V55H32Z" fill="#fffaf0"/>
<path d="M32 9A9.5 9.5 0 0 1 39.5 24H44V31H38Q38 42 51 47V55H32Z" fill="#ffc435"/>
</svg>
```

# Kalem taç

Kalemlerden yapılmış taç: oyunun sahibi, onu yapan çocuk. Oyun türünde taç zarın üstünde.

## atolye-tac

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M13 50L6 26L9 13L20 22L26 50Z" fill="#ff5d68" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M6 26L9 13L20 22Z" fill="#fffaf0" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M9 13L8 18.5L13.5 16.5Z" fill="#1f2937"/>
<path d="M51 50L58 26L55 13L44 22L38 50Z" fill="#91e5ff" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M58 26L55 13L44 22Z" fill="#fffaf0" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M55 13L56 18.5L50.5 16.5Z" fill="#1f2937"/>
<path d="M23.5 50V17L32 5L40.5 17V50Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M23.5 17L32.0 5L40.5 17Z" fill="#fffaf0" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M32.0 5L29.0 10H35.0Z" fill="#1f2937"/>
<rect x="10" y="45" width="44" height="13" rx="5" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## zar-soru-tac

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M17 29L10 11L23 18L32 5L41 18L54 11L47 29Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="12" y="27" width="40" height="32" rx="8" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="22" cy="35.5" r="3.4" fill="#fffaf0"/>
<circle cx="32" cy="43" r="3.4" fill="#fffaf0"/>
<circle cx="42" cy="50.5" r="3.4" fill="#fffaf0"/>
</svg>
```

## sekme-tac

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="4" width="56" height="56" rx="14" fill="#7c3aed"/>
<path d="M16 43L10 19L24 29L32 10L40 29L54 19L48 43Z" fill="#ffc435"/>
<path d="M10 19L12.5 29L20.5 26.5Z" fill="#fffaf0"/>
<path d="M54 19L51.5 29L43.5 26.5Z" fill="#fffaf0"/>
<path d="M32 10L27.5 20.7H36.5Z" fill="#fffaf0"/>
<rect x="16" y="47" width="32" height="7" rx="3" fill="#fffaf0"/>
</svg>
```
