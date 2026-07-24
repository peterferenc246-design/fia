#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HTML klon trestneho oznamenia Telekom/Schufa — 9 jazykov z podpisanych originalov."""
import json, re, html as H

L9=["de","en","sk","hr","pl","es","it","fr","sv"]
FLAG={"de":"de","en":"gb","sk":"sk","hr":"hr","pl":"pl","es":"es","it":"it","fr":"fr","sv":"se"}
TXT=json.load(open('to_text.json',encoding='utf-8'))
SHA="main"
BASE=("https://cdn.jsdelivr.net/gh/peterferenc246-design/fia@"+SHA+
      "/telekom-schufa-trestne-oznamenie/odoslane/")
ORIG7=BASE+"22_Strafrechtliche_Mitteilung_Telekom_and_Schufa_DE-HR-EN-FR-PL-IT-SK_signed_with_QES.pdf"
ORIG2=BASE+"Strafrechtliche_Mitteilung_Telekom-Schufa_ES-SV_v1.3.pdf"
QES={"de":9,"hr":9,"en":9,"fr":9,"pl":9,"it":9,"sk":9}

TIT={"de":"Strafrechtliche Mitteilung — Deutsche Telekom AG und Schufa Holding AG",
 "en":"Criminal complaint — Deutsche Telekom AG and Schufa Holding AG",
 "sk":"Trestné oznámenie — Deutsche Telekom AG a Schufa Holding AG",
 "hr":"Kaznena prijava — Deutsche Telekom AG i Schufa Holding AG",
 "pl":"Zawiadomienie o przestępstwie — Deutsche Telekom AG i Schufa Holding AG",
 "es":"Denuncia penal — Deutsche Telekom AG y Schufa Holding AG",
 "it":"Denuncia penale — Deutsche Telekom AG e Schufa Holding AG",
 "fr":"Dénonciation pénale — Deutsche Telekom AG et Schufa Holding AG",
 "sv":"Brottsanmälan — Deutsche Telekom AG och Schufa Holding AG"}
ORIGL={"de":"ORIGINAL","en":"ORIGINAL","sk":"ORIGINÁL","hr":"IZVORNIK","pl":"ORYGINAŁ",
 "es":"ORIGINAL","it":"ORIGINALE","fr":"ORIGINAL","sv":"ORIGINAL"}
KOPIA={"de":"KOPIE DES ORIGINALS — Übersetzung","en":"COPY OF THE ORIGINAL — translation",
 "sk":"KÓPIA ORIGINÁLU — preklad","hr":"PRESLIKA IZVORNIKA — prijevod","pl":"KOPIA ORYGINAŁU — tłumaczenie",
 "es":"COPIA DEL ORIGINAL — traducción","it":"COPIA DELL'ORIGINALE — traduzione",
 "fr":"COPIE DE L'ORIGINAL — traduction","sv":"KOPIA AV ORIGINALET — översättning"}
STIAHNI={"de":"⬇ Signiertes Original (QES)","en":"⬇ Signed original (QES)","sk":"⬇ Podpísaný originál (QES)",
 "hr":"⬇ Potpisani izvornik (QES)","pl":"⬇ Podpisany oryginał (QES)","es":"⬇ Original firmado (QES)",
 "it":"⬇ Originale firmato (QES)","fr":"⬇ Original signé (QES)","sv":"⬇ Signerat original (QES)"}
POZN={"de":"Nichtamtliche Übersetzung. Rechtsverbindlich ist die deutsche Originalfassung vom 11.07.2024, unterzeichnet mit qualifizierter elektronischer Signatur (QES).",
 "en":"Unofficial translation. The legally binding version is the German original of 11 July 2024, signed with a qualified electronic signature (QES).",
 "sk":"Neoficiálny preklad. Právne záväzné je nemecké originálne znenie z 11.07.2024 podpísané kvalifikovaným elektronickým podpisom (QES).",
 "hr":"Neslužbeni prijevod. Pravno obvezujuća je njemačka izvorna verzija od 11.07.2024. potpisana kvalificiranim elektroničkim potpisom (QES).",
 "pl":"Tłumaczenie nieoficjalne. Wiążąca prawnie jest niemiecka wersja oryginalna z 11.07.2024 podpisana kwalifikowanym podpisem elektronicznym (QES).",
 "es":"Traducción no oficial. La versión jurídicamente vinculante es el original alemán de 11.07.2024, firmado con firma electrónica cualificada (QES).",
 "it":"Traduzione non ufficiale. Fa fede la versione originale tedesca dell'11.07.2024, firmata con firma elettronica qualificata (QES).",
 "fr":"Traduction non officielle. Seule fait foi la version originale allemande du 11.07.2024, signée par signature électronique qualifiée (QES).",
 "sv":"Inofficiell översättning. Rättsligt bindande är den tyska originalversionen av den 11.07.2024, undertecknad med kvalificerad elektronisk underskrift (QES)."}

