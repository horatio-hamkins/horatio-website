#!/usr/bin/env python3
"""Turn Google Docs into blog posts. Runs automatically before `jekyll build`.

  _publish/publish.py                 update every post
  _publish/publish.py SLUG            update one post
  _publish/publish.py --diff [SLUG]   show what would change, write nothing

The Doc always wins. If a post file was edited by hand, the old version is first
saved in _publish/backups/.

Needs Python 3.11+ and pandoc. Posts are listed in _publish/posts.local.toml.
"""
import argparse, datetime, difflib, hashlib, html, io, json, re, subprocess, sys
import tempfile, tomllib, urllib.request, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "_publish" / "posts.local.toml"
MARKER = re.compile(r"=+\s*end of post\s*=+", re.I)
HASH_LINE = re.compile(r"^# generated-hash: (\w+)\n", re.M)
CAPTION_MAX = 150  # a line under an image longer than this is body text, not a caption


class PublishError(Exception):
    pass


def pandoc(args, data):
    r = subprocess.run(["pandoc", *args], input=data, capture_output=True)
    if r.returncode:
        raise PublishError("pandoc failed: " + r.stderr.decode(errors="replace").strip())
    return r.stdout


def download(doc):
    m = re.search(r"/d/([\w-]+)", doc)
    doc_id = m.group(1) if m else doc
    url = f"https://docs.google.com/document/d/{doc_id}/export?format=docx"
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            data = r.read()
    except OSError as e:
        raise PublishError(f"could not download the Doc ({e})")
    if not zipfile.is_zipfile(io.BytesIO(data)):
        raise PublishError("Google did not return the Doc. Is it shared as 'anyone with the link'?")
    return data


def text_of(node):
    """Visible text of a pandoc node, ignoring footnotes."""
    if isinstance(node, list):
        return "".join(map(text_of, node))
    if not isinstance(node, dict):
        return ""
    t, c = node["t"], node.get("c")
    if t == "Str":
        return c
    if t in ("Space", "SoftBreak", "LineBreak"):
        return " "
    if t == "Note":
        return ""
    if t in ("Code", "Math"):
        return c[1]
    if t in ("Link", "Span", "Image"):
        return text_of(c[1])
    return text_of(c) if isinstance(c, list) else ""


def find_images(node):
    if isinstance(node, list):
        return [i for n in node for i in find_images(n)]
    if isinstance(node, dict):
        return [node] if node.get("t") == "Image" else find_images(node.get("c"))
    return []


def drop_underline(node):
    """Google underlines every link, which would otherwise end up as HTML tags."""
    if isinstance(node, list):
        out = []
        for n in node:
            if isinstance(n, dict) and n.get("t") == "Underline":
                out += drop_underline(n["c"])
            else:
                out.append(drop_underline(n))
        return out
    if isinstance(node, dict):
        return {k: drop_underline(v) for k, v in node.items()}
    return node


def raw(s):
    return {"t": "RawInline", "c": ["html", s]}


def pixels(attr):
    m = re.fullmatch(r"([\d.]+)in", dict(attr[2]).get("width", ""))
    return round(float(m.group(1)) * 96) if m else None


def convert(docx, post, slug):
    """Return (markdown body, {image file name: bytes})."""
    with tempfile.TemporaryDirectory() as tmp:
        # reject = suggestions nobody has approved are left out; comments are dropped.
        doc = json.loads(pandoc(["-f", "docx", "-t", "json",
                                 "--track-changes=reject", f"--extract-media={tmp}"], docx))
        blocks = drop_underline(doc["blocks"])

        end = next((i for i, b in enumerate(blocks)
                    if MARKER.fullmatch(text_of(b).strip())), None)
        if end is None:
            raise PublishError("no '=== END OF POST ===' line in the Doc, so nothing was published")
        blocks = blocks[:end]

        # The page layout already prints the title.
        for i, b in enumerate(blocks[:6]):
            if text_of(b).strip().casefold() == post["title"].strip().casefold():
                del blocks[i]
                break

        images, out, after_image = {}, [], []
        for b in blocks:
            found = find_images(b)
            text = text_of(b).strip()
            if found:
                for img in found:
                    attr, alt, (src, _) = img["c"]
                    name = f"{len(images) + 1}{Path(src).suffix.lower()}"
                    images[name] = Path(src).read_bytes()
                    img["_"] = (name, pixels(attr), text_of(alt))
            if after_image and not found and b["t"] == "Para" and len(text) <= CAPTION_MAX:
                for img in after_image:
                    name, width, alt = img["_"]
                    img["_"] = (name, width, alt or text)
                b["c"].append(raw('\n{: style="text-align:center"}'))
                found = []
            out.append(b)
            after_image = found

        def place(node):
            if isinstance(node, list):
                return [place(n) for n in node]
            if isinstance(node, dict):
                if node.get("t") == "Image":
                    name, width, alt = node["_"]
                    size = f' width="{width}"' if width else ""
                    return raw(f'<img src="/images/blog/{slug}/{name}" '
                               f'alt="{html.escape(alt)}"{size}>')
                return {k: place(v) for k, v in node.items()}
            return node

        doc["blocks"] = place(out)
        body = pandoc(["-f", "json", "-t", "gfm", "--wrap=none"], json.dumps(doc).encode()).decode()
    if "{{" in body or "{%" in body:  # otherwise Jekyll would try to run it
        body = "{% raw %}\n" + body + "{% endraw %}\n"
    return body, images


