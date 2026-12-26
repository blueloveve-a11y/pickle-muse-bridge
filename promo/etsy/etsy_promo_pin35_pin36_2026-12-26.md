# Etsy `SeoulWeddingPaper` — Pinterest 핀 #35·#36 + 커뮤니티 홍보글 패키지 (2026-12-26)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-26 (세컨드 폰 11:39 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(이번 두 핀·본문 모두 사용 안 함) · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **`paebaek`/`pyebaek`은 항상 두 표기 병기**(핀 #36·커뮤니티 글) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-35-korean-wedding-toast-speech-cards.png` | **핀 #35** — Korean Wedding Toast & Speech Cards (한영 혼주 인사말 샘플 카드 + 결혼식 인사 3장 — 누가 말하나) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-36-bilingual-korean-wedding-terms-glossary.png` | **핀 #36** — Korean Wedding Terms: Bilingual Glossary Card (핵심 용어 8개 한영 용어 미니 가이드) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/wedding-toast-speech-art.png` | 핀 #35 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/korean-wedding-terms-art.png` | 핀 #36 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin35.py` | 핀 #35 조판 스크립트 (패널·샘플 인사 카드 + 인사 3장 박스) | Pillow |
| `promo/etsy/source/compose_pin36.py` | 핀 #36 조판 스크립트 (패널·용어 8개 2열 4행) | Pillow |
| `promo/etsy/etsy_promo_pin35_pin36_2026-12-26.md` | 이 문서 | — |

### 만든 방식
- **핀 #35**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 펼쳐 놓은 빈 인사 카드를 얹은 나무 강단(렉턴), 빈티지 놋쇠 스탠드 마이크, 청자 찻잔의 보리차, 접어 놓은 아이보리 냅킨 위 금색 펜, 흰 사기 접시의 금반지 두 개, 흰 동백과 연분홍 작약을 꽂은 흰 도자기 화병, 연분홍 실크 리본이 놓인 밝은 나무 테이블. 상단은 빈 한지(아트 y=423까지). 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~646)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **혼주 인사말 샘플 카드**(SAMPLE CARD · 혼주 인사말 · HOST'S WELCOME — 한글 두 줄·영문 두 줄·발화 안내 한 줄)와 **결혼식 인사 3장**(혼주 인사말 · 축사 · 신랑·신부 인사 — 각각 누가·시간·한 줄 설명)을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1215).
- **핀 #36**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 낮은 전통 나무 공부상 위에 펼쳐 놓은 빈 한지 책, 벼루와 놋쇠 받침 위 붓, 접어 놓은 아이보리 비단 천, 나무로 깎은 기러기(혼례 기러기), 연분홍 매화 가지를 꽂은 흰 도자기 화병, 복숭아빛 초가 꽂힌 놋쇠 촛대, 청자 접시에 담긴 대추와 밤. 상단 절반은 빈 한지(아트 y=536까지). 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(y 334~718)에는 **핵심 용어 8개**를 2열 4행으로 넣었다: 혼주 · 상견례 · 예단 · 함 · 폐백(PAEBAEK · PYEBAEK) · 피로연 · 예물 · 혼인서약 — 각각 한글 용어·로마자·한글 뜻·영문 뜻. 예단(신부 집 → 신랑 집)과 함(신랑 집 → 신부 집)은 화살표로 방향을 표시했다. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #35 — `pin-35-korean-wedding-toast-speech-cards.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding Toast` / `& Speech Cards`
- 한글 `혼주 인사말 · 축사 — 결혼식 한영 인사 카드`
- 캡션 `HOST'S WELCOME · CONGRATULATORY SPEECH · COUPLE'S THANKS · KOREAN + ENGLISH · PRINTABLE`
- 패널 A `혼주 인사말 샘플 · HOST'S WELCOME`
  - 샘플 카드 머리 `SAMPLE CARD · 혼주 인사말 · HOST'S WELCOME`
  - `바쁘신 중에도 귀한 걸음 해 주신 여러분께 양가를 대표해 깊이 감사드립니다.`
  - `두 사람이 서로 아끼며 살아가도록 따뜻한 눈으로 지켜봐 주십시오.`
  - `On behalf of both families, thank you for joining us on this happy day.`
  - `Please watch over the two of them as they begin their life together.`
  - `1–2 min · by the groom's or bride's father (or mother), for both families`