POPIS={"de":"Kontoauszug — Zahlungen für den Internetanschluss der Telekom (Beweis)",
 "en":"Bank statement — payments for the Telekom internet connection (evidence)",
 "sk":"Výpis z bankového účtu — úhrady za internetové pripojenie Telekom (dôkaz)",
 "hr":"Izvod s bankovnog računa — plaćanja za internetsku vezu Telekom (dokaz)",
 "pl":"Wyciąg bankowy — płatności za łącze internetowe Telekom (dowód)",
 "es":"Extracto bancario — pagos por la conexión a internet de Telekom (prueba)",
 "it":"Estratto conto — pagamenti per la connessione internet Telekom (prova)",
 "fr":"Relevé bancaire — paiements pour la connexion internet Telekom (preuve)",
 "sv":"Kontoutdrag — betalningar för Telekoms internetanslutning (bevis)"}
IMGB="https://cdn.jsdelivr.net/gh/peterferenc246-design/fia@main/telekom-schufa-trestne-oznamenie/img/"
def obrazky(L):
    return ('<figure class="dok"><img src="'+IMGB+'banka-1.jpg" alt="">'
            '<img src="'+IMGB+'banka-2.jpg" alt="">'
            '<figcaption>'+H.escape(POPIS[L])+'</figcaption></figure>')

def odseky(t):
    """text z PDF -> odseky; nadpisy a odrazky rozpozna heuristicky"""
    t = re.sub(r'\n{3,}', '\n\n', t.strip())
    riadky = t.split("\n")
    out, buf = [], []
    def flush():
        if buf:
            s = " ".join(x.strip() for x in buf if x.strip())
            s = re.sub(r'\s{2,}', ' ', s).strip()
            if s: out.append(("p", s))
            buf.clear()
    for ln in riadky:
        r = ln.strip()
        if not r:
            flush(); continue
        if re.match(r'^(Článok|Artikel|Article|Articolo|Artículo|Članak|Artykuł|Artikel)\s+\d', r) \
           or re.match(r'^[A-ZÁČĎÉÍĽŇÓŘŠŤÚÝŽÄÖÜÅ][A-ZÁČĎÉÍĽŇÓŘŠŤÚÝŽÄÖÜÅ \-–—]{6,}$', r):
            flush(); out.append(("h", r)); continue
        if re.match(r'^[•·\-–]\s+', r):
            flush(); out.append(("li", re.sub(r'^[•·\-–]\s+', '', r))); continue
        buf.append(r)
    flush()
    return out

def blok(L):
    h, li = [], []
    vlozene=False
    for typ, s in odseky(TXT[L]):
        if typ == "li":
            li.append("<li>"+H.escape(s)+"</li>"); continue
        if li:
            h.append("<ul>"+"".join(li)+"</ul>"); li = []
        h.append(("<h4>" if typ == "h" else "<p>") + H.escape(s) + ("</h4>" if typ == "h" else "</p>"))
        if (not vlozene) and typ=="p" and "108" in s and ("40" in s or "68" in s):
            h.append(obrazky(L)); vlozene=True
    if li: h.append("<ul>"+"".join(li)+"</ul>")
    if not vlozene: h.append(obrazky(L))
    return "".join(h)

flags = "".join(f'<button class="f{" on" if L=="de" else ""}" data-l="{L}">'
                f'<img src="https://flagcdn.com/{FLAG[L]}.svg" alt="{L.upper()}"></button>' for L in L9)
show  = "".join(f'body[data-l="{L}"] .b.{L}{{display:block}}body[data-l="{L}"] .i.{L}{{display:inline}}' for L in L9)
bloky = "".join(
 f'<div class="b {L}"><div class="mark">'
 + (f'<b>{ORIGL[L]}</b>' if L=="de" else f'<b>{KOPIA[L].split("—")[0].strip()}</b> —{KOPIA[L].split("—",1)[1]}')
 + f'</div><div class="note">{H.escape(POZN[L])}</div>'
 + f'<h2>{H.escape(TIT[L])}</h2>' + blok(L) + '</div>' for L in L9)

HTML=f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Strafrechtliche Mitteilung — Telekom / Schufa · FIA FOX</title>
<style>
:root{{--navy:#1F3864;--red:#C00000;--gold:#f0c040;--bd:#c9d8e8;--yellow:#fff6d6}}
*{{box-sizing:border-box}}
body{{margin:0;background:#f4f6f9;color:#22303f;
 font:16px/1.62 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif}}
#top{{position:sticky;top:0;z-index:9;background:var(--navy);color:#fff;padding:9px 16px;
 display:flex;align-items:center;gap:9px;flex-wrap:wrap}}
