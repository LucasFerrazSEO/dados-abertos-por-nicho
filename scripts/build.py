"""Build and validate the list of official open data sources by niche.

Reads data/fontes.json (the only source of truth) and:

- validates every niche and source (unique kebab-case id, required fields,
  allowed formats, check date, texts in three languages, no pipe);
- writes data/fontes.csv (one row per source);
- rewrites the generated blocks inside README.md, README.pt-BR.md and
  README.es.md, between the markers <!-- BEGIN:<name> --> and <!-- END:<name> -->.

Usage:
    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if anything is out of date

Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "fontes.json"
SOURCES_CSV = ROOT / "data" / "fontes.csv"
READMES = {"en": ROOT / "README.md", "pt": ROOT / "README.pt-BR.md", "es": ROOT / "README.es.md"}
LANGS = ("en", "pt", "es")

FORMATS = {
    "painel": {"en": "dashboard", "pt": "painel", "es": "panel"},
    "csv": {"en": "CSV", "pt": "CSV", "es": "CSV"},
    "xlsx": {"en": "XLSX", "pt": "XLSX", "es": "XLSX"},
    "xls": {"en": "XLS", "pt": "XLS", "es": "XLS"},
    "ods": {"en": "ODS", "pt": "ODS", "es": "ODS"},
    "json": {"en": "JSON", "pt": "JSON", "es": "JSON"},
    "api": {"en": "API", "pt": "API", "es": "API"},
    "xml": {"en": "XML", "pt": "XML", "es": "XML"},
    "pdf": {"en": "PDF", "pt": "PDF", "es": "PDF"},
    "zip": {"en": "ZIP", "pt": "ZIP", "es": "ZIP"},
    "dbc": {"en": "DBC", "pt": "DBC", "es": "DBC"},
    "txt": {"en": "TXT", "pt": "TXT", "es": "TXT"},
    "parquet": {"en": "Parquet", "pt": "Parquet", "es": "Parquet"},
    "shp": {"en": "shapefile", "pt": "shapefile", "es": "shapefile"},
    "varia": {"en": "varies by file", "pt": "varia por arquivo", "es": "varía por archivo"},
    "nao-verificado": {"en": "not checked", "pt": "não conferido", "es": "no verificado"},
}
REQUIRED = ("id", "name", "body", "url", "publishes", "frequency", "formats", "license", "license_url", "checked")

HEAD = {
    "overview": {
        "en": "| Niche | Sources | Formats offered |",
        "pt": "| Nicho | Fontes | Formatos oferecidos |",
        "es": "| Nicho | Fuentes | Formatos ofrecidos |",
    },
    "sources": {
        "en": "| Source | Body | What it publishes | Update frequency | Formats | License or terms | Checked |",
        "pt": "| Fonte | Órgão | O que publica | Atualização | Formatos | Licença ou termos | Conferido em |",
        "es": "| Fuente | Organismo | Qué publica | Actualización | Formatos | Licencia o términos | Verificado el |",
    },
    "excluded": {
        "en": "| Source | Why it is not in the list |",
        "pt": "| Fonte | Por que ficou de fora |",
        "es": "| Fuente | Por qué quedó fuera |",
    },
}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def check_text(where: str, obj: dict) -> None:
    if not isinstance(obj, dict):
        fail(f"{where}: expected an object with pt, en and es")
    for lang in LANGS:
        if not obj.get(lang):
            fail(f"{where}: missing text in {lang}")
        if "|" in obj[lang]:
            fail(f"{where}: text in {lang} contains a pipe")


def slug(text: str) -> str:
    """Anchor GitHub generates for a heading."""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    seen: set[str] = set()
    anchors: dict[str, set[str]] = {lang: set() for lang in LANGS}
    for niche in data["niches"]:
        nid = niche.get("id", "?")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nid):
            fail(f"{nid}: niche id must be kebab-case")
        if nid in seen:
            fail(f"duplicate id {nid}")
        seen.add(nid)
        check_text(f"{nid} name", niche.get("name"))
        check_text(f"{nid} intro", niche.get("intro"))
        for lang in LANGS:
            a = slug(niche["name"][lang])
            if a in anchors[lang]:
                fail(f"{nid}: duplicate heading in {lang}")
            anchors[lang].add(a)
        if not niche.get("sources"):
            fail(f"{nid}: at least one source is required")
        for s in niche["sources"]:
            sid = s.get("id", "?")
            for key in REQUIRED:
                if key not in s:
                    fail(f"{sid}: missing field {key}")
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", sid):
                fail(f"{sid}: id must be kebab-case")
            if sid in seen:
                fail(f"duplicate id {sid}")
            seen.add(sid)
            for key in ("name", "body"):
                if "|" in s[key]:
                    fail(f"{sid}: {key} contains a pipe")
            if not re.match(r"https?://", s["url"]):
                fail(f"{sid}: url must start with http")
            if s["license_url"] and not re.match(r"https?://", s["license_url"]):
                fail(f"{sid}: license_url must be empty or start with http")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s["checked"]):
                fail(f"{sid}: checked must be YYYY-MM-DD")
            if not s["formats"]:
                fail(f"{sid}: at least one format is required")
            for f in s["formats"]:
                if f not in FORMATS:
                    fail(f"{sid}: format {f!r} not in {sorted(FORMATS)}")
            for key in ("publishes", "frequency", "license"):
                check_text(f"{sid} {key}", s[key])
    for e in data["excluded"]:
        for key in ("name", "url"):
            if key not in e:
                fail(f"excluded entry missing {key}")
        if "|" in e["name"]:
            fail(f"excluded {e['name']}: name contains a pipe")
        if e["url"] and not re.match(r"https?://", e["url"]):
            fail(f"excluded {e['name']}: url must be empty or start with http")
        check_text(f"excluded {e['name']}", e.get("reason"))
    return data


def build_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["niche_id", "niche", "source_id", "source", "body", "url", "publishes_pt", "publishes_en",
                "publishes_es", "frequency_pt", "frequency_en", "frequency_es", "formats", "license_pt",
                "license_en", "license_es", "license_url", "checked"])
    for n in data["niches"]:
        for s in n["sources"]:
            w.writerow([n["id"], n["name"]["pt"], s["id"], s["name"], s["body"], s["url"],
                        s["publishes"]["pt"], s["publishes"]["en"], s["publishes"]["es"],
                        s["frequency"]["pt"], s["frequency"]["en"], s["frequency"]["es"],
                        ";".join(s["formats"]), s["license"]["pt"], s["license"]["en"], s["license"]["es"],
                        s["license_url"], s["checked"]])
    return buf.getvalue()


def formats(items: list[str], lang: str) -> str:
    return ", ".join(FORMATS[f][lang] for f in items)


def blocks(data: dict, lang: str) -> dict[str, str]:
    out: dict[str, str] = {}

    lines = [HEAD["overview"][lang], "|---|---|---|"]
    for n in data["niches"]:
        offered = []
        for s in n["sources"]:
            for f in s["formats"]:
                if f not in offered and f not in ("varia", "nao-verificado"):
                    offered.append(f)
        offered.sort(key=list(FORMATS).index)
        lines.append(f"| [{n['name'][lang]}](#{slug(n['name'][lang])}) | {len(n['sources'])} | {formats(offered, lang)} |")
    out["overview"] = "\n".join(lines)

    parts: list[str] = []
    for n in data["niches"]:
        parts += [f"### {n['name'][lang]}", "", n["intro"][lang], "", HEAD["sources"][lang],
                  "|---|---|---|---|---|---|---|"]
        for s in n["sources"]:
            lic = s["license"][lang]
            if s["license_url"]:
                lic = f"[{lic}]({s['license_url']})"
            parts.append(f"| [{s['name']}]({s['url']}) | {s['body']} | {s['publishes'][lang]} | "
                         f"{s['frequency'][lang]} | {formats(s['formats'], lang)} | {lic} | {s['checked']} |")
        parts.append("")
    out["niches"] = "\n".join(parts).rstrip("\n")

    lines = [HEAD["excluded"][lang], "|---|---|"]
    for e in data["excluded"]:
        name = f"[{e['name']}]({e['url']})" if e["url"] else e["name"]
        lines.append(f"| {name} | {e['reason'][lang]} |")
    out["excluded"] = "\n".join(lines)
    return out


def render_readme(text: str, parts: dict[str, str], path: Path) -> str:
    for name, body in parts.items():
        pattern = re.compile(rf"(<!-- BEGIN:{re.escape(name)} -->\n).*?(<!-- END:{re.escape(name)} -->)", re.S)
        if not pattern.search(text):
            fail(f"{path.name}: markers for {name} not found")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    return text


def main() -> None:
    check = "--check" in sys.argv
    data = load()
    outputs = {SOURCES_CSV: build_csv(data)}
    for lang, path in READMES.items():
        outputs[path] = render_readme(path.read_text(encoding="utf-8"), blocks(data, lang), path)
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    n_sources = sum(len(n["sources"]) for n in data["niches"])
    print(f"ok: {len(data['niches'])} niches, {n_sources} sources, {len(data['excluded'])} excluded"
          + ("" if check else f", updated: {', '.join(stale) or 'nothing'}"))


if __name__ == "__main__":
    main()
