# Etsy `SeoulWeddingPaper` — Pinterest 핀 #29·#30 + 커뮤니티 홍보글 패키지 (2026-12-24)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-24 (세컨드 폰 20:37 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(`Doljanchi`·`Doljabi`·`Korean First Birthday`만 사용) · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount 문구 없음) · **폐백 언급 0건**(두 핀 모두 폐백 소재 아님) · **`NO CANVA` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-29-bilingual-seating-chart-escort-cards.png` | **핀 #29** — Bilingual Seating Chart & Escort Cards (한영 좌석 배치표·에스코트 카드 — 좌석 배치표 샘플 4테이블 + 에스코트 카드 샘플 3장) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-30-bilingual-doljanchi-baekil-invitation.png` | **핀 #30** — Bilingual Doljanchi & Baek-il Invitation Cards (돌잔치·백일 한영 초대장 — 돌잔치 초대장 샘플 + 백일 초대장·감사 카드 샘플) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/seating-chart-escort-cards-art.png` | 핀 #29 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/doljanchi-baekil-invitation-art.png` | 핀 #30 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin29.py` | 핀 #29 조판 스크립트 (패널·좌석 배치표 4테이블 + 에스코트 카드 3장) | Pillow |
| `promo/etsy/source/compose_pin30.py` | 핀 #30 조판 스크립트 (패널·돌잔치 초대장 + 백일 초대장·감사 카드) | Pillow |
| `promo/etsy/etsy_promo_pin29_pin30_2026-12-24.md` | 이 문서 | — |

### 만든 방식
- **핀 #29**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 금선 두른 **빈 크림 좌석 배치표 보드**가 놓인 밝은 나무 이젤, 황동 쟁반 위에 가지런히 선 **빈 크림 에스코트 카드들**, 흰 동백과 세이지빛 유칼립투스 잎, 연분홍 실크 리본, 흰 접시 위 금반지 두 개. 상단 약 55%는 빈 한지. 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~752)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **좌석 배치표 샘플**(지민 & 다니엘 · 2027.05.22, 테이블 1~4를 2×2로: 신랑측 가족·신부측 가족·친구·직장 동료, 각 테이블마다 한글 이름 3명 + 영문 표기)과 **에스코트 카드 샘플 3장**(김정호·박성민·이도윤 — 한글 이름·영문 이름·테이블 번호 병기)을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1215).
- **핀 #30**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 케이크 스탠드 위 **무지개떡 탑**, 작은 분홍 한복 저고리, 접시에 담긴 흰 떡, 흰 화병의 복숭아꽃 가지, 술 달린 색동 복주머니, 금선 두른 **빈 크림 초대장 카드**, 작은 놋그릇. 상단 약 58%는 빈 한지. 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(y 334~696)에는 **돌잔치 초대장 샘플**(서윤의 첫 생일잔치 — 한글 초대 문구·영문 문구·날짜·장소·부모 이름)과 **백일 초대장 샘플**(하준의 백일)·**감사 카드 샘플**을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #29 — `pin-29-bilingual-seating-chart-escort-cards.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Seating Chart` / `& Escort Cards`
- 한글 `한영 좌석 배치표 · 에스코트 카드`
- 캡션 `KOREAN + ENGLISH · SEATING CHART · ESCORT CARDS · TABLE ASSIGNMENTS · PRINTABLE PDF`
- 패널 A `좌석 배치표 · SEATING CHART`
  - 머리 `지민 & 다니엘 · JIMIN & DANIEL · 2027.05.22`
  - `테이블 1 · TABLE 1 · 신랑측 가족` — `김정호 · 이영희 · 김민준` / `JUNGHO KIM · YOUNGHEE LEE · MINJUN KIM`
  - `테이블 2 · TABLE 2 · 신부측 가족` — `박성민 · 최은지 · 박하은` / `SUNGMIN PARK · EUNJI CHOI · HAEUN PARK`
  - `테이블 3 · TABLE 3 · 친구` — `이도윤 · 강서연 · 윤지호` / `DOYUN LEE · SEOYEON KANG · JIHO YOON`
  - `테이블 4 · TABLE 4 · 직장 동료` — `정하늘 · 오세진 · 한유진` / `HANEUL JUNG · SEJIN OH · YUJIN HAN`