- 패널 B `결혼식 인사 3장 · WHO SPEAKS`
  - `혼주 인사말` / `HOST'S WELCOME` / `신랑 측·신부 측 아버지(어머니) · 1~2분` / `Parents speak for both families`
  - `축사` / `CONGRATULATORY SPEECH` / `어른·선배·친구 대표 · 2~3분` / `An elder or friend gives a blessing`
  - `신랑·신부 인사` / `COUPLE'S THANKS` / `두 사람이 함께 · 30초~1분` / `Short thanks before the exit`
- 메모 두 줄
  - `이름·호칭·인사말을 주시면 한글·영문 카드로 다시 조판합니다.`
  - `Send your names, roles and lines — we typeset both cards in Korean and English.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Toast & Speech Cards` / `HOST'S WELCOME · CONGRATULATORY SPEECH · COUPLE'S THANKS · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #36 — `pin-36-bilingual-korean-wedding-terms-glossary.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding Terms` / `Bilingual Glossary Card`
- 한글 `한영 전통 혼례 용어 미니 가이드 — 뜻과 방향을 한눈에`
- 캡션 `8 KEY TERMS · ROMANIZATION · ENGLISH MEANING · KOREAN + ENGLISH · PRINTABLE`
- 패널 `핵심 용어 8개 · KEY TERMS` (2열 4행 — 왼쪽 열 4개, 오른쪽 열 4개)
  - `혼주` `HONJU` / `남녀 양가 부모 — 예식을 주관하는 분` / `Parents of the bride and groom, hosts of the wedding`
  - `상견례` `SANGGYEONRYE` / `결혼 전 양가 가족이 처음으로 인사하는 자리` / `First formal meeting of both families before the wedding`
  - `예단` `YEDAN` / `신부 집 → 신랑 집으로 보내는 예` / `Gifts sent from the bride's family to the groom's family`
  - `함` `HAM` / `신랑 집 → 신부 집으로 보내는 예물 상자` / `Gift box sent from the groom's family to the bride's family`
  - `폐백` `PAEBAEK · PYEBAEK` / `예식 뒤 신랑·신부가 어른들께 올리는 첫 절` / `Post-ceremony bows to the elders by the bride and groom`
  - `피로연` `PIROYEON` / `예식 뒤 하객을 맞아 대접하는 식사` / `Reception meal served after the ceremony`
  - `예물` `YEMUL` / `신랑·신부가 서로 주고받는 예 — 반지·시계 등` / `Gifts the couple exchange with each other — rings, watches`
  - `혼인서약` `HONIN SEOYAK` / `신랑·신부가 직접 낭독하는 결혼의 약속` / `The marriage vows the couple reads aloud`
- 메모 두 줄
  - `로마자 표기: Revised Romanization · 용어와 순서는 지역과 집안에 따라 다릅니다.`
  - `Romanisation follows the Revised Romanization system — customs differ by region and family.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Terms — Bilingual Glossary Card` / `8 KEY TERMS · ROMANIZATION · ENGLISH MEANING · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#34와 겹치지 않게 한 것 (추천안 교체 사유 포함)

브리프의 추천 테마를 기존 핀 #1~#34와 먼저 대조했다. **#35는 추천 2안 중 1안(혼주 인사말·축사 카드)을 채택**했고, **#36은 추천 2안을 모두 그대로 쓰지 못해 "용어 미니 가이드(glossary)"만 떼어 새로 확정**했다.

