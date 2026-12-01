"""Convert the scraped Seneca DSA HTML pages back into Docusaurus markdown.

Python tabs are kept, C++ tabs are dropped. Code blocks that only exist in C++
are kept as ```cpp and listed in cpp_only.txt so they can be rewritten by hand.
"""
import json
import os
import re
import urllib.parse
import urllib.request
from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(ROOT, "html")
DOCS = os.path.join(ROOT, "..", "site", "docs")
BASE = "/data-structures-and-algorithms"
SITE = "https://seneca-ictoer.github.io" + BASE

cpp_only = []
images = {}


def page_file(path):
    path = path.strip("/")
    return os.path.join(HTML, (path.replace("/", "__") or "index") + ".html")


def load(path):
    with open(page_file(path), encoding="utf8") as f:
        return BeautifulSoup(f, "html.parser")


def esc(text):
    text = text.replace("\\", "\\\\")
    for ch in "*_`[]$<>|":
        text = text.replace(ch, "\\" + ch)
    return text


def tex_of(katex):
    ann = katex.find("annotation", attrs={"encoding": "application/x-tex"})
    tex = ann.get_text() if ann else katex.get_text()
    return re.sub("[\u200b\u2061]", "", tex).strip()


def fix_href(href, cur_section):
    if href.startswith(BASE):
        href = href[len(BASE):] or "/"
    return href


def image(src, alt, cur_section):
    if src.startswith("data:"):
        import base64
        import hashlib
        head, data = src.split(",", 1)
        ext = head.split("/")[1].split(";")[0].replace("svg+xml", "svg")
        raw = base64.b64decode(data) if ";base64" in head else urllib.parse.unquote(data).encode()
        name = f"inline-{hashlib.sha1(raw).hexdigest()[:10]}.{ext}"
        dest = os.path.join(DOCS, cur_section, "images", name)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as f:
            f.write(raw)
        return f"![{alt}](./images/{name})"
    if src.startswith(BASE):
        src = src[len(BASE):]
    url = src if src.startswith("http") else "https://seneca-ictoer.github.io" + BASE + src
    name = os.path.basename(src.split("?")[0])
    name = re.sub(r"-[0-9a-f]{20,}(\.\w+)$", r"\1", name)
    images[url] = os.path.join(DOCS, cur_section, "images", name)
    return f"![{alt}](./images/{name})"


def inline(node, sec, in_table=False):
    out = []
    for c in node.children:
        if isinstance(c, NavigableString):
            t = str(c).replace("\u200b", "")
            out.append(esc(re.sub(r"\s+", " ", t)))
            continue
        cls = c.get("class", [])
        if "katex-display" in cls:
            out.append(f"\n\n$$\n{tex_of(c)}\n$$\n\n")
        elif "katex" in cls:
            out.append(f"${tex_of(c)}$")
        elif c.name in ("strong", "b"):
            out.append(f"**{inline(c, sec, in_table).strip()}**")
        elif c.name in ("em", "i"):
            out.append(f"*{inline(c, sec, in_table).strip()}*")
        elif c.name == "code":
            t = c.get_text()
            out.append(f"``{t}``" if "`" in t else f"`{t}`")
        elif c.name == "a":
            if "hash-link" in cls or not c.get("href"):
                out.append(inline(c, sec, in_table))
                continue
            out.append(f"[{inline(c, sec, in_table)}]({fix_href(c.get('href', ''), sec)})")
        elif c.name == "img":
            out.append(image(c["src"], c.get("alt", ""), sec))
        elif c.name == "br":
            out.append("<br/>" if in_table else "  \n")
        elif c.name in ("sup", "sub"):
            out.append(f"<{c.name}>{inline(c, sec, in_table)}</{c.name}>")
        else:
            out.append(inline(c, sec, in_table))
    return "".join(out)


def code_block(div, sec):
    pre = div.find("pre")
    lang = next((c[9:] for c in pre.get("class", []) if c.startswith("language-")), "")
    lang = {"c++": "cpp", "py": "python"}.get(lang, lang)
    lines = pre.select("span.token-line")
    text = "\n".join(l.get_text() for l in lines) if lines else pre.get_text()
    title = div.select_one("div[class*=codeBlockTitle]")
    head = f"```{lang}" + (f' title="{title.get_text()}"' if title else "")
    return lang, f"{head}\n{text.rstrip()}\n```"


def table(t, sec):
    rows = []
    for tr in t.find_all("tr"):
        rows.append([inline(td, sec, True).strip().replace("\n", " ") for td in tr.find_all(["td", "th"])])
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    has_head = t.find("thead") is not None
    head = rows[0] if has_head else [""] * width
    body = rows[1:] if has_head else rows
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * width]
    lines += ["| " + " | ".join(r) + " |" for r in body]
    return "\n".join(lines)


def lst(node, sec, depth=0):
    out = []
    ordered = node.name == "ol"
    start = int(node.get("start", 1))
    for i, li in enumerate(node.find_all("li", recursive=False)):
        marker = f"{start + i}. " if ordered else "- "
        pad = " " * len(marker)
        parts = []
        inline_buf = []
        for c in li.children:
            if isinstance(c, Tag) and c.name in ("ul", "ol", "pre", "div", "table", "p"):
                if inline_buf:
                    parts.append(inline_from_list(inline_buf, sec))
                    inline_buf = []
                parts.append(block(c, sec))
            else:
                inline_buf.append(c)
        if inline_buf:
            parts.append(inline_from_list(inline_buf, sec))
        parts = [p.strip("\n") for p in parts if p.strip()]
        body = "\n\n".join(parts) if any("\n" in p for p in parts[1:]) else "\n".join(parts)
        body = body.replace("\n", "\n" + pad)
        out.append(marker + body)
    return "\n".join(out)


