# Etsy `SeoulWeddingPaper` — 1월 신년 시즌 Pinterest 핀 2종 · 커뮤니티 카피 (2026-12-16)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-16 (세컨드 폰 14:00 정기 생산)
원칙: **$19 신규 샵 개설 제안 없음**(기존 샵 유지) · 폐백은 **`paebaek` / `pyebaek` 병기** · `dol` 단독 표기 금지 · **`No Canva — We typeset it for you` 가치 전면 배치** · 핵심 문구는 하단 100px(Pinterest UI 오버레이) 위에 배치

---

## 0. 만든 파일

| 파일 | 용도 | 크기 / 규격 |
|---|---|---|
| `promo/etsy/pinterest-hwangap-60th-pin.png` | 핀 #8 — 환갑·칠순 한영 감사장·테이블 카드 | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pinterest-paebaek-pyebaek-guide-pin.png` | 핀 #9 — 폐백·3세대 의례 키트 안내 | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/hwangap-card-art.png` | 핀 #8 아트 원본 (텍스트 없음) | 1024×1536, `images` CLI 생성 |
| `promo/etsy/source/paebaek-guide-art.png` | 핀 #9 아트 원본 (텍스트 없음) | 1024×1536, `images` CLI 생성 |
| `promo/etsy/source/compose_january_pins.py` | 핀 2종 한영 조판 스크립트 (Noto Serif/Sans CJK KR) | 재출력 가능 |

**검수**: 두 PNG 모두 `read_file`로 직접 열어 한글·영문 전 문장을 눈으로 확인했다. 아트 원본에는 글자·숫자·워터마크가 없고, 모든 타이포그래피는 Pillow + Noto Serif/Sans CJK KR로만 조판해 한글 깨짐이 없다. 배지·문구·URL은 모두 y≤1395 안에 있어 하단 100px 오버레이에 핵심 문구가 가려지지 않는다.

### 핀 이미지에 들어간 문구 (그대로 읽히는지 확인한 것)

**핀 #8 — `pinterest-hwangap-60th-pin.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean 60th & / 70th Birthday`
- 한글 `환갑 · 칠순 한영 감사장`
- 캡션 `HWANGAP · CHILSUN · PRINTABLE`
- 배지 `NO CANVA — WE TYPESET YOUR NAMES`
- 하단 `Bilingual Tribute Letter · Table Card · Banner` / `seoulweddingpaper.etsy.com`

**핀 #9 — `pinterest-paebaek-pyebaek-guide-pin.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Paebaek / Pyebaek / Ceremony Guide`
- 한글 `전통 폐백 한영 안내 카드`
- 캡션 `KOREAN + ENGLISH · NO CANVA · READY TO PRINT`
- 배지 `NO CANVA — WE TYPESET IT FOR YOU`
- 하단 `01 Bow · 02 Dates & Chestnuts · 03 Blessing · 04 Hug` / `전통 폐백 한영 안내 카드 · 3-GENERATION CEREMONY KIT` / `seoulweddingpaper.etsy.com`

---

## 1. Pinterest 2:3 핀 2종 — 제목 · 설명 · 보드 · 링크

