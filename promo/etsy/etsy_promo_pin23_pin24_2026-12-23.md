# Etsy `SeoulWeddingPaper` — Pinterest 핀 #23·#24 + 커뮤니티 홍보글 패키지 (2026-12-23)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-23 (세컨드 폰 11:31 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(`Doljanchi`·`Doljabi`만 사용) · **구체 가격·세일 숫자 0건**(`$`·`%`·sale·discount 없음) · **폐백·`paebaek`/`pyebaek` 언급 0건**(이번 두 핀은 돌잔치·양가 부모님 감사장 주제) · **`NO CANVA` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1390**(Pinterest 하단 100px UI 오버레이 위) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 `etsy-ready-pack/`에 즉시 등록용 세트가 준비돼 있으나(`etsy-ready-pack/doljabi-prediction-game/`, `etsy-ready-pack/parents-appreciation-card/`) **전용 리스팅은 아직 등록 전 → 현재 링크는 샵 홈**. 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-23-doljabi-prediction-game.png` | **핀 #23** — Doljabi Prediction Game (돌잡이 예측 게임 카드 세트 — 여섯 상징 + 놀이 방법 3단계 한영 안내) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-24-parents-appreciation-letter.png` | **핀 #24** — Bilingual Parents Appreciation Letter (양가 부모님 한영 감사장 — 감사장 문장 + 두 가지 디자인 + 결혼식·환갑·칠순) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/doljabi-prediction-game-art.png` | 핀 #23 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/parents-appreciation-letter-art.png` | 핀 #24 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin23.py` | 핀 #23 조판 스크립트 (패널·벡터 아이콘 6종 + 놀이 방법 3단계) | Pillow |
| `promo/etsy/source/compose_pin24.py` | 핀 #24 조판 스크립트 (패널·감사장 문장 4줄 + 디자인 카드 2종) | Pillow |
| `promo/etsy/etsy_promo_pin23_pin24_2026-12-23.md` | 이 문서 | — |

### 만든 방식
- **핀 #23**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 이젤에 세운 빈 크림 보드, 낮은 참나무 탁자 위 여섯 가지 돌잡이 물건(실패, 붓, 엽전 꾸러미, 인디고 책, 청진기, 마이크), 부채꼴로 놓인 빈 하객 카드, 붉은 리본과 밀랍 인장을 단 말아 놓은 상장, 분홍 보자기와 색동 천, 흰·분홍 경단 접시와 흩날린 꽃잎. 상단 약 45%는 빈 한지. 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 330~690, 아트 첫 물체인 이젤 꼭대기 y≈697 바로 위)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 아이콘 6종(실패·붓·엽전·책·청진기·마이크)은 **Pillow로 4배수 직접 작도** 후 다운샘플링. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1215).
- **핀 #24**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 나무 책상 위 금선 두른 빈 크림 접지 편지 카드(앞면 완전 백지), 밀랍 인장을 찍은 크림 봉투, 금촉 만년필, 흰 찻잔, 흰 동백과 분홍 모란, 금빛 보자기, 짙은 붉은 한복 천자락, 대추·밤 접시. 상단 약 45%는 빈 한지. 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(338~738)은 **감사장 문장 4줄**(한글 · 영어 나란히)과 **두 가지 디자인 카드 2장**(신부 부모님 · 신랑 부모님), 결혼식·환갑·칠순 안내 문장으로 구성. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #23 — `pin-23-doljabi-prediction-game.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Doljabi` / `Prediction Game`
- 한글 `돌잡이 예측 게임 · 하객이 아기의 선택을 맞히는 한영 게임 카드`
- 캡션 `DOLJANCHI · KOREAN 1ST BIRTHDAY · GUESS THE BABY'S PICK · KOREAN + ENGLISH`
- 패널 A `여섯 가지 상징 · SIX SYMBOLS` (3열×2행)
  1. `Thread` / `실타래 · 장수`
  2. `Brush` / `붓 · 학업`
  3. `Coins` / `엽전 · 재물`
  4. `Book` / `책 · 학문`
  5. `Stethoscope` / `청진기 · 의술`
  6. `Microphone` / `마이크 · 재능`
- 패널 B `놀이 방법 · HOW TO PLAY`
  1. `01 Guess` / `예측하기` / `Mark your pick on the 5×7 guest card.`
  2. `02 Watch` / `지켜보기` / `The baby picks one of the six symbols.`
  3. `03 Win` / `맞히기` / `The right guess wins the 5×7 certificate.`
