# Etsy `SeoulWeddingPaper` — Pinterest 핀 #27·#28 + 커뮤니티 홍보글 패키지 (2026-12-24)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-24 (세컨드 폰 11:37 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(`Doljanchi`·`Doljabi`·`Korean First Birthday`만 사용) · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount 문구 없음) · **폐백 언급 시 `Paebaek` / `Pyebaek` 병기**(핀 #28) · **`NO CANVA` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1390**(Pinterest 하단 100px UI 오버레이 위) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전**(그리고 `etsy-ready-pack/`에도 전용 세트가 아직 없음) → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-27-bilingual-wedding-program-table-signs.png` | **핀 #27** — Bilingual Wedding Ceremony Program & Table Signs (한영 결혼식 식순지·테이블 사인·웰컴 사인 — 식순지 샘플 6순서 + 사인 샘플 3종) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-28-korean-family-celebration-planning-timeline.png` | **핀 #28** — Korean Family Celebration Planning Timeline (백일·돌잔치·환갑·폐백(Paebaek / Pyebaek) 준비 타임라인 — 12/8/6/4주 카운트다운 4행 체크리스트) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/wedding-program-table-signs-art.png` | 핀 #27 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/celebration-timeline-checklist-art.png` | 핀 #28 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin27.py` | 핀 #27 조판 스크립트 (패널·식순지 카드 6행 + 사인 3종) | Pillow |
| `promo/etsy/source/compose_pin28.py` | 핀 #28 조판 스크립트 (패널·세로 타임라인 4행 + 체크박스) | Pillow |
| `promo/etsy/etsy_promo_pin27_pin28_2026-12-24.md` | 이 문서 | — |

### 만든 방식
- **핀 #27**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 금선 두른 **빈 크림 테이블 사인 3개**가 세워진 연회 테이블 모서리, 금 리본으로 묶은 **빈 크림 접힌 식순지**, 흰 목련과 분홍 모란, 작은 흰 접시 위 금반지 두 개, 금 만년필, 연분홍 실크 리본. 상단 약 50%는 빈 한지. 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~838)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **식순지 샘플 카드**(번호 01~06, 두 열: 입장·개식·혼인서약 / 축의·축가·성혼 선언, 각 한글+영문+설명)와 **사인 샘플 3종**(웰컴 사인·테이블 1·테이블 2)을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1215).
- **핀 #28**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 밝은 나무 식탁 위 **네 의례의 소품** — 백일(흰 백설기 탑 + 작은 분홍 한복 저고리), 돌잔치(무지개떡 탑 + 대추 + 색동 복주머니), 환갑(분홍 모란 꽃병 + 금 보자기 선물), 폐백(`Paebaek / Pyebaek` — 대추·밤 쟁반 + 붉은 실크) — 그리고 빈 크림 접힌 카드. 상단 약 58%는 빈 한지. 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(y 334~862)에는 **세로 타임라인** — 왼쪽 금선 줄기에 주차 원형 배지(12 / 8 / 6 / 4 WEEKS) 4개, 오른쪽에 의례 이름 + **체크박스 2개씩 8항목** — 을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #27 — `pin-27-bilingual-wedding-program-table-signs.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Wedding Program` / `& Table Signs`
- 한글 `한영 결혼식 식순지 · 테이블 사인 · 웰컴 사인`
- 캡션 `KOREAN + ENGLISH · WEDDING CEREMONY · TABLE SIGN · WELCOME SIGN · PRINTABLE PDF`
- 패널 A `결혼식 식순지 · CEREMONY PROGRAM CARD`
  - 카드 머리 `WEDDING CEREMONY · 결혼식 식순` / `지민 & 다니엘 · JIMIN & DANIEL · 2027.05.22`
  - `01 입장 · Processional` — `신부 입장 · Bride's entrance`
  - `02 개식 · Opening` — `사회자 · Officiant`
  - `03 혼인서약 · Vows` — `두 사람의 약속 · The couple's vows`
  - `04 축의 · Blessing` — `양가 어른 · Family elder`
  - `05 축가 · Song` — `축가 · Special song`
  - `06 성혼 선언 · Declaration` — `주례 · Officiant`
