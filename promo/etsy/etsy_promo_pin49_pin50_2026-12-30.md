# Etsy `SeoulWeddingPaper` — Pinterest 핀 #49·#50 + 커뮤니티 홍보글 패키지 (2026-12-30)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-30 (세컨드 폰 08:35 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건** · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·free·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **폐백(PAEBAEK · PYEBAEK) 표기 병기**(핀 이미지·설명에는 폐백 언급 자체가 없음) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위, 최하단 URL 글자 끝 y=1376) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-49-korean-wedding-name-spelling-guide.png` | **핀 #49** — Korean Wedding Name Spelling Guide (청첩장·자리 카드에 이름 쓰는 법 — 한영 이름 표기 가이드) | 1000×1500 (2:3), RGB PNG, 992,513 bytes |
| `promo/etsy/pin-50-korean-wedding-symbols-meanings-guide.png` | **핀 #50** — Korean Wedding Symbols & Meanings (전통 혼례 상징 8가지 — 뜻으로 읽는 예식 정물) | 1000×1500 (2:3), RGB PNG, 1,028,097 bytes |
| `promo/etsy/source/korean-name-spelling-art.png` | 핀 #49 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성, 1,087,997 bytes |
| `promo/etsy/source/korean-wedding-symbols-art.png` | 핀 #50 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성, 1,164,338 bytes |
| `promo/etsy/source/compose_pin49.py` | 핀 #49 조판 스크립트 (패널·이름 표기 8칸 원형 번호 배지 2열 4행) | Pillow, 12,292 bytes |
| `promo/etsy/source/compose_pin50.py` | 핀 #50 조판 스크립트 (패널·상징 8칸 원형 번호 배지 2열 4행) | Pillow, 12,046 bytes |
| `promo/etsy/etsy_promo_pin49_pin50_2026-12-30.md` | 이 문서 | — |

> git에는 **완성 핀 PNG 2장 + 이 문서 1개 = 신규 3개 파일만** 스테이징한다. 아트 원본·조판 스크립트·검수용 크롭(`_thumb49.png`·`_panelcrop49.png`·`_boundary49.png`·`_bottom49.png`, `_thumb50.png`·`_panelcrop50.png`·`_boundary50.png`·`_bottom50.png`)은 로컬(`promo/etsy/source/`)에만 두고 커밋하지 않는다.

### 만든 방식
- **핀 #49**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: 금선 두른 **빈 크림 자리 카드(이름 카드) 세 장**이 작은 놋쇠 카드 꽂이에 꽂혀 있고, 펼쳐 둔 **빈 크림 접지 카드**, 유리 잉크병과 **금 만년필**, 흰 동백과 솔가지를 꽂은 **흰 도자기 화병**, **진홍 리본으로 묶은 빈 크림 종이 두루마리**가 밝은 나무 탁자 위에 놓인 모습. 1차 생성본은 정물이 화면 아래까지 크게 차 하단 배지·푸터와 겹칠 높이였기 때문에, **"가로 띠 정물, 위 45%·아래 22% 빈 한지"** 프롬프트로 다시 생성했다(아트 첫 물체 art y≈501 → pin y≈734, 정물 밑단 art y≈877 → pin y≈1182). 아트(864×1152)를 1000×1333으로 확대해 **6px 아래로 이동**(shift=6, 상단 173px은 상단 빈 한지를 상하 반전해 이어 붙임)해 패널과 간격 16px을 만들었다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~718)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **이름 표기 8가지**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지(01~08) + 한글 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).
- **핀 #50**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **나무로 깎은 기러기**(리본 장식), **청실홍실로 묶은 나무 원앙 한 쌍**, **둘로 쪼갠 표주박**, **흰 접시에 담긴 대추와 밤**, **청자빛 흰 화병에 꽂은 소나무와 대나무 가지**, **놋쇠 그릇에 담긴 쌀**, 그리고 작은 **흰 도자기 닭 두 마리**가 밝은 나무 탁자 위에 놓인 모습. 1차 생성본은 정물이 화면 아래까지 크게 차 하단 배지·푸터와 겹쳤고 닭이 빠져 있어, **"가로 띠 정물, 위 45%·아래 22% 빈 한지" + 닭 두 마리**를 넣은 프롬프트로 다시 생성했다(아트 첫 물체 art y≈466 → pin y≈733, 정물 밑단 art y≈904 → pin y≈1202, 하단 페이드 1150→1210이 정물 밑단을 자연스럽게 지움). 아트(864×1152)를 1000×1333으로 확대해 **52px 아래로 이동**(shift=52, 상단 219px은 상단 빈 한지 반전으로 채움)해 패널과 간격 15px을 만들었다. 상단 크림 베일(300→450, alpha 214). 패널(y 334~718)에는 **전통 혼례 상징 8가지**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지(01~08) + 한글 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것 — 최종 확정본)

**핀 #49 — `pin-49-korean-wedding-name-spelling-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Name Spelling Guide`
- 한글 `청첩장·자리 카드에 이름 쓰는 법 — 한영 이름 표기 가이드`
- 캡션 `SURNAME FIRST · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `이름 표기 8가지 · WRITING KOREAN NAMES`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 성 먼저 SURNAME FIRST` — `성(姓)을 먼저, 이름은 뒤에 — 김지연 → Kim Ji-yeon` / `Write the surname first, then the given name — Kim Ji-yeon.`
  - `02 이름 붙임표 GIVEN NAME` — `두 음절 이름은 붙여 쓰거나 붙임표(-)로 — Jiyeon, Ji-yeon` / `A two-syllable given name is written Jiyeon or Ji-yeon.`
  - `03 관용 성씨 CONVENTIONAL SURNAMES` — `오래 써 온 성씨 표기를 그대로 — 김 Kim · 이 Lee · 박 Park` / `Long-used spellings like Kim, Lee and Park are accepted.`
  - `04 여권 표기 PASSPORT SPELLING` — `여권에 적힌 영문 철자를 그대로 씁니다` / `Use exactly the spelling on each person's passport.`
  - `05 대문자 CAPITAL LETTERS` — `성과 이름의 첫 글자는 대문자로 — Kim Ji-yeon` / `Capitalize the surname and the first letter of the given name.`
  - `06 영문 어순 ENGLISH ORDER` — `영어권 하객에게는 이름을 먼저 — Ji-yeon Kim` / `For English readers the given name may come first; keep one order.`
  - `07 결혼 후 성씨 SURNAME AFTER MARRIAGE` — `한국에서는 결혼해도 성씨가 바뀌지 않습니다` / `In Korea a person's surname does not change at marriage.`
  - `08 '님' 붙이기 HONORIFIC 님` — `자리 카드에는 이름 뒤에 '님'을 — 김지연 님` / `On place cards, add 님 after the full name — 김지연 님.`
