# Etsy `SeoulWeddingPaper` — Pinterest 핀 #41·#42 + 커뮤니티 홍보글 패키지 (2026-12-27)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-27 (세컨드 폰 20:40 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(이번 두 핀·본문 모두 사용 안 함) · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **폐백(PAEBAEK · PYEBAEK) 표기·예단 방향 정확**(함 = 신랑 측 → 신부 측, 예단 = 신부 측 → 신랑 측; 이번 두 핀·본문에는 폐백(PAEBAEK · PYEBAEK) 언급 없음) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위, 최하단 URL 끝 y=1376) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-41-korean-wedding-ham-yedan-checklist.png` | **핀 #41** — Korean Wedding Ham & Yedan Checklist (함 · 예단 한영 체크리스트 — 방향·품목·시기) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-42-korean-wedding-mc-script-cue-cards.png` | **핀 #42** — Korean Wedding MC Script & Cue Cards (결혼식 사회자 한영 진행 멘트 카드 6장) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/korean-wedding-ham-yedan-art.png` | 핀 #41 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/korean-wedding-mc-script-art.png` | 핀 #42 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin41.py` | 핀 #41 조판 스크립트 (패널·함/예단 2장 카드 + 방향 배지 + 체크박스) | Pillow |
| `promo/etsy/source/compose_pin42.py` | 핀 #42 조판 스크립트 (패널·멘트 6장 2열 3행) | Pillow |
| `promo/etsy/etsy_promo_pin41_pin42_2026-12-27.md` | 이 문서 | — |

### 만든 방식
- **핀 #41**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 크림 끈과 술로 묶은 **진홍 비단보에 싼 흑칠 함 상자**, 금실로 묶은 **접은 예단 비단 세 필**(진홍·연두·남색), 작은 나무 이젤 위 **금선 두른 빈 크림 카드**, 금 만년필, 놋쇠 접시에 담긴 대추와 밤, 흰 동백과 솔가지를 꽂은 흰 도자기 화병. 정물 전체가 46~73% 높이의 한 줄 띠 안에 들어오고 상단 절반은 빈 한지(아트 첫 물체 y≈528 → pin y≈778). 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~748)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **01 함 HAM** 카드(오른쪽 진홍 방향 배지 `신랑 측 → 신부 측` / `FROM THE GROOM'S FAMILY TO THE BRIDE'S FAMILY`, 한글·영문 설명, 체크박스 3개 `□ 혼서지 · wedding letter □ 채단 · silk fabric □ 신부 예물 · bride's gifts`, `보내는 때 · 예식 1~4주 전 (전통적으로는 예식 전날) — 1–4 weeks before`)와 **02 예단 YEDAN** 카드(방향 배지 `신부 측 → 신랑 측` / `FROM THE BRIDE'S FAMILY TO THE GROOM'S FAMILY`, 한글·영문 설명, 체크박스 `□ 현물 예단 (침구·반상기 등) □ 예단비 □ 예단 편지`, `보내는 때 · 예식 1~2개월 전 — 1–2 months before the wedding`), 그 아래 메모 두 줄을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1215).
- **핀 #42**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물을 **한 줄로 나란히** 놓은 사회자 책상: 진홍 실크 리본으로 묶은 **빈 크림 멘트 카드 뭉치**, 작은 원형 나무 스탠드 위 **검은 핸드 마이크**, **놋쇠 손종**, 접힌 아이보리 카드, 청자 찻잔(보리차), 금 만년필, 흰 동백과 솔가지를 꽂은 흰 도자기 화병. 1차 생성 아트가 정물을 50~82% 높이까지 길게 그려 아래쪽 펜·찻잔이 배지(y 1218~)와 겹칠 위치(pin y≈1255)까지 내려와, **정물 전체가 46~68% 높이의 컴팩트한 한 줄 띠 안에 들어오도록 아트를 재생성**했다(아트 첫 물체 y≈528 → pin y≈778, 마지막 물체 y≈807 → pin y≈1101). 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(y 334~716)에는 **사회자 멘트 6장**(2열 3행)을 넣었다 — 01 예식 전 · 02 개식 · 03 신부 입장 · 04 혼인서약 · 05 성혼 선언 · 06 피로연 안내, 각각 번호·한글 제목·영문 라벨·한글 멘트(「…」)·영문 멘트(“…”). 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #41 — `pin-41-korean-wedding-ham-yedan-checklist.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Ham & Yedan Checklist`
- 한글 `함 · 예단 한영 체크리스트 — 누가 누구에게 보내는 예물`
- 캡션 `HAM · YEDAN · WHO GIVES WHOM · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `함 · 예단 한영 체크리스트 · HAM & YEDAN CHECKLIST`
- 카드 1 — `01 함 HAM`
  - 방향 배지 `신랑 측 → 신부 측` / `FROM THE GROOM'S FAMILY TO THE BRIDE'S FAMILY`
  - `신랑 집이 신부 집으로 보내는 예물 상자 — 함진객이 메고 갑니다`
  - `The gift chest the groom's family sends to the bride's family — a friend carries it in.`
  - `□ 혼서지 · wedding letter      □ 채단 · silk fabric      □ 신부 예물 · bride's gifts`
  - `보내는 때 · 예식 1~4주 전 (전통적으로는 예식 전날) — 1–4 weeks before`
