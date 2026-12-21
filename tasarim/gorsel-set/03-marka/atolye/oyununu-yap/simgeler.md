# Oyun Atölyesi · Kendi oyununu yap

Her ailede site, oyun türü ve sekme işaretleri aynı son eki taşır. Site adı değişse de simgeler kullanılabilir. Önerim Hamleni çiz.

## atolye-hamle

Sarı kalem mor piyonun altından geçen yolu çiziyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M8 42Q15 34 15 28A11 11 0 1 1 27 28Q27 34 33 42Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M8 51H39" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M39 51L36 38L45 12Q47 6 53 8Q59 10 57 16L48 42Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M39 51L36 38L48 42Z" fill="#fffaf0" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44 18L55 22" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## zar-soru-hamle

Piyon aynı yerde kalıyor, çizginin ucunda kalemin yerini zar alıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M8 42Q15 34 15 28A11 11 0 1 1 27 28Q27 34 33 42Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M8 51H39" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect transform="rotate(12 44 37)" x="33" y="26" width="22" height="22" rx="5" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle transform="rotate(12 44 37)" cx="39" cy="32" r="2.2" fill="#1f2937"/>
<circle transform="rotate(12 44 37)" cx="44" cy="37" r="2.2" fill="#1f2937"/>
<circle transform="rotate(12 44 37)" cx="49" cy="42" r="2.2" fill="#1f2937"/>
</svg>
```

## sekme-hamle

Hamle ailesinin tek parça piyon silueti.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="4" width="56" height="56" rx="14" fill="#7c3aed"/>
<path d="M13 52V46H18Q24 39 26 30A11 11 0 1 1 38 30Q40 39 46 46H51V52Z" fill="#ffc435"/>
</svg>
```

## atolye-renk

Fırça oyun kumandasının sağ tarafına turkuaz boya sürüyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M8 45L12 26Q14 18 26 21H38Q50 18 52 26L56 45Q57 56 47 53L38 44H26L17 53Q7 56 8 45Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M18 26H23V31H28V36H23V41H18V36H13V31H18Z" fill="#fffaf0"/>
<path d="M34 24Q46 15 51 26L53 34Q48 39 45 33Q41 28 39 37Q34 42 33 36Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M34 21L47 8Q56 4 57 13L43 27Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M28 28Q28 16 37 16L45 23Q43 31 28 28Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## zar-soru-renk

Kumandanın sağ düğmelerini sarı bir zar oluşturuyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M8 45L12 26Q14 18 26 21H38Q50 18 52 26L56 45Q57 56 47 53L38 44H26L17 53Q7 56 8 45Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M18 26H23V31H28V36H23V41H18V36H13V31H18Z" fill="#fffaf0"/>
<rect transform="rotate(12 44 28)" x="33" y="17" width="22" height="22" rx="5" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle transform="rotate(12 44 28)" cx="39" cy="23" r="2.2" fill="#1f2937"/>
<circle transform="rotate(12 44 28)" cx="44" cy="28" r="2.2" fill="#1f2937"/>
<circle transform="rotate(12 44 28)" cx="49" cy="33" r="2.2" fill="#1f2937"/>
</svg>
```

## sekme-renk

Renk ailesindeki kumanda tek bir sarı siluete dönüşüyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="4" width="56" height="56" rx="14" fill="#7c3aed"/>
<path d="M9 42L13 24Q15 16 25 19H39Q49 16 51 24L55 42Q55 51 47 48L38 39H26L17 48Q9 51 9 42Z" fill="#ffc435"/>
</svg>
```

## atolye-dama

Kalemin gövdesi iki renkli bir oyun tahtasına dönüşüyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path transform="rotate(36 27 28)" d="M18 40V14Q18 7 25 7H39Q46 7 46 14V40L32 58Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path transform="rotate(36 27 28)" d="M18 40H46L32 58Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path transform="rotate(36 27 28)" d="M26 51H38L32 58Z" fill="#1f2937"/>
<path transform="rotate(36 27 28)" d="M20 24H32V38H20ZM32 9H39Q44 9 44 14V24H32Z" fill="#99efe9"/>
</svg>
```

## zar-soru-dama

Aynı kalemin gövdesi bu kez zarın beş noktalı yüzü oluyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path transform="rotate(36 27 28)" d="M18 40V14Q18 7 25 7H39Q46 7 46 14V40L32 58Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path transform="rotate(36 27 28)" d="M18 40H46L32 58Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path transform="rotate(36 27 28)" d="M26 51H38L32 58Z" fill="#1f2937"/>
<circle transform="rotate(36 27 28)" cx="25" cy="16" r="3" fill="#99efe9"/>
<circle transform="rotate(36 27 28)" cx="39" cy="16" r="3" fill="#99efe9"/>
<circle transform="rotate(36 27 28)" cx="32" cy="23" r="3" fill="#99efe9"/>
<circle transform="rotate(36 27 28)" cx="25" cy="31" r="3" fill="#99efe9"/>
<circle transform="rotate(36 27 28)" cx="39" cy="31" r="3" fill="#99efe9"/>
</svg>
```

## sekme-dama

Dama ailesindeki çapraz kalem, tek renkli bir kesit olarak kalıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="4" width="56" height="56" rx="14" fill="#7c3aed"/>
<path d="M12 52L15 34L36 12Q40 8 45 13L51 19Q55 23 51 27L30 48Z" fill="#ffc435"/>
</svg>
```