- 메모 두 줄
  - `국립국어원 『국어의 로마자 표기법』 기준 — 사람마다 쓰는 표기가 다를 수 있어 여권 표기를 먼저 확인하세요.`
  - `Based on the National Institute of Korean Language Romanization rules — spellings vary, so check the passport first.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Name Spelling Guide` / `SURNAME FIRST · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #50 — `pin-50-korean-wedding-symbols-meanings-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Symbols & Meanings`
- 한글 `전통 혼례 상징 한영 가이드 — 뜻으로 읽는 예식 정물`
- 캡션 `TRADITIONAL SYMBOLS · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `전통 혼례 상징 8가지 · WHAT THEY MEAN`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 기러기 WILD GOOSE` — `한 번 짝하면 평생 함께하는 새` / `Geese pair for life — a wish for lasting trust.`
  - `02 원앙 MANDARIN DUCK` — `부부의 금슬과 화목을 비는 새` / `Mandarin ducks stand for harmony and a long life together.`
  - `03 청실홍실 BLUE & RED THREAD` — `음과 양, 두 사람의 조화를 잇는 실` / `Blue and red threads stand for the harmony of yin and yang.`
  - `04 표주박 GOURD CUP` — `한 박을 둘로 나눠 하나가 된다는 뜻` / `Two halves of one gourd — two people become one.`
  - `05 대추·밤 JUJUBE & CHESTNUT` — `장수와 자손이 많기를 비는 열매` / `Jujubes and chestnuts wish for long life and many children.`
  - `06 소나무·대나무 PINE & BAMBOO` — `사계절 푸른 절개와 변치 않는 마음` / `Evergreen pine and bamboo stand for unchanging integrity.`
  - `07 닭 COUPLE CHICKENS` — `다산과 새 가정의 번영을 비는 상징` / `Chickens stand for many children and a thriving home.`
  - `08 쌀 RICE` — `재물과 넉넉한 살림을 비는 상징` / `A bowl of rice stands for wealth and a plentiful home.`
- 메모 두 줄
  - `지역·집안에 따라 상징과 차림이 다릅니다 — 예로부터 전해 온 대표적인 상징입니다.`
  - `Traditional wedding tables differ by region and family — these are the classic symbols of the Korean wedding table.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Symbols & Meanings` / `TRADITIONAL SYMBOLS · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#48과 겹치지 않게 한 것

2026-12-30 `git pull origin main` 뒤 `promo/etsy/`의 기존 핀 #1~#48(파일명 35장 + 초기 `pinterest-*.png` 7장)과 메타 문서 20종의 헤드라인·패널 제목을 전수 대조했다. #1~#48은 폐백(PAEBAEK · PYEBAEK), 환갑·칠순·팔순, 백일·돌잔치·돌잡이, 설날 세배, 감사장, 3세대 번들, 상견례, 식순지·좌석·청첩장·RSVP·메뉴·방명록·복식·용어·보자기·함·예단·혼주 인사말·사회자 멘트·화촉·반지·가족사진·당일 시간표·예식장 질문·시댁·처가 호칭까지 다뤘고, **청첩장·자리 카드에 한국 이름을 어떻게 적는지(성씨 철자·영문 어순·여권 표기·'님')**와 **전통 혼례 상징(대례상 정물)을 뜻으로 풀이한 핀**은 0건이었다.