- 패널 B `에스코트 카드 · ESCORT CARDS` — 카드 3장
  - `ESCORT CARD · 에스코트 카드` — `김정호` / `JUNGHO KIM` / `테이블 1 · TABLE 1`
  - `ESCORT CARD · 에스코트 카드` — `박성민` / `SUNGMIN PARK` / `테이블 2 · TABLE 2`
  - `ESCORT CARD · 에스코트 카드` — `이도윤` / `DOYUN LEE` / `테이블 3 · TABLE 3`
- 메모 `Send your guest list, table names and names in Hangul or English — we typeset both.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Bilingual Seating Chart & Escort Cards` / `SEATING CHART · ESCORT CARDS · TABLE ASSIGNMENTS · 5×7 & A4 · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #30 — `pin-30-bilingual-doljanchi-baekil-invitation.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Doljanchi & Baek-il` / `Invitation Cards`
- 한글 `돌잔치 · 백일 한영 초대장`
- 캡션 `DOLJANCHI FIRST BIRTHDAY · BAEK-IL 100 DAYS · KOREAN + ENGLISH · PRINT & DIGITAL`
- 패널 A `돌잔치 초대장 · DOLJANCHI INVITATION`
  - 카드 머리 `DOLJANCHI · FIRST BIRTHDAY · 돌잔치`
  - `서윤의 첫 생일잔치에 초대합니다`
  - `Seoyun's Doljanchi — our daughter turns one`
  - `2027.03.14 SUN · 11:30 AM`
  - `서울 한옥 하우스 · HANOK HOUSE, SEOUL`
  - `김지훈 · 이서연 · JIHOON KIM & SEOYEON LEE`
- 패널 B `백일 초대장 · 감사 카드 · BAEK-IL & THANK-YOU`
  - `BAEK-IL · 100 DAYS · 백일` — `하준의 백일을 초대합니다` / `Hajun's 100th Day · 2027.02.20 SAT`
  - `THANK-YOU CARD · 감사 카드` — `함께해 주셔서 감사합니다` / `Thank you for celebrating with us`
- 메모 `Send your child's name, date and venue — we typeset Korean and English on print and digital cards.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Bilingual Doljanchi & Baek-il Invitation Cards` / `DOLJANCHI · BAEK-IL 100 DAYS · KOREAN + ENGLISH · PRINT & DIGITAL` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#28과 겹치지 않게 한 것

| 기존 핀 | 기존 | #29·#30이 다르게 간 지점 | 
|---|---|---|
| #27 한영 결혼식 식순지·테이블/웰컴 사인 | 결혼식 순서 6항목 카드와 테이블·웰컴 사인 | **#29**는 결혼식 인쇄물이지만 **하객 명단을 테이블별로 나눈 좌석 배치표 + 개인별 에스코트 카드**(좌석 배정) — 검색어 `seating chart`·`escort cards`. #27의 식순·사인과 겹침 0 |
| #25 한영 혼인서약서 카드 | 신랑·신부가 읽는 서약서 | **#29**는 하객용 좌석 안내, **#30**은 초대장 — 서약서와 무관 |
| #26 백일·돌잔치 답례품 감사 태그 | 답례품에 묶는 작은 태그 | **#30**은 행사 **초대장**(돌잔치·백일) — 감사 카드는 구성 중 한 장으로만 들어감. 태그 아님 |
| #23 돌잡이 예측 게임 카드 | 하객 게임·상장 | **#30**은 게임 없음 — 초대장·감사 카드 |
| #17·#20·#12·#14·#28 백일·돌잔치 계열 | 돌상 차림·체크리스트·타임라인·의례 가이드 | **#30**은 준비 안내가 아니라 **초대장 자체의 레이아웃 견본**(한글+영문 문구·날짜·장소·부모 이름) |
| #18·#24·#15·#11·#5 부모님 감사장 계열 | 부모님께 드리는 감사장 | **#30**의 감사 카드는 하객에게 주는 `Thank you for celebrating with us` 카드 — 대상이 다름 |
| #21 환갑·칠순 생신상, #22·#16·#9·#1 폐백(Paebaek / Pyebaek) | 환갑·폐백 | 두 핀 모두 해당 없음(웨딩 좌석·아기 의례 초대) |
| #13·#19 설날 계열 | 설날 세배·덕담 | 두 핀 모두 계절 한정 아님(봄 웨딩·봄 아기 의례) |
| #1~#8 초기 핀(폐백 인포·환갑 썸네일·번들·플래너·감사장) | 단품·번들 안내 | **#29**는 좌석 배치 세트, **#30**은 초대장 세트 레이아웃 견본 |

