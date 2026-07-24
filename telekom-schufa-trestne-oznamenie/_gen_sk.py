#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SK klon trestneho oznamenia — verne z Wordu (tabulky, citaty, odkazy),
   hlavicka z originalu, bankove vypisy a podpis."""
import re, json, html as H, markdown

IMG = "img/"
ORIG = ("https://cdn.jsdelivr.net/gh/peterferenc246-design/fia@main/telekom-schufa-trestne-oznamenie/"
        "odoslane/22_Strafrechtliche_Mitteilung_Telekom_and_Schufa_DE-HR-EN-FR-PL-IT-SK_signed_with_QES.pdf")

HEAD = json.load(open('to_head.json', encoding='utf-8'))["sk"]
md = open('to_sk.md', encoding='utf-8').read().replace('\r', '')

# odkaz na chybajuci obrazok z Wordu (image2.png nemame) — text ostava
md = re.sub(r'!\[\]\([^)]*\)', '', md)

# bankove vypisy za odsek o nakladoch 108 € / 40 € / 68 €
BANKY = ('\n\n<figure class="dok"><img src="'+IMG+'banka-1.jpg" alt="Výpis z účtu — úhrada Telekom">'
         '<img src="'+IMG+'banka-2.jpg" alt="Doklad o úhrade Telekom">'
         '<figcaption>Výpis z bankového účtu a doklad — úhrady za internetové pripojenie Telekom (dôkaz)</figcaption>'
         '</figure>\n\n')
riadky = md.split('\n')
for i, l in enumerate(riadky):
    if '108' in l and '40' in l and '68' in l:
        riadky[i] = l + BANKY
        break
md = '\n'.join(riadky)

telo = markdown.markdown(md, extensions=['tables', 'sane_lists'])

# hlavicka z originalu
EMOJI = "📍📧📞📠🌐✉"
def stlpec(zoz, vynech=()):
    out = []
    for blok in zoz:
        blok = blok.strip()
        if not blok or any(v in blok for v in vynech):
            continue
        # z bloku vytiahni emoji a text; emoji patri pred text, nie na samostatny riadok
        ikona = ""
        casti = []
        for r in blok.split("\n"):
            r = r.strip()
            if not r:
                continue
            ik = "".join(c for c in r if c in EMOJI)
            txt = "".join(c for c in r if c not in EMOJI).strip(" ,")
            if ik and not ikona:
                ikona = ik
            if txt:
                casti.append(txt)
        if not casti:
            continue
        text = ", ".join(casti)
        out.append('<div>' + (ikona + " " if ikona else "") + H.escape(text) + '</div>')
    return ''.join(out)

lav  = stlpec(HEAD["lavo"],  ("SLOVENSKÁ VERZIA", "Neoficiálny preklad"))
prav = stlpec(HEAD["pravo"], ("11.07.2024", "Kumhausen, 11.7.2024"))
POZN = next((t for t in HEAD["lavo"] if "Neoficiálny preklad" in t), "")

PODPIS = ('<div class="podpis"><div class="pl">S úctou,<br><br>V Kumhausene, 11.7.2024</div>'
          '<div class="pr"><img src="'+IMG+'podpis.jpg" alt="Podpis">'
          '<div class="pm">Peter Ferenc</div></div></div>'
          '<p class="qes">[Originál z 11.07.2024 je podpísaný kvalifikovaným elektronickým podpisom — eIDAS]</p>')

HTML = f"""<!DOCTYPE html>
<html lang="sk"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Trestné oznámenie — Telekom / Schufa · FIA FOX</title>
<style>
:root{{--navy:#1F3864;--red:#C00000;--gold:#f0c040;--bd:#c9d8e8;--yellow:#fff6d6}}
*{{box-sizing:border-box}}
body{{margin:0;background:#f4f6f9;color:#22303f;
 font:16px/1.62 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif}}
#top{{position:sticky;top:0;z-index:9;background:var(--navy);color:#fff;padding:9px 16px;
 display:flex;align-items:center;gap:10px;flex-wrap:wrap}}