| 추천안 / 확정 | 대조 결과 | 결정 |
|---|---|---|
| **#35-A** 혼주 인사말·축사 카드 (Toasts & Speech Cards) | #21은 환갑·칠순 **생신상·가족 토스트**(생일 잔치), #25는 신랑·신부 **혼인서약서**(당사자 서약), #34는 **상견례** 자리 카드, #13은 **설날 덕담** 카드 — 결혼식 당일 **혼주 인사말·축사**를 다룬 핀은 없다(#1~#34 중 0건). | **채택 (#35)** |
| **#35-B** 웰컴 사인·좌석 배치도 (Welcome Sign & Seating Chart) | #27에 **웰컴 사인·테이블 사인**이 이미 들어 있고, #29가 **한영 좌석 배치표·에스코트 카드**를 통째로 다룬다. | 기존과 겹쳐 제외 |
| **#36-A** 백일·돌 답례품 태그·감사 카드 (Favor Tags) | #26이 `백일·돌잔치 답례품 감사 태그`(Baek-il & Doljanchi Thank-You Favor Tags)를 그대로 다룬다. | 기존과 겹쳐 제외 |
| **#36-B** 전통 예식 순서지·용어 미니 가이드 | "순서지" 부분은 #27 `한영 결혼식 식순지`(Ceremony Program)와 겹친다. 그러나 **혼례 용어 자체를 한영으로 풀이한 미니 가이드**는 #1~#34에 없다(#31은 보자기·예단·함 **포장** 안내, #16·#22·#9·#1은 **폐백 절차** 안내, #34는 **상견례 진행**, #33은 **피로연 메뉴**). | **"용어 미니 가이드" 부분만 채택 (#36)** |

| 기존 핀 | 기존 | #35·#36이 다르게 간 지점 |
|---|---|---|
| #34 상견례 진행·양가 자리 카드 · #29 좌석 배치표·에스코트 카드 · #27 식순지·테이블/웰컴 사인 · #25 혼인서약서 | 결혼식 당일 자리·식순·서약 인쇄물 | **#35**는 좌석·식순이 아니라 **말(인사·축사 원고)**, **#36**은 인쇄물 종류가 아니라 **혼례 용어 자체의 뜻과 방향** — 겹침 0 |
| #31 보자기·예단·함·답례품 포장 가이드 · #16·#22·#9·#1 폐백(Paebaek / Pyebaek) 가이드 | 결혼 선물 포장·폐백 절차 | 두 핀 모두 포장·절차 설명 없음 — #36은 용어 8개 각각 **한 줄 정의**만 두었고, 폐백은 절차 없이 한 줄 정의(Paebaek · Pyebaek 병기)만 |
| #21 환갑·칠순 생신상·가족 토스트 · #24·#18·#15·#11 양가 부모님 감사장 | 생신 잔치·감사장 | #35는 생신·감사장과 무관한 **결혼식 당일 혼주 인사말·축사** |
| #33 피로연 메뉴판·음식 이름표 | 피로연 상차림 | #36은 피로연을 용어 한 줄로만 정의, 메뉴·음식 없음 |
| #17·#23·#30·#26·#20·#12·#14·#28·#10·#6·#4 백일·돌잔치 핀 | 아기 의례 | 두 핀 모두 아기 의례와 무관 — `dol` 계열 표기 자체가 없음 |
| (기존 없음) 혼주 인사말·축사 / 혼례 용어집 | — | **새 테마 2종**: `혼주 인사말`·`축사`·`wedding toast`·`speech card`와 `wedding glossary`·`wedding terms`·`yedan`·`ham`이 처음으로 헤드라인에 등장 |

---

## 1. 핀 #35 — Korean Wedding Toast & Speech Cards

**이미지**: `promo/etsy/pin-35-korean-wedding-toast-speech-cards.png`

**제목 (92자 / 100자 이내)**
```
Korean Wedding Toast & Speech Cards, Bilingual Host & Couple Cards, Korean English Printable
```