- 카드 2 — `02 예단 YEDAN`
  - 방향 배지 `신부 측 → 신랑 측` / `FROM THE BRIDE'S FAMILY TO THE GROOM'S FAMILY`
  - `신부 집이 신랑 집으로 보내는 예물 — 현물 예단 · 예단비 · 예단 편지`
  - `Gifts the bride's family sends to the groom's family — keepsake gifts, gift money and a letter.`
  - `□ 현물 예단 (침구·반상기 등)      □ 예단비      □ 예단 편지`
  - `보내는 때 · 예식 1~2개월 전 — 1–2 months before the wedding`
- 메모 두 줄
  - `오늘날에는 예단을 먼저 보내고 함을 뒤에 보냅니다 · 순서·품목·시기는 지역과 집안에 따라 다릅니다.`
  - `Today yedan is usually sent first, then ham — order, items and timing differ by family.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Ham & Yedan Checklist` / `HAM · YEDAN · GIFT DIRECTIONS · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #42 — `pin-42-korean-wedding-mc-script-cue-cards.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `MC Script & Cue Cards`
- 한글 `결혼식 사회자 한영 진행 멘트 카드 — 개식부터 피로연까지`
- 캡션 `MC SCRIPT · ANNOUNCEMENTS · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `사회자 멘트 6장 · MC CUE CARDS`
  - `01 예식 전 BEFORE THE CEREMONY` — `「잠시 후 예식이 시작됩니다 — 자리에 앉아 주세요」` / `“The ceremony will begin shortly — please take your seats.”`
  - `02 개식 OPENING` — `「지금부터 신랑 신부의 결혼식을 시작하겠습니다」` / `“We now begin the wedding ceremony of the groom and bride.”`
  - `03 신부 입장 BRIDE'S ENTRANCE` — `「신부가 아버지의 손을 잡고 입장합니다」` / `“The bride enters with her father — please stand and welcome her.”`
  - `04 혼인서약 VOWS` — `「두 사람이 서로의 약속을 낭독합니다」` / `“The couple will now read their vows to each other.”`
  - `05 성혼 선언 DECLARATION` — `「두 사람이 부부가 되었음을 선언합니다」` / `“We now declare them husband and wife — congratulations!”`
  - `06 피로연 안내 RECEPTION` — `「예식 뒤 피로연장에서 뵙겠습니다」` / `“Please join us for the reception after the ceremony.”`