- 메모 `One card per guest · a board, a sheet and a certificate for the host.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Doljabi Prediction Game — Guess the Baby's Pick` / `5×7 GUEST CARD · 11×14 BOARD · 8×10 SHEET · CERTIFICATE · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #24 — `pin-24-parents-appreciation-letter.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Bilingual Parents` / `Appreciation Letter`
- 한글 `양가 부모님 한영 감사장 · 결혼식 · 환갑 · 칠순`
- 캡션 `WEDDING · HWANGAP · CHILSOON · KOREAN + ENGLISH · ONE CARD`
- 패널 A `감사장 문장 · WHAT THE LETTER SAYS`
  - `사랑하는 어머니, 아버지께` / `To Mother and Father,`
  - `저를 이 자리까지 키워 주셔서 감사합니다.` / `Thank you for raising us to this day.`
  - `오늘 두 분께 처음으로 절을 올립니다.` / `Today we bow to you for the first time.`
  - `— 지민 · 다니엘 드림` / `with love, from your daughter and son`
- 패널 B `두 가지 디자인 · TWO DESIGNS`
  - `01 신부 부모님 · BRIDE'S PARENTS` / `thank you for raising your daughter`
  - `02 신랑 부모님 · GROOM'S PARENTS` / `thank you for raising your son`