def build(post, slug):
    body, images = convert(download(post["doc"]), post, slug)
    date = post["date"]
    if not isinstance(date, datetime.date):
        raise PublishError("date must look like 2026-11-24, without quotes")
    q = lambda s: json.dumps(s, ensure_ascii=False)
    head = ["---", "# Generated from a Google Doc. Edit the Doc, not this file.",
            "layout: post", f"title: {q(post['title'])}", f"date: {date}",
            f"permalink: /blog/{slug}/", f"description: {q(post['description'])}"]
    if not post.get("ready", False):
        head.append("published: false")
    return "\n".join([*head, "---", "", body]), images


def digest(text):
    return hashlib.sha256(HASH_LINE.sub("", text).encode()).hexdigest()[:16]


def stamp(text):
    return text.replace("---\n", f"---\n# generated-hash: {digest(text)}\n", 1)


def untouched(text):
    m = HASH_LINE.search(text)
    return bool(m) and m.group(1) == digest(text)


def update(slug, post, diff):
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        raise PublishError("the post name may only use a-z, 0-9 and -")
    missing = [k for k in ("doc", "title", "date", "description") if k not in post]
    if missing:
        raise PublishError("missing in posts.local.toml: " + ", ".join(missing))
    path, img_dir = ROOT / "blog" / f"{slug}.md", ROOT / "images" / "blog" / slug
    text, images = build(post, slug)
    text = stamp(text)
    old = path.read_text() if path.exists() else None
    if diff:
        lines = difflib.unified_diff((old or "").splitlines(), text.splitlines(),
                                     "current", "from Google Doc", lineterm="", n=0)
        print("\n".join(lines) or f"{slug}: no changes")
        return
    have = {p.name: p.read_bytes() for p in img_dir.iterdir()} if img_dir.is_dir() else {}
    if old == text and have == images:
        print(f"  {slug}: up to date")
        return
    # Only write what differs, so `jekyll serve` does not rebuild for nothing.
    for name in have.keys() - images.keys():
        (img_dir / name).unlink()
    for name, data in images.items():
        if have.get(name) != data:
            img_dir.mkdir(parents=True, exist_ok=True)
            (img_dir / name).write_bytes(data)
    if old is not None and not untouched(old):
        backup = ROOT / "_publish" / "backups" / f"{slug}-{datetime.datetime.now():%Y%m%d-%H%M%S}.md"
        backup.parent.mkdir(exist_ok=True)
        backup.write_text(old)
        print(f"  {slug}: the file had been edited by hand; old version saved to {backup.relative_to(ROOT)}")
    if old != text:
        path.write_text(text)
    print(f"  {slug}: updated" + ("" if post.get("ready", False) else " (hidden: ready = false)"))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug", nargs="?")
    ap.add_argument("--diff", action="store_true")
    a = ap.parse_args()
    if not CONFIG.exists():
        sys.exit(f"{CONFIG} not found; see posts.example.toml")
    posts = tomllib.loads(CONFIG.read_text())
    if a.slug and a.slug not in posts:
        sys.exit(f"'{a.slug}' is not in posts.local.toml. Known posts: {', '.join(posts)}")
    failed = False
    for slug in [a.slug] if a.slug else posts:
        try:
            update(slug, posts[slug], a.diff)
        except PublishError as e:
            failed = True
            print(f"  {slug}: NOT UPDATED: {e}", file=sys.stderr)
    sys.exit(failed)


if __name__ == "__main__":
    main()