- 메모 두 줄
  - `멘트는 예시입니다 — 이름·순서·문구를 주시면 한글·영문으로 다시 조판합니다.`
  - `Sample lines — send names, order and wording; we typeset both languages for you.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding MC Script & Cue Cards` / `MC SCRIPT · ANNOUNCEMENTS · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#40과 겹치지 않게 한 것 (추천안 교체 사유 포함)

브리프의 추천 후보 2안(① 한국 전통 결혼식 답례품 한영 설명·감사 태그 카드 / ② 결혼식·돌·환갑 한영 행사 안내 표지판·포토테이블·드레스코드 안내)을 기존 핀 #1~#40과 먼저 전수 대조했다. **두 추천안 모두 기존 핀과 겹쳐 제외**하고, 브리프가 "적극 검토"하라고 예시로 든 미다룬 실용 주제 중 **함·예단 체크리스트(#41)** 와 **예식 사회자 한영 진행 멘트 카드(#42)** 를 확정했다. (같이 예시로 든 "혼인서약 카드·Vow Booklet"은 #25가 이미 다뤄 제외했다.)

| 추천안 / 확정 | 대조 결과 | 결정 |
|---|---|---|
| **추천 1** 한국 전통 결혼식 답례품(떡·차·약과 등) 한영 설명·감사 태그 카드 (Favor Tags & Treat Guide) | #31 `Korean Wedding Bojagi & Gift Wrapping Guide, Bilingual Gift Tags for Yedan, Ham & Favors`가 제목·SEO 태그에 `favors`·`favor tags`·`wedding gift tag`를 달고 **결혼 답례품 한영 태그**를 이미 다루며(세 가지 결혼 선물 `03 답례품 · DAPRYEPUM — 하객에게 드리는 감사 선물 — Thank-you gifts for guests, tied with a bilingual tag`), #26은 `Baek-il & Doljanchi Thank-You Favor Tags`(답례품 감사 태그)다. 앞선 #37 문서에서도 "결혼식 답례품 감사 태그·봉투 스티커" 추천안이 같은 이유(#31·#26)로 이미 제외됐다. '떡·차·약과 설명 카드'만 떼어도 #33 피로연 메뉴판·음식 이름표(음식 한영 이름·설명 카드)와 결이 겹친다. | 기존과 겹쳐 제외 |
| **추천 2** 결혼식·돌·환갑 등 한영 행사 안내 표지판 / 포토테이블·드레스코드 안내 (Signage & Dress Code Guide) | '안내 표지판' 부분이 #27 `Bilingual Wedding Ceremony Program & Table Signs`(웰컴 사인·테이블 사인·식순지)과 정면으로 겹치고, #37 문서에서도 "돌잔치·백일 한영 안내판/포토테이블 사인"이 같은 이유(#27·#14 등)로 제외됐다. 돌·환갑은 #17·#20·#21·#32가 이미 돌상·테이블 카드·생신상·잔치 세트를 다룬다. '드레스코드' 부분도 바로 전날 만든 #40 `Korean Wedding Attire & Hanbok Guide`(복식·한복 가이드)와 `attire`·`hanbok`·`dress` 키워드가 겹친다. | 기존과 겹쳐 제외 |
| **대체 확정 #41** 함 · 예단 한영 체크리스트 (Korean Wedding Ham & Yedan Checklist) | #1~#40에 **함·예단을 "누가 누구에게, 무엇을, 언제" 보내는지 체크리스트로 다룬 핀이 0건**이다. #31은 보자기 포장 4단계 + 선물 태그(세 가지 선물 정의 한 줄씩), #36은 용어집 정의 한 줄(예단·함), #34는 상견례 자리 카드, #37은 전통 혼례 절차, #22는 폐백(PAEBAEK · PYEBAEK) 포켓 가이드다. `ham`·`yedan`·`gift directions`가 헤드라인·태그에 처음 등장한다. | **채택 (#41)** |
| **대체 확정 #42** 결혼식 사회자 한영 진행 멘트 카드 (Korean Wedding MC Script & Cue Cards) | #1~#40에 **사회자가 실제로 읽는 한영 멘트(대본)** 를 다룬 핀이 0건이다. #27은 하객용 **인쇄 식순지**(순서 6단계와 담당자)와 테이블·웰컴 사인, #35는 **혼주 인사말·축사** 카드, #37은 전통 혼례 예법, #39는 청첩장·RSVP, #25는 혼인서약서다. `MC script`·`cue cards`·`emcee`가 처음으로 헤드라인에 등장한다. | **채택 (#42)** |
| (검토 후 제외) 혼인서약 카드 · Vow Booklet | #25 `Bilingual Korean-English Wedding Vow Cards`가 신랑·신부가 읽는 한영 혼인서약서 카드를 이미 다룬다. | 기존과 겹쳐 제외 |

| 기존 핀 | 기존 | #41·#42가 다르게 간 지점 |
|---|---|---|
| #31 보자기·예단·함·답례품 포장 가이드 | 보자기 포장 4단계 + 세 가지 선물 정의 한 줄 + 선물 태그 | **#41**은 포장법·태그가 아니라 **함·예단의 방향(신랑 측→신부 측 / 신부 측→신랑 측)과 체크리스트·보내는 시기** — 포장 단계·태그 없음 |
| #36 한영 전통 혼례 용어집 | 용어 8개 정의 한 줄 | #41은 용어 정의가 아니라 **준비물 체크박스·방향·시기** — 용어 목록 없음 |
| #34 상견례 가이드·양가 자리 카드 | 첫 만남 진행과 자리 카드 | #41은 예식 전 예물 전달 — 상견례·자리 없음 |
| #37 전통 혼례 예법 / #16·#22·#9 폐백(PAEBAEK · PYEBAEK) 핀 | 전안례·교배례·합근례·폐백(PAEBAEK · PYEBAEK) 절차 | #41은 절차가 아니라 **예물의 방향·품목·시기** — 예법 절차 없음 |
| #27 한영 결혼식 식순지·테이블 사인 | 하객용 인쇄 식순지 6순서 + 웰컴·테이블 사인 | **#42**는 하객용 식순지가 아니라 **사회자가 읽는 멘트(인용문)** — 사인 없음, 담당자 표 없음 |
| #35 혼주 인사말·축사 카드 | 혼주 인사말·축사·신랑신부 인사 원고 | #42는 인사말·축사가 아니라 **사회자의 진행 멘트**(착석 안내·개식·입장·서약·성혼 선언·피로연 안내) |
| #37 전통 혼례 예법 / #39 청첩장·RSVP | 전통 예법 절차 / 초대·회신 문구 | #42는 현대식 예식 진행 멘트 — 전통 예법·청첩장 문구 없음 |
| #25 혼인서약서 카드 | 신랑·신부가 읽는 서약 원고 | #42는 사회자가 소개하는 한 줄 멘트만 — 서약 원고 없음 |
| (기존 없음) 함·예단 체크리스트 / 사회자 멘트 카드 | — | **새 테마 2종**: `ham`·`yedan`·`gift directions`와 `MC script`·`cue cards`가 처음으로 헤드라인에 등장 |

---

## 1. 핀 #41 — Korean Wedding Ham & Yedan Checklist

**이미지**: `promo/etsy/pin-41-korean-wedding-ham-yedan-checklist.png`

**제목 (84자 / 100자 이내)**
```
Korean Wedding Ham & Yedan Checklist, Bilingual Korean English Gift Guide, Printable
```

**설명 (468자 / 500자 이내)**
```
Who sends ham and who sends yedan? A bilingual checklist: ham goes from the groom's family to the bride's family — a gift chest with the wedding letter, silk fabric and the bride's gifts, sent 1–4 weeks before. Yedan goes from the bride's family to the groom's family — keepsake gifts, gift money and a letter, sent 1–2 months before. Send your names and wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #39가 5/18, #40이 5/23에 간 보드. 5/28 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**발행 예정일**
- **2027-05-28 (금)** — #40(5/23 일)과 5일 간격. 봄 웨딩 시즌 마무리 + 가을 웨딩 시즌(9~10월) 준비. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding` | 14 | 8 | `bilingual wedding` | 17 |
| 2 | `ham yedan` | 9 | 9 | `korean english` | 14 |
| 3 | `korean yedan` | 12 | 10 | `korean tradition` | 16 |
| 4 | `wedding checklist` | 17 | 11 | `korean culture` | 14 |
| 5 | `korean wedding gift` | 19 | 12 | `printable wedding` | 17 |
| 6 | `yedan` | 5 | 13 | `no canva` | 8 |
| 7 | `ham chest` | 9 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 125자)**
```
#koreanwedding #ham #yedan #koreanweddinggift #weddingchecklist #bilingualwedding #koreanenglish #결혼준비 #한영 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(468자)에 해시태그(125자)를 그대로 붙이면 593자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(400자) 아래 짧은 해시태그 세트(69자)를 붙이면 469자로 500자 안에 든다 — `#koreanwedding #ham #yedan #bilingualwedding #koreanenglish #결혼준비 #한영`

