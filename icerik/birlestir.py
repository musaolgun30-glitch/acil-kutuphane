"""Acil durum kütüphanesini (ve varsa Türkçe Vikipedi'yi) tek bir ZIM dosyasında birleştirir.

Kullanım:
  python3 birlestir.py acil-kutuphane.html cikti.zim [vikipedi.zim]
"""
import datetime, html, io, json, re, sys, time
from libzim.reader import Archive
from libzim.writer import Creator, Hint, Item, StringProvider
from PIL import Image, ImageDraw

kaynak, cikti = sys.argv[1], sys.argv[2]
wiki = Archive(sys.argv[3]) if len(sys.argv) > 3 else None

src = open(kaynak, encoding="utf-8").read()
data = json.loads(re.search(r'<script type="application/json" id="seed">([\s\S]*?)</script>', src).group(1))
items, cats = data["items"], data["cats"]
P = "_acil/"

CSS = """body{font:17px/1.55 system-ui,sans-serif;margin:0;color:#141414;background:#fff}
header{background:#c8201a;color:#fff;padding:18px 16px}header a{color:#fff}
main{max-width:820px;margin:0 auto;padding:16px}h1{margin:0;font-size:30px;line-height:1.1}
h2{font-size:22px;margin:26px 0 6px}.warn{border-left:5px solid #c8201a;background:#fdecea;padding:10px 14px;font-weight:600;margin:12px 0}
.cat{color:#c8201a;font-weight:700}a{color:#b0170f}li{margin:4px 0}.kw{color:#777;font-size:14px}
.wiki{display:block;background:#141414;color:#fff;text-decoration:none;padding:14px 16px;border-radius:10px;font-weight:700;margin:8px 0 18px}
@media(prefers-color-scheme:dark){body{background:#121212;color:#eee}.warn{background:#2a1513}a{color:#ff7a70}.wiki{background:#eee;color:#141414}}"""


def page(title, body, home=True):
    back = '<a href="index">← Acil durum kütüphanesi</a>' if home else ""
    return (f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title>'
            f'<link rel="stylesheet" href="stil.css"></head><body><header>{back}<h1>{html.escape(title)}</h1></header>'
            f'<main>{body}</main></body></html>')


def render(b):
    out, ul = [], False
    for l in b.split("\n"):
        li = l.startswith("- ")
        if ul and not li:
            out.append("</ul>"); ul = False
        if li:
            if not ul:
                out.append("<ul>"); ul = True
            out.append("<li>" + html.escape(l[2:]) + "</li>")
        elif l.startswith("## "):
            out.append("<h2>" + html.escape(l[3:]) + "</h2>")
        elif l.startswith("! "):
            out.append('<div class="warn">' + html.escape(l[2:]) + "</div>")
        elif l.strip():
            out.append("<p>" + html.escape(l) + "</p>")
    if ul:
        out.append("</ul>")
    return "".join(out)


class It(Item):
    def __init__(s, path, title, content, mime, front):
        s.p, s.t, s.c, s.m, s.f = path, title, content, mime, front
    def get_path(s): return s.p
    def get_title(s): return s.t
    def get_mimetype(s): return s.m
    def get_contentprovider(s): return StringProvider(s.c)
    def get_hints(s): return {Hint.FRONT_ARTICLE: s.f, Hint.COMPRESS: not s.m.startswith(("image/", "video/", "audio/"))}


img = Image.new("RGB", (48, 48), "#c8201a"); d = ImageDraw.Draw(img)
d.rectangle([20, 8, 28, 40], fill="white"); d.rectangle([8, 20, 40, 28], fill="white")
ikon = io.BytesIO(); img.save(ikon, "PNG")

giris = '<p>İnternetsiz çalışan acil durum ve yeniden yapılanma bilgileri. Üstteki arama kutusuna konu yazın.</p>'
if wiki is not None:
    giris += f'<a class="wiki" href="../{html.escape(wiki.main_entry.get_item().path)}">Türkçe Vikipedi’ye git →</a>'
for c in cats:
    arts = [x for x in items if x["c"] == c]
    if arts:
        giris += f"<h2>{html.escape(c)}</h2><ul>" + "".join(
            f'<li><a href="{html.escape(x["id"])}">{html.escape(x["t"])}</a></li>' for x in arts) + "</ul>"

with Creator(cikti).config_indexing(True, "tur").config_nbworkers(4) as cr:
    cr.set_mainpath(P + "index")
    cr.add_illustration(ikon.getvalue(), 48)
    meta = {"Name": "acil-kutuphane_tr", "Title": "Acil Kütüphane", "Language": "tur",
            "Creator": "Acil Kütüphane" + (" ve Vikipedi yazarları" if wiki else ""),
            "Publisher": "Acil Kütüphane",
            "Description": "İnternetsiz acil durum bilgileri" + (" ve Türkçe Vikipedi" if wiki else ""),
            "Date": datetime.date.today().isoformat(), "Tags": "_category:other;acil;ilkyardim"}
    for k, v in meta.items():
        cr.add_metadata(k, v)
    cr.add_item(It(P + "stil.css", "", CSS, "text/css", False))
    cr.add_item(It(P + "index", "Acil durum kütüphanesi", page("Acil durum kütüphanesi", giris, False), "text/html", True))
    for x in items:
        body = f'<div class="cat">{html.escape(x["c"])}</div>' + render(x["b"])
        if x.get("k"):
            body += f'<p class="kw">Anahtar kelimeler: {html.escape(x["k"])}</p>'
        cr.add_item(It(P + x["id"], x["t"], page(x["t"], body), "text/html", True))

    if wiki is not None:
        n, bas = wiki.entry_count, time.time()
        for i in range(n):
            e = wiki.get_entry_by_id(i)
            if e.path.startswith(P):
                continue
            if e.is_redirect:
                cr.add_redirection(e.path, e.title, e.get_redirect_entry().path, {Hint.FRONT_ARTICLE: False})
            else:
                it = e.get_item()
                cr.add_item(It(e.path, e.title, bytes(it.content), it.mimetype, it.mimetype == "text/html"))
            if i % 50000 == 0:
                print(f"{i}/{n} kayıt kopyalandı ({int(time.time() - bas)} sn)", flush=True)
print("Tamam:", cikti)