- **확정 #49 청첩장·자리 카드 이름 표기 가이드 (Korean Name Spelling Guide)** — #1~#48에 `이름 표기`·`성씨 철자`·`로마자 표기법`·`영문 어순`·`여권 영문 이름`·`님`을 다룬 핀이 0건이다. #36은 혼례 **용어 8개**(혼주·상견례·예단·함·폐백 PAEBAEK · PYEBAEK·피로연·예물·혼인서약)의 뜻풀이로, 각 용어에 로마자를 병기했을 뿐 **사람 이름의 철자·순서·대문자 규칙은 없다**. #48은 시댁·처가를 **부르는 말**(아버님·어머니·아주버님 등) 가이드로, 영문 철자·영문 어순과 무관하다. #29는 이름 샘플이 얹힌 **좌석 배치표·에스코트 카드 레이아웃 견본**이지 이름 표기 규칙 안내가 아니다. #39는 초대 문구·RSVP, #25는 혼인서약서 카드로 무관하다.
- **확정 #50 전통 혼례 상징 뜻풀이 (Korean Wedding Symbols & Meanings)** — #37은 **전통 혼례 네 가지 예의 절차**(01 전안례 · 02 교배례 · 03 합근례 · 04 폐백 PAEBAEK · PYEBAEK)를 순서대로 설명한 핀이고, #50은 **절차가 아니라 물건·상징 8가지의 뜻**을 풀이한다(기러기·원앙·청실홍실·표주박·대추·밤·소나무·대나무·닭·쌀). #37의 서술 중 기러기(전안례)와 표주박(합근례)의 한 구절과만 인접하고, #50은 **원앙·청실홍실·대추·밤·소나무·대나무·닭·쌀 6가지를 새로** 엮었다. #43(화촉 점화)·#22(폐백 PAEBAEK · PYEBAEK 포켓 가이드)·#36(용어 8개)·#17(돌잔치 돌상)·#10(돌잡이 상징)과는 소재·각도가 다르다 — #50에는 화촉·폐백(PAEBAEK · PYEBAEK)을 싣지 않았다.
- 검토 후 제외한 후보: ① 결혼식 예산 항목 체크리스트 — 숫자 금지 원칙과 충돌(#47·#48 회차 제외 전례 유지). ② 스드메 체크리스트 — 영어권 검색 접근성 낮음(#47·#48 회차 제외 전례). ③ 결혼식 역할 분담(혼주·주례·사회자·들러리·화동·수모·축가·헬퍼) — #36의 `혼주` 용어·#42 사회자 멘트·#35 혼주 인사말과 겹쳐 보류. ④ 화촉 점화 — #43이 이미 단독 핀. ⑤ 답례품태그·감사 카드·드레스코드·축가 — 이전 회차 제외 전례. ⑥ 혼인신고·법률 안내 — 개정 위험·상품 연결 약함. ⑦ 신랑·신부 스냅 포즈 — #45와 인접. ⑧ 추석 차례 안내 — 계절 보류(#47·#48 회차 보류 유지). ⑨ 촌수(친척 촌수 계산) — #48 호칭 가이드 직후라 인접하고 수요가 좁음. ⑩ 결혼식 입장곡·플레이리스트 — 종이 상품 연결 약함. ⑪ 회혼례 — 수요 좁음(#45·#46 회차 제외 전례).

| 기존 핀 | 기존 | #49·#50이 다르게 간 지점 |
|---|---|---|
| #48 시댁·처가 호칭 | 결혼 후 새 가족을 **부르는 말**(아버님·어머님·아주버님·처형 등) | **#49**는 부르는 말이 아니라 **이름 자체를 영문으로 적는 규칙**(성 먼저·붙임표·성씨 철자·여권 표기·대문자·영문 어순·결혼 후 성씨 유지·'님'). **#50**은 호칭과 무관 |
| #36 한영 전통 혼례 용어집 | 혼주·상견례·예단·함·폐백(PAEBAEK · PYEBAEK)·피로연·예물·혼인서약 뜻풀이 | **#49**는 용어 뜻풀이 없음 — 사람 이름 표기 규칙. **#50**은 어휘가 아니라 **상징 8가지의 뜻** |
| #37 전통 혼례 네 가지 예 | 전안례·교배례·합근례·폐백(PAEBAEK · PYEBAEK) **절차 순서** | **#50**은 절차가 아니라 **물건·상징의 뜻** — 원앙·청실홍실·대추·밤·소나무·대나무·닭·쌀 6가지를 새로. **#49**는 의식·절차 없음 |
| #43 화촉 점화 | 화촉 점화 순서·멘트 | **#50**은 화촉을 싣지 않음(겹침 0). **#49**는 무관 |
| #22 폐백(PAEBAEK · PYEBAEK) 포켓 가이드 | 폐백 절 순서·부모님 덕담 | **#50**은 폐백(PAEBAEK · PYEBAEK)을 싣지 않음 — 대례상 상징 뜻풀이 |
| #17 돌잔치·돌잡이 상 / #10 돌잡이 상징 | 돌상 음식·돌잡이 물건의 의미 | **#50**은 돌잔치가 아니라 **전통 혼례 상징** — 소재 완전 분리 |
| #29 좌석 배치표·에스코트 카드 | 이름 샘플을 얹은 배치표·카드 레이아웃 | **#49**는 레이아웃이 아니라 **이름 표기 규칙** — 표·카드 디자인 없음 |
| #39 청첩장 문구·RSVP | 초대 문구·회신 카드 | **#49**는 문구·RSVP가 아니라 **이름 철자·어순 규칙** |
| (기존 없음) 이름 표기 규칙 / 전통 혼례 상징 뜻풀이 | — | **새 테마 2종**: `korean name spelling`·`성씨 영문 표기`·`여권 이름`과 `korean wedding symbols`·`전통 혼례 상징`이 처음으로 헤드라인에 등장 |

---

## 1. 핀 #49 — Korean Wedding Name Spelling Guide (청첩장·자리 카드 이름 표기 가이드)

**이미지**: `promo/etsy/pin-49-korean-wedding-name-spelling-guide.png`

**제목 (77자 / 100자 이내)**
```
Korean Name Spelling Guide, Bilingual Korean English Wedding Name Order Chart
```

**설명 — 영문 (497자 / 500자 이내)**
```
Writing a Korean name on an invitation or place card? A bilingual guide lays out eight rules: surname first (Kim Ji-yeon), two-syllable given names written Jiyeon or Ji-yeon, long-used surname spellings like Kim, Lee and Park, passport spelling, capital letters, English name order (Ji-yeon Kim), surnames that stay the same after marriage, and the honorific 님 on place cards. Send your list; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글**
```
청첩장·자리 카드에 한국 이름을 어떻게 쓸지 정리한 한영 가이드입니다. 성을 먼저 쓰기(Kim Ji-yeon), 두 음절 이름(Jiyeon 또는 Ji-yeon), 관용 성씨 표기(Kim·Lee·Park), 여권 영문 철자 그대로, 대문자 표기, 영문 어순(Ji-yeon Kim), 결혼 후에도 그대로인 성씨, 자리 카드의 '님'까지 8가지. 이름 명단을 보내 주시면 한글·영문 그대로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #48이 7/2에 간 보드. 7/7 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-07-07 (수)** — #48(7/2 금)과 5일 간격. 여름 신혼·가을 웨딩 시즌(9~10월) 청첩장·자리 카드 제작 시즌. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding` | 14 | 8 | `place cards` | 11 |
| 2 | `korean names` | 12 | 9 | `invitation wording` | 18 |
| 3 | `korean surname` | 14 | 10 | `korean american` | 15 |
| 4 | `name spelling` | 13 | 11 | `international couple` | 20 |
| 5 | `korean english` | 14 | 12 | `wedding printable` | 17 |
| 6 | `bilingual wedding` | 17 | 13 | `no canva` | 8 |
| 7 | `wedding stationery` | 18 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 136자)**
```
#koreanwedding #koreanname #koreanenglish #bilingualwedding #weddingstationery #koreanamerican #placecards #청첩장 #이름표기 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(497자)에 해시태그(136자)를 그대로 붙이면 633자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(429자) 아래 짧은 해시태그 세트(64자)를 붙이면 493자로 500자 안에 든다 — `#koreanwedding #koreanname #bilingualwedding #koreanenglish #청첩장`