**ALT 텍스트**
```
Korean wedding ham and yedan checklist pin: watercolor still life on warm hanji — a dark lacquered ham chest wrapped in crimson silk cloth with a cream cord and tassel, a neat stack of folded silk yedan fabric in crimson, sage and indigo tied with a gold cord, a blank cream card with a thin gold border on a small wooden easel, a gold pen, a brass dish of jujubes and chestnuts, and a white porcelain vase of white camellias and pine sprigs — under a cream guide panel titled 함 · 예단 한영 체크리스트 · HAM & YEDAN CHECKLIST with two cards: 01 함 HAM — 신랑 측 → 신부 측 (FROM THE GROOM'S FAMILY TO THE BRIDE'S FAMILY) — 신랑 집이 신부 집으로 보내는 예물 상자 — 함진객이 메고 갑니다 / The gift chest the groom's family sends to the bride's family — a friend carries it in. — □ 혼서지 · wedding letter □ 채단 · silk fabric □ 신부 예물 · bride's gifts — 보내는 때 · 예식 1~4주 전 (전통적으로는 예식 전날) — 1–4 weeks before; 02 예단 YEDAN — 신부 측 → 신랑 측 (FROM THE BRIDE'S FAMILY TO THE GROOM'S FAMILY) — 신부 집이 신랑 집으로 보내는 예물 — 현물 예단 · 예단비 · 예단 편지 / Gifts the bride's family sends to the groom's family — keepsake gifts, gift money and a letter. — □ 현물 예단 (침구·반상기 등) □ 예단비 □ 예단 편지 — 보내는 때 · 예식 1~2개월 전 — 1–2 months before the wedding; a note 오늘날에는 예단을 먼저 보내고 함을 뒤에 보냅니다 · 순서·품목·시기는 지역과 집안에 따라 다릅니다. / Today yedan is usually sent first, then ham — order, items and timing differ by family., headline Korean Wedding Ham & Yedan Checklist, 함 · 예단 한영 체크리스트 — 누가 누구에게 보내는 예물, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌 마무리와 가을 웨딩 시즌 준비에 모두 통하는 예물 방향 안내. **5/28(금)** 발행을 권한다(#40 5/23과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(함·예단 체크리스트 1종·한글/영문 병기·로마자·방향 배지·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(함·예단 방향·시기 재확인)**: ① **함(函)** — 신랑 집에서 신부 집으로 **혼서지(婚書紙)와 예물**을 넣어 보내는 상자(한국민속대백과사전 `함(函)`). 지방·집안에 따라 내용물이 달랐고, 반드시 넣는 것은 신부의 상·하의 두 벌과 패물, 혼서지였다(한국민족문화대백과사전 `혼례`). 전통적으로 **대례 전날(또는 이틀 전, 초행 전날)** 함진아비(함진객)가 메고 가 신부 집에서 **봉치떡** 위에 받았고, 오늘날에는 신랑 친구가 함진객이 되어 전하며 대접과 함값을 받는 풍속이 남아 있다. 현대에는 본식 **1~4주 전** 주말에 보내는 경우가 많다. ② **예단(禮緞)** — 신부 집에서 신랑 집으로 보내는 예물로, 현물 예단(침구·반상기·은수저 등)·예단비·예단 편지를 전하며 보통 본식 **1~2개월 전**에 전달한다. ③ 전통 혼례에서는 신랑 측이 납폐(함)를 먼저 보내고 신부가 혼례 후 예단을 드렸으나, 현대에는 **신부 측이 예단을 먼저 보내고 신랑 측이 함을 뒤에 보내는 순서**로 바뀌었다(2026-12-27 교차 확인: encykorea.aks.ac.kr/Article/E0063893 `혼례`, folkency.nfm.go.kr/topic/detail/510 `함(函)`, joongang.co.kr/article/3426490 `함·이바지음식 의의와 보내는 법`, g4marry.com `예단 예물 순서`, dongjak.grandculture.net/dongjak/toc/GC08201162 `혼례`). 지역·집안에 따라 다르다는 점을 핀 메모에 명시했고, 핀 카드에는 전통·현대 시기를 함께 적었다.
- 로마자 표기는 국어의 로마자 표기법(Revised Romanization)을 따랐다(함 ham, 예단 yedan, 함진객 hamjin-gaek, 혼서지 honseoji, 채단 chaedan). 미국식 영어 철자를 썼다.
- 폐백(PAEBAEK · PYEBAEK) 표기는 이번 핀·문서 본문에 등장하지 않는다(오기 0건). 예단은 `신부 측 → 신랑 측`, 함은 `신랑 측 → 신부 측` 방향으로만 적었다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #42 — Korean Wedding MC Script & Cue Cards

**이미지**: `promo/etsy/pin-42-korean-wedding-mc-script-cue-cards.png`

**제목 (85자 / 100자 이내)**
```
Korean Wedding MC Script & Cue Cards, Bilingual Korean English Ceremony Announcements
```

**설명 (456자 / 500자 이내)**
```
Six bilingual lines a wedding emcee can read as written: a seating notice before the ceremony, the opening, the bride's entrance with her father, the vows, the declaration that they are husband and wife, and the reception notice after the ceremony. Korean on top, English below, in two columns of cue cards. Send your names, order and wording; we typeset both languages for you. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #41이 5/28에 간 보드. 6/2 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**발행 예정일**
- **2027-06-02 (수)** — #41(5/28 금)과 5일 간격. 봄 웨딩 시즌 마무리·가을 웨딩 시즌(9~10월) 준비. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `wedding mc script` | 17 | 8 | `korean english` | 14 |
| 2 | `wedding emcee` | 13 | 9 | `wedding announcement` | 20 |
| 3 | `mc cue cards` | 12 | 10 | `wedding program` | 15 |
| 4 | `wedding script` | 14 | 11 | `wedding host` | 12 |
| 5 | `korean wedding` | 14 | 12 | `printable wedding` | 17 |
| 6 | `wedding ceremony` | 16 | 13 | `no canva` | 8 |
| 7 | `bilingual wedding` | 17 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 144자)**
```
#koreanwedding #weddingmc #mcscript #weddingemcee #emceescript #weddingceremony #bilingualwedding #koreanenglish #사회자 #결혼식사회자 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(456자)에 해시태그(144자)를 그대로 붙이면 600자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(388자) 아래 짧은 해시태그 세트(81자)를 붙이면 469자로 500자 안에 든다 — `#koreanwedding #weddingmc #mcscript #bilingualwedding #koreanenglish #사회자 #결혼식사회자`

