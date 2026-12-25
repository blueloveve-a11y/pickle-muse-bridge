# Etsy `SeoulWeddingPaper` — Pinterest 핀 #33·#34 + 커뮤니티 홍보글 패키지 (2026-12-25)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-25 (세컨드 폰 20:38 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(이번 두 핀·본문 모두 사용 안 함) · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount 문구 없음) · **폐백 언급 0건** · **`축의`·`축의금` 표현 0건** · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-33-korean-wedding-reception-menu-food-labels.png` | **핀 #33** — Korean Wedding Reception Menu & Food Labels (한영 피로연 메뉴판 샘플 + 음식 이름표 4종) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-34-korean-sanggyeonrye-guide-place-cards.png` | **핀 #34** — Korean Sanggyeonrye Guide & Place Cards (상견례 진행 4단계 + 양가 자리 카드 샘플) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/wedding-reception-menu-art.png` | 핀 #33 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/korean-sanggyeonrye-art.png` | 핀 #34 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin33.py` | 핀 #33 조판 스크립트 (패널·메뉴판 샘플 2열 6행 + 음식 이름표 4칸) | Pillow |
| `promo/etsy/source/compose_pin34.py` | 핀 #34 조판 스크립트 (패널·진행 4단계 2×2 + 양가 자리 카드 2칸) | Pillow |
| `promo/etsy/etsy_promo_pin33_pin34_2026-12-25.md` | 이 문서 | — |

### 만든 방식
- **핀 #33**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 나무 이젤 위 빈 크림 메뉴판(금 테두리), 황동 받침에 꽂힌 빈 접지 카드 세 장, 흰 사기 그릇의 잡채, 검은 사기 접시의 갈비찜, 잡곡밥 한 그릇, 황동 수저·젓가락, 식혜 한 잔, 흰 동백과 솔가지를 꽂은 흰 도자기 화병. 상단 약 40%(아트 y=464까지)는 빈 한지. 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~688)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **피로연 메뉴판 샘플**(WEDDING RECEPTION · 예식 피로연 / 오늘의 피로연 메뉴 / 2열 6행: 잡채 · Japchae, 갈비찜 · Galbijjim, 잡곡밥 · Japgok-bap, 된장국 · Doenjang-guk, 배추김치 · Baechu-kimchi, 식혜 · Sikhye — 각각 한 줄 영문 설명)과 **음식 이름표 4종**(잡채 · Japchae, 갈비찜 · Galbijjim, 잡곡밥 · Japgok-bap, 식혜 · Sikhye — 한글 이름·영문 로마자·한 줄 설명)을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1215).
- **핀 #34**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 창호지 문이 있는 조용한 한실, 둥근 나무 상 위에 놓인 빈 크림 메뉴 카드 한 장, 붉은 리본을 단 빈 접지 자리 카드 두 장(서로 마주 보는 자리), 청자 다관과 잔 두 개, 황동 접시에 담긴 약과·한과, 금실로 묶은 자주색 실크 보자기 선물 상자, 흰 동백과 솔가지가 꽂힌 흰 도자기 화병. 상단 약 35%(아트 y=412까지)는 빈 한지. 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(y 334~628)에는 **상견례 진행 4단계**(2×2: 01 Greet 인사 · 02 Introduce 가족 소개 · 03 Sit & Dine 식사 · 04 Close 마무리 — 각 단계 한글 이름과 한 줄 영문 설명)와 **양가 자리 카드 샘플**(신랑 측 · GROOM'S SIDE: 아버님 · 어머님 · 예비신랑 / 신부 측 · BRIDE'S SIDE: 아버님 · 어머님 · 예비신부)을 넣고, 맨 아래에 관례 안내 두 줄(한글·영문)을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #33 — `pin-33-korean-wedding-reception-menu-food-labels.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding Reception` / `Menu & Food Labels`
- 한글 `예식 피로연 한영 메뉴판 · 음식 이름표 · 식사 안내 카드`
- 캡션 `MENU CARD · DISH LABELS · KOREAN + ENGLISH · PRINTABLE`
- 패널 A `피로연 메뉴판 샘플 · SAMPLE MENU CARD`
  - 메뉴 카드 머리 `WEDDING RECEPTION · 예식 피로연` / `오늘의 피로연 메뉴`
  - 1열: `잡채 · Japchae` — `Stir-fried glass noodles with vegetables` / `갈비찜 · Galbijjim` — `Braised beef short ribs` / `잡곡밥 · Japgok-bap` — `Multigrain rice`
  - 2열: `된장국 · Doenjang-guk` — `Soybean paste soup` / `배추김치 · Baechu-kimchi` — `Napa cabbage kimchi` / `식혜 · Sikhye` — `Sweet rice punch`
