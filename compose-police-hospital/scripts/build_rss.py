#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""컴포즈커피 경찰병원점 블로그 RSS 2.0 피드 생성기

`blog/posts.json`을 원본으로 저장소 루트의 `rss.xml`을 다시 만든다.
새 글을 발행한 뒤(또는 action.md 절차대로) `python3 scripts/build_rss.py`만 실행하면 된다.
"""
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent

SITE = {
    "title": "컴포즈커피 경찰병원점 블로그 · 소식",
    "link": "https://jungwon9563.github.io/compose-police-hospital/blog/",
    "description": "경찰병원역 1번 출구·IT벤처타워에 있는 컴포즈커피 경찰병원점의 블로그입니다. 출근길 커피 이용 안내, 영업시간, 주차 지원, 메뉴 소식을 전합니다.",
    "language": "ko",
    "baseUrl": "https://jungwon9563.github.io/compose-police-hospital/",
    "rssUrl": "https://jungwon9563.github.io/compose-police-hospital/rss.xml",
}

KST = timezone(timedelta(hours=9))
ATOM_NS = "http://www.w3.org/2005/Atom"
MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
        ".webp": "image/webp", ".gif": "image/gif"}


def published_time(html_path: Path, date_str: str) -> datetime:
    """글 HTML의 article:published_time을 우선 사용, 없으면 date 09:00 KST."""
    if html_path.exists():
        m = re.search(
            r'property="article:published_time"\s+content="([^"]+)"',
            html_path.read_text(encoding="utf-8"),
        )
        if m:
            try:
                dt = datetime.fromisoformat(m.group(1).strip())
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=KST)
                return dt.astimezone(KST)
            except ValueError:
                pass
    return datetime.strptime(date_str, "%Y-%m-%d").replace(hour=9, tzinfo=KST)


def strip_query(url: str) -> str:
    parts = urlsplit(url)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))


def build() -> ET.Element:
    meta = json.loads((ROOT / "blog" / "posts.json").read_text(encoding="utf-8"))
    base = SITE["baseUrl"]

    posts = []
    for p in meta.get("posts", []):
        if not p.get("slug"):
            continue
        link = base + "blog/" + p["slug"] + ".html"
        dt = published_time(ROOT / p.get("path", "blog/" + p["slug"] + ".html"), p["date"])
        posts.append((dt, p, link))
    posts.sort(key=lambda x: x[0], reverse=True)

    rss = ET.Element("rss", {"version": "2.0", "xmlns:atom": ATOM_NS})
    ch = ET.SubElement(rss, "channel")
    ET.SubElement(ch, "title").text = SITE["title"]
    ET.SubElement(ch, "link").text = SITE["link"]
    ET.SubElement(ch, "description").text = SITE["description"]
    ET.SubElement(ch, "language").text = SITE["language"]
    ET.SubElement(ch, "atom:link", {
        "href": SITE["rssUrl"],
        "rel": "self",
        "type": "application/rss+xml",
    })
    if posts:
        ET.SubElement(ch, "lastBuildDate").text = format_datetime(posts[0][0])
    ET.SubElement(ch, "generator").text = "build_rss.py"

    for dt, p, link in posts:
        it = ET.SubElement(ch, "item")
        ET.SubElement(it, "title").text = p["title"]
        ET.SubElement(it, "link").text = link
        ET.SubElement(it, "guid", {"isPermaLink": "true"}).text = link
        ET.SubElement(it, "pubDate").text = format_datetime(dt)
        if p.get("category"):
            ET.SubElement(it, "category").text = p["category"]
        ET.SubElement(it, "description").text = p.get("excerpt", "")
        img = p.get("image")
        if img:
            img_abs = strip_query(base + img.lstrip("/"))
            rel = img.split("?")[0].lstrip("/")
            f = ROOT / rel
            length = f.stat().st_size if f.exists() else 0
            mime = MIME.get(Path(rel).suffix.lower(), "image/jpeg")
            ET.SubElement(it, "enclosure", {
                "url": img_abs,
                "type": mime,
                "length": str(length),
            })

    ET.indent(rss, space="  ")
    return rss


def main() -> int:
    rss = build()
    body = ET.tostring(rss, encoding="unicode")
    out = '<?xml version="1.0" encoding="UTF-8"?>\n' + body + "\n"
    target = ROOT / "rss.xml"
    target.write_text(out, encoding="utf-8")
    ET.fromstring(out.encode("utf-8"))
    n = len(rss.findall("./channel/item"))
    print(f"wrote {target} ({n} items, {len(out.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