**ALT 텍스트**
```
Korean wedding MC script and cue cards pin: watercolor still life on warm hanji — a small stack of blank cream cue cards tied with a crimson silk ribbon, a black vintage handheld microphone on a small round wooden stand, a small brass hand bell, a folded ivory card, a celadon cup of barley tea, a gold pen, and a white porcelain vase of white camellias and pine sprigs — under a cream guide panel titled 사회자 멘트 6장 · MC CUE CARDS with six cue cards in two columns: 01 예식 전 BEFORE THE CEREMONY — 「잠시 후 예식이 시작됩니다 — 자리에 앉아 주세요」 / “The ceremony will begin shortly — please take your seats.”; 02 개식 OPENING — 「지금부터 신랑 신부의 결혼식을 시작하겠습니다」 / “We now begin the wedding ceremony of the groom and bride.”; 03 신부 입장 BRIDE'S ENTRANCE — 「신부가 아버지의 손을 잡고 입장합니다」 / “The bride enters with her father — please stand and welcome her.”; 04 혼인서약 VOWS — 「두 사람이 서로의 약속을 낭독합니다」 / “The couple will now read their vows to each other.”; 05 성혼 선언 DECLARATION — 「두 사람이 부부가 되었음을 선언합니다」 / “We now declare them husband and wife — congratulations!”; 06 피로연 안내 RECEPTION — 「예식 뒤 피로연장에서 뵙겠습니다」 / “Please join us for the reception after the ceremony.” — a note 멘트는 예시입니다 — 이름·순서·문구를 주시면 한글·영문으로 다시 조판합니다. / Sample lines — send names, order and wording; we typeset both languages for you., headline Korean Wedding MC Script & Cue Cards, 결혼식 사회자 한영 진행 멘트 카드 — 개식부터 피로연까지, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌 마무리와 가을 웨딩 시즌 준비에 맞는 사회자 멘트 카드. **6/2(수)** 발행을 권한다(#41 5/28과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(사회자 멘트 카드 6종·한글/영문 병기·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(결혼식 사회자 멘트 재확인)**: 우리나라 「건전가정의례준칙」 별표 3의 혼인예식 식순은 **개식 · 신랑 입장 · 신부 입장 · 맞절 · 혼인서약 및 서명 · 성혼선언 · 주례사 · 양가 부모에 대한 인사 · 초대 손님에 대한 인사 · 행진 · 폐식**의 11단계이고, 웨딩홀 예식에서는 여기에 **화촉 점화·주례 소개·예물 교환·축가·예식 5분 전 착석 안내** 등을 더하거나 빼서 진행한다. 그래서 핀의 6장은 11단계를 그대로 옮긴 것이 아니라, 사회자가 실제로 말하는 자리(착석 안내·개식·신부 입장·서약·성혼 선언·피로연 안내)를 골라 한영 멘트 예시로 압축한 것이다. 멘트 문구는 모두 이 핀을 위해 새로 쓴 일반적인 예시이며 특정 웨딩홀 안내문을 옮기지 않았다(2026-12-27 교차 확인: areum.co.kr/magazine/wedding-mc-script `결혼식 사회 대본`, wedfairday.com/wedding-mc-script/ `결혼식 사회자 대본`, pagesisters.cc/wedding/phrases/speech/host `결혼식 사회자 대본·식순`). 주례가 있는 예식에서는 사회자가 서약·성혼 선언을 주례에게 넘긴다는 점, 예식장 최종 순서표에 맞춰 대본을 짜야 한다는 점을 알아 둔다.
- 로마자 표기는 국어의 로마자 표기법(Revised Romanization)을 따랐다(사회자 sahoeja). `MC`·`emcee`는 영어권에서 통용되는 표기다.
- 폐백(PAEBAEK · PYEBAEK)·예단·함 표기는 이번 핀·문서 본문에 등장하지 않는다(방향 오기 0건).
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#42)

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
| 3/19(금) | #27 한영 결혼식 식순지·테이블 사인·웰컴 사인 | 샵 홈 | #26과 5일 간격. 봄 웨딩 시즌 |
| 3/24(수) | #28 가족 의례 준비 타임라인 체크리스트 | 샵 홈 | #27과 5일 간격. 봄 가족 의례 시즌 |
| 3/29(월) | #29 한영 좌석 배치표·에스코트 카드 | 샵 홈 | #28과 5일 간격. 봄 웨딩 시즌 |
| 4/3(토) | #30 돌잔치·백일 한영 초대장 | 샵 홈 | #29와 5일 간격. 봄 아기 의례 시즌 |
| 4/8(목) | #31 보자기·예단·함·답례품 포장 가이드 | 샵 홈 | #30과 5일 간격. 봄 웨딩 시즌 마무리 |
| 4/13(화) | #32 칠순·팔순 70·80 잔치 세트 | 샵 홈 | #31과 5일 간격. 가정의 달(5월) 시즌 진입 |
| 4/18(일) | #33 피로연 메뉴판·음식 이름표 | 샵 홈 | #32와 5일 간격. 봄 웨딩 시즌 피로연 수요 |
| 4/23(금) | #34 상견례 진행 안내·양가 자리 카드 | 샵 홈 | #33과 5일 간격. 봄·가을 웨딩 전 상견례 시즌 |
| 4/28(수) | #35 혼주 인사말·축사 한영 카드 | 샵 홈 | #34와 5일 간격. 봄 웨딩 시즌 — 인사·축사 |
| 5/3(월) | #36 한영 전통 혼례 용어 미니 가이드 | 샵 홈 | #35와 5일 간격. 봄 웨딩 시즌 — 용어 안내 |
| 5/8(토) | #37 전통 혼례 식순 가이드 (전안례·교배례·합근례·폐백 PAEBAEK · PYEBAEK) | 샵 홈 | #36과 5일 간격. 봄 웨딩 시즌 — 전통 예법 |
| 5/13(목) | #38 결혼식 방명록 사인·축하 메시지 카드 | 샵 홈 | #37과 5일 간격. 봄 웨딩 시즌 — 방명록 |
| 5/18(화) | #39 한영 청첩장 문구·RSVP 회신 카드 가이드 | 샵 홈 | #38과 5일 간격. 봄 웨딩 시즌 막판·가을 웨딩 초대장 준비 |
| 5/23(일) | #40 전통 혼례 복식·한복 가이드 (활옷·원삼·사모관대) | 샵 홈 | #39와 5일 간격. 봄 웨딩 시즌 마무리·가을 웨딩 준비 |
| **5/28(금)** | **#41 함·예단 한영 체크리스트 (방향·품목·시기)** | 샵 홈 | #40과 5일 간격. 봄 웨딩 마무리·가을 웨딩 예물 준비 |
| **6/2(수)** | **#42 결혼식 사회자 한영 진행 멘트 카드 (MC Cue Cards)** | 샵 홈 | #41과 5일 간격. 봄 웨딩 마무리·가을 웨딩 식순·사회자 준비 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38·#39·#40·#41·#42은 가을 웨딩 시즌(9~10월)에, #32는 가을(9~10월)에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Facebook 1 · Reddit 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Facebook 국제커플·한인 가족 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-41-korean-wedding-ham-yedan-checklist.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 5/28 #41 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
A question for couples who planned a bilingual wedding: which way did the gift chests go in your family?

In the Korean tradition I know, ham (함) is sent from the groom's family to the bride's family — a chest with a wedding letter, silk fabric and gifts for the bride, traditionally carried by a friend of the groom the day before the wedding. Yedan (예단) goes the other way, from the bride's family to the groom's family — keepsake gifts, gift money and a letter — usually about one to two months before.

A lot of couples today send yedan first and ham later, and some skip the chests entirely and just exchange rings. Which way did your family do it, and who carried the ham?

Curious because every family seems to have a slightly different order.
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English celebration paper for a living — bilingual wedding ham and yedan checklists like this one are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 함·예단 설명은 공개 자료(한국민족문화대백과사전·한국민속대백과사전 등)로 확인한 내용만 썼다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 표현 없음. 함 = 신랑 측→신부 측, 예단 = 신부 측→신랑 측 방향을 본문 그대로 유지할 것.
- Reddit 글과 3~5일 간격으로 올린다.

### 글 2 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican` · `r/korea` · `r/wedding`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 6/2 #42 발행과 같은 주.