- 패널 B `음식 이름표 4종 · DISH LABELS`
  - `잡채` / `Japchae` / `Sweet potato glass noodles`
  - `갈비찜` / `Galbijjim` / `Braised beef short ribs`
  - `잡곡밥` / `Japgok-bap` / `Multigrain rice`
  - `식혜` / `Sikhye` / `Sweet rice punch`
- 메모 `Send your dish list — we typeset a bilingual menu card and matching dish labels.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Reception Menu & Food Labels` / `MENU CARD · DISH LABELS · TABLE SIGN · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #34 — `pin-34-korean-sanggyeonrye-guide-place-cards.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Sanggyeonrye` / `Guide & Place Cards`
- 한글 `상견례 — 양가 가족 첫 만남 · 한영 진행 안내 · 자리 카드`
- 캡션 `SANGGYEONRYE · THE FIRST FAMILY MEETING · PLACE CARDS · KOREAN + ENGLISH · PRINTABLE`
- 패널 A `상견례 진행 4단계 · HOW IT GOES` (2×2)
  - `01 Greet` / `인사` / `Greet one another standing as both families arrive.`
  - `02 Introduce` / `가족 소개` / `Each of you introduces your own family.`
  - `03 Sit & Dine` / `식사` / `Parents face each other; each of you sits beside your own parents.`
  - `04 Close` / `마무리` / `Share big-picture wedding plans, then say goodbye together.`
- 패널 B `양가 자리 카드 샘플 · PLACE CARDS` (2칸)
  - `신랑 측 · GROOM'S SIDE` / `아버님 · 어머님 · 예비신랑` / `FATHER · MOTHER · GROOM`
  - `신부 측 · BRIDE'S SIDE` / `아버님 · 어머님 · 예비신부` / `FATHER · MOTHER · BRIDE`
- 메모 두 줄
  - `관례상 장소는 신랑 측, 날짜는 신부 측이 정하지만 요즘은 양가가 함께 조율합니다.`
  - `By custom the groom's side picks the venue and the bride's side the date — today most families plan together.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Sanggyeonrye — First Meeting Guide & Place Cards` / `FOUR STEPS · PLACE CARDS · FAMILY INTRODUCTION · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#32와 겹치지 않게 한 것

브리프 추천 방향(피로연 메뉴판·자리표 / 상견례 인사 가이드·양가 좌석 카드)을 먼저 기존 핀 #1~#32와 대조한 뒤, 겹치는 각도를 갈라 확정했다.

| 기존 핀 | 기존 | #33·#34가 다르게 간 지점 |
|---|---|---|
| #29 한영 좌석 배치표·에스코트 카드 · #27 한영 결혼식 식순지·테이블/웰컴 사인 · #25 혼인서약서 | 결혼식 당일 **자리 배정·식순·서약** 인쇄물 | **#33**은 좌석·식순이 아니라 **음식**(피로연 메뉴판·음식 이름표), **#34**는 결혼식 당일이 아니라 **식전 양가 첫 만남(상견례)** — 겹침 0 |
| #31 보자기·예단·함·답례품 포장 가이드 · #16·#22·#9·#1 폐백(Paebaek / Pyebaek) 가이드 | 결혼 선물 포장·폐백 절차 | 두 핀 모두 폐백(Paebaek / Pyebaek)·예단·함 언급 0건 — **#33**은 피로연 상차림, **#34**는 양가 첫 만남 예절 |
| #32 칠순·팔순 잔치 세트 · #21 생신상·가족 토스트 · #18·#24 감사장 | 생신 잔치 인쇄물 | 두 핀 모두 생신·감사장과 무관한 **결혼 전·당일** 소재 |
| #17·#23·#30·#26·#20·#12·#14·#28·#10·#6·#4 백일·돌잔치 핀 | 아기 의례 | 두 핀 모두 아기 의례와 무관 — `dol` 계열 표기 자체가 없음 |
| #19·#13·#15·#11·#5·#7·#8·#2·#3 설날·환갑 초기 핀 | 설날·생신 시즌 | 두 핀 모두 시즌 무관 |
| (기존 없음) 상견례 / 피로연 메뉴 | — | **새 테마 2종**: `상견례`·`sanggyeonrye`와 `피로연 메뉴`·`reception menu`·`dish labels`가 처음으로 헤드라인에 등장 |

---

## 1. 핀 #33 — Korean Wedding Reception Menu & Food Labels

**이미지**: `promo/etsy/pin-33-korean-wedding-reception-menu-food-labels.png`

**제목 (80자 / 100자 이내)**
```
Korean Wedding Reception Menu & Food Labels, Bilingual Korean English Dish Cards
```

**설명 (445자 / 500자 이내)**
```
Bilingual Korean-English menu card and dish labels for a Korean wedding reception. The sample shows a reception menu with japchae, galbijjim, japgok-bap, doenjang-guk, baechu-kimchi and sikhye, plus four matching food labels for a buffet or table. Send your dish list, names and date in Hangul or English; we typeset the menu card and labels to match. No Canva, no editing app. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #29 3/29, #31 4/8이 간 보드. 4/18 발행은 #31과 10일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding menu` | 19 | 8 | `korean english` | 14 |
| 2 | `korean menu card` | 16 | 9 | `korean food label` | 17 |
| 3 | `bilingual menu` | 14 | 10 | `buffet labels` | 13 |
| 4 | `food label cards` | 16 | 11 | `japchae` | 7 |
| 5 | `dish labels` | 11 | 12 | `printable menu` | 14 |
| 6 | `korean wedding` | 14 | 13 | `no canva` | 8 |
| 7 | `reception menu` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때)**
```
#koreanwedding #koreanweddingreception #menucard #dishlabels #bilingualmenu #japchae #koreanfood #weddingreception #피로연메뉴 #한영메뉴판 #음식이름표 #seoulweddingpaper
```