**대체텍스트 (ALT)**
```
Korean wedding name spelling guide pin: watercolor still life on warm hanji — blank cream place cards with thin gold borders standing in small brass card holders, an open blank cream folded card, a glass inkwell with a gold fountain pen, a white porcelain vase of white camellias and pine sprigs, and a rolled blank cream paper tied with a crimson silk ribbon on a light wooden table — under a cream guide panel titled 이름 표기 8가지 · WRITING KOREAN NAMES with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 성 먼저 SURNAME FIRST — 성(姓)을 먼저, 이름은 뒤에 — 김지연 → Kim Ji-yeon / Write the surname first, then the given name — Kim Ji-yeon.; 02 이름 붙임표 GIVEN NAME — 두 음절 이름은 붙여 쓰거나 붙임표(-)로 — Jiyeon, Ji-yeon / A two-syllable given name is written Jiyeon or Ji-yeon.; 03 관용 성씨 CONVENTIONAL SURNAMES — 오래 써 온 성씨 표기를 그대로 — 김 Kim · 이 Lee · 박 Park / Long-used spellings like Kim, Lee and Park are accepted.; 04 여권 표기 PASSPORT SPELLING — 여권에 적힌 영문 철자를 그대로 씁니다 / Use exactly the spelling on each person's passport.; 05 대문자 CAPITAL LETTERS — 성과 이름의 첫 글자는 대문자로 — Kim Ji-yeon / Capitalize the surname and the first letter of the given name.; 06 영문 어순 ENGLISH ORDER — 영어권 하객에게는 이름을 먼저 — Ji-yeon Kim / For English readers the given name may come first; keep one order.; 07 결혼 후 성씨 SURNAME AFTER MARRIAGE — 한국에서는 결혼해도 성씨가 바뀌지 않습니다 / In Korea a person's surname does not change at marriage.; 08 '님' 붙이기 HONORIFIC 님 — 자리 카드에는 이름 뒤에 '님'을 — 김지연 님 / On place cards, add 님 after the full name — 김지연 님. — a note 국립국어원 『국어의 로마자 표기법』 기준 — 사람마다 쓰는 표기가 다를 수 있어 여권 표기를 먼저 확인하세요. / Based on the National Institute of Korean Language Romanization rules — spellings vary, so check the passport first., headline Korean Wedding Name Spelling Guide, 청첩장·자리 카드에 이름 쓰는 법 — 한영 이름 표기 가이드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- 한영 결혼식 청첩장·자리 카드·에스코트 카드를 만들 때 가장 많이 막히는 지점("한국 이름을 영문으로 어떻게 적지?")을 한 장으로 잡는 실용 규칙 카드.
- #48과 같은 8칸 구성을 쓰되, 내용을 **번호 01~08의 규칙 순서대로 읽히게** 했다: 성 먼저 → 이름 붙임표 → 관용 성씨 → 여권 표기 → 대문자 → 영문 어순 → 결혼 후 성씨 → '님'.
- 상단 정물의 **빈 자리 카드·잉크병·만년필·두루마리**가 '이름을 적는 종이'를 시각적으로 바로 보여준다. 모든 항목은 **한글 설명 한 줄 + 영문 설명 한 줄**로 통일했고, 예시는 국립국어원 기준의 실제 표기만 썼다.
- 8칸은 **행 우선(왼쪽→오른쪽) 번호순**으로 채워 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 청첩장·자리 카드·좌석표를 한영으로 만드는 국제커플·한인 2세·웨딩 플래너에게 통하는 실무 카드. **7/7(수)** 발행을 권한다(#48 7/2와 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(이름 표기 가이드 1종·한글/영문 병기·8규칙·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(이름 표기 재확인)**: ① **국어의 로마자 표기법**(문화체육관광부 고시 제2014-0042호, 현행 [시행 2024. 5. 23.] 문화체육관광부고시 제2024-27호, law.go.kr): 제3장 제3항 "고유 명사는 첫 글자를 대문자로 적는다", 제4항 "인명은 성과 이름의 순서로 띄어 쓴다. 이름은 붙여 쓰는 것을 원칙으로 하되 음절 사이에 붙임표(-)를 쓰는 것을 허용한다. (2) 성의 표기는 따로 정한다", 제7항 "인명, 회사명, 단체명 등은 그동안 써 온 표기를 쓸 수 있다". ② 국립국어원 온라인가나다 답변(2026-08-04): '김민혁' → `Kim Minhyeok` 또는 `Gim Minhyeok`(성은 관습 표기 `Kim` 허용), 이름은 제4항에 따라 `Min-hyeok`도 허용, 제7항에 따라 다른 표기도 가능하며 "여권 등에 다른 표기가 등록되어 있다면 그 표기를 그대로 쓰시는 것이 일반적"이라고 안내. ③ 국립국어원 답변(2026-02-19): '정이영' → `Jeong Iyeong` 또는 `Jeong I-yeong`, `Iyeong`의 y는 소문자; 규정상 '강'은 `Gang`이나 관습 다른 표기도 인정. ④ 국립국어원 답변(2020-01-16): '박'은 규정상 `Bak`이나 제7항에 따라 그동안 써 온 `Park`를 계속 쓸 수 있음; (2025-01-08): '최'는 규정상 `Choe`이나 그동안 써 온 `Choi` 등 사용 가능. → 핀의 03번 예시 `김 Kim · 이 Lee · 박 Park`는 이 제7항·관습 표기 근거에 따른 것이다. ⑤ **결혼 후 성씨**: 한국은 혼인신고를 해도 부부가 각자 성과 본을 유지한다(가족관계등록부도 각자 유지, 민법 제781조는 자녀의 성·본 규정). 2026-12 일반 안내(웨딩 연구소 결혼 후 체크리스트, 메리로그 혼인신고 가이드)에서 교차 확인 — 핀 07번은 이 내용만 적었다. ⑥ `'님'`은 자리 카드 등에서 이름 뒤에 붙이는 높임 표현으로, 법령·규정이 아니라 실무 팁으로만 적었다. ⑦ 영문 표기는 'Romanization'만 사용(영국식 `Romanisation` 0건).
- 로마자 표기는 한글 이름을 그대로 예시로 썼고, 별도 로마자 병기는 하지 않았다.
- `축의`·`축의금`·폐백(PAEBAEK · PYEBAEK)·함·예단·`dol` 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #50 — Korean Wedding Symbols & Meanings (전통 혼례 상징 8가지 뜻풀이)

**이미지**: `promo/etsy/pin-50-korean-wedding-symbols-meanings-guide.png`

**제목 (87자 / 100자 이내)**
```
Korean Wedding Symbols and Meanings, Bilingual Korean English Traditional Wedding Guide
```

**설명 — 영문 (475자 / 500자 이내)**
```
What do the objects on a Korean wedding table mean? This bilingual guide explains eight traditional symbols: the wild goose (fidelity), mandarin ducks (harmony), blue and red thread (yin and yang), the gourd cup (two become one), jujubes and chestnuts (long life and many children), pine and bamboo (integrity), chickens (children), and rice (wealth). Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글**
```
한국 전통 혼례상에 놓인 물건들의 뜻을 한영으로 풀어 쓴 가이드입니다. 기러기(부부의 신의), 원앙(화목), 청실홍실(음양 조화), 표주박(둘이 하나로), 대추·밤(장수와 자손), 소나무·대나무(절개), 닭(다산), 쌀(재물과 풍요)까지 8가지 상징. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #49가 7/7에 간 보드. 7/12 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-07-12 (월)** — #49(7/7 수)와 5일 간격. 여름 신혼·가을 웨딩 시즌 준비 및 추석·설 가족 모임 대비. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding` | 14 | 8 | `bilingual wedding` | 17 |
| 2 | `wedding symbols` | 15 | 9 | `wedding guide` | 13 |
| 3 | `korean symbols` | 14 | 10 | `korean american` | 15 |
| 4 | `korean traditions` | 17 | 11 | `international couple` | 20 |
| 5 | `korean culture` | 14 | 12 | `wedding printable` | 17 |
| 6 | `traditional wedding` | 19 | 13 | `no canva` | 8 |
| 7 | `korean english` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 161자)**
```
#koreanwedding #koreantraditions #koreanweddingsymbols #koreanculture #koreanenglish #bilingualwedding #koreanamerican #weddingguide #전통혼례 #혼례 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(475자)에 해시태그(161자)를 그대로 붙이면 636자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(407자) 아래 짧은 해시태그 세트(75자)를 붙이면 482자로 500자 안에 든다 — `#koreanwedding #koreantraditions #koreanweddingsymbols #koreanenglish #전통혼례`