기존 핀(#1 폐백 · #2 환갑 · #3 번들 · #4 돌잔치 · #5 감사장 · #6 돌잡이 의미 · #7 2027 플래너)에 이어 붙이는 **1월 신년 시즌 핀 #8·#9**이다. 1월은 "2027년 날짜를 잡는 달"이므로 제목·설명에 `2027` 시즌 뉘앙스와 검색어(`Korean 60th birthday`, `hwangap`, `chilsun`, `paebaek`, `pyebaek`)를 앞쪽에 둔다.

### 핀 #8 — 환갑·칠순 한영 감사장·테이블 카드

**이미지**: `promo/etsy/pinterest-hwangap-60th-pin.png`

**제목 (73자 / 100자 이내)**
```
Korean 60th & 70th Birthday Cards — Hwangap & Chilsun Bilingual Printable
```

**설명 (443자 / 500자 이내)**
```
Sixty and seventy are the birthdays Korean families mark with a full table, a bow from the children, and a letter that gets kept. Our Hwangap · Chilsun set puts Korean and English on one card — a bilingual tribute letter, table cards, and a banner — ready to print and frame. Send us the honoree's name, age and date; we typeset both languages for you. No Canva, no editing app. Save this for the Korean 60th or 70th birthday you are planning.
```

**보드 추천 (기존 보드 연계)**
- 1순위: `Korean Birthday & Family Celebrations`
- 2순위: `Korean Family Celebrations`

**링크**: `https://seoulweddingpaper.etsy.com`
(환갑 키트 리스팅을 등록한 뒤에는 그 리스팅 URL로 바로 걸 것. 등록 전에는 샵 홈으로.)

**키워드 / 해시태그**
```
#hwangap #chilsun #korean60thbirthday #korean70thbirthday #koreanbirthday #bilingualprintable #koreanfamily #koreanparty #tributecard #seoulweddingpaper
```

**ALT 텍스트**
```
Korean 60th and 70th birthday card: cream hanji paper with white porcelain, pink peonies and gold leaf, headline Korean 60th & 70th Birthday, 환갑 · 칠순 한영 감사장, NO CANVA — WE TYPESET YOUR NAMES
```

---

### 핀 #9 — 폐백(Paebaek / Pyebaek) & 3세대 의례 키트 안내

**이미지**: `promo/etsy/pinterest-paebaek-pyebaek-guide-pin.png`

**제목 (76자 / 100자 이내)**
```
Paebaek / Pyebaek Ceremony Guide — Korean & English Printable Card, No Canva
```

**설명 (470자 / 500자 이내)**
```
The paebaek (pyebaek) is the bow that closes a Korean wedding: the couple bows to both sets of parents, shares dates and chestnuts, and the elders give a blessing. This bilingual guide card sets out the four steps in Korean and English so every guest can follow — and pairs with our 3-generation ceremony kit. Send the names and date; we typeset both languages for you. No Canva, no editing app. Ready to print at home. Save this for the Korean wedding you are planning.
```

**보드 추천 (기존 보드 연계)**
- 1순위: `Korean Wedding Ideas`
- 2순위: `Paebaek · Hanbok · Korean Ceremony` (같은 핀을 두 보드에 시간차로 저장)

**링크**: `https://seoulweddingpaper.etsy.com`
(폐백 안내 카드 리스팅 URL이 따로 있으면 그쪽으로 직결. 3세대 번들은 미등록이므로 번들 링크로 걸지 말 것.)

**키워드 / 해시태그**
```
#paebaek #pyebaek #koreanwedding #koreanweddingceremony #bilingualprintable #koreanbride #koreanengagements #weddingceremonyguide #koreanweddingideas #seoulweddingpaper
```

**ALT 텍스트**
```
Paebaek / Pyebaek ceremony guide card: cream hanji paper with red jujubes and chestnuts in a lacquer bowl, red and blue cheongsachorong lanterns and silk wedding bojagi, headline Paebaek / Pyebaek Ceremony Guide, 전통 폐백 한영 안내 카드, NO CANVA — WE TYPESET IT FOR YOU
```

**발행 메모**
- 하루 1핀, 순서는 **#8 → 3일 뒤 #9**. 1월 5일 `NEWYEAR25` 세일이 시작되면 같은 주에 한 번 더 저장 유도(핀 재발행).
- 두 핀 모두 아트 원본에 글자가 없고 타이포그래피를 코드로 얹었으므로, 문구만 고쳐 `python3 hub-clone/promo/etsy/source/compose_january_pins.py`로 다시 출력할 수 있다.

---

## 2. 1월 신년 시즌 커뮤니티 홍보글 초안 2종

**공통 원칙**
- 90:10 법칙 — 홍보 글 1편 전에 댓글·답변 9개를 먼저 남긴다. 두 글을 같은 날 올리지 않는다(3~5일 간격).
- **본문에 링크를 넣지 않는다.** 샵 언급은 누가 물어보면 댓글로만, 또는 프로필에 둔다. Facebook 그룹은 판매 자체가 금지된 곳이 많으므로 게시 전 그룹 규칙을 확인하고 모르면 모더레이터에게 먼저 DM.
- 판매자로 숨기지 않고 "이런 걸 만드는 사람"으로 밝힌다. 없는 개인 경험을 만들지 않는다.
- 폐백은 항상 `paebaek (pyebaek)` 병기. `dol` 단독 표기 없음.
- 1월 소재: "2027년 날짜를 1월에 정리한다"는 계절감만 녹이고, 없는 세일·재고·실적은 만들지 않는다.

---

### 초안 1 — Reddit (`r/AsianAmerican` 기본 · `r/weddingplanning` 변형)

**대상**: `r/AsianAmerican` (1순위, 2027 가족 행사·이중언어 고민 글) / `r/weddingplanning` (2순위, 예식 준비 관점으로 문장 2~3개만 교체해 사용)

**제목**
```
Planning a Korean hwangap or paebaek in 2027? The January wording checklist we wish couples did first
```

**본문**
```
January is when the 2027 dates get decided, and a hwangap (60th/70th) and a paebaek (pyebaek) often land on the same family calendar. A few things we have learned from typesetting these cards for mixed Korean/English families:

1. Pick the words before the venue. Who is "어머니" on the card — Mother, or her name? Getting the Korean line and the English line to mean the same thing matters more than the font.
2. Print the order, not just the invitation. For a paebaek, a bilingual card on the table (1 bow to parents, 2 share dates and chestnuts, 3 elders bless, 4 hug to close) keeps the room together. For a hwangap, a tribute letter and table cards in both languages do the same job.
3. Tell the parents what is coming. The silence at the blessing lands better when it is not a surprise.
4. If you cannot read your own Korean text confidently, have someone check it — or have it typeset for you instead of editing a Canva template at midnight.

Disclosure: we design bilingual Korean/English ceremony printables (hwangap/chilsun, paebaek/pyebaek, doljanchi) at SeoulWeddingPaper, so take the paper advice with that in mind. Not dropping a link — happy to answer wording questions in the comments.

For those who have done one: did your family settle the wording first or the venue first?
```

**`r/weddingplanning` 변형 제목**
```
Korean hwangap or paebaek in 2027 — how are you handling the two-language program?
```
**`r/weddingplanning` 변형 첫 문단**
```
January is when the 2027 dates get decided. If one of the family celebrations this year is a Korean hwangap (60th/70th) or a paebaek (pyebaek) and the guest list speaks two languages, here is what we see working as a stationery maker:
```
(나머지 본문은 동일하게 두고, Disclosure 문단은 `r/weddingplanning`의 벤더 자기홍보 규칙과 벤더 주간 스레드를 확인한 뒤 게시. 벤더 스레드가 있으면 그쪽에 같은 내용을 압축해 올린다.)

**게시 메모**
- `r/AsianAmerican`은 계정 연령·카르마 제한이 있는 경우가 있어 게시 전 사이드바 규칙 확인.
- 댓글 질문에는 실제로 답할 것만 약속한다. "파일 공유" 같은 문장은 넣지 않았다.

---

### 초안 2 — Facebook 국제커플 그룹 (`Subtle Asian Weddings` · 국제결혼/한영 커플 그룹)

**이미지**: `promo/etsy/pinterest-paebaek-pyebaek-guide-pin.png` (세로가 싫은 그룹은 정사각 크롭본을 따로 만들어 올림)

**본문**
```
January question for anyone planning a Korean ceremony in 2027 👋

We make bilingual Korean/English ceremony cards, and the same thing comes up every new year: the Korean side has one plan, the international side has another, and nobody notices until the week of.

If you have a paebaek (pyebaek) or a hwangap (60th/70th) coming up, here is a small January habit that saves a lot of group-chat confusion:

• Put both languages on the same page, not two separate printouts. Korean first, English right underneath.
• For the paebaek, print the four steps on a card for the table: bow to parents → share dates and chestnuts → elders bless → hug to close. No MC improvising.
• For a hwangap, a bilingual tribute letter and table cards with the name and age already typeset feel far more personal than a banner off a shelf.
• Decide on the names and honorifics now — the Korean and English lines have to mean the same thing.

If you send us the names and the date, we typeset Korean and English for you — no Canva, no editing app — and send back a print-ready PDF, usually within 24 hours.

If it is not for you this year, bookmark it for later. And if you are planning one: which piece of paper do you think of first, the invitation or the table card?
```

**게시 메모**
- 그룹 규칙이 판매·링크를 금지하는 곳이 많다. 본문에는 링크·가격·세일 코드를 넣지 않았다. 누가 물어보면 댓글로 샵 이름만 안내하거나, 허용 그룹이면 댓글에 `https://seoulweddingpaper.etsy.com`을 건다.
- `usually within 24 hours`는 현재 샵 소요와 맞춰 둔 문장이다. 실제 소요가 다르면 게시 전에 고칠 것.
- 1월 5일 `NEWYEAR25` 세일을 시작하면 댓글 안내에서만 언급(본문 수정 금지, 그룹 스팸으로 읽힘).

---

## 3. 핵심 파일 경로

- `hub-clone/promo/etsy/pinterest-hwangap-60th-pin.png`
- `hub-clone/promo/etsy/pinterest-paebaek-pyebaek-guide-pin.png`
- `hub-clone/promo/etsy/source/compose_january_pins.py`
- `hub-clone/promo/etsy/source/hwangap-card-art.png`
- `hub-clone/promo/etsy/source/paebaek-guide-art.png`
- `hub-clone/promo/etsy/etsy_january_pins_2026-12-16.md` (이 문서)
