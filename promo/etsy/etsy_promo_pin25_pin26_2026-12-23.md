# Etsy `SeoulWeddingPaper` — Pinterest 핀 #25·#26 + 커뮤니티 홍보글 패키지 (2026-12-23)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-23 (세컨드 폰 20:31 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(`Doljanchi`·`Doljabi`·`Korean First Birthday`만 사용) · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount 문구 없음) · **폐백 언급 0건**(이번 두 핀은 혼인서약서·백일/돌잔치 답례 태그 주제) · **`NO CANVA` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1390**(Pinterest 하단 100px UI 오버레이 위) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전**(그리고 `etsy-ready-pack/`에도 전용 세트가 아직 없음) → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-25-bilingual-wedding-vow-cards.png` | **핀 #25** — Bilingual Korean-English Wedding Vow Cards (한영 혼인서약서 카드 — 양면 레이아웃 앞/뒷면 샘플 + 주문 3단계) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-26-baekil-doljanchi-favor-tags.png` | **핀 #26** — Baek-il & Doljanchi Thank-You Favor Tags (백일·돌잔치 답례품 감사 태그 — 태그 샘플 2종 + 전통 매듭·복주머니·무지개 모티프 3종) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/bilingual-wedding-vow-cards-art.png` | 핀 #25 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/baekil-doljanchi-favor-tags-art.png` | 핀 #26 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin25.py` | 핀 #25 조판 스크립트 (패널·앞/뒷면 카드 2장 + 주문 3단계) | Pillow |
| `promo/etsy/source/compose_pin26.py` | 핀 #26 조판 스크립트 (패널·태그 2장 + 벡터 아이콘 3종) | Pillow |
| `promo/etsy/etsy_promo_pin25_pin26_2026-12-23.md` | 이 문서 | — |

### 만든 방식
- **핀 #25**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 금선 두른 빈 크림 서약서 카드를 펼쳐 세운 모습(안쪽 완전 백지), 흰 도자기 접시 위의 금반지 두 개, 금촉 만년필, 흰 목련과 분홍 모란, 연금빛 보자기, 연분홍 리본. 상단 약 50%(원본 864×1152의 y≈626까지)는 빈 한지. 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~836)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **서약서 양면 레이아웃** — FRONT(앞면·한국어 서약)와 BACK(뒷면·영어 서약) 샘플 카드 2장 — 과 **주문 방법 3단계**(Send your words → We set the type → Print & hold) — 를 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1215).
- **핀 #26**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 작은 광주리 안 한지 답례품 주머니 여러 개(빨간 실끈과 **빈** 크림 태그), 빨간 술이 달린 색동 복주머니, 접어 놓은 색동 천(무지개 줄무늬), 유리 접시 위 백설기와 대추, 작은 무지개떡, 흩날린 꽃잎. 상단 약 50%(원본 864×1152의 y≈593까지)는 빈 한지. 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(y 334~772)에는 **태그 샘플 2장**(백일 `서아 · SEOA 2027.03.14` / 돌잔치 `도윤 · DOYUN 2027.05.02`, 구멍 뚫린 태그 모양 + 빨간 끈)과 **세 가지 모티프 3종**(전통 매듭 · 복주머니 · 무지개 — Pillow로 4배수 직접 작도 후 다운샘플링)을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #25 — `pin-25-bilingual-wedding-vow-cards.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Bilingual Wedding` / `Vow Cards`
- 한글 `한영 혼인서약서 카드 · 국제커플 · 재외교포 웨딩`
- 캡션 `KOREAN + ENGLISH · TWO-SIDED VOW CARDS · INTERNATIONAL COUPLES · PRINTABLE PDF`
- 패널 A `서약서 양면 레이아웃 · TWO-SIDED LAYOUT`
  - `01 FRONT · 앞면 · KOREAN` / `사랑하는 나의 사람에게` / `오늘 우리는 서로의 삶을` / `함께 걷기로 약속합니다.` / `지민 · 다니엘 · 2027.05.22`
  - `02 BACK · 뒷면 · ENGLISH` / `To my person,` / `Today we promise to walk` / `through life together.` / `JIMIN & DANIEL · MAY 22, 2027`