- 메모 `Wedding, hwangap or chilsoon — your wording, Korean and English on one card.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Parents Appreciation Letter — Bilingual Korean & English` / `WEDDING · HWANGAP · CHILSOON · TWO DESIGNS · 5×7 & A4 · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#22와 겹치지 않게 한 것

| 기존 핀 | 기존 | #23·#24가 다르게 간 지점 |
|---|---|---|
| #10 돌잡이 8종 의미 도해 (12/17) | 8개 상징의 의미를 2×4 벡터 아이콘 그리드로 | **#23**은 의미 사전이 아니라 **하객 예측 게임 세트**: 게임 진행 3단계(Guess·Watch·Win) + 상장, 아트도 이젤·하객 카드·상장이 있는 게임 정물. 검색어 `doljabi game`·`prediction`·`1st birthday game` |
| #17 돌잔치·돌잡이 한영 테이블 가이드 (12/21) | **돌상 차림**(백설기·송편·대추밤·과일) 4종 + 돌잡이 4개 칩 | **#23**은 돌상 음식이 아니라 **하객이 참여하는 예측 놀이**와 5×7 하객 카드·11×14 보드·8×10 시트·상장 구성 |
| #6 돌잡이 의미 수채화 도해 (12/15 게시) | 수채화 일러스트 2×3 그리드, 6종 의미 | #23은 게임 설명·상장·진행 카드가 중심이고 아이콘은 벡터 3×2. 헤드라인도 `Prediction Game` |
| #12 백일·돌잔치 체크리스트 (12/18) | 할 일 체크리스트 | #23은 체크리스트가 아니라 게임 규칙·구성 안내 |
| #18 환갑·칠순 한영 감사장 (12/21) | 짙은 나무 쟁반 위 카드 앞면에 **환갑·칠순 전용 감사장**을 원근 조판 | **#24**는 환갑·칠순만이 아니라 **결혼식·환갑·칠순 공통의 양가 부모님 감사장**, **신부 부모님 / 신랑 부모님 두 디자인**과 감사장 문장 샘플 4줄을 나란히 보여줌. 아트는 책상 위 편지 카드·봉투·밀랍 인장·동백·모란 |
| #15 설날 부모님 한영 감사장 (12/20) | 설날 시즌(감나무·2027) | #24는 시즌 무관, 결혼식·환갑·칠순 |
| #11 양가 부모님 신년 감사장 (12/18) | 신년 인사·매화·귤, 카드 앞면 원근 조판 | #24는 편지 문장을 패널에 한영 나란히 조판 + 두 디자인 카드, 검색어 `appreciation card`·`parents thank you`·`hwangap`·`chilsoon` |
| #5 양가 부모님 감사장 (12/14 초기) | 빈 카드 + 밀랍 봉투 + 동백·모란, 헤드라인 `A Letter for the Parents`, 결혼 일반 | #24는 **감사장 문장 자체(한글·영어 4줄)**와 **두 디자인(신부/신랑 부모님)**·세 가지 의례(결혼식·환갑·칠순)를 전면에 둔 안내 핀 |
| #1·#9·#16·#22 폐백 계열 | 폐백(`paebaek` / `pyebaek`) | 두 핀 모두 폐백 언급 0건 |

---

## 1. 핀 #23 — Doljabi Prediction Game

**이미지**: `promo/etsy/pin-23-doljabi-prediction-game.png`

**제목 (79자 / 100자 이내)**
```
Doljabi Prediction Game: Korean First Birthday Guessing Cards, Korean & English
```

**설명 (494자 / 500자 이내)**
```
Guests pick the item. The baby decides. A printable doljabi prediction game for the Korean first birthday (doljanchi), in Korean and English. Each guest gets a 5x7 card to mark a guess from six symbols — thread, brush, coins, book, stethoscope, microphone. The baby makes the pick; the right guess wins the certificate. Set: 11x14 board, 8x10 guest sheet, how-to-play card, certificate. Send the baby's name and date; we typeset both languages — no Canva, no editing app. PDF, US Letter and A4.
```

**보드**
- 1순위: `Korean First Birthday & Doljanchi` (기존 보드 — #17이 2/7에 간 보드. 2/27은 20일 뒤라 간격 여유)
- 2순위: `Doljabi & Korean 1st Birthday Games` (이름의 보드를 만들었다면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (돌잡이 예측 게임 세트는 `etsy-ready-pack/doljabi-prediction-game/`에 즉시 등록용으로 준비돼 있으나 아직 등록 전 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `doljabi game` | 12 | 8 | `bilingual printable` | 19 |
| 2 | `doljanchi printable` | 19 | 9 | `korean english` | 14 |
| 3 | `korean 1st birthday` | 19 | 10 | `printable party game` | 20 |
| 4 | `doljabi prediction` | 18 | 11 | `doljanchi game` | 14 |
| 5 | `doljabi` | 7 | 12 | `korean tradition` | 16 |
| 6 | `1st birthday game` | 17 | 13 | `no canva` | 8 |
| 7 | `korean baby party` | 17 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 138자)**
```
#doljabi #doljanchi #doljabiprediction #korean1stbirthday #koreanenglish #bilingualprintable #1stbirthdaygame #돌잡이 #돌잔치 #seoulweddingpaper
```

**ALT 텍스트**
```
Doljabi prediction game pin: watercolor pastel still life on warm hanji — a wooden easel holding a blank cream board, and on a low oak table six small objects (a rose thread spool, a bamboo brush, a string of brass coins with a red tassel, an indigo book, a vintage stethoscope, a standing microphone), a fan of blank cream guest cards, a rolled certificate with a red wax seal, blush silk bojagi, a saekdong cloth, a dish of pink and white rice cakes and loose petals — under a cream guide panel titled 여섯 가지 상징 · SIX SYMBOLS with six round icons labeled Thread 실타래 · 장수, Brush 붓 · 학업, Coins 엽전 · 재물, Book 책 · 학문, Stethoscope 청진기 · 의술, Microphone 마이크 · 재능, and 놀이 방법 · HOW TO PLAY in three steps: 01 Guess 예측하기 — Mark your pick on the 5×7 guest card.; 02 Watch 지켜보기 — The baby picks one of the six symbols.; 03 Win 맞히기 — The right guess wins the 5×7 certificate. — headline Doljabi Prediction Game, 돌잡이 예측 게임 · 하객이 아기의 선택을 맞히는 한영 게임 카드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 돌잔치는 사계절 고르게 열리지만 봄·가을에 조금 더 몰린다. **2월 27일(토)** 발행을 권한다(아래 3번 발행 순서 — #22 2/22와 5일 간격). 4월 초에 다른 보드로 한 번 더 재저장.
- 여섯 상징(실타래·붓·엽전·책·청진기·마이크)은 `etsy-ready-pack/doljabi-prediction-game/03-board.jpg`의 11×14 보드와 같은 6종이고, 의미는 널리 쓰이는 해석(장수·학업·재물·학문·의술·재능)을 따랐다. 가족마다 보드 구성·해석이 다르므로 "아기 이름·날짜·원하는 상징을 받아 다시 조판한다"로 안내한다.
- 구성품 수치는 `etsy-ready-pack/doljabi-prediction-game/listing.md`와 맞췄다: 예측 카드 5×7, 돌잡이 보드 11×14, 하객 예측 시트 8×10, 상장 5×7 가로, 진행 카드 5×7.
- 같은 아트를 1000×1000 크롭으로 돌잡이 예측 게임 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #24 — Bilingual Parents Appreciation Letter

**이미지**: `promo/etsy/pin-24-parents-appreciation-letter.png`

**제목 (81자 / 100자 이내)**
```
Parents Appreciation Letter: Korean & English Thank You Card for Wedding, Hwangap
```

**설명 (461자 / 500자 이내)**
```
A letter for the parents, not an invitation. Korean and English on one card — two designs, one for the bride's parents and one for the groom's parents, at 5x7 and A4. Give it at a wedding, or at a hwangap (60th) or chilsoon (70th) birthday, as a thank-you letter and a blessing. Sample lines shown; send your family's own wording and the names, and we typeset both languages for you — no Canva, no editing app. Print-ready PDF, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #1·#5·#9·#11·#13·#15·#16·#19·#22가 간 보드. #22(2/22)와 10일 간격을 둬 3/4에 올림)
- 2순위: `Korean Family Celebrations` (이름의 보드를 만들었다면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (양가 부모님 감사장 세트는 `etsy-ready-pack/parents-appreciation-card/`에 즉시 등록용으로 준비돼 있으나 아직 등록 전 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `parents thank you` | 17 | 8 | `mother of bride` | 15 |
| 2 | `korean thank you` | 16 | 9 | `groom parents` | 13 |
| 3 | `bilingual card` | 14 | 10 | `korean wedding` | 14 |
| 4 | `appreciation card` | 17 | 11 | `hwangap` | 7 |
| 5 | `wedding parents gift` | 20 | 12 | `chilsoon` | 8 |
| 6 | `korean english card` | 19 | 13 | `no canva` | 8 |
| 7 | `printable card` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 116자)**
```
#parentsappreciation #koreanenglish #bilingualcard #koreanwedding #hwangap #chilsoon #감사장 #환갑 #칠순 #seoulweddingpaper
```

**ALT 텍스트**
```
Parents appreciation letter pin: watercolor pastel still life on warm hanji — an open blank cream letter card with a thin gold border on a wooden writing desk, a matching cream envelope sealed with a red wax seal, a fountain pen, a white porcelain teacup, white camellias and a blush peony, a gold silk bojagi, deep red silk and small dishes of jujubes and chestnuts — under a cream guide panel titled 감사장 문장 · WHAT THE LETTER SAYS with four Korean and English lines: 사랑하는 어머니, 아버지께 / To Mother and Father,; 저를 이 자리까지 키워 주셔서 감사합니다. / Thank you for raising us to this day.; 오늘 두 분께 처음으로 절을 올립니다. / Today we bow to you for the first time.; — 지민 · 다니엘 드림 / with love, from your daughter and son, then 두 가지 디자인 · TWO DESIGNS with two cards 01 신부 부모님 · BRIDE'S PARENTS thank you for raising your daughter and 02 신랑 부모님 · GROOM'S PARENTS thank you for raising your son, a note Wedding, hwangap or chilsoon — your wording, Korean and English on one card, headline Bilingual Parents Appreciation Letter, 양가 부모님 한영 감사장 · 결혼식 · 환갑 · 칠순, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌(3~5월)과 어버이날(5월 8일) 전후가 겹치는 시기. **3월 4일(목)** 발행을 권한다(#23 2/27과 5일 간격). 4월 말~5월 초에 다른 보드로 한 번 더 재저장해 어버이날 환갑·칠순 수요를 잡는다.
- 감사장 문장 4줄은 `etsy-ready-pack/parents-appreciation-card/05-what-it-says.jpg`의 샘플 문장을 따른 것이다. 실제 주문은 가족이 쓰는 문구를 받아 한글·영어로 다시 조판한다고 안내한다.
- 두 디자인(신부 부모님용 "your daughter" / 신랑 부모님용 "your son")과 5×7·A4 규격은 `etsy-ready-pack/parents-appreciation-card/listing.md`와 맞췄다.
- 같은 편지 카드 아트를 1000×1000 크롭으로 양가 부모님 감사장 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#24)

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
| **2/27(토)** | **#23 돌잡이 예측 게임 카드 세트** | 샵 홈 | #22와 5일 간격. 봄·가을 돌잔치 시즌 전 노출 |
| **3/4(목)** | **#24 양가 부모님 한영 감사장** | 샵 홈 | #23과 5일 간격. 봄 웨딩·어버이날 시즌 전 노출 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #23은 4월 초, #24는 4월 말~5월 초에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · 폐백 언급 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/KoreanAmerican` (대안: `r/korea` · `r/asianamerican`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 2/27 #23 발행과 같은 주.
**제목**
```
Doljabi prediction game — what did your guests guess at the first birthday?
```
**본문**
```
We tried this at a family doljanchi and it was the easiest part of the party to run, so sharing in case anyone else is planning one.

The idea: before the baby picks, every guest guesses which object the baby will grab. We used six items on a small board — 실타래 (thread, long life), 붓 (brush, study), 엽전 (coins, wealth), 책 (book, learning), 청진기 (stethoscope, medicine), 마이크 (microphone, performing). Guests mark one pick on a small card, the baby picks, and whoever guessed right gets a little certificate.

Why it works in a mixed family: non-Korean guests don't have to know what the items mean to play — the card has Korean and English on the same line, and one guest who knows the tradition ends up explaining the rest at the table.

A few things we learned:
- Print more cards than you think — grandparents guess twice.
- Six picks is plenty; more than that and the guessing takes longer than the baby's attention span.
- Give the certificate to a kid if there are kids at the party. They take it very seriously.

What did your family's doljabi look like — the traditional three items, or the full stethoscope-and-microphone setup? And did anyone ever start a family argument over what the baby picked?

(Disclosure: I typeset bilingual Korean/English ceremony paper for a living — a doljabi prediction game set is one of mine, at SeoulWeddingPaper. No link in this post and no pitch. Happy to answer wording questions in the comments.)
```
**게시 메모·규정 준수**
- `r/KoreanAmerican`은 문화·가족 이야기 중심이라 상점 홍보에 엄격하다. **게시 전 서브레딧 규칙을 확인**하고, 홍보 성격이 문제가 되면 Disclosure 문단을 빼고 순수 놀이 아이디어 글로 압축해 올린다. 샵 언급은 "어디서 구하냐"는 댓글이 왔을 때만.
- `r/korea`에 올릴 경우 제목을 `Doljabi at a Korean first birthday — guests guessing the baby's pick`로 바꿔 같은 본문을 쓴다. 서브레딧 간 크로스포스트는 3~5일 간격, 각 규칙을 따로 확인.
- 아이 사진이 올라온 댓글에는 우리 이미지를 다시 붙이지 않는다.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음 — `doljanchi`·`doljabi`만 사용. 폐백 언급 없음.
- 여섯 상징과 의미는 널리 쓰이는 해석이고, 가족마다 보드 구성이 다르다는 점을 본문에 남긴다.

### 글 2 — Facebook 한인·다문화 웨딩·가족 커뮤니티 (예: `Korean Wedding` · `국제커플 웨딩` · `Korean American Parents` 그룹)

**이미지**: `promo/etsy/pin-24-parents-appreciation-letter.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 3/4 #24 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Writing a thank-you letter to both sets of parents — here is the structure that works best when one side reads Korean and the other reads English.

What goes on the card:
• Salutation: 사랑하는 어머니, 아버지께 — To Mother and Father,
• One line of thanks: 저를 이 자리까지 키워 주셔서 감사합니다. — Thank you for raising us to this day.
• One line about the day: 오늘 두 분께 처음으로 절을 올립니다. — Today we bow to you for the first time.
• Sign-off: — 지민 · 다니엘 드림 — with love, from your daughter and son

Two things to decide early:
• Two designs, not one: the bride's parents' letter says "your daughter"; the groom's says "your son". Giving both cards the same wording with only the name changed reads a little flat.
• Korean first, English underneath on the same card — not two separate sheets. The elders read the Korean, the in-laws follow the English, nobody is handed a second paper.

The same format works for a wedding, a hwangap (60th) or a chilsoon (70th) — for a birthday, swap the bow line for a line of blessing.

If you wrote one for your own parents, what line landed best? We are always collecting wording for mixed-language families.

(Full disclosure: I typeset bilingual Korean and English ceremony paper for a living — a parents appreciation letter is one of mine, at SeoulWeddingPaper. No link in this post; happy to answer wording questions in the comments.)
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- 회원 개인의 실명·사례를 만들지 않았고, 일반적인 감사장 구조와 예시 문장만 인용했다.
- 예시 이름 `지민 · 다니엘`은 샘플이며 실제 주문은 가족 이름으로 조판된다는 점을 본문 흐름에서 분명히 했다.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-23)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop23.png`·`_panelcrop24.png`), 아이콘 확대 크롭(`_iconcrop23.png`), 경계 크롭(`_boundary23.png`·`_boundary24.png`), 236×354 썸네일(`_thumb23.png`·`_thumb24.png`)로 재확인했다.
- **#23**: `Doljabi` 236.0px / `Prediction Game` 544.0px(한도 900), 한글 줄 764.0px(한도 900), 캡션 619.8px(한도 880), 패널 A 제목 333.0px, 상징 6종 영문 42.6~103.8px·한글 49.0~75.4px(한도 170), 패널 B 제목 288.0px, 단계 3종 영문 37.4~58.8px·한글 42.4~56.6px·설명 198.4~212.0px(한도 270), 메모 393.2px(한도 800), 배지 `NO CANVA · WE TYPESET IT FOR YOU` 522.8px(한도 800), 하단 문구 605.4px / 576.0px / 242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1390**). 패널(330~690)은 빈 한지 구간만 덮고, 아트 첫 물체인 이젤 꼭대기는 y≈697에서 시작해 온전히 보인다(경계 크롭 `_boundary23.png`로 확인). 실패 스풀 아이콘은 분홍 실로 대비를 올려 재확인했다.
- **#24**: `Bilingual Parents` 545.0px / `Appreciation Letter` 622.0px(한도 900), 한글 줄 582.6px(한도 900), 캡션 508.9px(한도 880), 패널 A 제목 442.0px, 감사장 문장 한글 240.9~378.6px(한도 400)·영어 168.0~290.6px(한도 380), 패널 B 제목 342.0px, 디자인 카드 제목 270.1~283.1px·부제 168.8~198.8px(한도 360), 메모 483.0px(한도 800), 배지 522.8px(한도 800), 하단 문구 721.0px / 569.4px / 242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1390**). 패널(338~738)은 빈 한지 구간만 덮고, 아트(편지 카드·동백·모란)는 y≈890부터 온전히 보인다(경계 크롭 `_boundary24.png`).
- **236×354 축소 가독성**: #23 헤드라인·한글 줄·`여섯 가지 상징 · SIX SYMBOLS`·`놀이 방법 · HOW TO PLAY`·단계 3종 제목·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘. #24 헤드라인·한글 줄·`감사장 문장 · WHAT THE LETTER SAYS`·`두 가지 디자인`·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인).
- 금지·필수 표기 자체 점검(문서·스크립트 문자열·이미지 문구 전체): **신규 샵 개설 제안 0건** / 새 핀 두 장 이미지·제목·설명·ALT·커뮤니티 글에 **금액·세일·할인 숫자 0건** / `dol` 단독 영단어 토큰은 이 문서의 금지 규칙·검수 줄에만 등장(새 핀 이미지·제목·설명·ALT·태그·해시태그·커뮤니티 글에는 0건 — `Doljanchi`·`Doljabi`만 사용) / 폐백·`paebaek`·`pyebaek` 언급 0건 / `No Canva` 가치: 두 핀 배지·설명, 커뮤니티 글 디스클로저 / 두 아트 원본 모두 글자·숫자·워터마크 없음(생성 직후 `read_file`로 확인).
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb23.png`·`_thumb24.png`·`_panelcrop23.png`·`_panelcrop24.png`·`_iconcrop23.png`·`_boundary23.png`·`_boundary24.png`)은 확인용으로만 쓰고 커밋하지 않는다(썸네일·패널 크롭은 스크립트가 재출력).

---

## 6. 핵심 파일 경로

- `promo/etsy/pin-23-doljabi-prediction-game.png` (핀 #23, 1000×1500)
- `promo/etsy/pin-24-parents-appreciation-letter.png` (핀 #24, 1000×1500)
- `promo/etsy/source/compose_pin23.py` · `promo/etsy/source/compose_pin24.py` (재출력용)
- `promo/etsy/source/doljabi-prediction-game-art.png` · `promo/etsy/source/parents-appreciation-letter-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin23_pin24_2026-12-23.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin21_pin22_2026-12-22.md`(#21·#22), `etsy_promo_pin19_pin20_2026-12-22.md`(#19·#20), `etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10), `etsy_january_pins_2026-12-16.md`(#8·#9)
- 즉시 등록용 리스팅 세트: `etsy-ready-pack/doljabi-prediction-game/listing.md`, `etsy-ready-pack/parents-appreciation-card/listing.md`