---

## 1. 핀 #29 — Bilingual Seating Chart & Escort Cards

**이미지**: `promo/etsy/pin-29-bilingual-seating-chart-escort-cards.png`

**제목 (84자 / 100자 이내)**
```
Bilingual Korean English Seating Chart & Escort Cards, Printable Wedding Table Signs
```

**설명 (463자 / 500자 이내)**
```
Bilingual Korean-English seating chart and escort cards for a wedding with guests who read either language. The chart lists every table with the family side and guest names in Korean and English; matching escort cards show each guest's name, table number and table name. Send your guest list and table list in Hangul or English; we typeset both for you. No Canva, no editing app. Print-ready PDF: A2 or A3 chart, 5x7 or A4 cards, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #27이 3/19에 간 보드. 3/29 발행은 10일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `seating chart` | 13 | 8 | `korean wedding` | 14 |
| 2 | `escort cards` | 12 | 9 | `korean american` | 15 |
| 3 | `seating chart sign` | 18 | 10 | `escort card pdf` | 15 |
| 4 | `wedding table signs` | 19 | 11 | `seating chart pdf` | 17 |
| 5 | `table plan wedding` | 18 | 12 | `international couple` | 20 |
| 6 | `bilingual wedding` | 17 | 13 | `no canva` | 8 |
| 7 | `korean english` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때)**
```
#seatingchart #escortcards #seatingsign #tablesigns #bilingualwedding #koreanwedding #koreanenglish #국제커플웨딩 #좌석배치표 #에스코트카드 #seoulweddingpaper
```

**ALT 텍스트**
```
Bilingual seating chart and escort cards pin: watercolor still life on warm hanji — a blank cream seating-chart board in a thin gold frame on a light wooden easel, a brass tray holding neat rows of blank cream tented escort cards, a white camellia blossom with sage eucalyptus leaves, a blush silk ribbon, two gold rings on a small white porcelain dish — under a cream guide panel titled 좌석 배치표 · SEATING CHART with a sample chart for 지민 & 다니엘 · JIMIN & DANIEL · 2027.05.22: 테이블 1 · TABLE 1 · 신랑측 가족 김정호 · 이영희 · 김민준 JUNGHO KIM · YOUNGHEE LEE · MINJUN KIM; 테이블 2 · TABLE 2 · 신부측 가족 박성민 · 최은지 · 박하은 SUNGMIN PARK · EUNJI CHOI · HAEUN PARK; 테이블 3 · TABLE 3 · 친구 이도윤 · 강서연 · 윤지호 DOYUN LEE · SEOYEON KANG · JIHO YOON; 테이블 4 · TABLE 4 · 직장 동료 정하늘 · 오세진 · 한유진 HANEUL JUNG · SEJIN OH · YUJIN HAN — then 에스코트 카드 · ESCORT CARDS with three sample cards: 김정호 JUNGHO KIM 테이블 1 · TABLE 1; 박성민 SUNGMIN PARK 테이블 2 · TABLE 2; 이도윤 DOYUN LEE 테이블 3 · TABLE 3 — a note Send your guest list, table names and names in Hangul or English — we typeset both., headline Seating Chart & Escort Cards, 한영 좌석 배치표 · 에스코트 카드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌(3~5월) 직전에 이어지는 좌석 안내 소재. **3월 29일(월)** 발행을 권한다(#28 3/24와 5일 간격).
- 아직 `etsy-ready-pack/`에 전용 리스팅 세트가 없다. 리스팅을 만들 때 이 핀의 구성(좌석 배치표 4테이블 샘플·에스코트 카드 3장·A2/A3 차트·5×7/A4 카드·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- 샘플 이름(지민 & 다니엘, 김정호·이영희·김민준 등)·날짜(2027.05.22)·테이블 배분은 예시이며, 실제 주문은 하객 명단·테이블 목록·한글/영문 표기를 받아 다시 조판한다고 안내한다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #30 — Bilingual Doljanchi & Baek-il Invitation Cards

**이미지**: `promo/etsy/pin-30-bilingual-doljanchi-baekil-invitation.png`

**제목 (87자 / 100자 이내)**
```
Bilingual Korean English Doljanchi & Baek-il Invitation, First Birthday & 100 Days Card
```

**설명 (477자 / 500자 이내)**
```
Bilingual Korean-English invitation cards for a Doljanchi (first birthday) or Baek-il (100 days). One card in Korean and English — child's name, date, time, venue and parents' names — so both sides of the family read the same invitation. Matching thank-you card included. Send your child's name, date and venue in Hangul or English; we typeset both for you. No Canva, no editing app. Print-ready PDF at 5x7 and A4, plus a digital JPG for text or email. Two rounds of revisions.
```

**보드**
- 1순위: `Korean First Birthday & Doljanchi` (기존 보드 — #26이 3/14에 간 보드. 4/3 발행은 20일 간격)
- 2순위: `Korean Family Celebrations` (이름의 보드를 만들었다면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `doljanchi invitation` | 20 | 8 | `korean english` | 14 |
| 2 | `baek il invitation` | 18 | 9 | `doljanchi` | 9 |
| 3 | `korean 1st birthday` | 19 | 10 | `baek il` | 7 |
| 4 | `korean baby 100 days` | 20 | 11 | `korean party invite` | 19 |
| 5 | `first birthday card` | 19 | 12 | `korean american` | 15 |
| 6 | `bilingual invitation` | 20 | 13 | `no canva` | 8 |
| 7 | `korean invitation` | 17 | | | |

**해시태그 (핀 설명 끝에 붙일 때)**
```
#doljanchi #baekil #firstbirthday #100days #bilingualinvitation #koreaninvitation #koreanbaby #돌잔치 #백일 #한영초대장 #seoulweddingpaper
```

**ALT 텍스트**
```
Bilingual Doljanchi and Baek-il invitation pin: watercolor still life on warm hanji — a pastel rainbow rice cake tower on a cake stand, a small pink hanbok jacket, a dish of white rice cakes, peach blossoms in a white vase, a silk lucky pouch with a tassel, a blank cream invitation card with a thin gold border, a small brass bowl — under a cream guide panel titled 돌잔치 초대장 · DOLJANCHI INVITATION with a sample card: DOLJANCHI · FIRST BIRTHDAY · 돌잔치, 서윤의 첫 생일잔치에 초대합니다, Seoyun's Doljanchi — our daughter turns one, 2027.03.14 SUN · 11:30 AM, 서울 한옥 하우스 · HANOK HOUSE, SEOUL, 김지훈 · 이서연 · JIHOON KIM & SEOYEON LEE — then 백일 초대장 · 감사 카드 · BAEK-IL & THANK-YOU with two sample cards: BAEK-IL · 100 DAYS · 백일, 하준의 백일을 초대합니다, Hajun's 100th Day · 2027.02.20 SAT; THANK-YOU CARD · 감사 카드, 함께해 주셔서 감사합니다, Thank you for celebrating with us — a note Send your child's name, date and venue — we typeset Korean and English on print and digital cards., headline Doljanchi & Baek-il Invitation Cards, 돌잔치 · 백일 한영 초대장, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 아기 의례(3~5월 백일·돌잔치) 시즌. **4월 3일(토)** 발행을 권한다(#29 3/29와 5일 간격). 5월 초에 다른 보드로 한 번 더 재저장.
- 아직 `etsy-ready-pack/`에 전용 리스팅 세트가 없다. 리스팅을 만들 때 이 핀의 구성(돌잔치 초대장·백일 초대장·감사 카드·한글/영문 병기·5×7 & A4 인쇄 PDF + 디지털 JPG·2회 수정)으로 맞출 것을 권한다.
- 샘플 이름 `서윤`, `하준`, 부모 `김지훈 · 이서연`, 날짜 `2027.03.14`·`2027.02.20`은 예시이며, 실제 주문은 아이 이름·날짜·장소·부모 이름을 받아 한글·영어로 다시 조판한다고 안내한다.
- `Baek-il`(100일)과 `Doljanchi`(첫돌)는 다른 행사다 — 핀에서 두 카드를 나란히 보여 준 것처럼 실제 주문은 어느 행사인지에 따라 문구를 받아 조판한다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#30)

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
| **3/29(월)** | **#29 한영 좌석 배치표·에스코트 카드** | 샵 홈 | #28과 5일 간격. 봄 웨딩 시즌 |
| **4/3(토)** | **#30 돌잔치·백일 한영 초대장** | 샵 홈 | #29와 5일 간격. 봄 아기 의례 시즌 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29는 4월 초, #30은 5월 초에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · 폐백 언급 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican` · `r/wedding`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 3/29 #29 발행과 같은 주.
**제목**
```
Bilingual Korean-English seating chart and escort cards — how did you handle two scripts and two sides of the family?
```
**본문**
```
We keep seeing the same snag at Korean-English weddings: the seating chart has to work for two rooms of guests at once — relatives who read Korean, friends and colleagues who read English, and a few who read both — and nobody wants to hunt for their name on two separate sheets.

What has worked, from the seating charts and escort cards we see:
- One chart, two lines per name — Korean first and English underneath — so every guest finds themselves on the same card.
- Table labels that carry a number and a family side: 테이블 1 · 신랑측 가족 / Groom's family. Guests who read only one language still know where to go.
- Table names in both scripts: 테이블 3 · 친구 / Friends, 테이블 4 · 직장 동료 / Colleagues.
- Escort cards that repeat the table number in both scripts, so nobody walks from the chart to table 3 and back.
- Spellings kept consistent between the invitation, the chart and the escort cards — mismatched romanisation confuses older relatives the most.
- Generous size: A2 or A3 for the seating chart, 5×7 for the escort cards. A 5×7 chart on an easel is unreadable for anyone over 50.

If you had a bilingual wedding: did you use one chart with both scripts, or a Korean chart for one side and an English one for the other? And how did you settle names where family members spell them differently?
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 결혼 준비 담당자 커뮤니티라 상점 홍보에 엄격하다. **게시 전 서브레딧 규칙을 확인**하고, 홍보 성격이 문제가 되면 Disclosure 없이 순수 조언 글로 압축해 올린다. 샵 언급은 "어디서 구하냐"는 댓글이 왔을 때만.
- `r/AsianAmerican`나 `r/wedding`에 올릴 경우 제목을 `Bilingual Korean-English seating chart and escort cards — what worked for you?`로 바꿔 같은 본문을 쓴다. 서브레딧 간 크로스포스트는 3~5일 간격, 각 규칙을 따로 확인.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음 — `Doljanchi`·`Doljabi`만 사용. Paebaek / Pyebaek 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — seating charts and escort cards are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "We keep seeing", "from the seating charts and escort cards we see" 같은 일반적 서술만 사용.

### 글 2 — Facebook 국제커플·한인 부모 그룹 (예: `International Couples in Korea` · `Korean-American Moms` · `국제커플 웨딩`)

**이미지**: `promo/etsy/pin-30-bilingual-doljanchi-baekil-invitation.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 4/3 #30 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Inviting both sides of the family to a Doljanchi (first birthday) or Baek-il (100 days) when one side is in Korea and the other is abroad.

What helps to sort out first:
• Which day it is — Baek-il comes at 100 days, Doljanchi is the first birthday a year later. They are different events, and 100 days comes around sooner than most people expect.
• One invitation, both languages. Child's name, date, time, venue and parents' names in Korean and English on the same card, so grandparents and out-of-town friends read the same thing.
• Print or digital — a print card for the table and a digital JPG to text or email for relatives who can't travel.
• A matching thank-you card for gifts and favours; easy to forget until the week after.
• Names: decide early whether the child's Korean name and English name both appear, and keep the same spelling on the invitation, the thank-you card and any signs.

For those who celebrated a Baek-il or Doljanchi across two countries: what did you put on the invitation, and did you send print, digital, or both?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English ceremony and family celebration paper for a living — Doljanchi and Baek-il invitation cards are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 본문의 예시 날짜·이름은 샘플이며 실제 주문은 아이 이름·날짜·장소·문구로 조판된다는 점을 흐름에서 분명히 했다.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-24)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop29.png`·`_panelcrop30.png`), 경계 크롭(`_boundary29.png`·`_boundary30.png`), 236×354 썸네일(`_thumb29.png`·`_thumb30.png`)로 재확인했다.
- **#29**: `Seating Chart` 428.0px / `& Escort Cards` 467.5px(한도 900), 한글 줄 416.6px(한도 900), 캡션 694.0px(한도 880), 패널 A 제목 340.0px, 이름 줄 369.8px(한도 760), 테이블 라벨 4개 233.9·235.9·183.7·220.6px·한글 이름 139.6px×4·영문 이름 253.6·250.6·243.0·220.4px(한도 356), 패널 B 제목 347.0px, 카드 라벨 167.0px×3·한글 이름 73.2px×3·영문 이름 97.4·118.6·87.8px·테이블 줄 108.0px×3(한도 230), 메모 479.6px(한도 800), 배지 `NO CANVA · WE TYPESET IT FOR YOU` 522.8px(한도 800), 하단 문구 481.8·601.8·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1380**). 패널(334~752)은 빈 한지 구간만 덮고, 아트 첫 물체(이젤 꼭지)는 y≈762에서 시작해 온전히 보인다(`_boundary29.png`로 확인). 메모 줄은 패널 안쪽 금선(743) 안에 들어온다.
- **#30**: `Doljanchi & Baek-il` 614.0px / `Invitation Cards` 513.5px(한도 900), 한글 줄 323.8px(한도 900), 캡션 633.6px(한도 880), 패널 A 제목 456.2px, 카드 머리 236.5px·제목 394.6px·영문 문구 355.8px·날짜 245.2px·장소 249.5px·부모 줄 262.0px(한도 760), 패널 B 제목 517.0px, 미니 카드 라벨 145.8·159.4px·첫 줄 203.0px×2·둘째 줄 192.2·183.8px(한도 360), 메모 531.4px(한도 800), 배지 522.8px(한도 800), 하단 문구 577.0·501.8·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1380**). 패널(334~696)은 빈 한지 구간만 덮고, 아트 첫 물체(복숭아꽃 가지 끝)는 y≈706에서 시작해 온전히 보인다(`_boundary30.png`로 확인). 메모 줄은 패널 안쪽 금선(687) 안에 들어온다.
- **236×354 축소 가독성**: #29 헤드라인·한글 줄·`좌석 배치표 · SEATING CHART`·4테이블·`에스코트 카드 · ESCORT CARDS`·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘. #30 헤드라인·한글 줄·`돌잔치 초대장 · DOLJANCHI INVITATION`·`서윤의 첫 생일잔치에 초대합니다`·`백일 초대장 · 감사 카드`·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 글자·숫자·워터마크 없음(생성 직후 `read_file`로 확인). 864×1152. #29 아트는 빈 좌석 배치표 보드·빈 에스코트 카드만, #30 아트는 떡·한복·복주머니·빈 초대장 카드만 그려져 있다.
- 금지·필수 표기 자체 점검(문서·스크립트 문자열·이미지 문구 전체): **신규 샵 개설 제안 0건** / 새 핀 두 장 이미지·제목·설명·ALT·태그·해시태그·커뮤니티 글에 **금액·세일·할인 숫자 0건** / `dol` 단독 영단어 토큰 0건 — `Doljanchi`만 사용(이 문서의 금지 규칙·검수 줄과 스크립트 주석 제외) / 폐백 언급 0건 / `축의` 표현 0건 / `NO CANVA` 가치: 두 핀 배지·설명, 커뮤니티 글 디스클로저.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb29.png`·`_thumb30.png`·`_panelcrop29.png`·`_panelcrop30.png`·`_boundary29.png`·`_boundary30.png`)은 확인용으로만 쓰고 커밋하지 않는다(스크립트가 재출력).

---

## 6. 핵심 파일 경로

- `promo/etsy/pin-29-bilingual-seating-chart-escort-cards.png` (핀 #29, 1000×1500)
- `promo/etsy/pin-30-bilingual-doljanchi-baekil-invitation.png` (핀 #30, 1000×1500)
- `promo/etsy/source/compose_pin29.py` · `promo/etsy/source/compose_pin30.py` (재출력용)
- `promo/etsy/source/seating-chart-escort-cards-art.png` · `promo/etsy/source/doljanchi-baekil-invitation-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin29_pin30_2026-12-24.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin27_pin28_2026-12-24.md`(#27·#28), `etsy_promo_pin25_pin26_2026-12-23.md`(#25·#26), `etsy_promo_pin23_pin24_2026-12-23.md`(#23·#24), `etsy_promo_pin21_pin22_2026-12-22.md`(#21·#22), `etsy_promo_pin19_pin20_2026-12-22.md`(#19·#20), `etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10), `etsy_january_pins_2026-12-16.md`(#8·#9)
- 즉시 등록용 리스팅 세트: `etsy-ready-pack/doljabi-prediction-game/listing.md`, `etsy-ready-pack/parents-appreciation-card/listing.md` (핀 #29·#30의 전용 리스팅 세트는 아직 없음)
