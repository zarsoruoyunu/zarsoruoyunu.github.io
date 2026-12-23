#!/usr/bin/env python3
"""Siteyi _site/ klasörüne hazırlar.

oyunlar/ klasörüne yüklenen her oyun dosyasından (Oyunumu indir ile indirilmiş
.html ya da .json) oyunun verisini çıkarır, oyunlar/<kısa-ad>.json olarak yazar
ve galerinin listesini oyunlar/liste.json içine koyar.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "oyunlar"
OUT = ROOT / "_site"
OPEN = '<script id="game-data" type="application/json">'
CLOSE = "</script>"
TR = str.maketrans("çğıİöşüÇĞÖŞÜâîûÂÎÛ", "cgiiosucgosuaiuaiu")


def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.translate(TR).lower()).strip("-")
    return s[:50].strip("-") or "oyun"


def added_at(path):
    """Dosyanın galeriye eklendiği an (git kaydından); yoksa dosya tarihi.
    Aynı adla yeniden yüklenen (düzeltilen) oyun yerinde kalır ve "yeni" olmaz;
    silinip sonra yeniden eklenen oyun ise yeni eklenmiş sayılır."""
    try:
        out = subprocess.run(
            ["git", "log", "--diff-filter=A", "-1", "--format=%ct", "--", str(path.relative_to(ROOT))],
            cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
        if out:
            return int(out)
    except Exception:
        pass
    return int(path.stat().st_mtime)


def read_game(path):
    text = path.read_text(encoding="utf-8", errors="replace").strip()
    if text.startswith("{"):
        return json.loads(text)
    i = text.find(OPEN)
    if i < 0:
        return None
    j = text.find(CLOSE, i)
    return json.loads(text[i + len(OPEN):j])


def text(v):
    """Elle değiştirilmiş dosyada başlık sayı vb. olabilir: hep düz yazıya çevir."""
    if isinstance(v, str):
        return v.strip()
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return str(v)
    return ""


def make_entry(p, g, used):
    title = text(g.get("title")) or p.stem
    questions = sum(
        1
        for c in g["categories"] if isinstance(c, dict)
        for q in (c.get("questions") or []) if isinstance(q, dict)
        and str(q.get("q", "")).strip() and str(q.get("a", "")).strip()
    )
    # Link dosya adından gelir. Tarayıcının aynı ada eklediği " (1)" gibi ekler
    # atılır; böylece yeniden indirilen dosya da aynı linki alır.
    base = slug = slugify(re.sub(r"\s*\(\d+\)$", "", p.stem))
    k = 2
    while slug in used:
        slug, k = f"{base}-{k}", k + 1
    data = json.dumps(g, ensure_ascii=False)
    entry = {
        "slug": slug,
        "title": title,
        "emoji": text(g.get("emoji")) or "🎲",
        # Oyun simgesi çizim anahtarı (varsa). Sayfa yalnız kendi tablosundaki anahtarları kabul eder.
        "cover": cover if re.fullmatch(r"[a-z0-9-]{1,24}", cover := text(g.get("cover"))) else "",
        "subtitle": text(g.get("subtitle")),
        "authors": text(g.get("authors")),
        "questions": questions,
        "added": added_at(p),
    }
    # Hata çıkmadıysa yaz: yarım kalan dosya ya da boşa ayrılmış link olmasın.
    (OUT / "oyunlar" / f"{slug}.json").write_text(data, encoding="utf-8")
    used.add(slug)
    return entry


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "oyunlar").mkdir(parents=True)
    shutil.copy(ROOT / "index.html", OUT / "index.html")
    # Yalnız öğrenci rehberi ve hızlı başlangıç kâğıdı yayınlanır; öğretmen rehberi depoda kalır.
    shutil.copy(ROOT / "rehberler" / "hizli-baslangic.pdf", OUT / "hizli-baslangic.pdf")
    shutil.copy(ROOT / "rehberler" / "ogrenci-rehberi.pdf", OUT / "ogrenci-rehberi.pdf")

    games, used, skipped = [], set(), 0
    files = sorted(SRC.iterdir()) if SRC.exists() else []
    for p in files:
        if p.suffix.lower() not in (".html", ".htm", ".json") or p.name == "liste.json":
            continue
        # Bozuk tek bir dosya galerinin güncellenmesini durdurmasın: atla, uyar.
        try:
            g = read_game(p)
        except Exception as e:
            print(f"::warning file=oyunlar/{p.name}::Okunamadı, atlandı ({e})")
            skipped += 1
            continue
        if not isinstance(g, dict) or not isinstance(g.get("categories"), list):
            print(f"::warning file=oyunlar/{p.name}::İçinde oyun yok, atlandı")
            skipped += 1
            continue
        try:
            entry = make_entry(p, g, used)
        except Exception as e:
            print(f"::warning file=oyunlar/{p.name}::İşlenemedi, atlandı ({type(e).__name__}: {e})")
            skipped += 1
            continue
        games.append(entry)
        print(f"+ oyunlar/{p.name} -> {entry['slug']} ({entry['title']}, {entry['questions']} soru)")

    # En son eklenen oyun en üstte (düzeltmeler sırayı değiştirmez).
    games.sort(key=lambda x: x["title"].translate(TR).lower())
    games.sort(key=lambda x: x["added"], reverse=True)
    (OUT / "oyunlar" / "liste.json").write_text(
        json.dumps({"games": games}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Galeride {len(games)} oyun var." + (f" {skipped} dosya atlandı." if skipped else ""))


if __name__ == "__main__":
    main()