**제목**
```
Bilingual Korean-English wedding — does the emcee read both languages at every step?
```
**본문**
```
We're planning a ceremony that has to work for Korean-speaking grandparents and English-speaking friends. One thing I keep going back and forth on is the emcee.

In a Korean wedding the emcee (사회자) runs the whole thing: a seating notice before the start, the opening, the bride coming in with her father, the vows, the declaration, then the reception notice. If the ceremony is bilingual, does your emcee say each line twice — Korean first, then English — or split the lines between the two languages step by step?

Also: do you give the emcee a written script with names and order filled in, or just the order of service? And when there is an officiant, does the emcee hand the vows and the declaration over to them in both languages, or only in one?

Curious what bilingual couples here actually did.
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 벤더 자기홍보 규칙이 따로 있으니 **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고**, 메인에는 질문 중심으로 올린다. `r/AsianAmerican`에 올릴 경우 제목을 `Bilingual Korean-English wedding — how did the emcee handle both languages?`로 바꿔 같은 본문을 쓴다. `r/korea`에 올릴 경우 제목을 `For bilingual couples: how did your Korean wedding emcee handle English?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — wedding MC cue cards are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "I keep going back and forth", "Curious what bilingual couples here actually did" 같은 일반적 서술만 사용하고, 실제 손님 사례를 만들지 않았다.

