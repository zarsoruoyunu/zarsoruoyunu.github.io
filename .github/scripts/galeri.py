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
    """Dosyanın siteye en son yüklendiği an (git kaydından); yoksa dosya tarihi."""
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%ct", "--", str(path.relative_to(ROOT))],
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


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "oyunlar").mkdir(parents=True)
    shutil.copy(ROOT / "index.html", OUT / "index.html")
    if (ROOT / "rehberler").exists():   # öğrenci ve öğretmen rehberleri (PDF)
        shutil.copytree(ROOT / "rehberler", OUT / "rehberler")

    games, used = [], set()
    files = sorted(SRC.iterdir()) if SRC.exists() else []
    for p in files:
        if p.suffix.lower() not in (".html", ".htm", ".json") or p.name == "liste.json":
            continue
        try:
            g = read_game(p)
        except Exception as e:  # bozuk dosya siteyi durdurmasın
            print(f"::warning file=oyunlar/{p.name}::Okunamadı, atlandı ({e})")
            continue
        if not isinstance(g, dict) or not isinstance(g.get("categories"), list):
            print(f"::warning file=oyunlar/{p.name}::İçinde oyun yok, atlandı")
            continue
        title = (g.get("title") or "").strip() or p.stem
        # Link dosya adından gelir. Tarayıcının aynı ada eklediği " (1)" gibi ekler
        # atılır; böylece yeniden indirilen dosya da aynı linki alır.
        base = slug = slugify(re.sub(r"\s*\(\d+\)$", "", p.stem))
        k = 2
        while slug in used:
            slug, k = f"{base}-{k}", k + 1
        used.add(slug)
        (OUT / "oyunlar" / f"{slug}.json").write_text(json.dumps(g, ensure_ascii=False), encoding="utf-8")
        questions = sum(
            1
            for c in g["categories"] if isinstance(c, dict)
            for q in (c.get("questions") or []) if isinstance(q, dict)
            and str(q.get("q", "")).strip() and str(q.get("a", "")).strip()
        )
        games.append({
            "slug": slug,
            "title": title,
            "emoji": g.get("emoji") or "🎲",
            "subtitle": g.get("subtitle") or "",
            "authors": g.get("authors") or "",
            "questions": questions,
            "added": added_at(p),
        })
        print(f"+ oyunlar/{p.name} -> {slug} ({title}, {questions} soru)")

    # En yeni yüklenen (ya da güncellenen) oyun en üstte.
    games.sort(key=lambda x: x["title"].translate(TR).lower())
    games.sort(key=lambda x: x["added"], reverse=True)
    (OUT / "oyunlar" / "liste.json").write_text(
        json.dumps({"games": games}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Galeride {len(games)} oyun var.")


if __name__ == "__main__":
    main()