**ALT 텍스트**
```
Korean wedding reception menu and food labels pin: watercolor still life on warm hanji — a blank cream tented menu card with a gold border on a wooden easel, three blank folded place cards on brass stands, a white porcelain bowl of japchae (stir-fried glass noodles with vegetables), a dark ceramic dish of braised short ribs, a bowl of multigrain rice, a brass spoon and chopsticks, a glass bowl of pale golden sikhye with pine nuts, and a white porcelain vase of white camellias and pine sprigs — under a cream guide panel titled 피로연 메뉴판 샘플 · SAMPLE MENU CARD with a sample menu card headed WEDDING RECEPTION · 예식 피로연 and 오늘의 피로연 메뉴, listing 잡채 · Japchae — Stir-fried glass noodles with vegetables; 갈비찜 · Galbijjim — Braised beef short ribs; 잡곡밥 · Japgok-bap — Multigrain rice; 된장국 · Doenjang-guk — Soybean paste soup; 배추김치 · Baechu-kimchi — Napa cabbage kimchi; 식혜 · Sikhye — Sweet rice punch — then 음식 이름표 4종 · DISH LABELS with four label cards: 잡채 Japchae — Sweet potato glass noodles; 갈비찜 Galbijjim — Braised beef short ribs; 잡곡밥 Japgok-bap — Multigrain rice; 식혜 Sikhye — Sweet rice punch — a note Send your dish list — we typeset a bilingual menu card and matching dish labels., headline Korean Wedding Reception Menu & Food Labels, 예식 피로연 한영 메뉴판 · 음식 이름표 · 식사 안내 카드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌(3~5월) 막판과 가을 웨딩 시즌(9~10월)에 맞는 피로연 상차림 소재. **4월 18일(일)** 발행을 권한다(#32 4/13과 5일 간격). 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(피로연 메뉴판 1종·음식 이름표 4종·한글/영문 병기·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- 음식 설명은 널리 쓰이는 표준 명칭을 따랐다(잡채 = sweet potato starch glass noodles, 갈비찜 = braised beef short ribs, 잡곡밥 = multigrain rice, 된장국 = soybean paste soup, 배추김치 = napa cabbage kimchi, 식혜 = sweet rice punch). 실제 주문은 손님의 식단 목록을 받아 다시 조판한다고 안내한다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #34 — Korean Sanggyeonrye Guide & Place Cards

**이미지**: `promo/etsy/pin-34-korean-sanggyeonrye-guide-place-cards.png`

**제목 (88자 / 100자 이내)**
```
Korean Sanggyeonrye Guide & Place Cards, Bilingual First Meeting Cards for Both Families
```

**설명 (466자 / 500자 이내)**
```
Bilingual Korean-English guide and place cards for the sanggyeonrye, the first formal meeting of both families before a wedding. The card walks through four steps — greet, introduce your family, sit and dine, close — and includes two place cards for the groom's side and the bride's side. Send your family names and roles in Hangul or English; we typeset the set to match. No Canva, no editing app. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #31 4/8, #33 4/18에 이어 4/23 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `sanggyeonrye` | 12 | 8 | `korean english` | 14 |
| 2 | `korean sanggyeonrye` | 19 | 9 | `family meeting` | 14 |
| 3 | `place cards` | 11 | 10 | `wedding place card` | 18 |
| 4 | `korean place card` | 17 | 11 | `korean tradition` | 16 |
| 5 | `korean first meeting` | 20 | 12 | `printable place card` | 20 |
| 6 | `bilingual place card` | 20 | 13 | `no canva` | 8 |
| 7 | `korean wedding` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때)**
```
#sanggyeonrye #koreanwedding #placecards #firstmeeting #koreanenglish #bilingualwedding #koreantradition #koreanfamilymeeting #상견례 #한영자리카드 #양가상견례 #seoulweddingpaper
```