**대체텍스트 (ALT)**
```
Korean wedding symbols and meanings pin: watercolor still life on warm hanji — a carved wooden wild goose with a ribbon, a pair of wooden mandarin ducks tied together with red and blue silk thread, two halves of a dried gourd cup, a white porcelain dish of red jujubes and chestnuts, a white porcelain vase of pine and bamboo branches, a small brass bowl of white rice, and two tiny white ceramic chicken figurines on a light wooden table — under a cream guide panel titled 전통 혼례 상징 8가지 · WHAT THEY MEAN with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 기러기 WILD GOOSE — 한 번 짝하면 평생 함께하는 새 / Geese pair for life — a wish for lasting trust.; 02 원앙 MANDARIN DUCK — 부부의 금슬과 화목을 비는 새 / Mandarin ducks stand for harmony and a long life together.; 03 청실홍실 BLUE & RED THREAD — 음과 양, 두 사람의 조화를 잇는 실 / Blue and red threads stand for the harmony of yin and yang.; 04 표주박 GOURD CUP — 한 박을 둘로 나눠 하나가 된다는 뜻 / Two halves of one gourd — two people become one.; 05 대추·밤 JUJUBE & CHESTNUT — 장수와 자손이 많기를 비는 열매 / Jujubes and chestnuts wish for long life and many children.; 06 소나무·대나무 PINE & BAMBOO — 사계절 푸른 절개와 변치 않는 마음 / Evergreen pine and bamboo stand for unchanging integrity.; 07 닭 COUPLE CHICKENS — 다산과 새 가정의 번영을 비는 상징 / Chickens stand for many children and a thriving home.; 08 쌀 RICE — 재물과 넉넉한 살림을 비는 상징 / A bowl of rice stands for wealth and a plentiful home. — a note 지역·집안에 따라 상징과 차림이 다릅니다 — 예로부터 전해 온 대표적인 상징입니다. / Traditional wedding tables differ by region and family — these are the classic symbols of the Korean wedding table., headline Korean Wedding Symbols & Meanings, 전통 혼례 상징 한영 가이드 — 뜻으로 읽는 예식 정물, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- 전통 혼례상(대례상)에 놓인 물건을 '이름'이 아니라 **'뜻'으로 읽게 해 주는 문화 가이드 카드**. #10(돌잡이 상징 도해)처럼 '물건 → 의미'를 번호로 훑을 수 있게 했다.
- 절차 설명(#37)이 아니라 상징 사전이므로, 기러기·원앙·청실홍실·표주박·대추·밤·소나무·대나무·닭·쌀 8가지만 담백하게 담고, 화촉·폐백(PAEBAEK · PYEBAEK)처럼 다른 핀(#43·#22·#37)과 겹치는 요소는 뺐다.
- 상단 정물에 패널의 상징을 실제 사물로 그대로 배치해(나무 기러기·청홍실로 묶은 원앙·표주박 반쪽·대추와 밤 접시·소나무와 대나무 화병·쌀그릇·도자기 닭) 이미지와 설명을 1:1로 맞췄다. 지역·집안마다 다르다는 점을 메모로 반드시 남겼다.
- 8칸은 **행 우선(왼쪽→오른쪽) 번호순**으로 채워 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 가을 웨딩 시즌과 추석·설 가족 모임 앞에 "한국 결혼식 전통"을 검색하는 국제커플·한인 2세·교사·웨딩 플래너에게 통하는 문화 카드. **7/12(월)** 발행을 권한다(#49 7/7과 5일 간격). 가을 웨딩 시즌(9~10월)과 추석·설 전에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(전통 혼례 상징 가이드 1종·한글/영문 병기·8상징·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(상징 재확인)**: ① **대례상(교배상·초례상) 차림**: 디지털충주문화대전 `전통혼례` — "쌀은 부를, 대추는 수를, 밤은 복을, 닭은 자손을, 소나무와 대나무는 절개를, 청홍실은 금슬을 상징"(촛대 2개·용떡·암탉·소나무/대나무 화병·밤·쌀·대추 진설). ② 우리역사넷 `목기러기가 올라가는 초례상` — 기러기는 한 배우자만 맞이하므로 "한평생 해로(偕老)", 소나무·대나무는 굳은 절개, 대추와 밤은 장수와 다남(多男)의 상징. ③ 부산역사문화대전 `초례상` — 촛대·소나무/대나무 화병·청실홍실·밥·대추·쌀·암탉과 수탉을 올려 절개·장수·건강·다산·부부 금슬을 기원. ④ 한국민족문화대백과사전 `혼례` — 합근지례의 표주박 두 개를 청실·홍실로 묶고, 술을 교환해 하나가 된다는 의식. ⑤ 한국민속대백과사전 `대례상` — 소나무·대나무는 건강·장수·지조·굳은 절개, 닭 두 마리는 청색·홍색 보자기에 싸서 대례상 양 끝에 놓음. ⑥ 코리아나 `전통혼례, 원형과 현대판` — 대추=장수, 밤=복과 건강, 닭=다산, 소나무·대나무=절개; 표주박 잔은 교환한 뒤 온전히 맞춰 놓으며 "둘이 합쳐짐으로써 비로소 온전한 하나가 된다"는 의미. ⑦ **원앙**: 나무 원앙 한 쌍(원앙세트)은 부부 금슬·백년해로의 상징으로 결혼식에 쓰이며 두 오리를 청색·홍색 천으로 감싼다(bestofkorea `Korean Weddings` 2023-01-18, brides `10 Korean Wedding Traditions` 2020-11-12: 오리 장식은 fidelity·peace·plentiful offspring). ⑧ 핀의 8가지(기러기·원앙·청실홍실·표주박·대추·밤·소나무·대나무·닭·쌀)는 위 자료에서 의미가 일관되게 확인되는 것만 골랐고, 지역·집안에 따라 차림과 상징이 다르다는 점을 하단 메모에 명시했다. ⑨ 화촉(촛불)은 #43(화촉 점화 가이드)과, 폐백(PAEBAEK · PYEBAEK)은 #22·#16·#37과 겹쳐 싣지 않았다. ⑩ '쌀 = 재물·풍요'는 ①의 "쌀은 부를"에 근거한다.
- 로마자 표기는 한글 제목(기러기·원앙 등)을 그대로 썼고, 별도 로마자 병기는 하지 않았다.
- `축의`·`축의금`·폐백(PAEBAEK · PYEBAEK)·함·예단·`dol` 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#50)

| 날짜 | 핀 | 링크 | 이유 |
|---|---|---|---|
| **1/16(토)** | #19 설날 세배 예절·세뱃돈/감사 봉투 | 샵 홈 | 설날 2/7 전 3주 — 기존 계획 |
| **1/21(목)** | #20 백일 100일 체크리스트·테이블 카드 | 샵 홈 | 겨울 백일 시즌 — 기존 계획 |
| 1/27(수) | #15 설날 부모님 감사장 | 샵 홈 | 설날 2/7 전 11일 — 기존 계획 |
| 2/2(화) | #16 봄 웨딩 폐백(PAEBAEK · PYEBAEK) 가이드 | 샵 홈 | 기존 계획 |
| 2/7(일) | #17 돌잔치·돌잡이 한영 테이블 가이드 | 샵 홈 | 기존 계획 |
| 2/12(금) | #18 환갑·칠순 한영 감사장 | 샵 홈 | 기존 계획 |
| 2/17(수) | #21 환갑·칠순 생신상·가족 토스트 가이드 | 샵 홈 | #18과 5일 간격 — 기존 계획 |
| 2/22(월) | #22 폐백(PAEBAEK · PYEBAEK) 포켓 가이드 | 샵 홈 | #21과 5일 간격 — 기존 계획 |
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
| 5/28(금) | #41 함·예단 한영 체크리스트 (방향·품목·시기) | 샵 홈 | #40과 5일 간격. 봄 웨딩 마무리·가을 웨딩 예물 준비 |
| 6/2(수) | #42 결혼식 사회자 한영 진행 멘트 카드 (MC Cue Cards) | 샵 홈 | #41과 5일 간격. 봄 웨딩 마무리·가을 웨딩 식순·사회자 준비 |
| 6/7(월) | #43 화촉 점화 한영 가이드 (Hwachok Candle Lighting) | 샵 홈 | #42와 5일 간격. 봄 웨딩 마무리·가을 웨딩 예식 첫 순서 준비 |
| 6/12(토) | #44 결혼반지·예물 교환 한영 가이드 (Ring Exchange) | 샵 홈 | #43과 5일 간격. 봄 웨딩 마무리·가을 웨딩 예식 중간 순서 준비 |
| 6/17(목) | #45 결혼식 가족사진 촬영 순서 한영 체크리스트 (Family Photo Shot List) | 샵 홈 | #44와 5일 간격. 봄 웨딩 마무리·가을 웨딩 예식 후 사진 준비 |
| 6/22(화) | #46 결혼식 당일 시간표 한영 가이드 (Wedding Day Timeline) | 샵 홈 | #45와 5일 간격. 봄 웨딩 마무리·가을 웨딩 당일 일정 준비 |
| 6/27(일) | #47 예식장 투어·계약 전 질문 한영 체크리스트 (Venue Questions Checklist) | 샵 홈 | #46과 5일 간격. 봄 웨딩 마무리·가을 웨딩 예식장 상담·계약 준비 |
| 7/2(금) | #48 시댁·처가 호칭 한영 가이드 (In-Law Titles Guide) | 샵 홈 | #47과 5일 간격. 여름 신혼·가을 웨딩 준비 및 가족 모임 대비 |
| **7/7(수)** | **#49 청첩장·자리 카드 이름 표기 가이드 (Name Spelling Guide)** | 샵 홈 | #48과 5일 간격. 여름 신혼·가을 웨딩 청첩장·자리 카드 제작 시즌 |
| **7/12(월)** | **#50 전통 혼례 상징 8가지 뜻풀이 (Symbols & Meanings)** | 샵 홈 | #49와 5일 간격. 가을 웨딩 준비·추석·설 가족 모임 대비 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38·#39·#40·#41·#42·#43·#44·#45·#46·#47·#48·#49·#50은 가을 웨딩 시즌(9~10월)에, #32는 가을(9~10월)에 재저장 1회. #48·#50은 추석·설 전 가족 모임 시즌에 한 번 더.

---

## 4. 커뮤니티 홍보글 초안 2종 (Facebook 1 · Reddit 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Facebook 국제커플·한인 가족 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-49-korean-wedding-name-spelling-guide.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 7/7 #49 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
When you make bilingual Korean-English wedding invitations, the hardest part is often not the wording but the names.

Korean names go surname first, so 김지연 becomes Kim Ji-yeon. A two-syllable given name can be written together (Jiyeon) or with a hyphen (Ji-yeon). Long-used surname spellings like Kim, Lee and Park are accepted even though the official romanization system would spell them Gim, I and Bak, and the safest rule of all is simply to copy the spelling on each person's passport. And in Korea, a person's surname doesn't change after marriage.

For those who've made bilingual invitations or place cards: did you keep the Korean order (Kim Ji-yeon), switch to given-name-first for English readers (Ji-yeon Kim), or put both on the card?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — bilingual name guides like this are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 이름 표기 규칙은 국립국어원 로마자 표기법·여권 표기 관행으로 확인한 내용만 썼다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 표현 없음. 구체 금액·할인율은 본문에 넣지 않았다.
- Reddit 글과 3~5일 간격으로 올린다.

### 글 2 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican` · `r/korea` · `r/Korean-American`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 7/12 #50 발행과 같은 주.

