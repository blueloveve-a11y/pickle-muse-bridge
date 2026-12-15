#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A4 1장 안내문 HTML 생성 (한글 폰트 서브셋 + 일러스트 내장 → 어디서든 동일하게 인쇄).
실행: python3 promo/center-outreach/build_html.py
결과: promo/center-outreach/hometi_facility_brochure.html (자체 완결형 단일 파일)
레이아웃 높이 검사: python3 promo/center-outreach/check_html_fit.py
"""
import base64, io, os, re, tempfile
from fontTools import subset
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
SANS_TTF = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
SERIF_TTF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"

# ---------- 일러스트: 웹용 JPEG 로 압축해 내장 ----------
src = Image.open(os.path.join(BASE, "hometi-cover-illus.png")).convert("RGB")
w, h = src.size
crop = src.crop((0, 90, w, min(h, 90 + int(w / 3.086))))
crop = crop.resize((1600, int(1600 / 3.086)), Image.LANCZOS)
buf = io.BytesIO()
crop.save(buf, "JPEG", quality=86, optimize=True, progressive=True)
IMG_B64 = base64.b64encode(buf.getvalue()).decode()

TPL = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>홈티(기관 방문) 치료 안내 | 정관언어발달센터·해오름아동발달센터</title>
<style>
@font-face{font-family:"NCSansK";src:url(data:font/woff;base64,__SANS__) format("woff");font-weight:400;font-style:normal;font-display:swap}
@font-face{font-family:"NCSerifK";src:url(data:font/woff;base64,__SERIF__) format("woff");font-weight:400;font-style:normal;font-display:swap}
:root{
  --cream:#FDFAF4; --ink:#38322E; --sub:#6C6058; --green:#2C6052; --green-soft:#E8F0EA;
  --coral:#C67458; --coral-soft:#FAEBE2; --band:#F7F0E7; --line:#E7DCD0;
}
*{box-sizing:border-box}
html,body,.page{-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{margin:0;padding:0;background:#EFEAE2}
body{
  font-family:"NCSansK","Noto Sans KR","Noto Sans CJK KR","Malgun Gothic","Apple SD Gothic Neo",sans-serif;
  color:var(--ink); -webkit-font-smoothing:antialiased;
}
.page{
  width:210mm; min-height:297mm; padding:15mm 16mm 13mm; margin:8mm auto; background:var(--cream);
  position:relative; overflow:hidden; box-shadow:0 2mm 6mm rgba(0,0,0,.15);
  display:flex; flex-direction:column;
}
.page::before{content:"";position:absolute;top:-22mm;right:-22mm;width:66mm;height:66mm;border-radius:50%;background:#FAF3E8;z-index:0}
.page::after{content:"";position:absolute;bottom:-30mm;left:-26mm;width:62mm;height:62mm;border-radius:50%;background:#F7F0E4;z-index:0}
.page>*{position:relative;z-index:1}

.brand{font-size:8.4pt;color:var(--green);letter-spacing:.16em;margin:0 0 2.6mm}
.brand .dot{color:var(--coral);letter-spacing:0}
h1{font-family:"NCSerifK","Noto Serif KR","Noto Serif CJK KR",serif;font-weight:400;
   font-size:19pt;line-height:1.2;margin:0 0 1.4mm;letter-spacing:-.01em}
.sub-title{font-family:"NCSerifK","Noto Serif KR","Noto Serif CJK KR",serif;font-size:12.2pt;line-height:1.3;color:var(--green);margin:0 0 1.8mm}
.rule{width:19mm;height:1.2mm;background:var(--coral);border-radius:1mm;margin:0 0 3.4mm}
.lead{font-size:9pt;line-height:1.55;color:var(--sub);margin:0 0 4.0mm}

.banner{width:100%;height:29mm;object-fit:cover;object-position:center 42%;display:block;
  border-radius:2.9mm;border:.25mm solid #E2D6C8}

.highlight{background:var(--band);border-radius:2.2mm;border-left:1.1mm solid var(--coral);
  padding:3mm 4.4mm 3.2mm;margin:3.8mm 0}
.kicker{font-size:6.8pt;color:var(--coral);letter-spacing:.14em;margin:0 0 1.8mm}
.highlight h2{font-family:"NCSerifK","Noto Serif KR","Noto Serif CJK KR",serif;font-weight:400;
  font-size:14.2pt;line-height:1.3;margin:0 0 2mm}
.highlight p{font-size:8.6pt;line-height:1.6;color:#5C5048;margin:0}

h2.sec{font-family:"NCSerifK","Noto Serif KR","Noto Serif CJK KR",serif;font-weight:400;
  font-size:12.2pt;color:var(--green);margin:0 0 3mm}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:2.2mm}
.card{background:#fff;border:.25mm solid var(--line);border-radius:1.9mm;padding:2.5mm 3.2mm 2.6mm}
.card .ico{width:7.2mm;height:7.2mm;border-radius:50%;display:flex;align-items:center;justify-content:center;margin-bottom:2.5mm}
.card:nth-child(odd) .ico{background:var(--green-soft);color:var(--green)}
.card:nth-child(even) .ico{background:var(--coral-soft);color:var(--coral)}
.card .ico svg{width:4.5mm;height:4.5mm;display:block}
.card h3{font-size:10.4pt;font-weight:400;margin:0 0 1.6mm}
.card p{font-size:7.8pt;line-height:1.5;color:var(--sub);margin:0}
.caption{font-size:7.6pt;line-height:1.4;color:var(--sub);margin:1.6mm 0 3.0mm}

.hometi{background:var(--green-soft);border-radius:2.4mm;padding:1.8mm 4mm 2mm;margin:0 0 4.4mm}
.hometi h2.sec{margin:0 0 2.2mm}
.hometi h2.sec .hsub{font-family:"NCSansK","Noto Sans KR","Noto Sans CJK KR",sans-serif;
  font-size:7.4pt;color:#5D7A6C;margin-left:3mm;letter-spacing:0}
.hgrid{display:grid;grid-template-columns:1fr 1fr;gap:2.2mm}
.hcard{background:#fff;border:.25mm solid #D6E2D8;border-radius:1.8mm;padding:2.2mm 3mm;
  display:flex;align-items:center;gap:2.8mm}
.hcard .ico{flex:0 0 auto;width:8mm;height:8mm;border-radius:50%;display:flex;align-items:center;justify-content:center}
.hcard:nth-child(odd) .ico{background:var(--green-soft);color:var(--green)}
.hcard:nth-child(even) .ico{background:var(--coral-soft);color:var(--coral)}
.hcard .ico svg{width:5mm;height:5mm;display:block}
.hcard h3{font-size:10pt;font-weight:400;margin:0 0 .9mm}
.hcard p{font-size:7.4pt;line-height:1.4;color:var(--sub);margin:0}

.support{display:flex;flex-direction:column;gap:1.6mm}
.srow{display:flex;gap:3.2mm}
.srow .bullet{flex:0 0 auto;width:1.6mm;height:1.6mm;border-radius:50%;background:var(--coral);margin-top:2.8mm}
.srow h4{font-size:9pt;font-weight:400;margin:0 0 .5mm}
.srow p{font-size:7.5pt;line-height:1.5;color:var(--sub);margin:0}
.note{font-size:6.9pt;line-height:1.5;color:#86766C;margin:2mm 0 2.2mm}

.steps{display:flex;align-items:center;background:var(--green-soft);border-radius:1.7mm;padding:2.4mm 3mm;gap:.6mm}
.step{display:flex;align-items:center;gap:2mm;flex:1 1 0;font-size:7.8pt;color:#28483E;white-space:nowrap}
.step .num{flex:0 0 auto;width:3.6mm;height:3.6mm;border-radius:50%;background:var(--green);color:#fff;
  font-size:6.8pt;display:flex;align-items:center;justify-content:center}
.arrow{flex:0 0 auto;width:4.6mm;height:1.4mm;position:relative;margin:0 .4mm}
.arrow::before{content:"";position:absolute;top:.5mm;left:0;width:3.2mm;height:.45mm;background:#96B2A6}
.arrow::after{content:"";position:absolute;top:.05mm;left:3mm;width:1.4mm;height:1.4mm;
  border-top:.45mm solid #96B2A6;border-right:.45mm solid #96B2A6;transform:rotate(45deg)}

.partner{font-size:7.6pt;color:#7C7066;margin:2.4mm 0 0}

.footwrap{margin-top:auto;display:grid;grid-template-columns:1fr 70mm;gap:2.6mm;align-items:stretch}
.foot{background:#2C5A4E;border-radius:2.2mm;padding:2.8mm 4.4mm;color:#FFFBF4}
.foot .cols{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.foot h5{font-family:"NCSerifK","Noto Serif KR","Noto Serif CJK KR",serif;font-weight:400;font-size:9.4pt;margin:0 0 1.6mm}
.foot .tel{font-size:8.6pt;margin:0 0 1mm}
.foot .addr{font-size:6.2pt;color:#CEE0D7;margin:0}
.foot hr{border:0;border-top:.25mm solid #4E786C;margin:2.8mm 0 2.4mm}
.foot .ask{font-family:"NCSerifK","Noto Serif KR","Noto Serif CJK KR",serif;font-size:7.8pt;margin:0}
.foot .blog{font-size:6.2pt;color:#BED4CA;margin:1.8mm 0 0}

.who{background:#fff;border:.25mm solid var(--line);border-radius:2.2mm;
  padding:3.4mm 3.2mm 3mm 6mm;position:relative}
.who::before{content:"";position:absolute;left:3.5mm;top:3.9mm;width:.5mm;height:7.2mm;
  background:var(--coral);border-radius:.3mm}
.who .k{font-size:5.2pt;color:var(--coral);letter-spacing:.22em;margin:0 0 1.4mm}
.who .n{font-family:"NCSerifK","Noto Serif KR","Noto Serif CJK KR",serif;font-weight:400;
  font-size:12.8pt;line-height:1.15;margin:0 0 2.2mm;letter-spacing:.02em}
.who .r{font-size:6.1pt;line-height:1.4;color:var(--sub);margin:0 0 1mm}
.who .c{font-size:6.2pt;color:var(--green);margin:0;line-height:1.35}
.who hr{border:0;border-top:.25mm solid var(--line);margin:2.2mm 0 2mm}
.who .t{font-size:5.8pt;line-height:1.4;color:#5C5048;margin:0}

@media print{
  html,body{background:#fff}
  .page{margin:0;box-shadow:none;width:210mm;height:297mm;min-height:297mm}
  @page{size:A4;margin:0}
}
</style>
</head>
<body>
<div class="page">

  <p class="brand">정관언어발달센터 <span class="dot">·</span> 해오름아동발달센터</p>
  <h1>아이 곁으로 찾아가는 치료</h1>
  <p class="sub-title">홈티(기관 방문) 치료 안내</p>
  <div class="rule"></div>
  <p class="lead">이동이 어려운 아이들을 위해, 치료사가 직접 기관으로 찾아갑니다.</p>

  <img class="banner" alt="치료사가 시설에서 아이와 그림책을 함께 보며 수업하는 모습" src="data:image/jpeg;base64,__IMG__">

  <div class="highlight">
    <p class="kicker">가장 중요한 안내</p>
    <h2>치료사가 직접 기관으로 찾아가 수업을 실시합니다</h2>
    <p>꾸준히 치료를 받아야 하는데 움직이기 불편하거나, 시설 일정과 시간이 맞지 않아 센터 내원이 어려운 경우가 있습니다. 그런 아이들을 위해 치료사가 시설로 찾아가 아이에게 맞춘 수업을 진행합니다.</p>
  </div>

  <h2 class="sec">센터에서 진행하는 치료</h2>
  <div class="cards">
    <div class="card">
      <div class="ico"><svg viewBox="0 0 24 24" fill="none"><path d="M4 5.5h16v10.5H10.5L6 20v-4H4z" fill="currentColor"/><path d="M8 9.4h8M8 12.4h5" stroke="#FDFAF4" stroke-width="1.8" stroke-linecap="round"/></svg></div>
      <h3>언어치료</h3>
      <p>발음·어휘·문장, 대화 주고받기</p>
    </div>
    <div class="card">
      <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="3" y="14" width="8" height="7" rx="1.6" fill="currentColor" stroke="none"/><rect x="13" y="14" width="8" height="7" rx="1.6"/><rect x="8" y="4" width="8" height="7" rx="1.6"/><circle cx="12" cy="7.5" r="1.5" fill="currentColor" stroke="none"/></svg></div>
      <h3>놀이치료</h3>
      <p>놀이로 마음 표현, 관계와 정서</p>
    </div>
    <div class="card">
      <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="8.6" cy="14.4" r="4.9"/><circle cx="15.4" cy="14.4" r="4.9"/><circle cx="12" cy="9.2" r="4.9"/></svg></div>
      <h3>감각통합</h3>
      <p>감각 조절, 신체 협응과 집중</p>
    </div>
    <div class="card">
      <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="12" cy="9.6" r="4.6"/><rect x="10" y="15.6" width="4" height="2.1" rx=".7" fill="currentColor" stroke="none"/><rect x="10.5" y="18.4" width="3" height="1.8" rx=".7" fill="currentColor" stroke="none"/><path d="M5.4 5.2 3.6 4M18.6 5.2 20.4 4M12 2.6v-1.4"/></svg></div>
      <h3>인지·발달</h3>
      <p>주의집중·기억·문제해결</p>
    </div>
  </div>

  <div class="hometi">
    <h2 class="sec">홈티치료 영역<span class="hsub">기관으로 찾아가 진행하는 두 영역</span></h2>
    <div class="hgrid">
      <div class="hcard">
        <div class="ico"><svg viewBox="0 0 24 24" fill="none"><path d="M4 5.5h16v10.5H10.5L6 20v-4H4z" fill="currentColor"/><path d="M8 9.4h8M8 12.4h5" stroke="#FFFBF4" stroke-width="1.8" stroke-linecap="round"/></svg></div>
        <div>
          <h3>언어치료</h3>
          <p>아이의 생활 공간에서 언어 자극과 상호작용</p>
        </div>
      </div>
      <div class="hcard">
        <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5.5" width="18" height="13" rx="2"/><circle cx="16.4" cy="9.8" r="1.5" fill="currentColor" stroke="none"/><path d="M4.6 17 L9.4 11.4 L12.8 15.3 L14.6 13.4 L19.4 17 Z" fill="currentColor" stroke="none"/></svg></div>
        <div>
          <h3>미술심리치료</h3>
          <p>그림·만들기로 마음 표현, 정서 안정</p>
        </div>
      </div>
    </div>
  </div>
  <p class="caption">치료 목표는 보호자와 시설 담당자께 함께 공유드리고, 아이의 변화도 나눕니다.</p>

  <h2 class="sec">이용하실 수 있는 지원</h2>
  <div class="support">
    <div class="srow"><span class="bullet"></span><div>
      <h4>부산광역시교육청 치료지원(마중물카드)</h4>
      <p>유치원·학교에 다니는 특수교육대상자 중 치료지원이 필요한 아이 · 월 최대 16만 원 범위(기관이용형·가정방문형)</p>
    </div></div>
    <div class="srow"><span class="bullet"></span><div>
      <h4>발달재활서비스</h4>
      <p>장애아동, 그리고 발달지연이 있는 영유아 · 소득 기준에 따라 지원</p>
    </div></div>
    <div class="srow"><span class="bullet"></span><div>
      <h4>그 밖의 지원</h4>
      <p>지역사회서비스투자사업 등 아이에게 맞는 지원을 함께 확인해 드립니다</p>
    </div></div>
  </div>
  <p class="note">지원 대상과 금액은 해마다 기준이 달라질 수 있습니다. 장애 등록 여부와 관계없이 상담은 가능하며, 아이에게 맞는 방법을 함께 찾아드립니다.</p>

  <div class="steps">
    <div class="step"><span class="num">1</span>전화 상담</div>
    <span class="arrow"></span>
    <div class="step"><span class="num">2</span>아이 상태·일정 확인</div>
    <span class="arrow"></span>
    <div class="step"><span class="num">3</span>지원 서비스 확인</div>
    <span class="arrow"></span>
    <div class="step"><span class="num">4</span>기관 방문 수업 시작</div>
  </div>

  <p class="partner">부산 기장·반송 지역 장애인거주시설 · 아동보호시설과 함께 방문 치료를 진행하고 있습니다.</p>

  <div class="footwrap">
    <div class="foot">
      <div class="cols">
        <div>
          <h5>정관언어발달센터</h5>
          <p class="tel">051-727-2088</p>
          <p class="addr">부산 기장군 정관읍 정관로 391, 5층</p>
        </div>
        <div>
          <h5>해오름아동발달센터</h5>
          <p class="tel">051-724-7942</p>
          <p class="addr">부산 기장군 기장읍 읍내로 92, 6층</p>
        </div>
      </div>
      <hr>
      <p class="ask">요청하시면 직접 찾아뵙고 인사드리며 자세히 설명드리겠습니다.</p>
      <p class="blog">공식 블로그&nbsp; blog.naver.com/sunbeamforyou</p>
    </div>
    <div class="who">
      <p class="k">원 장</p>
      <p class="n">허승룡</p>
      <p class="r">정관언어발달센터 · 해오름아동발달센터 원장</p>
      <p class="c">1급 언어재활사 · 부산가톨릭대학교 언어청각치료학과 겸임교수</p>
      <hr>
      <p class="t">정관 051-727-2088 · 해오름 051-724-7942</p>
    </div>
  </div>

</div>
</body>
</html>
"""