- 패널 B `주문 방법 · HOW IT WORKS`
  1. `01 Send your words` / `문구 보내기` / `Vows in Korean or English — or our sample.`
  2. `02 We set the type` / `조판` / `Front and back, your names and the date.`
  3. `03 Print & hold` / `출력` / `5×7 and A4, print-ready PDF at 300 dpi.`
- 메모 `Korean on one side, English on the other — or both on each side.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Bilingual Korean-English Wedding Vow Cards` / `TWO-SIDED · KOREAN + ENGLISH · 5×7 & A4 · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #26 — `pin-26-baekil-doljanchi-favor-tags.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Baek-il & Doljanchi` / `Thank-You Favor Tags`
- 한글 `백일·돌잔치 답례품 감사 태그 · 한글·영문 이름과 날짜 맞춤 조판`
- 캡션 `BAEK-IL 100 DAYS · KOREAN FIRST BIRTHDAY · CUSTOM NAMES & DATE · KOREAN + ENGLISH`
- 패널 A `태그 한 장에 담는 것 · WHAT'S ON EACH TAG`
  - 태그 1 `BAEK-IL · 100일 · 100 DAYS` / `서아 · SEOA` / `2027.03.14` / `감사합니다 · Thank you`
  - 태그 2 `DOLJANCHI · 첫돌 · FIRST BIRTHDAY` / `도윤 · DOYUN` / `2027.05.02` / `감사합니다 · Thank you`
- 패널 B `세 가지 모티프 · THREE MOTIFS`
  - `전통 매듭 · Traditional Knot`
  - `복주머니 · Lucky Pouch`
  - `무지개 · Rainbow`
- 메모 `Send the name and date — we set them in Korean and English, with your motif.`
- 배지 `PRINTABLE · WE SET THE NAMES`
- 하단 `Baek-il & Doljanchi Thank-You Favor Tags — Korean & English` / `CUSTOM NAME & DATE · KOREAN + ENGLISH · 2×3.5 IN TAGS · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#24와 겹치지 않게 한 것

| 기존 핀 | 기존 | #25·#26이 다르게 간 지점 |
|---|---|---|
| #1·#9·#16·#22 폐백(`paebaek` / `pyebaek`) 계열 | 폐백 절차·가이드 | 두 핀 모두 폐백 언급 0건 |
| #5·#11·#15·#18·#24 양가 부모님 감사장 계열 | 부모님께 드리는 감사장·감사 편지 | **#25**는 부모님이 아니라 **신랑·신부가 식에서 읽는 혼인서약서** — 두 사람의 서약 문구를 앞면 한국어 / 뒷면 영어로 담는 양면 카드. 검색어 `wedding vow card`·`vow cards printable`·`bilingual vow card` |
| #3 3세대 번들, #4 돌잔치·백일 키트, #14 연간 플래너 | 여러 상품 묶음·안내 | **#25**는 단일 상품(서약서 카드)의 레이아웃·주문 흐름, **#26**은 답례품 태그 단일 상품 |
| #10 돌잡이 8종 의미 도해 · #17 돌잔치 테이블 가이드 | 돌상 차림·돌잡이 상징 | **#26**은 돌상·돌잡이가 아니라 **답례품에 다는 감사 태그** — 이름·날짜 맞춤 조판과 모티프(매듭·복주머니·무지개) |
| #12 백일·돌잔치 체크리스트 · #20 백일 체크리스트 | 할 일 체크리스트 | **#26**은 체크리스트가 아니라 태그 견본과 모티프 선택 |
| #23 돌잡이 예측 게임 | 하객 예측 게임·상장 | **#26**은 게임이 아니라 감사 태그. 검색어 `doljanchi favor tag`·`baek il favor tag`·`thank you tag` |
| #13·#19 설날 계열 | 설날 세배·덕담 | 두 핀 모두 계절 한정 아님(봄·가을 웨딩, 사계절 백일·돌잔치) |

---

## 1. 핀 #25 — Bilingual Korean-English Wedding Vow Cards

**이미지**: `promo/etsy/pin-25-bilingual-wedding-vow-cards.png`

**제목 (99자 / 100자 이내)**
```
Bilingual Korean English Wedding Vow Cards, Two-Sided Vows for International Couples, Printable PDF
```

**설명 (449자 / 500자 이내)**
```
Your vows on a card you can hold at the ceremony, for international couples and Korean-American weddings. Korean and English on one two-sided vow card — Korean on the front, English on the back, or both languages on each side. Send your own words in either language (or start from our sample) with your names and date, and we typeset both languages for you — no Canva, no editing app. Print-ready PDF at 5x7 and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #24가 3/4에 간 보드. 5일 뒤라 간격 여유)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `wedding vow card` | 16 | 8 | `wedding vows pdf` | 16 |
| 2 | `vow cards printable` | 19 | 9 | `two sided vow card` | 18 |
| 3 | `bilingual vow card` | 18 | 10 | `korean american` | 15 |
| 4 | `korean wedding vow` | 18 | 11 | `printable wedding` | 17 |
| 5 | `korean english vows` | 19 | 12 | `no canva` | 8 |
| 6 | `international couple` | 20 | 13 | `vow reading card` | 16 |
| 7 | `korean wedding` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 124자)**
```
#weddingvowcards #bilingualvows #koreanenglish #internationalcouple #koreanwedding #vowcards #혼인서약서 #한영웨딩 #seoulweddingpaper
```