**설명 (390자 / 500자 이내)**
```
Bilingual Korean-English speech cards for a Korean wedding day. A sample host's welcome card (혼주 인사말) plus three speaker cards — host's welcome, congratulatory speech and the couple's thanks — each with who speaks and how long. Send your names, roles and lines; we typeset both languages for you. No Canva, no editing app. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #34가 4/23에 간 보드. 4/28 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `wedding speech card` | 19 | 8 | `wedding speech` | 14 |
| 2 | `korean wedding toast` | 20 | 9 | `speech card` | 11 |
| 3 | `host welcome card` | 17 | 10 | `korean wedding card` | 19 |
| 4 | `wedding toast` | 13 | 11 | `groom father speech` | 19 |
| 5 | `korean wedding` | 14 | 12 | `bride father speech` | 19 |
| 6 | `korean english` | 14 | 13 | `no canva` | 8 |
| 7 | `bilingual wedding` | 17 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 147자)**
```
#koreanwedding #weddingtoast #weddingspeech #hostwelcome #bilingualwedding #koreanenglish #koreanweddingcards #혼주인사말 #축사 #한영인사카드 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(390자)에 해시태그(147자)를 그대로 붙이면 537자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고 붙인다(322+147=469자).

**ALT 텍스트**
```
Korean wedding toast and speech cards pin: watercolor still life on warm hanji — a wooden lectern holding a blank open speech card, a vintage brass standing microphone, a celadon cup of barley tea, a gold pen resting on a folded ivory napkin, two gold rings on a white ceramic dish, a white porcelain vase of white camellias and pale blush peonies, and a blush silk ribbon on a light wooden table — under a cream guide panel titled 혼주 인사말 샘플 · HOST'S WELCOME with a sample card: SAMPLE CARD · 혼주 인사말 · HOST'S WELCOME — 바쁘신 중에도 귀한 걸음 해 주신 여러분께 양가를 대표해 깊이 감사드립니다. / 두 사람이 서로 아끼며 살아가도록 따뜻한 눈으로 지켜봐 주십시오. / On behalf of both families, thank you for joining us on this happy day. / Please watch over the two of them as they begin their life together. / 1–2 min · by the groom's or bride's father (or mother), for both families — then 결혼식 인사 3장 · WHO SPEAKS with three cards: 혼주 인사말 HOST'S WELCOME — 신랑 측·신부 측 아버지(어머니) · 1~2분 — Parents speak for both families; 축사 CONGRATULATORY SPEECH — 어른·선배·친구 대표 · 2~3분 — An elder or friend gives a blessing; 신랑·신부 인사 COUPLE'S THANKS — 두 사람이 함께 · 30초~1분 — Short thanks before the exit — a note 이름·호칭·인사말을 주시면 한글·영문 카드로 다시 조판합니다. / Send your names, roles and lines — we typeset both cards in Korean and English., headline Korean Wedding Toast & Speech Cards, 혼주 인사말 · 축사 — 결혼식 한영 인사 카드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌(3~5월) 막판에 맞는 인사·축사 소재. **4월 28일(수)** 발행을 권한다(#34 4/23과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(혼주 인사말 샘플 카드 1종·인사 3장 카드·한글/영문 병기·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모**: 주례 없는 결혼식에서는 신랑 측 또는 신부 측 아버지(어머니·양가 대표도 가능)가 양가를 대표해 혼주 인사를 하며 1~2분이 권장 길이다. 축사(덕담)는 어른·선배·친구 대표가 2~3분, 신랑·신부의 감사 인사는 행진 직전 30초~1분이 일반적이다(2026-12-26 공개 가이드 교차 확인: omusician.com `결혼식감사인사말`, ssumday.com `혼주 인사말`, dearmio.com `주례 없는 결혼식 부모님 덕담`). 혼주 인사 구성은 ① 하객 감사 ② 소개 ③ 덕담 한두 마디 ④ 마무리 감사 순. 샘플 문구는 예시이며 실제 주문은 이름·호칭·문구를 받아 다시 조판한다고 안내한다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #36 — Korean Wedding Terms: Bilingual Glossary Card

**이미지**: `promo/etsy/pin-36-bilingual-korean-wedding-terms-glossary.png`

**제목 (92자 / 100자 이내)**
```
Korean Wedding Terms Glossary Card, Bilingual Korean English Ceremony Words, Printable Guide
```

**설명 (457자 / 500자 이내)**
```
Bilingual Korean-English glossary card for a Korean wedding: eight key terms — honju, sanggyeonrye, yedan, ham, paebaek / pyebaek, piroyeon, yemul and honin seoyak — each with the Korean word, romanisation and a plain English meaning. Yedan is sent from the bride's family to the groom's family and ham the other way. Send the terms you want; we typeset the card. No Canva, no editing app. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #35가 4/28에 간 보드. 5/3 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding terms` | 20 | 8 | `glossary card` | 13 |
| 2 | `wedding glossary` | 16 | 9 | `korean glossary` | 15 |
| 3 | `korean wedding words` | 20 | 10 | `sanggyeonrye` | 12 |
| 4 | `bilingual wedding` | 17 | 11 | `yedan` | 5 |
| 5 | `korean english` | 14 | 12 | `paebaek pyebaek` | 15 |
| 6 | `korean wedding` | 14 | 13 | `no canva` | 8 |
| 7 | `wedding terms` | 13 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 145자)**
```
#koreanwedding #weddingterms #glossary #koreanenglish #bilingualwedding #koreantraditions #yedan #paebaekpyebaek #한영혼례용어 #전통혼례 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(457자)에 해시태그(145자)를 그대로 붙이면 602자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(389자) 아래 짧은 해시태그 세트(94자)를 붙이면 483자로 500자 안에 든다 — `#koreanwedding #weddingglossary #koreanenglish #yedan #paebaekpyebaek #혼례용어 #seoulweddingpaper`