**ALT 텍스트**
```
Korean sanggyeonrye guide and place cards pin: watercolor still life on warm hanji — a quiet Korean dining room with a paper screen door, a round wooden table holding a blank cream menu card, two blank folded place cards with crimson ribbons set facing each other, a celadon teapot and two cups, a brass plate of yakgwa and hangwa sweets, a small crimson silk bojagi gift box tied with gold cord, and a white porcelain vase of white camellias and pine sprigs — under a cream guide panel titled 상견례 진행 4단계 · HOW IT GOES with four steps: 01 Greet 인사 — Greet one another standing as both families arrive.; 02 Introduce 가족 소개 — Each of you introduces your own family.; 03 Sit & Dine 식사 — Parents face each other; each of you sits beside your own parents.; 04 Close 마무리 — Share big-picture wedding plans, then say goodbye together. — then 양가 자리 카드 샘플 · PLACE CARDS with two cards: 신랑 측 · GROOM'S SIDE — 아버님 · 어머님 · 예비신랑 — FATHER · MOTHER · GROOM; 신부 측 · BRIDE'S SIDE — 아버님 · 어머님 · 예비신부 — FATHER · MOTHER · BRIDE — a note 관례상 장소는 신랑 측, 날짜는 신부 측이 정하지만 요즘은 양가가 함께 조율합니다. / By custom the groom's side picks the venue and the bride's side the date — today most families plan together., headline Korean Sanggyeonrye Guide & Place Cards, 상견례 — 양가 가족 첫 만남 · 한영 진행 안내 · 자리 카드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- **4월 23일(금)** 발행을 권한다(#33 4/18과 5일 간격). 봄 웨딩 시즌 신부·신랑 양가가 상견례를 잡는 시기이고, 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(상견례 진행 안내 카드 1종·양가 자리 카드 2종·한글/영문 병기·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모**: 상견례는 결혼을 앞두고 양가 가족이 처음으로 정식 인사를 나누는 자리다. "관례상 장소는 신랑 측, 날짜는 신부 측이 정한다"는 관례가 있으나 요즘은 양가가 함께 조율한다는 점을 핀에 명시했다. 자리 배치는 양가 부모님이 마주 보고 앉고 예비부부는 각자 자기 부모님 옆에 앉는 방식이 일반적이며, 가족 소개는 예비부부가 각자 자기 가족을 소개하는 순서가 무난하고, 첫 자리에서는 결혼식 시기·규모 같은 큰 방향만 나누고 예단·예물·비용 같은 세부 사항은 다음으로 미루는 편이 좋다(2026-12-25 공개 가이드 교차 확인: seonbae.kr `상견례`, 369wedding, tomato12, weddingnote). 폐백(paebaek / pyebaek)·예단·함은 이 핀에서 일절 언급하지 않았다.
- 자리 카드는 샘플 이름 대신 **역할 표기**(아버님·어머님·예비신랑/예비신부)로 두어 실제 주문에서 이름·호칭을 받아 다시 조판한다고 안내한다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#34)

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
| **4/18(일)** | **#33 피로연 메뉴판·음식 이름표** | 샵 홈 | #32와 5일 간격. 봄 웨딩 시즌 피로연 수요 |
| **4/23(금)** | **#34 상견례 진행 안내·양가 자리 카드** | 샵 홈 | #33과 5일 간격. 봄·가을 웨딩 전 상견례 시즌 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34는 가을 웨딩 시즌(9~10월)에, #32는 가을(9~10월)에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · 폐백 언급 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 4/18 #33 발행과 같은 주.
**제목**
```
Korean wedding reception menu cards — what dishes did you put on yours?
```
**본문**
```
Putting together a Korean wedding reception menu in two languages? Here is the short list we see most often and how the names are usually written:

- Japchae (잡채) — stir-fried sweet potato glass noodles with vegetables
- Galbijjim (갈비찜) — braised beef short ribs
- Japgok-bap (잡곡밥) — multigrain rice
- Doenjang-guk (된장국) — soybean paste soup
- Baechu-kimchi (배추김치) — napa cabbage kimchi
- Sikhye (식혜) — sweet rice punch

A few things that make a two-language menu easier to read for guests:
- One romanisation per dish, the same on the menu card and on the label beside the dish.
- Keep the Korean name first for family, the English line right under it for friends and coworkers.
- Short English descriptions do more than long ones: “Stir-fried glass noodles with vegetables” tells a guest more than “Japchae.”
- If the reception is a buffet, a small label at each dish saves the menu card from being the only place people look.

For those who have done a Korean reception with non-Korean guests: did a bilingual menu card help, or did you default to dish labels only?
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 벤더 자기홍보 규칙이 따로 있으니 **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고**, 메인에는 Disclosure 문단을 빼고 질문 중심으로 올린다. `r/AsianAmerican`에 올릴 경우 제목을 `Korean wedding reception dishes — how do you spell them in English on a menu?`로 바꿔 같은 본문을 쓴다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding and family celebration paper for a living — reception menu cards and dish labels are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "Here is the short list we see most often", "we see" 같은 일반적 서술만 사용.

### 글 2 — Facebook 국제커플·한인 가족 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-34-korean-sanggyeonrye-guide-place-cards.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 4/23 #34 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Preparing for a sanggyeonrye (상견례) — the first formal meeting between both families before a Korean wedding?

A few things families usually sort out before the day:
• The table. By custom the groom's side picks the venue and the bride's side the date, but most families today plan it together.
• Seating. Parents sit facing each other, and the couple each sit beside their own parents so they can keep the conversation going.
• Introductions. Each of you introduces your own family to the other — short and clear works better than a long speech.
• Place cards. Small cards for both sides (신랑 측 · 신부 측) help everyone find the right seat without guessing.
• What to talk about. The couple's story, hometowns, hobbies. Wedding timing and scale in big strokes — leave money, gifts and detailed plans for a later conversation.
• After the meal. A thank-you call to each side's parents that evening is a small thing that lands well.