- 패널 B `테이블 사인 · 웰컴 사인 · TABLE & WELCOME SIGNS`
  - 사인 1 `WELCOME SIGN · 웰컴 사인` — `환영합니다` / `Welcome` / `JIMIN & DANIEL · 2027.05.22`
  - 사인 2 `TABLE SIGN · 테이블 사인` — `테이블 1` / `신랑측 가족` / `Groom's family`
  - 사인 3 `TABLE SIGN · 테이블 사인` — `테이블 2` / `신부측 친구` / `Bride's friends`
- 메모 `Send your order of service, names and table list — we typeset Korean and English.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Bilingual Wedding Ceremony Program & Table Signs` / `PROGRAM · TABLE SIGN · WELCOME SIGN · 5×7 & A4 · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #28 — `pin-28-korean-family-celebration-planning-timeline.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Family Celebration` / `Planning Timeline`
- 한글 `백일 · 돌잔치 · 환갑 · 폐백(Paebaek / Pyebaek) 준비 타임라인`
- 캡션 `BAEK-IL 100 DAYS · DOLJANCHI 1ST BIRTHDAY · HWANGAP 60TH · PAEBAEK / PYEBAEK`
- 패널 `준비 타임라인 · PLANNING TIMELINE`
  - `12 WEEKS` — `백일` `BAEK-IL · 100 DAYS`
    - ☐ `Book the date, venue & guest list · 날짜·장소·초대 정하기`
    - ☐ `Order the Baek-il card & welcome sign · 백일 카드·웰컴 사인 주문`
  - `8 WEEKS` — `돌잔치` `DOLJANCHI · 1ST BIRTHDAY`
    - ☐ `Pick the doljabi items & guest list · 돌잡이 물건·초대 정하기`
    - ☐ `Order the invitation, doljabi board & signs · 초대장·돌잡이 보드·사인`
  - `6 WEEKS` — `환갑` `HWANGAP · 60TH BIRTHDAY`
    - ☐ `Gather children's names & tribute words · 자녀 이름·덕담 모으기`
    - ☐ `Order the tribute card & table signs · 감사장·테이블 카드`
  - `4 WEEKS` — `폐백` `PAEBAEK / PYEBAEK · WEDDING BOW`
    - ☐ `Check the bow order & blessing lines · 절 순서·덕담 확인`
    - ☐ `Order the pocket guide & blessing card · 포켓 가이드·덕담 카드`
- 메모 `Suggested countdown — work back from your date. Send names and wording; we typeset Korean + English.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Family Celebration Planning Checklist` / `BAEK-IL · DOLJANCHI · HWANGAP · PAEBAEK / PYEBAEK · KOREAN + ENGLISH` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#26과 겹치지 않게 한 것

| 기존 핀 | 기존 | #27·#28이 다르게 간 지점 |
|---|---|---|
| #25 한영 혼인서약서 카드 | 신랑·신부가 읽는 양면 서약서 | **#27**은 서약서가 아니라 **결혼식 식순지(순서 6항목) + 웰컴 사인·테이블 사인** — 하객이 보는 인쇄물. 검색어 `wedding program`·`table signs` |
| #16·#22·#9·#1 Paebaek / Pyebaek 계열 | 폐백(Paebaek / Pyebaek) 절차·포켓 가이드 | **#27**은 폐백 언급 0건(결혼식 식순·사인). **#28**은 폐백을 4행 중 한 행으로만 두고 `Paebaek / Pyebaek` 병기 |
| #17 돌잔치·돌잡이 테이블 가이드 | 돌상 차림·돌잡이 상징 | **#27**은 결혼식 테이블 사인(행사가 다름). **#28**은 돌상 안내가 아니라 **주문 시점 타임라인** |
| #14 가족 의례 밀스톤 가이드 | 다섯 의례를 한 줄씩 나열 | **#28**은 의례 소개가 아니라 **주 단위 카운트다운 + 체크박스** — `WHEN TO ORDER` 관점 |
| #12 백일·돌잔치 체크리스트 | 두 행사·3구간(8–10주/3–4주/당일 주간) 할 일 체크리스트 | **#28**은 **네 의례(백일·돌잔치·환갑·폐백(Paebaek / Pyebaek))별 주차 배지(12/8/6/4주) + '무엇을 주문하나'** 중심. 환갑·Paebaek/Pyebaek가 새로 들어감 |
| #20 백일 100일 체크리스트·테이블 카드 | 백일 단일 행사 전용 테이블 카드 | **#28**은 백일을 1행(12주)으로만 두고 4개 의례 비교 타임라인 |
| #21 환갑·칠순 생신상·토스트 가이드 | 상 차림·토스트 문구 | **#28**은 상·토스트 내용 없이 **주문 시점** 한 줄만 |
| #18·#24·#15·#11·#5 부모님 감사장 계열 | 카드 앞면에 감사 문구 조판 | **#27**은 감사장이 아니라 식순지·사인, **#28**은 감사장을 주문 항목 한 줄로만 |
| #23 돌잡이 예측 게임 | 하객 게임·상장 | 두 핀 모두 게임 없음 |
| #13·#19 설날 계열 | 설날 세배·덕담 | 두 핀 모두 계절 한정 아님(봄·가을 웨딩, 사계절 가족 의례) |
| #1~#8 초기 핀(Paebaek / Pyebaek 인포·환갑 썸네일·번들·플래너·감사장) | 각 주제 단품·번들 안내 | **#27**은 단일 인쇄 세트(식순지+사인) 레이아웃 견본, **#28**은 주문 시점 타임라인 |