def inline_from_list(nodes, sec):
    wrapper = BeautifulSoup("<span></span>", "html.parser").span
    for n in nodes:
        wrapper.append(n.__copy__() if isinstance(n, Tag) else NavigableString(str(n)))
    return inline(wrapper, sec).strip()


def tabs(div, sec, page):
    labels = [li.get_text(strip=True) for li in div.select("ul[role=tablist] > li")]
    panels = div.select_one("div.margin-top--md").find_all("div", attrs={"role": "tabpanel"}, recursive=False)
    pairs = list(zip(labels, panels))
    py = [p for l, p in pairs if "python" in l.lower()]
    if py:
        return blocks(py[0], sec, page)
    cpp_only.append(f"{page}: tabs {labels}")
    return blocks(panels[0], sec, page)


def admonition(div, sec, page):
    kind = next(c.split("-")[-1] for c in div["class"] if c.startswith("theme-admonition-"))
    heading = div.select_one("div[class*=admonitionHeading]").get_text(strip=True)
    content = blocks(div.select_one("div[class*=admonitionContent]"), sec, page)
    default = {"info": "info", "tip": "tip", "caution": "caution", "danger": "danger", "warning": "warning", "note": "note"}
    title = "" if heading.lower() == default.get(kind, kind) else " " + heading
    return f":::{kind}{title}\n\n{content}\n\n:::"


def block(c, sec, page=""):
    if isinstance(c, NavigableString):
        t = str(c).strip()
        return esc(t) if t else ""
    cls = c.get("class", [])
    if c.name == "header":
        return ""
    if c.name in ("h1", "h2", "h3", "h4", "h5", "h6"):
        return "#" * int(c.name[1]) + " " + inline(c, sec).strip()
    if c.name == "p":
        return inline(c, sec).strip()
    if c.name in ("ul", "ol"):
        return lst(c, sec)
    if c.name == "table":
        return table(c, sec)
    if c.name == "hr":
        return "---"
    if c.name == "img":
        return image(c["src"], c.get("alt", ""), sec)
    if c.name == "blockquote":
        return "\n".join("> " + l for l in blocks(c, sec, page).split("\n"))
    if c.name == "div" and "theme-code-block" in cls:
        lang, text = code_block(c, sec)
        if lang in ("cpp", "c"):
            cpp_only.append(f"{page}: code block")
        return text
    if c.name == "div" and "tabs-container" in cls:
        return tabs(c, sec, page)
    if c.name == "div" and "theme-admonition" in cls:
        return admonition(c, sec, page)
    if c.name == "span" and "katex-display" in " ".join(cls) or c.select_one(":scope > .katex-display"):
        return f"$$\n{tex_of(c)}\n$$"
    if c.name in ("div", "span", "section", "figure", "details", "summary"):
        return blocks(c, sec, page)
    return inline(c, sec).strip()


def blocks(node, sec, page=""):
    parts = [block(c, sec, page) for c in node.children]
    return "\n\n".join(p for p in parts if p and p.strip())


def page_order():
    order, path, seen = [], "/", set()
    while path and path not in seen:
        seen.add(path)
        order.append(path)
        s = load(path)
        nxt = s.select_one("a.pagination-nav__link--next")
        path = fix_href(nxt["href"], "") if nxt else None
    return order


def main():
    order = page_order()
    all_pages = {os.path.basename(f)[:-5].replace("__", "/") for f in os.listdir(HTML)}
    print("ordered", len(order), "missing", sorted(all_pages - {p.strip("/") or "index" for p in order}))
    categories = {}
    for pos, path in enumerate(order):
        s = load(path)
        art = s.select_one("div.theme-doc-markdown")
        title = art.find("h1").get_text(strip=True)
        crumbs = [c.get_text(strip=True) for c in s.select("nav.theme-doc-breadcrumbs li")[1:]]
        p = path.strip("/")
        sec, slug = (p.split("/") if p else ("", "intro"))
        if sec and sec not in categories:
            categories[sec] = (crumbs[0], len(categories) + 1)
        body = blocks(art, sec, p or "index")
        desc = s.find("meta", attrs={"name": "description"})
        fm = [
            "---",
            f"id: {slug}",
            f"title: {json.dumps(title)}",
            f"sidebar_position: {pos}",
        ]
        if not sec:
            fm.append("slug: /")
        if desc and desc.get("content"):
            fm.append(f"description: {json.dumps(desc['content'])}")
        fm.append("---")
        md = "\n".join(fm) + f"\n\n# {esc(title)}\n\n" + body + "\n"
        md = re.sub(r"\n{3,}", "\n\n", md)
        out = os.path.join(DOCS, sec, slug + ".md")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf8", newline="\n") as f:
            f.write(md)
    for sec, (label, pos) in categories.items():
        with open(os.path.join(DOCS, sec, "_category_.json"), "w", encoding="utf8") as f:
            json.dump({"label": label, "position": pos + 1}, f, indent=2)
    for url, dest in images.items():
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if not os.path.exists(dest):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (python-dsa-notes)"})
                with urllib.request.urlopen(req) as r, open(dest, "wb") as f:
                    f.write(r.read())
            except Exception as e:
                print("IMG FAIL", url, e)
    with open(os.path.join(ROOT, "cpp_only.txt"), "w") as f:
        f.write("\n".join(cpp_only))
    print("images", len(images), "cpp-only", len(cpp_only))


if __name__ == "__main__":
    main()