---

## 5. 검수 기록 (2026-12-27)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop41.png`·`_panelcrop42.png`), 경계 크롭(`_boundary41.png`·`_boundary42.png`), 236×354 썸네일(`_thumb41.png`·`_thumb42.png`)로 재확인했다.
- 1차 렌더 후 다듬은 것 — **#41**: 방향 배지의 영문이 `FROM THE GROOM'S FAMILY TO THE BRIDE'S`로 끝나 어색해 `…TO THE BRIDE'S FAMILY` / `…TO THE GROOM'S FAMILY`로 고치고 재렌더(폭 246.6px, 한도 302 통과). **#42**: 1차 아트가 정물을 50~82% 높이까지 그려 펜·찻잔이 핀 y≈1255까지 내려와 배지(y 1218~1282)와 겹칠 위치였기에, 정물 전체가 46~68% 높이의 컴팩트한 한 줄 띠 안에 들어오도록 **아트를 재생성**했다(재측정: 아트 첫 물체 pin y≈778, 마지막 물체 pin y≈1101 → 배지 위에서 117px 여유). 재렌더 후 겹침 0.
- **#41**: `Korean Wedding` 533.5px / `Ham & Yedan Checklist` 749.0px(한도 900), 한글 줄 700.2px(한도 900), 캡션 478.6px(한도 880), 패널 제목 560.8px(한도 800), 방향 배지 한글 137.0px·영문 246.6px(한도 302), 카드 1 설명 410.0·424.6px·체크박스 465.8px·시기 413.0px / 카드 2 설명 433.0·476.4px·체크박스 320.2px·시기 370.8px(한도 760), 메모 459.0·406.2px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 511.0·482.3·242.0px(한도 860), 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**). 패널(334~748)은 빈 한지 구간만 덮고, 아트 첫 물체는 pin y≈778에서 시작(간격 30px). 정물 본체는 pin y≈1139까지, 바닥 그림자 끝은 1164로 하단 페이드(1150~)에 살짝 걸치지만 물체 잘림은 없다(`_boundary41.png`·원본으로 확인).
- **#42**: `Korean Wedding` 533.5px / `MC Script & Cue Cards` 722.0px(한도 900), 한글 줄 738.2px(한도 900), 캡션 458.0px(한도 880), 패널 제목 344.4px(한도 800), 멘트 6장 한글 339.8·328.5·272.1·258.0·272.1·239.8px, 영문 288.8·305.8·330.5·256.1·302.6·256.3px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 360.4·394.8px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 499.0·470.9·242.0px(한도 860), 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**). 패널(334~716)은 빈 한지 구간만 덮고, 아트 첫 물체는 pin y≈778(패널과 간격 62px), 마지막 물체는 pin y≈1101로 배지(1218~) 위에 온전히 들어온다(`_boundary42.png`·원본으로 확인).
- **236×354 축소 가독성**: #41 헤드라인·한글 줄·`함 · 예단 한영 체크리스트 · HAM & YEDAN CHECKLIST`·함/예단 제목·방향 배지·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘. #42 헤드라인·한글 줄·`사회자 멘트 6장 · MC CUE CARDS`·여섯 항목 제목(예식 전·개식·신부 입장·혼인서약·성혼 선언·피로연 안내)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #41 아트는 진홍 비단보에 싼 흑칠 함 상자·접은 비단 세 필·빈 크림 카드와 이젤·금펜·대추와 밤 접시·동백과 솔 화병만, #42 아트는 빈 멘트 카드 뭉치·핸드 마이크·놋쇠 손종·접힌 빈 카드·청자 찻잔·금펜·동백과 솔 화병만 그려져 있다. 손·사람 없음(기형 0건). 빈 카드 2종(이젤 카드·접힌 카드)은 글자 없이 비어 있다.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb41.png`·`_thumb42.png`·`_panelcrop41.png`·`_panelcrop42.png`·`_boundary41.png`·`_boundary42.png`)은 확인용으로만 쓰고 커밋하지 않는다(스크립트가 재출력).