**ALT 텍스트**
```
Korean wedding terms glossary card pin: watercolor still life on warm hanji — a low traditional Korean study desk with an open blank hanji book, a dark ink stone and a calligraphy brush on a small brass rest, a folded ivory silk cloth, a carved wooden goose, a white porcelain vase of pale plum blossom, a brass candle holder with a peach candle, and a celadon dish of jujubes and chestnuts — under a cream guide panel titled 핵심 용어 8개 · KEY TERMS listing eight terms in two columns: 혼주 HONJU — 남녀 양가 부모 — 예식을 주관하는 분 — Parents of the bride and groom, hosts of the wedding; 상견례 SANGGYEONRYE — 결혼 전 양가 가족이 처음으로 인사하는 자리 — First formal meeting of both families before the wedding; 예단 YEDAN — 신부 집 → 신랑 집으로 보내는 예 — Gifts sent from the bride's family to the groom's family; 함 HAM — 신랑 집 → 신부 집으로 보내는 예물 상자 — Gift box sent from the groom's family to the bride's family; 폐백 PAEBAEK · PYEBAEK — 예식 뒤 신랑·신부가 어른들께 올리는 첫 절 — Post-ceremony bows to the elders by the bride and groom; 피로연 PIROYEON — 예식 뒤 하객을 맞아 대접하는 식사 — Reception meal served after the ceremony; 예물 YEMUL — 신랑·신부가 서로 주고받는 예 — 반지·시계 등 — Gifts the couple exchange with each other — rings, watches; 혼인서약 HONIN SEOYAK — 신랑·신부가 직접 낭독하는 결혼의 약속 — The marriage vows the couple reads aloud — a note 로마자 표기: Revised Romanization · 용어와 순서는 지역과 집안에 따라 다릅니다. / Romanisation follows the Revised Romanization system — customs differ by region and family., headline Korean Wedding Terms — Bilingual Glossary Card, 한영 전통 혼례 용어 미니 가이드 — 뜻과 방향을 한눈에, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 국제커플·이중언어 하객이 있는 봄 웨딩 시즌에 맞는 용어 안내 소재. **5월 3일(월)** 발행을 권한다(#35 4/28과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(용어 8개 한영 미니 가이드 카드 1종·로마자 병기·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(방향·용어 재확인)**: 예단(禮緞)은 **신부 집 → 신랑 집**, 함(函)은 **신랑 집 → 신부 집**으로 보내는 예물 상자(혼서지·채단을 담음). 예물(禮物)은 신랑·신부가 **서로 주고받는** 물건(반지·시계 등)이라 예단과 구분된다. 폐백(幣帛, `Paebaek` / `Pyebaek`)은 예식 뒤 신랑·신부(전통적으로는 신부)가 시댁·양가 어른들께 올리는 첫 절. 피로연은 예식 뒤 하객을 대접하는 식사, 혼주는 양가 부모, 상견례는 결혼 전 양가 첫 공식 만남, 혼인서약은 신랑·신부가 낭독하는 결혼의 약속(2026-12-26 교차 확인: 한국민족문화대백과사전 `폐백`, 국립국어원 우리말샘 `예단비`·`함진아비`, wedding-expo.kr `예물·예단·함·폐백 Q&A`, yugacrew.com `폐백 뜻·예단 예물 차이`). 지역·집안에 따라 다를 수 있다는 점을 핀 하단 메모에 명시했다.
- 로마자 표기는 국어의 로마자 표기법(Revised Romanization)을 따랐다(혼주 honju, 상견례 sanggyeonrye, 예단 yedan, 함 ham, 폐백 paebaek / pyebaek, 피로연 piroyeon, 예물 yemul, 혼인서약 honin seoyak).
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#36)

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
| **4/28(수)** | **#35 혼주 인사말·축사 한영 카드** | 샵 홈 | #34와 5일 간격. 봄 웨딩 시즌 — 인사·축사 |
| **5/3(월)** | **#36 한영 전통 혼례 용어 미니 가이드** | 샵 홈 | #35와 5일 간격. 봄 웨딩 시즌 — 용어 안내 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36은 가을 웨딩 시즌(9~10월)에, #32는 가을(9~10월)에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `paebaek`/`pyebaek`은 항상 병기 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 4/28 #35 발행과 같은 주.
**제목**
```
Non-Korean guests at the wedding — how did your parents word their welcome in two languages?
```
**본문**
```
For anyone planning a wedding with Korean and non-Korean guests on both sides: the part we get asked about most is the parents' welcome — the 혼주 인사말 (honju insamal) — and the congratulatory speech (축사, chuksa).