For families who have held a sanggyeonrye across two countries: did you use place cards or a seating plan, and how did you introduce both sides?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English celebration paper for a living — sanggyeonrye guides and place cards are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 자리 배치·진행 순서는 가족마다 다를 수 있다는 전제로 썼다.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-25)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop33.png`·`_panelcrop34.png`), 경계 크롭(`_boundary33.png`·`_boundary34.png`), 236×354 썸네일(`_thumb33.png`·`_thumb34.png`)로 재확인했다.
- 1차 렌더 후 #34 문구를 다듬었다: 캡션 `SANGYEONRYE` → `SANGGYEONRYE`(상견례 로마자 표기 일치), 한글 줄을 `상견례 — 양가 가족 첫 만남 · 한영 진행 안내 · 자리 카드`로 바꿔 첫 보는 사람도 뜻을 알게 했고, 3단계 설명을 `Parents face each other; each of you sits beside your own parents.`로 교정했다. 재렌더 후 겹침 0.
- **#33**: `Korean Wedding Reception` 871.5px / `Menu & Food Labels` 646.5px(한도 900), 한글 줄 693.4px(한도 900), 캡션 441.2px(한도 880), 패널 A 제목 445.4px, 메뉴 항목 이름 114.3·144.2·159.5·183.1·208.7·103.0px(한도 360), 설명 183.8·105.4·67.8·92.4·96.6·79.0px(한도 370), 패널 B 제목 324.6px, 이름표 105.3·130.2·145.5·94.0px·설명 109.5·95.2·63.4·70.5px(한도 176), 메모 415.8px(한도 800), 배지 `NO CANVA · WE TYPESET IT FOR YOU` 522.8px(한도 800), 하단 문구 600.8·560.0·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1377(**≤1380**). 패널(334~688)은 빈 한지 구간만 덮고, 아트 첫 물체(이젤 꼭대기)는 pin y≈704에서 시작해 온전히 보인다(`_boundary33.png`로 확인).
- **#34**: `Korean Sanggyeonrye` 692.0px / `Guide & Place Cards` 642.0px(한도 900), 한글 줄 706.8px(한도 900), 캡션 678.9px(한도 880), 패널 A 제목 352.4px, 4단계 제목 52.8·94.6·95.8·51.8px·한글 26.2·55.8·26.2·39.4px·설명 263.0·206.6·344.0·319.6px(한도 370), 패널 B 제목 366.2px, 자리 카드 제목 206.0·194.0px·역할 줄 154.0px×2·영문 142.0·136.0px(한도 360), 메모 한글 368.0px·영문 566.6px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 732.6·649.0·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1377(**≤1380**). 패널(334~628)은 빈 한지 구간만 덮고, 아트 첫 물체(창호지 문 상단)는 pin y≈644에서 시작해 온전히 보인다(`_boundary34.png`로 확인).
- **236×354 축소 가독성**: #33 헤드라인·한글 줄·`피로연 메뉴판 샘플 · SAMPLE MENU CARD`·메뉴 항목 6종·`음식 이름표 4종 · DISH LABELS`·이름표 4칸·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘. #34 헤드라인·한글 줄·`상견례 진행 4단계 · HOW IT GOES`·4단계 제목(인사·가족 소개·식사·마무리)·`양가 자리 카드 샘플 · PLACE CARDS`·`신랑 측 · GROOM'S SIDE`·`신부 측 · BRIDE'S SIDE`·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #33 아트는 빈 메뉴판·빈 접지 카드 3장·잡채·갈비찜·잡곡밥·식혜·수저·동백 화병만, #34 아트는 창호지 문·빈 메뉴 카드·빈 자리 카드 2장·다기·약과·보자기 선물 상자·동백 화병만 그려져 있다. 손·사람 없음(기형 0건).
- 금지·필수 표기 자체 점검(문서·스크립트 문자열·이미지 문구 전체): **신규 샵 개설 제안 0건** / 새 핀 두 장 이미지·제목·설명·ALT·태그·해시태그·커뮤니티 글에 **금액·세일·할인 숫자 0건**(`$`·`%`·free·sale·discount·off 없음 — 조판 스크립트의 모든 `check()` 출력 문자열로 정규식 검사, 0건) / `dol` 단독 영문어 토큰 0건 / 폐백 언급 0건 / `축의` 표현 0건 / `NO CANVA` 가치: 두 핀 배지·설명, 커뮤니티 글 디스클로저.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb33.png`·`_thumb34.png`·`_panelcrop33.png`·`_panelcrop34.png`·`_boundary33.png`·`_boundary34.png`)은 확인용으로만 쓰고 커밋하지 않는다(스크립트가 재출력).

---

## 6. 핵심 파일 경로

- `promo/etsy/pin-33-korean-wedding-reception-menu-food-labels.png` (핀 #33, 1000×1500)
- `promo/etsy/pin-34-korean-sanggyeonrye-guide-place-cards.png` (핀 #34, 1000×1500)
- `promo/etsy/source/compose_pin33.py` · `promo/etsy/source/compose_pin34.py` (재출력용)
- `promo/etsy/source/wedding-reception-menu-art.png` · `promo/etsy/source/korean-sanggyeonrye-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin33_pin34_2026-12-25.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin31_pin32_2026-12-25.md`(#31·#32), `etsy_promo_pin29_pin30_2026-12-24.md`(#29·#30), `etsy_promo_pin27_pin28_2026-12-24.md`(#27·#28), `etsy_promo_pin25_pin26_2026-12-23.md`(#25·#26), `etsy_promo_pin23_pin24_2026-12-23.md`(#23·#24), `etsy_promo_pin21_pin22_2026-12-22.md`(#21·#22), `etsy_promo_pin19_pin20_2026-12-22.md`(#19·#20), `etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10), `etsy_january_pins_2026-12-16.md`(#8·#9)
- 즉시 등록용 리스팅 세트: `etsy-ready-pack/hwangap-70th-80th/listing.md`(환갑·칠순·팔순 세트), `etsy-ready-pack/doljanchi-set/`, `etsy-ready-pack/parents-appreciation-card/` (핀 #31~#34의 전용 리스팅 세트는 아직 없음)