---

## 6. 금지어 grep 0건 확인표 (2026-12-27)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 70줄 전체), ② 이 문서의 핀 #41·#42 제목·설명·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문.

| 금지 항목 | 패턴 | ① 핀 이미지 문구 | ② 제목·설명·ALT·태그·해시태그 | ③ 커뮤니티 글 2편 |
|---|---|---|---|---|
| `$` | `\$` | 0 | 0 | 0 |
| `%` | `%` | 0 | 0 | 0 |
| `free` | `(?i)\bfree\b` | 0 | 0 | 0 |
| `sale` | `(?i)\bsale\b` | 0 | 0 | 0 |
| `discount` | `(?i)discount` | 0 | 0 | 0 |
| `off` | `(?i)\boff\b` | 0 | 0 | 0 |
| `dol` 단독 | `(?i)\bdol\b` | 0 | 0 | 0 |
| `축의` | `축의` | 0 | 0 | 0 |
| `$19` 신규샵 제안 | `\$19` · `new shop` | 0 | 0 | 0 |
| `paebaek`/`pyebaek` 단독 표기 | 두 표기 중 하나만 있는 줄 | 해당 없음(언급 0) | 해당 없음(언급 0) | 해당 없음(언급 0) |
| `Romanisation` 혼용 | `(?i)romanis` | 0 | 0 (`Revised Romanization`) | 0 |
| 필수: `NO CANVA · WE TYPESET IT FOR YOU` | 이미지 배지 | 있음(두 핀 배지) | 있음(두 핀 설명 `No Canva`) | 있음(디스클로저 댓글) |

---

## 7. 핵심 파일 경로

- `promo/etsy/pin-41-korean-wedding-ham-yedan-checklist.png` (핀 #41, 1000×1500)
- `promo/etsy/pin-42-korean-wedding-mc-script-cue-cards.png` (핀 #42, 1000×1500)
- `promo/etsy/source/compose_pin41.py` · `promo/etsy/source/compose_pin42.py` (재출력용)
- `promo/etsy/source/korean-wedding-ham-yedan-art.png` · `promo/etsy/source/korean-wedding-mc-script-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin41_pin42_2026-12-27.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin39_pin40_2026-12-27.md`(#39·#40), `etsy_promo_pin37_pin38_2026-12-26.md`(#37·#38), `etsy_promo_pin35_pin36_2026-12-26.md`(#35·#36), `etsy_promo_pin33_pin34_2026-12-25.md`(#33·#34), `etsy_promo_pin31_pin32_2026-12-25.md`(#31·#32), `etsy_promo_pin29_pin30_2026-12-24.md`(#29·#30), `etsy_promo_pin27_pin28_2026-12-24.md`(#27·#28), `etsy_promo_pin25_pin26_2026-12-23.md`(#25·#26), `etsy_promo_pin23_pin24_2026-12-23.md`(#23·#24), `etsy_promo_pin21_pin22_2026-12-22.md`(#21·#22), `etsy_promo_pin19_pin20_2026-12-22.md`(#19·#20), `etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10), `etsy_january_pins_2026-12-16.md`(#8·#9)
- 즉시 등록용 리스팅 세트: `etsy-ready-pack/hwangap-70th-80th/listing.md`(환갑·칠순·팔순 세트), `etsy-ready-pack/doljanchi-set/`, `etsy-ready-pack/parents-appreciation-card/` (핀 #31~#42의 전용 리스팅 세트는 아직 없음)