**제목**
```
What do the objects on a traditional Korean wedding table actually mean?
```
**본문**
```
I've been reading about traditional Korean wedding tables and wanted to check my understanding with people who've been to or had a Korean wedding.

From what I've read: a wooden goose or a pair of mandarin ducks stands for pairing for life; blue and red thread stands for yin and yang in harmony; two halves of one gourd are used as cups because they become one whole again; jujubes and chestnuts are tossed toward the bride as a wish for long life and many children; pine and bamboo stand for unchanging integrity; and a pair of chickens and a bowl of rice stand for children and prosperity. It seems the details differ by region and family.

For those who included a traditional element in your wedding, or attended one: which of these did you actually see, and did your family explain the meanings the same way?
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 벤더 자기홍보 규칙이 따로 있으니 **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고**, 메인에는 질문 중심으로 올린다. `r/AsianAmerican`에 올릴 경우 제목을 `What do the symbols on a Korean wedding table mean?`로 바꿔 같은 본문을 쓴다. `r/korea`에 올릴 경우 제목을 `For those who've attended Korean weddings: what do the table symbols mean?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — bilingual symbol guides like this are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "I've been reading", "For those who included a traditional element" 같은 일반적 서술만 사용하고, 실제 손님 사례를 만들지 않았다.

---

## 5. 검수 기록 (2026-12-30)

### 이미지 문구 최종 확정 — 문서 ↔ 이미지 100% 일치 검수표