A host's welcome that works in two languages usually has four short parts:
- Thanks to the guests, on behalf of both families
- Who is speaking — "I am the father of the bride, ___"
- One blessing for the couple — one sentence is plenty
- Thanks again, and an invitation to the meal

A few things that help bilingual guests follow along:
- One speaker, both languages: say each part in Korean, then the same part in English — not the whole speech in Korean followed by the whole speech in English.
- Keep the Korean and English lines the same length in meaning, so nobody needs a translator.
- 1–2 minutes for the host's welcome is common; a congratulatory speech from an elder or friend runs 2–3 minutes.
- A short thank-you from the couple before they walk out (30 seconds–1 minute) is a nice way to close.

If your parents gave a welcome at a bilingual wedding: did they speak both languages themselves, or did someone translate?
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 벤더 자기홍보 규칙이 따로 있으니 **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고**, 메인에는 Disclosure 문단을 빼고 질문 중심으로 올린다. `r/AsianAmerican`에 올릴 경우 제목을 `Korean wedding speeches in two languages — did your parents speak both or did someone translate?`로 바꿔 같은 본문을 쓴다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. `paebaek`/`pyebaek` 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding speech cards for a living — host's welcome and congratulatory speech cards are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "we get asked about most", "is common" 같은 일반적 서술만 사용.