#top a{{color:#fff;text-decoration:none;font-size:13px;border-bottom:1px solid rgba(255,255,255,.45)}}
#top .sp{{flex:1}}
.dl{{background:#ffd34d;color:#3a2c00;border-radius:4px;padding:5px 13px;font-weight:700;font-size:12.5px;border-bottom:0!important}}
.wrap{{max-width:900px;margin:0 auto;padding:22px 18px 60px}}
.doc{{background:#fff;border:1px solid var(--bd);border-radius:8px;padding:34px 40px}}
.hl{{display:flex;gap:30px;flex-wrap:wrap;padding-bottom:16px;border-bottom:1px solid var(--bd)}}
.hl .c{{flex:1 1 46%;font-size:14px;line-height:1.55}}
.hl .c div:first-child{{font-weight:700;color:var(--navy)}}
.datum{{text-align:right;font-size:14px;margin:14px 0 0}}
h1.t{{text-align:center;font-size:24px;color:var(--navy);margin:26px 0 20px}}
.pozn{{background:var(--yellow);border:1px solid var(--gold);border-radius:4px;padding:10px 14px;
 font-size:12.5px;margin:0 0 22px}}
.telo p{{margin:0 0 11px}}
.telo blockquote{{margin:0 0 11px;padding:0 0 0 14px;border-left:3px solid var(--bd);color:#2b3a4d}}
.telo ul{{margin:0 0 12px;padding-left:22px}}
.telo li{{margin-bottom:5px}}
.telo table{{width:100%;border-collapse:collapse;margin:10px 0 16px;font-size:14px}}
.telo th,.telo td{{border:1px solid var(--bd);padding:6px 9px;vertical-align:top;text-align:left}}
.telo th{{background:#eef4fb;color:var(--navy)}}
.telo a{{color:#0563C1}}
.telo h1,.telo h2,.telo h3{{font-size:16px;color:var(--navy);margin:20px 0 8px}}
.dok{{margin:18px 0;padding:14px;background:#f7fafd;border:1px solid var(--bd);border-radius:6px}}
.dok img{{display:block;max-width:100%;height:auto;border:1px solid var(--bd);border-radius:4px;margin:0 auto 10px}}
.dok figcaption{{font-size:12.5px;color:#5a6a7d;text-align:center;font-style:italic}}
.podpis{{display:flex;gap:30px;flex-wrap:wrap;margin:34px 0 0;page-break-inside:avoid}}
.podpis .pl{{flex:1 1 45%;align-self:flex-end;font-size:15px}}
.podpis .pr{{flex:1 1 40%;text-align:center}}
.podpis .pr img{{max-width:230px;height:auto;display:block;margin:0 auto -6px}}
.podpis .pm{{border-top:1px dotted #55606d;padding-top:4px;font-size:15px}}
.qes{{font-size:12.5px;color:#5a6a7d;font-style:italic;margin-top:16px}}
</style></head>
<body>

<div id="top">
 <a href="https://register.foxprof.club/">← FIA FOX</a>
 <span class="sp"></span>
 <a class="dl" href="{ORIG}#page=50" target="_blank" rel="noopener">⬇ Podpísaný originál (QES)</a>
</div>

<div class="wrap"><div class="doc">

<div class="hl"><div class="c">{lav}</div><div class="c">{prav}</div></div>
<div class="datum">Kumhausen, 11.7.2024</div>

<h1 class="t">Trestné oznámenie</h1>

<div class="pozn">{H.escape(POZN)}</div>

<div class="telo">
{telo}
</div>

{PODPIS}

</div></div>
</body></html>"""

open('to_sk.html','w',encoding='utf-8').write(HTML)
print("SK klon:", len(HTML), "znakov")
print("  tabuliek:", HTML.count("<table"), "| odkazov:", HTML.count("<a href"),
      "| obrázkov:", HTML.count("<img"), "| citátov:", HTML.count("<blockquote"))