---

## 1. 핀 #27 — Bilingual Wedding Ceremony Program & Table Signs

**이미지**: `promo/etsy/pin-27-bilingual-wedding-program-table-signs.png`

**제목 (88자 / 100자 이내)**
```
Bilingual Korean English Wedding Ceremony Program & Table Signs, Printable Wedding Signs
```

**설명 (487자 / 500자 이내)**
```
Bilingual Korean-English wedding ceremony program and table signs for a bilingual wedding. A full order of service in Korean and English — processional, opening, vows, blessing, song, declaration — plus a welcome sign and numbered table signs for the reception. Send your order of service, names, date and table list; we typeset both languages for you. No Canva, no editing app. Print-ready PDF at 5x7 and A4, 300 dpi. Two rounds of revisions. Save this for your Korean wedding planning.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #25가 3/9에 간 보드. 3/19 발행은 10일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `wedding program` | 15 | 8 | `korean english` | 14 |
| 2 | `ceremony program` | 16 | 9 | `printable table sign` | 20 |
| 3 | `wedding table signs` | 19 | 10 | `wedding program pdf` | 19 |
| 4 | `welcome sign wedding` | 20 | 11 | `korean american` | 15 |
| 5 | `wedding signs pdf` | 17 | 12 | `international couple` | 20 |
| 6 | `bilingual wedding` | 17 | 13 | `no canva` | 8 |
| 7 | `korean wedding` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 140자)**
```
#weddingprogram #ceremonyprogram #tablesigns #weddingsigns #bilingualwedding #koreanwedding #koreanenglish #국제커플웨딩 #웨딩식순지 #seoulweddingpaper
```

**ALT 텍스트**
```
Bilingual wedding ceremony program and table signs pin: watercolor still life on warm hanji — a reception table corner with three blank cream tented table signs in thin gold frames, a blank folded ceremony program tied with a pale gold ribbon, white magnolia and blush peony blossoms, two gold rings on a small white porcelain dish, a gold fountain pen, a blush silk ribbon — under a cream guide panel titled 결혼식 식순지 · CEREMONY PROGRAM CARD with a sample program for 지민 & 다니엘 · JIMIN & DANIEL · 2027.05.22: 01 입장 · Processional 신부 입장 · Bride's entrance; 02 개식 · Opening 사회자 · Officiant; 03 혼인서약 · Vows 두 사람의 약속 · The couple's vows; 04 축의 · Blessing 양가 어른 · Family elder; 05 축가 · Song 축가 · Special song; 06 성혼 선언 · Declaration 주례 · Officiant — then 테이블 사인 · 웰컴 사인 · TABLE & WELCOME SIGNS with three sample signs: WELCOME SIGN · 웰컴 사인 환영합니다 Welcome JIMIN & DANIEL · 2027.05.22; TABLE SIGN · 테이블 사인 테이블 1 신랑측 가족 Groom's family; TABLE SIGN · 테이블 사인 테이블 2 신부측 친구 Bride's friends — a note Send your order of service, names and table list — we typeset Korean and English., headline Wedding Program & Table Signs, 한영 결혼식 식순지 · 테이블 사인 · 웰컴 사인, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌(3~5월) 직전. **3월 19일(금)** 발행을 권한다(#26 3/14와 5일 간격).
- 아직 `etsy-ready-pack/`에 전용 리스팅 세트가 없다. 리스팅을 만들 때 이 핀의 구성(식순지 6순서·웰컴 사인·테이블 사인·5×7 & A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- 샘플 이름 `지민 & 다니엘`·날짜 `2027.05.22`·식순 항목·테이블 배분(신랑측/신부측)은 예시이며, 실제 주문은 하객이 읽을 식순과 이름·날짜·테이블 목록을 받아 한글·영어로 다시 조판한다고 안내한다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #28 — Korean Family Celebration Planning Checklist: Baek-il, Doljanchi, Hwangap & Paebaek/Pyebaek

**이미지**: `promo/etsy/pin-28-korean-family-celebration-planning-timeline.png`

**제목 (100자 / 100자 이내)**
```
Korean Family Celebration Planning Checklist: Baek-il, Doljanchi, Hwangap & Paebaek/Pyebaek Timeline
```

**설명 (475자 / 500자 이내)**
```
Baek-il to Paebaek: a countdown checklist for Korean family celebrations. Four milestones on one timeline — Baek-il (100 days), Doljanchi (first birthday), Hwangap (60th birthday) and Paebaek / Pyebaek (the wedding bow) — with what to book and order at 12, 8, 6 and 4 weeks before. Korean and English on the same checklist, so both sides of the family can follow. Send your dates, names and wording; we typeset both languages for you. No Canva, no editing app. Printable PDF.
```

**보드**
- 1순위: `Korean Family Celebrations` (이름의 보드를 만들었다면 그쪽 — 백일~환갑 가족 의례 전용. 없으면 기존 `Korean First Birthday & Doljanchi`)
- 2순위: `Korean First Birthday & Doljanchi` (기존 보드 — 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `baek il checklist` | 17 | 8 | `korean 60th birthday` | 20 |
| 2 | `doljanchi checklist` | 19 | 9 | `wedding checklist` | 17 |
| 3 | `hwangap` | 7 | 10 | `planning checklist` | 18 |
| 4 | `paebaek pyebaek` | 15 | 11 | `korean celebration` | 18 |
| 5 | `korean family` | 13 | 12 | `korean baby 100 days` | 20 |
| 6 | `korean wedding` | 14 | 13 | `no canva` | 8 |
| 7 | `korean 1st birthday` | 19 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 110자)**
```
#baekil #doljanchi #hwangap #paebaek #pyebaek #koreanfamily #koreanwedding #백일 #돌잔치 #환갑 #폐백 #seoulweddingpaper
```

**ALT 텍스트**
```
Korean family celebration planning timeline pin: watercolor still life on warm hanji — a light wooden table with a white rice cake stack and a tiny pastel hanbok jacket for Baek-il, a rainbow rice cake tower with jujubes and a silk lucky pouch for Doljanchi, a vase of blush peonies and a gold bojagi gift for Hwangap, and a tray of chestnuts and jujubes on red silk for Paebaek / Pyebaek — under a cream guide panel titled 준비 타임라인 · PLANNING TIMELINE with a vertical timeline of four stops: 12 WEEKS — 백일 BAEK-IL · 100 DAYS with check boxes Book the date, venue & guest list · 날짜·장소·초대 정하기 and Order the Baek-il card & welcome sign · 백일 카드·웰컴 사인 주문; 8 WEEKS — 돌잔치 DOLJANCHI · 1ST BIRTHDAY with Pick the doljabi items & guest list · 돌잡이 물건·초대 정하기 and Order the invitation, doljabi board & signs · 초대장·돌잡이 보드·사인; 6 WEEKS — 환갑 HWANGAP · 60TH BIRTHDAY with Gather children's names & tribute words · 자녀 이름·덕담 모으기 and Order the tribute card & table signs · 감사장·테이블 카드; 4 WEEKS — 폐백 PAEBAEK / PYEBAEK · WEDDING BOW with Check the bow order & blessing lines · 절 순서·덕담 확인 and Order the pocket guide & blessing card · 포켓 가이드·덕담 카드 — a note Suggested countdown — work back from your date. Send names and wording; we typeset Korean + English., headline Family Celebration Planning Timeline, 백일 · 돌잔치 · 환갑 · 폐백(Paebaek / Pyebaek) 준비 타임라인, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 사계절 가족 의례이지만 백일·돌잔치는 봄에 조금 더 몰린다. **3월 24일(수)** 발행을 권한다(#27 3/19와 5일 간격). 5월 초에 다른 보드로 한 번 더 재저장.
- 주차 배지(12/8/6/4주)는 **권장 카운트다운**이다(핀 메모에도 `Suggested countdown — work back from your date`라고 적었다). 고정 규칙이 아니라 날짜에서 거꾸로 계산하는 가이드로 안내한다.
- 타임라인 구성(백일 12주·돌잔치 8주·환갑 6주·폐백(Paebaek / Pyebaek) 4주, 각 2항목 체크박스)은 이 핀의 제안이며 아직 `etsy-ready-pack/`에 전용 리스팅 세트가 없다. 리스팅을 만들 때 같은 구성으로 맞춘다.
- `Baek-il`(100일)과 `Doljanchi`(첫돌)는 다른 행사다 — 핀에서 두 행을 나란히 보여 준 것처럼 실제 주문은 어느 행사인지에 따라 날짜·문구를 받아 조판한다.
- 폐백은 핀 이미지·제목·설명·ALT·태그·해시태그 모두에서 `Paebaek` / `Pyebaek`를 병기했다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#28)

| 날짜 | 핀 | 링크 | 이유 |
|---|---|---|---|
| **1/16(토)** | #19 설날 세배 예절·세뱃돈/감사 봉투 | 샵 홈 | 설날 2/7 전 3주 — 기존 계획 |
| **1/21(목)** | #20 백일 100일 체크리스트·테이블 카드 | 샵 홈 | 겨울 백일 시즌 — 기존 계획 |
| 1/27(수) | #15 설날 부모님 감사장 | 샵 홈 | 설날 2/7 전 11일 — 기존 계획 |
| 2/2(화) | #16 봄 웨딩 폐백(paebaek / pyebaek) 가이드 | 샵 홈 | 기존 계획 |
| 2/7(일) | #17 돌잔치·돌잡이 한영 테이블 가이드 | 샵 홈 | 기존 계획 |
| 2/12(금) | #18 환갑·칠순 한영 감사장 | 샵 홈 | 기존 계획 |
| 2/17(수) | #21 환갑·칠순 생신상·가족 토스트 가이드 | 샵 홈 | #18과 5일 간격 — 기존 계획 |
| 2/22(월) | #22 Paebaek / Pyebaek 포켓 가이드 | 샵 홈 | #21과 5일 간격 — 기존 계획 |
| 2/27(토) | #23 돌잡이 예측 게임 카드 세트 | 샵 홈 | #22와 5일 간격 — 기존 계획 |
| 3/4(목) | #24 양가 부모님 한영 감사장 | 샵 홈 | #23과 5일 간격 — 기존 계획 |
| 3/9(화) | #25 한영 혼인서약서 카드 | 샵 홈 | #24와 5일 간격. 봄 웨딩 시즌 직전 |
| 3/14(일) | #26 백일·돌잔치 답례품 감사 태그 | 샵 홈 | #25와 5일 간격. 봄 백일·돌잔치 시즌 |
| **3/19(금)** | **#27 한영 결혼식 식순지·테이블 사인·웰컴 사인** | 샵 홈 | #26과 5일 간격. 봄 웨딩 시즌 |
| **3/24(수)** | **#28 가족 의례 준비 타임라인 체크리스트** | 샵 홈 | #27과 5일 간격. 봄 가족 의례 시즌 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #27은 4월 초, #28은 5월 초에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · 폐백은 `Paebaek / Pyebaek` 병기 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican` · `r/korea`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 3/19 #27 발행과 같은 주.
**제목**
```
Bilingual Korean-English wedding ceremony programs and table signs — how did you lay them out?
```
**본문**
```
We keep seeing the same snag at Korean-English weddings: the program has to work for two rooms of guests at once — one side reads Korean, the other reads English — and nobody wants a separate sheet for each side.

What has worked, from the programs and signs we see:
- One card, every line in both languages — Korean first and English underneath on the same line, one number per item, so both families follow the same order. Two separate booklets get lost.
- Keep the order of service short: processional, opening, vows, blessing, song, declaration. Six lines fit on one 5×7 card at a readable size.
- Table signs carry the table number plus whose side it is — 테이블 1 · 신랑측 가족 / Groom's family — so guests who read only one language still know where to go.
- The welcome sign is the one place for the names and the date in both scripts: 환영합니다 / Welcome, JIMIN & DANIEL, 2027.05.22.
- Same type size for both languages. On templates the English line often ends up smaller than the Korean; keeping them equal looks deliberate.

If you had a bilingual ceremony: did you put both languages on every line of the program, or Korean on one side and English on the other? And did your table signs use family side (groom's / bride's) or table numbers only?
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 결혼 준비 담당자 커뮤니티라 상점 홍보에 엄격하다. **게시 전 서브레딧 규칙을 확인**하고, 홍보 성격이 문제가 되면 아래 Disclosure를 빼고 순수 조언 글로 압축해 올린다. 샵 언급은 "어디서 구하냐"는 댓글이 왔을 때만.
- `r/AsianAmerican`나 `r/korea`에 올릴 경우 제목을 `Bilingual ceremony program and table signs for a Korean-English wedding — what worked?`로 바꿔 같은 본문을 쓴다. 서브레딧 간 크로스포스트는 3~5일 간격, 각 규칙을 따로 확인.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음 — `Doljanchi`·`Doljabi`만 사용. Paebaek / Pyebaek 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — ceremony programs and table signs are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "We keep seeing", "from the programs and signs we see" 같은 일반적 서술만 사용.

### 글 2 — Facebook 국제커플 그룹 (예: `International Couples in Korea` · `Korean-American Couples` · `국제커플 웨딩`)

**이미지**: `promo/etsy/pin-28-korean-family-celebration-planning-timeline.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 3/24 #28 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Planning the Korean side of the family calendar from abroad — Baek-il (100 days), Doljanchi (first birthday), Hwangap (60th birthday), and Paebaek / Pyebaek (the bow at a Korean wedding).

What helps to sort out first:
• Whose day it is — the baby's 100th day or first birthday, a parent's 60th, or the wedding day.
• What gets printed, not just booked: a card and welcome sign for Baek-il, an invitation and doljabi board for Doljanchi, a tribute card for Hwangap, or the bow-order card for Paebaek / Pyebaek.
• Names in both scripts — Korean first, English underneath — so both families read the same card.
• Work back from the date: about 12 weeks for Baek-il, 8 weeks for Doljanchi, 6 weeks for Hwangap, and 4 weeks for Paebaek / Pyebaek. Most of that time is gathering the list and the wording; the typesetting is quick once the words are settled.
• Baek-il and Doljanchi are different occasions — and 100 days comes around sooner than you think. Decide early which one gets the bigger table.

For those of you who planned one of these across two cultures: what did you order first, and what did you leave until the last week?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English ceremony and family celebration paper for a living — Baek-il, Doljanchi, Hwangap and Paebaek / Pyebaek cards are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 본문의 예시 이름·날짜·주차는 샘플·권장 카운트다운이며 실제 주문은 가족 이름·날짜·문구로 조판된다는 점을 흐름에서 분명히 했다.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-24)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop27.png`·`_panelcrop28.png`), 경계 크롭(`_boundary27.png`·`_boundary28.png`), 236×354 썸네일(`_thumb27.png`·`_thumb28.png`)로 재확인했다.
- **#27**: `Wedding Program` 580.0px / `& Table Signs` 431.0px(한도 900), 한글 줄 564.2px(한도 900), 캡션 670.8px(한도 880), 패널 A 제목 504.0px, 카드 머리 220.0px·이름 줄 390.8px(한도 760), 식순 항목 6개(175.8·134.3·142.0·132.6·101.4·208.4px, 한도 350)·설명 6개(139.6·86.8·172.4·118.8·96.2·76.6px, 한도 350), 패널 B 제목 569.6px, 사인 라벨 151.8·140.6·140.6px·본문 106.6·81.6·82.6px·서브 73.4·76.0·76.0px·메타 159.0·83.0·80.0px(한도 230), 메모 479.0px(한도 800), 배지 `NO CANVA · WE TYPESET IT FOR YOU` 522.8px(한도 800), 하단 문구 659.8·502.3·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1390**). 패널(334~838)은 빈 한지 구간만 덮고, 아트 첫 물체(왼쪽 꽃봉오리 윗부분)는 y≈850에서 시작해 온전히 보인다(`_boundary27.png`로 확인).
- **#28**: `Family Celebration` 607.5px / `Planning Timeline` 587.0px(한도 900), 한글 줄 806.0px(한도 900), 캡션 626.5px(한도 880), 패널 제목 421.0px, 의례 라벨 135.8·192.2·192.8·259.0px(오른쪽 한도 619.6~590.2), 체크 항목 8개 342.4·386.6·348.0·406.6·380.6·337.6·335.6·376.4px(한도 690), 메모 608.7px(한도 800), 배지 522.8px(한도 800), 하단 문구 579.2·543.4·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1390**). 패널(334~862)은 빈 한지 구간만 덮고, 아트 첫 물체(모란 꽃봉오리)는 y≈945에서 시작해 온전히 보인다(`_boundary28.png`로 확인). 타임라인 줄기·원형 배지 4개·체크박스 8개 레이아웃 겹침 없음.
- **236×354 축소 가독성**: #27 헤드라인·한글 줄·`결혼식 식순지 · CEREMONY PROGRAM CARD`·식순 6항목·`TABLE & WELCOME SIGNS`·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘. #28 헤드라인·한글 줄·`준비 타임라인 · PLANNING TIMELINE`·`백일/돌잔치/환갑/폐백(Paebaek / Pyebaek)` 4행과 주차 배지(12/8/6/4 WEEKS)·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 글자·숫자·워터마크 없음(생성 직후 `read_file`로 확인). 864×1152. #27 아트는 빈 사인 3개·빈 식순지(백지)만 그려져 있고, #28 아트는 네 의례 소품과 빈 카드만 있다.
- 금지·필수 표기 자체 점검(문서·스크립트 문자열·이미지 문구 전체): **신규 샵 개설 제안 0건** / 새 핀 두 장 이미지·제목·설명·ALT·태그·해시태그·커뮤니티 글에 **금액·세일·할인 숫자 0건** / `dol` 단독 영단어 토큰은 이 문서의 금지 규칙·검수 줄(및 스크립트 주석)에만 등장, 새 핀 이미지·제목·설명·ALT·태그·해시태그·커뮤니티 글에는 **0건 — `Doljanchi`·`Doljabi`만 사용** / 폐백 언급은 모두 `Paebaek` / `Pyebaek` 병기(핀 #28 이미지·제목·설명·ALT·태그·해시태그, 커뮤니티 글 2) / `NO CANVA` 가치: 두 핀 배지·설명, 커뮤니티 글 디스클로저.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb27.png`·`_thumb28.png`·`_panelcrop27.png`·`_panelcrop28.png`·`_boundary27.png`·`_boundary28.png`)은 확인용으로만 쓰고 커밋하지 않는다(썸네일·패널 크롭은 스크립트가 재출력).

---

## 6. 핵심 파일 경로

- `promo/etsy/pin-27-bilingual-wedding-program-table-signs.png` (핀 #27, 1000×1500)
- `promo/etsy/pin-28-korean-family-celebration-planning-timeline.png` (핀 #28, 1000×1500)
- `promo/etsy/source/compose_pin27.py` · `promo/etsy/source/compose_pin28.py` (재출력용)
- `promo/etsy/source/wedding-program-table-signs-art.png` · `promo/etsy/source/celebration-timeline-checklist-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin27_pin28_2026-12-24.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin25_pin26_2026-12-23.md`(#25·#26), `etsy_promo_pin23_pin24_2026-12-23.md`(#23·#24), `etsy_promo_pin21_pin22_2026-12-22.md`(#21·#22), `etsy_promo_pin19_pin20_2026-12-22.md`(#19·#20), `etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10), `etsy_january_pins_2026-12-16.md`(#8·#9)
- 즉시 등록용 리스팅 세트: `etsy-ready-pack/doljabi-prediction-game/listing.md`, `etsy-ready-pack/parents-appreciation-card/listing.md` (핀 #27·#28의 전용 리스팅 세트는 아직 없음)