### 글 2 — Facebook 국제커플·한인 가족 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-36-bilingual-korean-wedding-terms-glossary.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 5/3 #36 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
A small thing that trips up a lot of couples planning a Korean wedding with guests from two cultures: the words for the gifts, because two of them go in opposite directions.

• 예단 (yedan) — gifts sent from the bride's family to the groom's family.
• 함 (ham) — the gift box sent the other way, from the groom's family to the bride's family.
• 예물 (yemul) — what the couple exchange with each other (rings, watches and the like).
• 폐백 (paebaek / pyebaek) — the bows the bride and groom give to the elders after the ceremony.
• 피로연 (piroyeon) — the reception meal after the ceremony.
• 혼주 (honju) — the parents of the bride and groom, the hosts of the wedding.
• 상견례 (sanggyeonrye) — the first formal meeting of both families before the wedding.
• 혼인서약 (honin seoyak) — the marriage vows the couple reads aloud.

Why the direction matters: if a non-Korean partner says "the ham goes from the bride's side", everyone who knows the custom quietly notices. A one-page glossary card tucked in the invitation or printed in the program saves a lot of questions on the day.

Which word did you have to explain the most to guests from the other side of the family?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English celebration paper for a living — wedding terminology glossary cards are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 용어·방향은 지역과 집안에 따라 다를 수 있다는 전제로 썼다. 폐백은 `paebaek / pyebaek` 두 표기를 함께 적었다.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-26)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop35.png`·`_panelcrop36.png`), 경계 크롭(`_boundary35.png`·`_boundary36.png`), 236×354 썸네일(`_thumb35.png`·`_thumb36.png`)로 재확인했다.
- 1차 렌더 후 #36을 다듬었다: 용어 8개의 열 구분선이 하단 메모 줄까지 내려와 겹치던 것을 마지막 행 아래(y=666)에서 끊고, 하단 메모 두 줄을 676/691로 내리고 패널 끝을 712→718로 늘려 이중 금선 안쪽에 여유를 두었다. 재렌더 후 겹침 0.
- **#35**: `Korean Wedding Toast` 720.5px / `& Speech Cards` 494.5px(한도 900), 한글 줄 551.0px(한도 900), 캡션 728.8px(한도 880), 패널 A 제목 391.0px, 샘플 카드 머리 289.0px·한글 491.3·425.5px·영문 362.0·343.4px·발화 안내 330.4px(한도 780), 패널 B 제목 325.8px, 인사 3장 제목 88.0·32.8·110.6px·영문 캡 88.6·135.0·94.8px·한글 설명 180.8·129.4·120.2px·영문 설명 131.0·141.4·113.7px(한도 256), 메모 283.6·418.6px(한도 800/830), 배지 `NO CANVA · WE TYPESET IT FOR YOU` 522.8px(한도 800), 하단 문구 481.6·752.0·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1377(**≤1380**). 패널(334~646)은 빈 한지 구간만 덮고, 아트 첫 물체(마이크 상단)는 pin y≈656에서 시작해 온전히 보인다(`_boundary35.png`로 확인).
- **#36**: `Korean Wedding Terms` 751.5px / `Bilingual Glossary Card` 746.0px(한도 900), 한글 줄 690.0px(한도 900), 캡션 607.2px(한도 880), 패널 제목 286.2px, 용어 머리(용어+로마자) — 혼주 42.5+12+43.0 · 상견례 64.0+12+93.0 · 예단 42.5+12+37.0 · 함 21.0+12+24.0 · 폐백 42.5+12+112.0 · 피로연 42.5+12+61.0 · 예물 42.5+12+37.0 · 혼인서약 85.5+12+88.0 (전부 ≤ 392 assert 통과), 한글 뜻 186.0·220.6·165.6·202.4·213.6·172.6·228.0·196.0px, 영문 뜻 247.2·264.0·258.0·271.6·267.8·197.8·282.4·199.8px(한도 392), 메모 386.8·447.0px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 625.0·631.6·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1377(**≤1380**). 패널(334~718)은 빈 한지 구간만 덮고, 아트 첫 물체(매화 가지 끝)는 pin y≈787에서 시작해 온전히 보인다(`_boundary36.png`로 확인).
- **236×354 축소 가독성**: #35 헤드라인·한글 줄·`혼주 인사말 샘플 · HOST'S WELCOME`·샘플 카드 한글 두 줄·`결혼식 인사 3장 · WHO SPEAKS`·세 박스 제목(혼주 인사말·축사·신랑·신부 인사)·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘. #36 헤드라인·한글 줄·`핵심 용어 8개 · KEY TERMS`·용어 8개(혼주·상견례·예단·함·폐백·피로연·예물·혼인서약)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #35 아트는 펼쳐 놓은 빈 카드가 얹힌 강단·마이크·청자 찻잔·금색 펜·금반지 접시·동백·작약 화병·실크 리본만, #36 아트는 빈 한지 책·벼루·붓·비단 천·나무 기러기·매화 화병·촛대·대추·밤 접시만 그려져 있다. 손·사람 없음(기형 0건). #36 아트는 상단 절반이 완전히 빈 한지가 되도록 1회 재생성해 패널과 아트의 간격(718→787)을 확보했다.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb35.png`·`_thumb36.png`·`_panelcrop35.png`·`_panelcrop36.png`·`_boundary35.png`·`_boundary36.png`)은 확인용으로만 쓰고 커밋하지 않는다(스크립트가 재출력).