| 항목 | 핀 #49 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Wedding` / `Name Spelling Guide` | 같음 (§0·§1) | ✅ |
| 한글 줄 | `청첩장·자리 카드에 이름 쓰는 법 — 한영 이름 표기 가이드` | 같음 | ✅ |
| 캡션 | `SURNAME FIRST · KOREAN + ENGLISH · PRINTABLE` | 같음 | ✅ |
| 패널 제목 | `이름 표기 8가지 · WRITING KOREAN NAMES` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§1·§2) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `성 먼저 SURNAME FIRST` / `성(姓)을 먼저, 이름은 뒤에 — 김지연 → Kim Ji-yeon` / `Write the surname first, then the given name — Kim Ji-yeon.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `이름 붙임표 GIVEN NAME` / `두 음절 이름은 붙여 쓰거나 붙임표(-)로 — Jiyeon, Ji-yeon` / `A two-syllable given name is written Jiyeon or Ji-yeon.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `관용 성씨 CONVENTIONAL SURNAMES` / `오래 써 온 성씨 표기를 그대로 — 김 Kim · 이 Lee · 박 Park` / `Long-used spellings like Kim, Lee and Park are accepted.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `여권 표기 PASSPORT SPELLING` / `여권에 적힌 영문 철자를 그대로 씁니다` / `Use exactly the spelling on each person's passport.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `대문자 CAPITAL LETTERS` / `성과 이름의 첫 글자는 대문자로 — Kim Ji-yeon` / `Capitalize the surname and the first letter of the given name.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `영문 어순 ENGLISH ORDER` / `영어권 하객에게는 이름을 먼저 — Ji-yeon Kim` / `For English readers the given name may come first; keep one order.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `결혼 후 성씨 SURNAME AFTER MARRIAGE` / `한국에서는 결혼해도 성씨가 바뀌지 않습니다` / `In Korea a person's surname does not change at marriage.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `'님' 붙이기 HONORIFIC 님` / `자리 카드에는 이름 뒤에 '님'을 — 김지연 님` / `On place cards, add 님 after the full name — 김지연 님.` | 같음 | ✅ |
| 메모 | `국립국어원 『국어의 로마자 표기법』 기준 — 사람마다 쓰는 표기가 다를 수 있어 여권 표기를 먼저 확인하세요.` / `Based on the National Institute of Korean Language Romanization rules — spellings vary, so check the passport first.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Wedding Name Spelling Guide` / `SURNAME FIRST · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

| 항목 | 핀 #50 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Wedding` / `Symbols & Meanings` | 같음 (§0·§2) | ✅ |
| 한글 줄 | `전통 혼례 상징 한영 가이드 — 뜻으로 읽는 예식 정물` | 같음 | ✅ |
| 캡션 | `TRADITIONAL SYMBOLS · KOREAN + ENGLISH · PRINTABLE` | 같음 | ✅ |
| 패널 제목 | `전통 혼례 상징 8가지 · WHAT THEY MEAN` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§1·§2) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `기러기 WILD GOOSE` / `한 번 짝하면 평생 함께하는 새` / `Geese pair for life — a wish for lasting trust.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `원앙 MANDARIN DUCK` / `부부의 금슬과 화목을 비는 새` / `Mandarin ducks stand for harmony and a long life together.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `청실홍실 BLUE & RED THREAD` / `음과 양, 두 사람의 조화를 잇는 실` / `Blue and red threads stand for the harmony of yin and yang.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `표주박 GOURD CUP` / `한 박을 둘로 나눠 하나가 된다는 뜻` / `Two halves of one gourd — two people become one.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `대추·밤 JUJUBE & CHESTNUT` / `장수와 자손이 많기를 비는 열매` / `Jujubes and chestnuts wish for long life and many children.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `소나무·대나무 PINE & BAMBOO` / `사계절 푸른 절개와 변치 않는 마음` / `Evergreen pine and bamboo stand for unchanging integrity.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `닭 COUPLE CHICKENS` / `다산과 새 가정의 번영을 비는 상징` / `Chickens stand for many children and a thriving home.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `쌀 RICE` / `재물과 넉넉한 살림을 비는 상징` / `A bowl of rice stands for wealth and a plentiful home.` | 같음 | ✅ |
| 메모 | `지역·집안에 따라 상징과 차림이 다릅니다 — 예로부터 전해 온 대표적인 상징입니다.` / `Traditional wedding tables differ by region and family — these are the classic symbols of the Korean wedding table.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Wedding Symbols & Meanings` / `TRADITIONAL SYMBOLS · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

### 배치(행 우선 vs 열 우선) 검증 — 직전 #48 피드백 반영
- 두 스크립트 모두 `for i, cue in enumerate(cues): col, row = i % 2, i // 2` — 좌표는 `cols_x=[98, 512]`, `rows_y=[380, 452, 524, 596]`.
- 이는 **행 우선(왼쪽→오른쪽)** 채움이다: i=0→(왼쪽,1행)=01, i=1→(오른쪽,1행)=02, i=2→(왼쪽,2행)=03, i=3→(오른쪽,2행)=04, i=4→(왼쪽,3행)=05, i=5→(오른쪽,3행)=06, i=6→(왼쪽,4행)=07, i=7→(오른쪽,4행)=08.
- 즉 **위에서 읽으면 01·02 → 03·04 → 05·06 → 07·08** 순이고, **왼쪽 열만 세로로 읽으면 01·03·05·07**, **오른쪽 열만 세로로 읽으면 02·04·06·08**이다. 이 문서의 §0·§1·§2·§5 표·ALT 문구는 모두 이 **행 우선** 좌표를 그대로 적었다(열 우선 서술 0건).
- 직전 #48 문서에서 "왼쪽 열 시댁 01~04, 오른쪽 열 처가 05~08"로 적었던 서술과 달리 실제 #48 이미지는 행 우선(01|02 / 03|04 …)이었던 차이를 바로잡아, 이번 #49·#50은 스크립트 좌표·이미지 픽셀·문서 서술·ALT를 100% 일치시켰다. `read_file`로 두 PNG 원본을 열어 1행 왼쪽 01 / 1행 오른쪽 02, 2행 왼쪽 03 / 2행 오른쪽 04, 3행 왼쪽 05 / 3행 오른쪽 06, 4행 왼쪽 07 / 4행 오른쪽 08 배치를 눈으로 재확인했다.