**ALT 텍스트**
```
Bilingual wedding vow cards pin: watercolor pastel still life on warm hanji — a blank cream vow card propped open with a thin gold border and empty pages, two gold wedding bands on a small white porcelain dish, a gold fountain pen, white magnolia and blush peony blossoms, pale gold silk bojagi and a blush ribbon — under a cream guide panel titled 서약서 양면 레이아웃 · TWO-SIDED LAYOUT with two sample cards: 01 FRONT · 앞면 · KOREAN with 사랑하는 나의 사람에게, 오늘 우리는 서로의 삶을 함께 걷기로 약속합니다., 지민 · 다니엘 · 2027.05.22; 02 BACK · 뒷면 · ENGLISH with To my person,, Today we promise to walk through life together., JIMIN & DANIEL · MAY 22, 2027 — then 주문 방법 · HOW IT WORKS in three steps: 01 Send your words 문구 보내기 — Vows in Korean or English — or our sample.; 02 We set the type 조판 — Front and back, your names and the date.; 03 Print & hold 출력 — 5×7 and A4, print-ready PDF at 300 dpi. — a note Korean on one side, English on the other — or both on each side., headline Bilingual Wedding Vow Cards, 한영 혼인서약서 카드 · 국제커플 · 재외교포 웨딩, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌(3~5월) 직전. **3월 9일(화)** 발행을 권한다(#24 3/4와 5일 간격). 4월 초 다른 보드로 한 번 더 재저장.
- 아직 `etsy-ready-pack/`에 전용 리스팅 세트가 없다. 리스팅을 만들 때 이 핀의 구성(양면 레이아웃·5×7 & A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- 샘플 문구(사랑하는 나의 사람에게 / 오늘 우리는 서로의 삶을 함께 걷기로 약속합니다. / To my person, / Today we promise to walk through life together.)는 예시이며, 실제 주문은 가족이 쓰는 문구를 받아 한글·영어로 다시 조판한다고 안내한다. 샘플 이름 `지민 · 다니엘`도 예시다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #26 — Baek-il & Doljanchi Thank-You Favor Tags

**이미지**: `promo/etsy/pin-26-baekil-doljanchi-favor-tags.png`

**제목 (99자 / 100자 이내)**
```
Baek-il & Doljanchi Thank You Favor Tags, Korean 100 Days & First Birthday, Bilingual Printable PDF
```

**설명 (452자 / 500자 이내)**
```
Thank-you tags for the favor bags at a Baek-il (100 days) or a Doljanchi (Korean first birthday). Each tag carries the baby's name in Korean and English, the date and a short thank-you, with a traditional knot, a lucky pouch or a rainbow motif. Send the name, the date and the motif you want; we set the type in both languages for you. Print-ready PDF at 2x3.5 in, cut and tie to pouches or gift bags. No Canva, no editing app. Two rounds of revisions.
```

**보드**
- 1순위: `Korean First Birthday & Doljanchi` (기존 보드 — #23이 2/27에 간 보드. 15일 뒤라 간격 여유)
- 2순위: `Baek-il & Doljanchi Favor Tags` (이름의 보드를 만들었다면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `doljanchi favor tag` | 19 | 8 | `korean english tag` | 18 |
| 2 | `baek il favor tag` | 17 | 9 | `doljanchi printable` | 19 |
| 3 | `korean 1st birthday` | 19 | 10 | `korean baby party` | 17 |
| 4 | `korean baby 100 days` | 20 | 11 | `first birthday favor` | 20 |
| 5 | `favor tags printable` | 20 | 12 | `custom name tag` | 15 |
| 6 | `thank you tag` | 13 | 13 | `no canva` | 8 |
| 7 | `bilingual favor tag` | 19 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 125자)**
```
#baekil #doljanchi #favortags #thankyoutags #korean1stbirthday #koreanenglish #bilingualprintable #백일 #돌잔치 #seoulweddingpaper
```

**ALT 텍스트**
```
Baek-il and Doljanchi thank-you favor tags pin: watercolor pastel still life on warm hanji — a small woven basket of hanji favor bags tied with red silk cords and blank cream tags, a colorful silk lucky pouch with a red tassel, a folded saekdong rainbow cloth, a dish of white rice cake with jujubes, a small rainbow rice cake and loose petals — under a cream guide panel titled 태그 한 장에 담는 것 · WHAT'S ON EACH TAG with two sample tags: BAEK-IL · 100일 · 100 DAYS, 서아 · SEOA, 2027.03.14, 감사합니다 · Thank you; and DOLJANCHI · 첫돌 · FIRST BIRTHDAY, 도윤 · DOYUN, 2027.05.02, 감사합니다 · Thank you, then 세 가지 모티프 · THREE MOTIFS with three round icons labeled 전통 매듭 · Traditional Knot, 복주머니 · Lucky Pouch, 무지개 · Rainbow, a note Send the name and date — we set them in Korean and English, with your motif., headline Baek-il & Doljanchi Thank-You Favor Tags, 백일·돌잔치 답례품 감사 태그 · 한글·영문 이름과 날짜 맞춤 조판, red badge PRINTABLE · WE SET THE NAMES, seoulweddingpaper.etsy.com
```

**발행 메모**
- 백일·돌잔치는 사계절 고르게 있지만 봄에 조금 더 몰린다. **3월 14일(일)** 발행을 권한다(#25 3/9와 5일 간격). 5월 초에 다른 보드로 한 번 더 재저장.
- 태그 구성(이름 한글·영문, 날짜, 감사 문구, 모티프 3종 중 선택, 2×3.5 in)은 이 핀의 제안이며 아직 `etsy-ready-pack/`에 전용 리스팅 세트가 없다. 리스팅을 만들 때 같은 규격으로 맞춘다.
- `Doljanchi`·`Baek-il`은 다른 행사다(100일 vs 첫돌) — 핀에서 두 태그 샘플을 나란히 보여 준 것처럼, 실제 주문은 어느 행사인지에 따라 문구·날짜를 받아 조판한다고 안내한다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#26)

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
| **3/9(화)** | **#25 한영 혼인서약서 카드** | 샵 홈 | #24와 5일 간격. 봄 웨딩 시즌 직전 |
| **3/14(일)** | **#26 백일·돌잔치 답례품 감사 태그** | 샵 홈 | #25와 5일 간격. 봄 백일·돌잔치 시즌 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #25는 4월 초, #26은 5월 초에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · 폐백 언급 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/weddingplanning` (대안: `r/korea` · `r/asianamerican` · `r/wedding`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 3/9 #25 발행과 같은 주.
**제목**
```
Bilingual vows when only half the room speaks Korean — what structure worked for you?
```
**본문**
```
We keep seeing couples run into the same snag: the vows are written in English, one side of the family follows, and the other side is handed a separate sheet or squints at a screen. For a bilingual wedding, the usual fix is a two-sided vow card — Korean on the front, English on the back, or both languages on each side — short enough to actually read at the ceremony.

A few things that seem to help:
- Three or four lines, not a page. Vows are read out loud; longer usually means rushing.
- Write the Korean and English as two versions of the same promise instead of a literal translation. "I promise to..." straight across often sounds stiff; a natural Korean sentence lands much better.
- Put the names and the date at the bottom of both sides, so the card doubles as a keepsake after the ceremony.
- Give each of you a card — same layout, your own words.

If you did a bilingual ceremony, what did you do: one card each, two languages on one side, or reading the translation afterwards? And did anyone print the Korean on the front and English on the back — did it feel natural to read off?
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 결혼 준비 담당자 커뮤니티라 상점 홍보에 엄격하다. **게시 전 서브레딧 규칙을 확인**하고, 홍보 성격이 문제가 되면 Disclosure 문단을 빼고 순수 조언 글로 압축해 올린다. 샵 언급은 "어디서 구하냐"는 댓글이 왔을 때만.
- `r/korea`에 올릴 경우 제목을 `Bilingual Korean–English wedding vows — Korean front, English back?`로 바꿔 같은 본문을 쓴다. 서브레딧 간 크로스포스트는 3~5일 간격, 각 규칙을 따로 확인.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음 — `Doljanchi`·`Doljabi`만 사용. 폐백 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English ceremony paper for a living — bilingual wedding vow cards are one of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "We keep seeing", "seem to help" 같은 일반적 서술만 사용.

### 글 2 — Facebook 국제커플 그룹 (예: `International Couples in Korea` · `Korean-American Couples` · `국제커플 웨딩`)

**이미지**: `promo/etsy/pin-26-baekil-doljanchi-favor-tags.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 3/14 #26 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Putting together the favor bags for a baby's Baek-il (100 days) or Doljanchi (first birthday) and want the thank-you tags to work for both families.

What goes on each tag:
• The baby's name in both scripts — 서아 · SEOA
• The date — 14 March 2027
• A short line in both languages — 감사합니다 · Thank you
• One motif that ties it together — a traditional knot (매듭), a lucky pouch (복주머니), or a rainbow (무지개)

A few practical things:
• Korean first, English underneath on the same tag — not two sets of tags for two sides of the family.
• 2×3.5 in is enough for a name and one line; smaller gets cramped once it is tied to a pouch.
• Baek-il (100 days) and Doljanchi (first birthday) are different occasions — the date and wording differ, so decide which one you are celebrating before printing. Some families do 100 days quietly and the first birthday bigger.

What did you put on your Baek-il or Doljanchi favors — a name-only tag, or a thank-you line? Looking for wording ideas.
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English ceremony paper for a living — Baek-il and Doljanchi favor tags are one of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 예시 이름 `서아`·`도윤`과 날짜는 샘플이며 실제 주문은 가족 이름·날짜로 조판된다는 점을 본문 흐름에서 분명히 했다.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-23)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop25.png`·`_panelcrop26.png`), 경계 크롭(`_boundary25.png`·`_boundary26.png`), 236×354 썸네일(`_thumb25.png`·`_thumb26.png`)로 재확인했다.
- **#25**: `Bilingual Wedding` 593.0px / `Vow Cards` 340.0px(한도 900), 한글 줄 612.4px(한도 900), 캡션 668.2px(한도 880), 패널 A 제목 484.0px, 카드 라벨 180.5·174.5px(한도 360), 인사 184.4·132.8px(한도 340), 서약 본문 218.6·220.6·276.9·232.3px(한도 340), 이름·날짜 줄 168.0·203.0px(한도 340), 패널 B 제목 308.0px, 단계 제목 155.8·139.8·113.2px·한글 69.0·26.2·26.2px·설명 222.2·217.8·206.6px(한도 260), 메모 381.2px(한도 800), 배지 `NO CANVA · WE TYPESET IT FOR YOU` 522.8px(한도 800), 하단 문구 575.4·442.2·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1390**). 패널(334~836)은 빈 한지 구간만 덮고, 아트 첫 물체(서약서 카드 윗변)는 y≈892에서 시작해 온전히 보인다(`_boundary25.png`로 확인).
- **#26**: `Baek-il & Doljanchi` 614.0px / `Thank-You Favor Tags` 712.5px(한도 900), 한글 줄 776.0px(한도 900), 캡션 670.0px(한도 880), 패널 A 제목 498.0px, 태그 캡션 165.6·223.0px, 이름 151.0·183.5px, 날짜 87.8·91.8px, 감사 문구 186.4·186.4px(한도 360), 패널 B 제목 352.0px, 모티프 라벨 196.9·166.1·120.6px(한도 260), 메모 464.0px(한도 800), 배지 `PRINTABLE · WE SET THE NAMES` 465.6px(한도 800), 하단 문구 760.2·556.4·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1390**). 패널(334~772)은 빈 한지 구간만 덮고, 아트 첫 물체(복주머니 윗부분)는 y≈853에서 시작해 온전히 보인다(`_boundary26.png`).
- **236×354 축소 가독성**: #25 헤드라인·한글 줄·`서약서 양면 레이아웃 · TWO-SIDED LAYOUT`·`주문 방법 · HOW IT WORKS`·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘. #26 헤드라인·한글 줄·`태그 한 장에 담는 것 · WHAT'S ON EACH TAG`·`세 가지 모티프 · THREE MOTIFS`·`PRINTABLE · WE SET THE NAMES`·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인).
- **아트 원본 검수**: 두 아트 원본 모두 글자·숫자·워터마크 없음(생성 직후 `read_file`로 확인). 864×1152.
- **모티프 아이콘**: 전통 매듭(고리·다이아몬드 매듭·술), 복주머니(몸통·금띠·매듭·술), 무지개(색동 6색 아치·구름) — Pillow로 4배수 작도 후 다운샘플링, 패널 크롭에서 확인.
- 금지·필수 표기 자체 점검(문서·스크립트 문자열·이미지 문구 전체): **신규 샵 개설 제안 0건** / 새 핀 두 장 이미지·제목·설명·ALT·커뮤니티 글에 **금액·세일·할인 숫자 0건** / `dol` 단독 영단어 토큰은 이 문서의 금지 규칙·검수 줄에만 등장(새 핀 이미지·제목·설명·ALT·태그·해시태그·커뮤니티 글에는 0건 — `Doljanchi`만 사용) / 폐백·`paebaek`·`pyebaek` 언급 0건(단, §3 표의 기존 핀 설명 줄에 한해 `paebaek / pyebaek` 병기) / `No Canva` 가치: 두 핀 배지·설명, 커뮤니티 글 디스클로저.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb25.png`·`_thumb26.png`·`_panelcrop25.png`·`_panelcrop26.png`·`_boundary25.png`·`_boundary26.png`)은 확인용으로만 쓰고 커밋하지 않는다(썸네일·패널 크롭은 스크립트가 재출력).

---

## 6. 핵심 파일 경로

- `promo/etsy/pin-25-bilingual-wedding-vow-cards.png` (핀 #25, 1000×1500)
- `promo/etsy/pin-26-baekil-doljanchi-favor-tags.png` (핀 #26, 1000×1500)
- `promo/etsy/source/compose_pin25.py` · `promo/etsy/source/compose_pin26.py` (재출력용)
- `promo/etsy/source/bilingual-wedding-vow-cards-art.png` · `promo/etsy/source/baekil-doljanchi-favor-tags-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin25_pin26_2026-12-23.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin23_pin24_2026-12-23.md`(#23·#24), `etsy_promo_pin21_pin22_2026-12-22.md`(#21·#22), `etsy_promo_pin19_pin20_2026-12-22.md`(#19·#20), `etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10), `etsy_january_pins_2026-12-16.md`(#8·#9)
- 즉시 등록용 리스팅 세트: `etsy-ready-pack/doljabi-prediction-game/listing.md`, `etsy-ready-pack/parents-appreciation-card/listing.md` (핀 #25·#26의 전용 리스팅 세트는 아직 없음)