---

## 6. 금지어 grep 0건 확인표 (2026-12-26)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #35·#36 제목·설명·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문.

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
| `paebaek`/`pyebaek` 단독 표기 | 두 표기 중 하나만 있는 줄 | 0 (항상 `PAEBAEK · PYEBAEK` 병기) | 0 (항상 `paebaek / pyebaek` 또는 `paebaek pyebaek` 병기) | 0 (항상 `paebaek / pyebaek` 병기) |
| 필수: `NO CANVA · WE TYPESET IT FOR YOU` | 이미지 배지 | 있음(두 핀 배지) | 있음(두 핀 설명 `No Canva, no editing app.`) | 있음(디스클로저 댓글) |

---

## 7. 핵심 파일 경로

- `promo/etsy/pin-35-korean-wedding-toast-speech-cards.png` (핀 #35, 1000×1500)
- `promo/etsy/pin-36-bilingual-korean-wedding-terms-glossary.png` (핀 #36, 1000×1500)
- `promo/etsy/source/compose_pin35.py` · `promo/etsy/source/compose_pin36.py` (재출력용)
- `promo/etsy/source/wedding-toast-speech-art.png` · `promo/etsy/source/korean-wedding-terms-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin35_pin36_2026-12-26.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin33_pin34_2026-12-25.md`(#33·#34), `etsy_promo_pin31_pin32_2026-12-25.md`(#31·#32), `etsy_promo_pin29_pin30_2026-12-24.md`(#29·#30), `etsy_promo_pin27_pin28_2026-12-24.md`(#27·#28), `etsy_promo_pin25_pin26_2026-12-23.md`(#25·#26), `etsy_promo_pin23_pin24_2026-12-23.md`(#23·#24), `etsy_promo_pin21_pin22_2026-12-22.md`(#21·#22), `etsy_promo_pin19_pin20_2026-12-22.md`(#19·#20), `etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10), `etsy_january_pins_2026-12-16.md`(#8·#9)
- 즉시 등록용 리스팅 세트: `etsy-ready-pack/hwangap-70th-80th/listing.md`(환갑·칠순·팔순 세트), `etsy-ready-pack/doljanchi-set/`, `etsy-ready-pack/parents-appreciation-card/` (핀 #31~#36의 전용 리스팅 세트는 아직 없음)