def build_font_b64(ttf_path, chars):
    """chars 에 쓰인 글자만 남긴 woff 를 base64 로."""
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".woff")
    tmp.close()
    opts = subset.Options()
    opts.flavor = "woff"
    opts.layout_features = ["*"]
    opts.name_IDs = ["*"]
    opts.notdef_outline = True
    opts.recalc_bounds = True
    font = subset.load_font(ttf_path, opts)
    subsetter = subset.Subsetter(options=opts)
    subsetter.populate(unicodes=[ord(c) for c in chars])
    subsetter.subset(font)
    subset.save_font(font, tmp.name, opts)
    font.close()
    data = open(tmp.name, "rb").read()
    os.unlink(tmp.name)
    return base64.b64encode(data).decode(), len(data)

draft = TPL.replace("__SANS__", "").replace("__SERIF__", "").replace("__IMG__", "")
plain = re.sub(r"<[^>]+>", "", draft)
chars = set(plain) | set(chr(i) for i in range(32, 127))
chars |= set("·‘’“”…—–①")

sans_b64, sans_size = build_font_b64(SANS_TTF, chars)
serif_b64, serif_size = build_font_b64(SERIF_TTF, chars)

html = (TPL.replace("__SANS__", sans_b64)
           .replace("__SERIF__", serif_b64)
           .replace("__IMG__", IMG_B64))
out = os.path.join(BASE, "hometi_facility_brochure.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print("saved", out, os.path.getsize(out), "bytes | sans woff", sans_size, "serif woff", serif_size)