#top a{{color:#fff;text-decoration:none;font-size:13px;border-bottom:1px solid rgba(255,255,255,.45)}}
#top .sp{{flex:1}}
.f{{background:none;border:1px solid rgba(255,255,255,.4);border-radius:3px;padding:0;cursor:pointer;
 width:30px;height:20px;opacity:.55;overflow:hidden}}
.f img{{width:30px;height:20px;object-fit:cover;display:block}}
.f.on{{opacity:1;border-color:#ffd34d;box-shadow:0 0 0 2px rgba(255,211,77,.5)}}
.dl{{background:#ffd34d;color:#3a2c00;border-radius:4px;padding:4px 12px;font-weight:700;font-size:12.5px;border:0}}
.wrap{{max-width:860px;margin:0 auto;padding:22px 18px 60px}}
.head{{background:var(--navy);color:#fff;border-radius:8px;padding:22px 26px;margin-bottom:18px}}
.head h1{{margin:0 0 6px;font-size:21px;line-height:1.3}}
.head .m{{font-size:13px;opacity:.9;line-height:1.6}}
.head .r{{margin-top:10px;padding-top:9px;border-top:1px solid rgba(255,255,255,.25);font-size:12.5px;
 font-family:Consolas,"Courier New",monospace;color:#ffd34d}}
.b{{display:none;background:#fff;border:1px solid var(--bd);border-radius:8px;padding:24px 28px}}
.b h2{{font-size:19px;color:var(--navy);margin:0 0 16px;line-height:1.35}}
.b h4{{font-size:15px;color:var(--navy);margin:20px 0 6px}}
.b p{{margin:0 0 10px}}
.b ul{{margin:0 0 12px;padding-left:22px}}
.b li{{margin-bottom:5px}}
.mark{{font-size:11.5px;letter-spacing:.03em;background:#eef2f7;color:#54637a;border-left:3px solid #b9c4d1;
 border-radius:3px;padding:5px 10px;margin-bottom:10px}}
.mark b{{color:var(--navy)}}
.note{{background:var(--yellow);border:1px solid var(--gold);border-radius:4px;padding:9px 13px;
 font-size:12.5px;margin-bottom:16px}}
.dok{{margin:18px 0;padding:14px;background:#f7fafd;border:1px solid var(--bd);border-radius:6px}}
.dok img{{display:block;max-width:100%;height:auto;border:1px solid var(--bd);border-radius:4px;margin:0 auto 10px}}
.dok figcaption{{font-size:12.5px;color:#5a6a7d;text-align:center;font-style:italic}}
.i{{display:none}}
{show}
</style></head>
<body data-l="de">

<div id="top">
 <a href="https://register.foxprof.club/">← FIA FOX</a>
 {flags}
 <span class="sp"></span>
 <a class="dl" href="{ORIG7}#page=9" target="_blank" rel="noopener">{"".join(f'<span class="i {L}">{STIAHNI[L]}</span>' for L in L9)}</a>
</div>

<div class="wrap">
<div class="head">
 <h1>{"".join(f'<span class="i {L}">{H.escape(TIT[L])}</span>' for L in L9)}</h1>
 <div class="m">Polizeiinspektion Landshut · 11.07.2024 · Peter Ferenc<br>
  Deutsche Telekom AG · Schufa Holding AG · GDPR / DSGVO</div>
 <div class="r">709 AR 303/24 601 · TFIA-2026-JV</div>
</div>

{bloky}
</div>

<script>
document.querySelectorAll('.f').forEach(function(b){{
 b.addEventListener('click',function(){{
  document.body.dataset.l=b.dataset.l; document.documentElement.lang=b.dataset.l;
  document.querySelectorAll('.f').forEach(function(x){{x.classList.remove('on');}});
  b.classList.add('on');
  var d=document.querySelector('.dl');
  d.href = (['es','sv'].indexOf(b.dataset.l)>=0) ? '{ORIG2}' : '{ORIG7}#page=9';
  window.scrollTo(0,0);
 }});
}});
</script>
</body></html>"""

open('trestne-oznamenie-telekom-schufa.html','w',encoding='utf-8').write(HTML)
print("HTML:", len(HTML), "znakov")
for L in L9:
    n=len(re.findall(r'<p>|<li>|<h4>', blok(L)))
    print(f"  {L}: {len(TXT[L]):>6} zn. zdroja -> {n:>3} blokov")
