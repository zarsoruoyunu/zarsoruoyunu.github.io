# Oyun Atölyesi · Bağımsız marka seti

Aynı son eki taşıyan üç çizim birlikte kullanılmak üzere hazırlandı. atolye siteyi, zar-soru oyun türünü, sekme tarayıcı simgesini gösterir. Site adı prototiptir.

## atolye-kutu

Bir kutudan fırlayan parçalar, aynı malzemelerden farklı oyunlar kurulabileceğini anlatıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M12 27L32 20L52 27L32 37Z" fill="#1f2937" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect transform="rotate(-17 22 19)" x="13" y="10" width="18" height="18" rx="4" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="43" cy="17" r="8" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M12 28L32 34L52 28V49L32 57L12 49Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M32 38V56" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M12 27L32 34L25 43L6 35ZM52 27L32 34L39 43L58 35Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## zar-soru-kutu

Oyun seçilince kutudaki parçaların yerini zar alıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect transform="rotate(-10 32 21)" x="19" y="8" width="26" height="26" rx="6" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle transform="rotate(-10 32 21)" cx="26" cy="14" r="2.8" fill="#1f2937"/>
<circle transform="rotate(-10 32 21)" cx="32" cy="20" r="2.8" fill="#1f2937"/>
<circle transform="rotate(-10 32 21)" cx="38" cy="26" r="2.8" fill="#1f2937"/>
<path d="M12 28L32 34L52 28V49L32 57L12 49Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M32 38V56" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M12 27L32 34L25 43L6 35ZM52 27L32 34L39 43L58 35Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M10 15L13 19M53 13L51 18" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## sekme-kutu

Kutu kapağının iki kanadı ve sarı oyun parçası sekmede kalıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="4" width="56" height="56" rx="14" fill="#7c3aed"/>
<rect transform="rotate(-16 31 21)" x="21" y="11" width="20" height="20" rx="4" fill="#ffc435"/>
<path d="M9 34L16 26L32 34L48 26L55 34L41 43L32 37L23 43ZM18 43L32 48L46 43V49L32 55L18 49Z" fill="#99efe9"/>
</svg>
```

## atolye-ucus

Zarın üç noktası bir kâğıt uçağın kanadına katlanıyor. Uçak, sınıfa taşınan oyun fikrini anlatıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M7 25L56 8L43 53L28 39L20 45L19 32Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M7 25L56 8L20 33Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20 33L56 8L29 39L20 45Z" fill="#ffc435" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="45" cy="27" r="2.25" fill="#fffaf0"/>
<circle cx="42" cy="34" r="2.25" fill="#fffaf0"/>
<circle cx="39" cy="41" r="2.25" fill="#fffaf0"/>
<path d="M9 54L15 49M23 54L28 50" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## zar-soru-ucus

Kâğıt kanattan hız alan zar, tahtadaki ilk hamleyi çağrıştırıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M6 15L35 21L31 42L13 37L18 32Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M15 25L28 29" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<rect transform="rotate(15 40 29)" x="24" y="13" width="32" height="32" rx="7" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle transform="rotate(15 40 29)" cx="33" cy="20" r="3.5" fill="#ffc435"/>
<circle transform="rotate(15 40 29)" cx="40" cy="29" r="3.5" fill="#ffc435"/>
<circle transform="rotate(15 40 29)" cx="47" cy="38" r="3.5" fill="#ffc435"/>
<path d="M11 49H19M25 55H31" fill="none" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## sekme-ucus

Uçağın iki ayrı renkli kanadı mor zeminde tek bir siluet oluşturuyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="4" width="56" height="56" rx="14" fill="#7c3aed"/>
<path d="M9 29L54 12L23 36Z" fill="#99efe9"/>
<path d="M24 38L54 12L43 51Z" fill="#ffc435"/>
</svg>
```

## atolye-etiket

Köşesi kalkan bir çıkartmanın içindeki yapboz parçası oyunu kişiselleştirmeyi anlatıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M8 18Q8 8 18 8H46Q56 8 56 18V35Q56 41 49 47L45 51Q40 56 34 56H18Q8 56 8 46Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<path transform="rotate(-12 27 28)" d="M16 20H23C19 10 37 10 33 20H40V26C29 21 29 40 40 35V42H30C35 31 16 31 21 42H16Z" fill="#ffc435"/>
<path d="M34 56Q39 51 38 44Q37 37 44 38Q51 39 56 34Q53 51 34 56Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
```

## zar-soru-etiket

Aynı çıkartma bu kez beşli bir zar yüzü. Kıvrılan köşe, son noktayı açığa çıkarıyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<path d="M8 18Q8 8 18 8H46Q56 8 56 18V35Q56 41 49 47L45 51Q40 56 34 56H18Q8 56 8 46Z" fill="#7c3aed" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="19" cy="19" r="5" fill="#ffc435"/>
<circle cx="44" cy="19" r="5" fill="#ffc435"/>
<circle cx="31" cy="31" r="5" fill="#ffc435"/>
<circle cx="19" cy="44" r="5" fill="#ffc435"/>
<path d="M34 56Q39 51 38 44Q37 37 44 38Q51 39 56 34Q53 51 34 56Z" fill="#99efe9" stroke="#1f2937" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="44" cy="44" r="2.8" fill="#1f2937"/>
</svg>
```

## sekme-etiket

Mor etiketin turkuaz kıvrımı ve sarı yapboz parçası küçük boyuta indirgeniyor.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect x="4" y="4" width="56" height="56" rx="14" fill="#7c3aed"/>
<path d="M13 20H22C17 6 39 6 34 20H43V27C30 22 30 43 43 38V43H13Z" fill="#ffc435"/>
<path d="M34 55Q39 49 39 40L55 37Q51 52 34 55Z" fill="#99efe9"/>
</svg>
```