### 육안 검수
- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림·오탈자 0건.** 패널 크롭(`_panelcrop49.png`·`_panelcrop50.png`), 경계 크롭(`_boundary49.png`·`_boundary50.png`), 하단 띠 크롭(`_bottom49.png`·`_bottom50.png`), 236×354 썸네일(`_thumb49.png`·`_thumb50.png`)로 재확인했다.
- **단어 중복 검수**: 헤드라인·한글 줄·캡션·패널 제목·메모·하단에서 같은 단어를 이어 쓰지 않았다. #49는 헤드라인의 `Name Spelling Guide`를 캡션에서 `SURNAME FIRST`로 바꿔 피했고, 패널 제목의 `이름 표기 8가지`와 항목 02의 제목이 겹치던 것을 `이름 붙임표`로 고쳤다. #50은 헤드라인 `Symbols & Meanings` 반복을 패널 제목에서 `WHAT THEY MEAN`, 캡션에서 `TRADITIONAL SYMBOLS`로 피했다. 두 핀 모두 번호별 형식을 **한글 제목 + 영문 라벨(골드 캡션) → 한글 설명 한 줄 → 영문 설명 한 줄**로 #44~#48과 똑같이 통일했고, 번호마다 원형 금선 배지(01~08)를 두었다.
- 1차 렌더에서 고친 것: ① #49 항목 02 한글 제목 `이름 표기`가 패널 제목과 겹쳐 `이름 붙임표`로 수정 ② #49·#50 첫 아트 생성본이 정물을 화면 아래까지 크게 그려 하단 배지·푸터와 겹칠 높이였고(정물이 art y≈1100까지), "가로 띠 정물, 위 45%·아래 22% 빈 한지" 프롬프트로 두 아트를 다시 생성 ③ #50 아트에 닭 두 마리가 없어 `images --edit`로 작은 흰 도자기 닭 두 마리를 추가 ④ #50 항목 05 영문을 `Dates and chestnuts…`에서 `Jujubes and chestnuts…`로(달력 날짜와 혼동 방지), 항목 07 영문을 `A pair of chickens wish…`에서 `Chickens stand for…`로(주어·동사 수 일치) 수정.
- **#49**: `Korean Wedding` 533.5px / `Name Spelling Guide` 667.0px(한도 900), 한글 줄 728.4px(한도 900), 캡션 352.6px(한도 880), 패널 제목 471.8px(한도 800), 8칸 한글 제목 70.2·113.0·91.6·91.6·63.8·91.6·119.4·100.4px(한도 190), 영문 라벨 83.8·65.1·144.0·108.4·90.6·84.8·143.9·71.0px(한도 240), 한글 설명 343.5·377.0·380.1·246.0·307.0·302.9·284.2·273.5px, 영문 설명 290.8·261.4·276.5·248.0·295.1·322.5·282.5·256.9px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 511.0·554.0px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 477.2·368.7·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#49 배치**: 패널 y 334~718, 아트 첫 물체(동백 꽃잎·솔가지 끝)는 pin y≈734 → **간격 16px**(겹침 0, 픽셀 검사 734−718=16). 정물 밑단은 pin y≈1182이고 하단 페이드(1150→1210)로 접시·테이블 아래쪽이 자연스럽게 지워진다(`_boundary49.png`·`_bottom49.png` 확인). 배지(y 1218~1282)와 겹침 0, y 1210~1217은 순수 크림(픽셀 최대 차이 0). 세로 구분선 y 372~650, 가로 구분선 2~4행 머리 위.
- **#50**: `Korean Wedding` 533.5px / `Symbols & Meanings` 661.5px(한도 900), 한글 줄 661.8px(한도 900), 캡션 404.8px(한도 880), 패널 제목 440.4px(한도 800), 8칸 한글 제목 63.8·42.4·85.2·63.8·71.2·135.4·21.0·21.0px(한도 190), 영문 라벨 65.1·88.8·106.4·61.2·109.4·82.8·98.6·23.7px(한도 240), 한글 설명 189.6·185.5·212.9·221.9·199.6·217.8·217.8·199.6px, 영문 설명 208.6·291.7·294.8·247.7·293.8·290.6·270.2·258.3px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 384.0·543.8px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 474.8·419.3·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#50 배치**: 패널 y 334~718, 아트 첫 물체(소나무·대나무 가지 끝)는 pin y≈733 → **간격 15px**(겹침 0, 픽셀 검사 733−718=15; y719~732는 패널 둥근 모서리 안티앨리어스 1px 제외하고 빈 한지). 정물 밑단은 pin y≈1202이고 하단 페이드(1150→1210)로 테이블·정물 밑단이 자연스럽게 지워진다(`_boundary50.png`·`_bottom50.png` 확인). 배지(y 1218~1282)와 겹침 0, y 1210~1217은 순수 크림(픽셀 최대 차이 0). 세로 구분선 y 372~650, 가로 구분선 2~4행 머리 위.
- **236×354 축소 가독성**: #49 헤드라인·한글 줄·패널 제목·여덟 항목 제목(성 먼저·이름 붙임표·관용 성씨·여권 표기·대문자·영문 어순·결혼 후 성씨·'님' 붙이기)·배지·하단 첫 줄이 읽힘. #50 헤드라인·한글 줄·패널 제목·여덟 항목 제목(기러기·원앙·청실홍실·표주박·대추·밤·소나무·대나무·닭·쌀)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #49 아트는 빈 자리 카드 세 장(놋쇠 꽂이)·펼친 빈 카드·유리 잉크병·금 만년필·흰 동백과 솔 화병·진홍 리본 두루마리만, #50 아트는 나무 기러기·청홍실로 묶은 나무 원앙 한 쌍·표주박 반쪽 두 개·대추와 밤 접시·소나무와 대나무 화병·쌀그릇·흰 도자기 닭 두 마리만 그려져 있다. 손·사람 없음(기형 0건). 빈 카드·두루마리는 글자 없이 비어 있다.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb49.png`·`_panelcrop49.png`·`_boundary49.png`·`_bottom49.png`·`_thumb50.png`·`_panelcrop50.png`·`_boundary50.png`·`_bottom50.png` — `promo/etsy/source/`에 출력)은 확인용으로만 쓰고 커밋하지 않는다.

---

## 6. 금지어 grep 0건 확인표 (2026-12-30)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #49·#50 제목·설명(영문/한글)·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문. (아래 표의 '패턴' 열 자체는 검사 대상에서 제외)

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
| `paebaek`/`pyebaek` 단독 표기 | 두 표기 중 하나만 있는 줄 | 해당 없음(핀 이미지 언급 0) | 해당 없음(이 문서의 폐백 표기는 모두 폐백(PAEBAEK · PYEBAEK) 병기) | 해당 없음(언급 0) |
| `Romanisation` 혼용 | `(?i)romanis` | 0 | 0 | 0 |
| 필수: `NO CANVA · WE TYPESET IT FOR YOU` | 이미지 배지 | 있음(두 핀 배지) | 있음(두 핀 설명 `No Canva`) | 있음(디스클로저 댓글) |

---

## 7. 핵심 파일 경로

- `promo/etsy/pin-49-korean-wedding-name-spelling-guide.png` (핀 #49, 1000×1500, 992,513 bytes)
- `promo/etsy/pin-50-korean-wedding-symbols-meanings-guide.png` (핀 #50, 1000×1500, 1,028,097 bytes)
- `promo/etsy/source/compose_pin49.py` (12,292 bytes) · `promo/etsy/source/compose_pin50.py` (12,046 bytes) (재출력용)
- `promo/etsy/source/korean-name-spelling-art.png` (1,087,997 bytes) · `promo/etsy/source/korean-wedding-symbols-art.png` (1,164,338 bytes) (아트 원본)
- `promo/etsy/etsy_promo_pin49_pin50_2026-12-30.md` (이 문서)
