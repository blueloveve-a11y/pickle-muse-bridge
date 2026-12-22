# Etsy `SeoulWeddingPaper` — Pinterest 핀 #19·#20 + 커뮤니티 홍보글 패키지 (2026-12-22)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-22 (세컨드 폰 11:33 정기 생산 사이드 트랙)
원칙 준수: **$19 신규 샵 개설 제안 없음**(기존 샵 유지) · **`dol` 단독 표기 없음**(이번 두 핀·본문 어디에도 쓰지 않음) · **폐백·`paebaek`/`pyebaek` 언급 없음** · **구체 가격·세일 숫자 0건**(상시 세일 전환 대비, `$`·`%` 없음) · **`NO CANVA` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1390**(Pinterest 하단 100px UI 오버레이 위) · 실제 외부 게시·Etsy 수정·계정 로그인 없음(초안·소재만 제작)
시즌 기준: **2027년 설날은 2월 7일(일)**, 설 연휴 2월 6일(토)~9일(화) (한국천문연구원 2027 달력자료·우주항공청 2027 월력요항 기준 — 12-19 문서와 동일)
리스팅 URL: Seollal 봉투·백일 세트는 톤이 맞는 `etsy-ready-pack/` 패키지(부모님 신년 감사장·돌잔치/백일 세트)가 준비돼 있으나 새 핀 전용 리스팅은 아직 등록 전 → **현재 링크는 샵 홈**. 등록 후 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-19-seollal-sebae-envelope-guide.png` | **핀 #19** — Sebae Etiquette & New Year Envelope (2027 설날 세배 예절·세뱃돈/감사 봉투 한영 안내 카드) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-20-baekil-100days-checklist.png` | **핀 #20** — Baek-il · 100 Days Checklist & Table Card (백일 가족 모임 한영 준비 체크리스트·테이블 카드) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/sebae-envelope-2027-art.png` | 핀 #19 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/baekil-100days-table-art.png` | 핀 #20 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin19.py` | 핀 #19 조판 스크립트 (패널·아이콘·봉투 라벨 + 붉은 봉투 세로글 조판) | Pillow |
| `promo/etsy/source/compose_pin20.py` | 핀 #20 조판 스크립트 (체크리스트 + 카드면 원근 조판) | Pillow + OpenCV |
| `promo/etsy/etsy_promo_pin19_pin20_2026-12-22.md` | 이 문서 | — |

### 만든 방식
- **핀 #19**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 붉은 실크 세봉투(금선 테두리)·크림 종이 봉투·귤 더미·솔가지·백자 접시의 동전 장식·붉은 보자기 접기, 상단 45%는 빈 한지. 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 308px → 470px, alpha 213), 하단 크림 페이드(1150→1215px). 중단(y 342~748)에 반투명 크림 가이드 패널(이중 금선)을 얹고, 4단계 아이콘 4종(합장 손·덕담 말풍선·봉투·하트 봉투)과 봉투 라벨 샘플 2종(크림 세뱃돈 봉투 / 붉은 감사 봉투)은 **Pillow로 4배수 직접 작도** 후 다운샘플링했다. 아트 속 붉은 봉투 면에는 세로 한글 `새해복많이받으세요` 9자를 글자별로 직접 조판(각도 보정 없이 봉투 중심선 x=348 art px를 따라 배치, 고스트 골드 `#F0DDB8`)했다. 모든 글자는 Noto Serif/Sans CJK KR 조판.
- **핀 #20**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 나무 쟁반에 세운 빈 크림 접지 카드(금선 테두리), 흰 백자 공기, 접시에 담긴 백설기·수수팥떡, 동백꽃과 솔가지, 금 리본으로 묶은 네이비 보자기. 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(plateau 306px → 470px, alpha 210), 하단 페이드(1160→1215px). 빈 카드 앞면 금선 네 모서리(아트 기준 `TL 150,661 · TR 436,623 · BR 469,829 · BL 181,888` → 1000×1500 기준 `TL 173.6,932.0 · TR 504.6,888.1 · BR 542.8,1126.5 · BL 209.5,1194.8`)에 **원근 변환**(0.86 인셋)으로 한영 테이블 카드 샘플을 인쇄된 것처럼 얹었다. 패널(342~806)은 3구간(D-60·D-14·D-DAY) 체크박스 6항목이며 체크 3개는 네이비 체크 표시. 배지는 네이비(팔레트: 한지 크림·네이비·골드), 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #19 — `pin-19-seollal-sebae-envelope-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Sebae Etiquette &` / `New Year Envelope`
- 한글 `2027 설날 · 세배 예절 · 세뱃돈 · 감사 봉투 한영 안내 카드`
- 캡션 `SEOLLAL 2027 · FEB 7 · KOREAN + ENGLISH · PRINTABLE`
- 섹션 A `세배 예절 네 단계 · SEBAE IN FOUR STEPS`
  1. `01 Sebae Bow` / `세배 · 두 손 모아 큰절` / `Right hand over left, bow to the elders.`
  2. `02 New Year Greeting` / `덕담 · 새해 복 많이 받으세요` / `“Happy New Year” — said with a bow.`
  3. `03 Sebae Envelope` / `세뱃돈 봉투 · new bills, new envelope` / `Given with both hands, a wish for the year.`
  4. `04 Thank-You Envelope` / `감사 봉투 · a bilingual note inside` / `For the elders who blessed your new year.`
- 섹션 B `봉투 라벨 · ENVELOPE LABELS WE TYPESET`
  - 크림 봉투 라벨: `새해 복 많이 받으세요` / `Happy New Year · 2027` — 캡션 `세뱃돈 봉투 · Sebae Envelope`
  - 붉은 봉투 라벨: `감사합니다 · Thank you` / `for your love and blessings` — 캡션 `감사 봉투 · Thank-You Envelope`
  - 메모 `Print, fold, tuck in — Korean above, English below.`
- 아트 속 붉은 봉투 세로글 `새해복많이받으세요` (세로 한 줄)
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Sebae Etiquette & New Year Envelope Card Set` / `5×7 CARD · ENVELOPE LABELS · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #20 — `pin-20-baekil-100days-checklist.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Baek-il · 100 Days` / `Checklist & Table Card`
- 한글 `백일 가족 모임 · 한영 준비 체크리스트 · 테이블 카드`
- 캡션 `100 DAYS CELEBRATION · KOREAN + ENGLISH · NO CANVA`
- 체크리스트 3구간 6항목 (체크 3개 = 첫 항목)
  - `D-60 · 두 달 전 · PLAN AHEAD` — `Book the baek-il table (baekilsang) or plan a home table.` / `백일상 예약하거나 집에서 상 차리기` ✓ · `Order rice cakes to share — baekseolgi and red bean cakes.` / `나눌 떡 주문 — 백설기 · 수수팥떡`
  - `D-14 · 2주 전 · TWO WEEKS BEFORE` — `Send the 100-day card in Korean and English.` / `한영 백일 카드 · 초대장 보내기` ✓ · `Typeset one table card with the baby's name and the date.` / `아기 이름 · 날짜로 한영 테이블 카드`
  - `D-DAY · 백일 당일 · THE DAY` — `Place the table card where both families can read it.` / `양가가 함께 읽도록 테이블 카드 놓기` ✓ · `Photo with the card, then share out the rice cakes.` / `카드와 사진 남기고 떡 나눠 주기`
  - 메모 `100 days, one table — Korean and English read side by side.`
- 카드 앞면(원근 조판) `BAEK-IL · 100 DAYS` / `100일을 축하해요` / `사랑하는 우리 아기` / `100 days of you, and every day after` / `엄마 · 아빠가` / `with love, from Mom and Dad`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Baek-il 100 Days Table Card & Bilingual Checklist` / `5×7 TABLE CARD · A4 · 100-DAY CARD · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 기존 핀 #1~#18과 겹치지 않게 한 것

| 기존 핀 | 기존 | #19·#20이 다르게 간 지점 |
|---|---|---|
| #13 설날 세배 덕담 카드 | 떡국·복주머니·귤 정물에 **덕담 카드 앞면** 조판, 헤드라인 `Korean New Year Seollal Blessings` | **#19**는 카드가 아니라 **세배 예절 4단계 + 세뱃돈/감사 봉투**가 주제. 아트 정물도 **빈 봉투 두 장**이 주인공(붉은 봉투에 세로 덕담 글자)이고, 패널에 **봉투 라벨 2종 샘플**을 벡터로 그렸다. 검색어도 `sebae`·`new year envelope`·`세뱃돈` |
| #15 설날 부모님 감사장 | 감나무·소나무 정물에 접지 감사장, 가격 배지 | #19는 부모님 감사장이 아니라 **세뱃돈 봉투·감사 봉투** 안내. 가격·세일 표기 없음, 2027 설날(2/7)을 캡션·설명에 명시 |
| #11 양가 부모님 신년 감사장 | 매화·귤·붉은 보자기 + 원근 편지문 | #19는 봉투·세배 예절이고 카드 앞면 편지문이 없다 |
| #12 백일·돌잔치 체크리스트 | 아트 없는 풀 타이포 인포그래픽, `8–10주/3–4주/당일 주간` 8항목, 돌잡이 포함 | **#20**은 **백일 단독** + **수채화 테이블 정물 아트** + 원근 조판된 **백일 테이블 카드 샘플**, 시간축도 `D-60·D-14·D-DAY` 6항목으로 전부 다름. 항목마다 '테이블 카드' 축(한영 카드·양가가 함께 읽기)을 넣었다 |
| #14 가족 의례 밀스톤 가이드 | 백일·돌·환갑·칠순·팔순 5행 목록 | #20은 백일 한 건만, 준비 순서와 상 카드 |
| #17 돌잔치·돌잡이 테이블 가이드 | 돌상 음식·돌잡이 아이콘 8종 | #20은 돌잡이·돌잔치를 다루지 않는 **백일 전용** 핀 |

---

## 1. 핀 #19 — Sebae Etiquette & New Year Envelope (2027 설날)

**이미지**: `promo/etsy/pin-19-seollal-sebae-envelope-guide.png`

**제목 (82자 / 100자 이내)**
```
Sebae Etiquette & Korean New Year Envelope: Bilingual 2027 Seollal Card, Printable
```

**설명 (442자 / 500자 이내)**
```
Seollal is February 7, 2027. This bilingual card walks through the sebae bow in Korean and English — hands together, right hand over left, the greeting, the sebae money envelope, and a thank-you envelope for the elders. The envelope labels are typeset in both languages too: Korean above, English below. Send the names and wording; we typeset it all for you — no Canva, no editing app. 5x7 card, printable PDF. Save it for the lunar new year.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #1·#5·#9·#11·#13·#15가 간 보드. #13과 최소 3일, #15와 최소 3일 간격)
- 2순위: `Korean Family Celebrations` (이름의 보드를 만들었다면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (세뱃돈·감사 봉투 라벨·세배 카드 전용 리스팅은 아직 등록 전 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `sebae` | 5 | 8 | `세배` | 2 |
| 2 | `sebae money` | 11 | 9 | `세뱃돈` | 3 |
| 3 | `korean new year` | 15 | 10 | `bilingual card` | 14 |
| 4 | `seollal` | 7 | 11 | `korean english` | 14 |
| 5 | `2027 seollal` | 12 | 12 | `printable card` | 14 |
| 6 | `new year envelope` | 17 | 13 | `no canva` | 8 |
| 7 | `korean envelope` | 15 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 115자)**
```
#sebae #seollal #koreannewyear #sebaemoney #koreanenglish #bilingualcard #printablecard #세배 #세뱃돈 #seoulweddingpaper
```

**ALT 텍스트**
```
Sebae etiquette and New Year envelope pin: watercolor pastel still life on warm hanji — a tall crimson silk envelope with a gold border and the vertical Korean greeting 새해복많이받으세요, a blank ivory paper envelope beside it, a pile of tangerines with leaves, a pine sprig, a white dish of brass coin charms and a folded crimson silk bojagi — under a cream guide panel titled 세배 예절 네 단계 · SEBAE IN FOUR STEPS with four round icons: hands pressed together for the sebae bow, a speech bubble for the new year greeting, a sealed envelope for the sebae money envelope, a heart-sealed envelope for the thank-you envelope, then two envelope label samples reading 새해 복 많이 받으세요 / Happy New Year · 2027 and 감사합니다 · Thank you / for your love and blessings, headline Sebae Etiquette & New Year Envelope, 2027 설날 · 세배 예절 · 세뱃돈 · 감사 봉투 한영 안내 카드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 2027년 설날은 **2월 7일(일)**. 검색 인덱싱을 위해 **1월 16일(토)** 발행을 권한다(아래 3번 발행 순서 참고). 원한다면 12월 말~1월 초로 당겨도 되지만, 기존 예약분 #15(1/27)와 3일 이상 간격만 지키면 된다.
- 세배 절차 설명(오른손이 위로, 두 손으로 주고받기)은 널리 알려진 일반 예절이다. 가족마다 다르므로 "이름·문구·원하는 인사말을 받아 두 언어로 다시 조판한다"로 답한다.
- 붉은 봉투 세로글 `새해복많이받으세요`는 예시 문구다. 실제 주문에서는 받는 분 이름·문구로 바꿔 조판한다고 안내한다.
- 봉투 라벨 크롭(`source/_panelcrop19.png`류 크롭)과 붉은 봉투 크롭(`source/_envcrop19.png`)은 리스팅 2~3번 컷으로 재활용할 수 있다. (임시 크롭은 커밋하지 않음 — 스크립트 재출력)
- 설명문에 2027년 설날 날짜(2/7)를 넣었지만 **가격·세일·할인 문구는 넣지 않았다.**

---

## 2. 핀 #20 — Baek-il · 100 Days Checklist & Table Card

**이미지**: `promo/etsy/pin-20-baekil-100days-checklist.png`

**제목 (82자 / 100자 이내)**
```
Baek-il 100 Days Checklist: Korean & English Table Card, Printable 100th Day Guide
```

**설명 (488자 / 500자 이내)**
```
Planning a baby's baek-il (100 days)? This bilingual checklist lays out the family table in Korean and English — booking the baek-il table, rice cakes to share, the 100-day card and a table card with the baby's name and date. Six clear steps across three time frames, and a sample table card in both languages so grandparents and guests read the same words. Send the baby's name and date; we typeset it for you — no Canva. 5x7 table card, A4, printable. Save it for the 100-day countdown.
```

**보드**
- 1순위: `Korean First Birthday & Doljanchi` (기존 보드 — #4·#6·#10·#12·#17이 간 보드. #12와 최소 7일, #17과 최소 3일 간격)
- 2순위: `Korean Family Celebrations` (이름의 보드를 만들었다면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (백일 카드·테이블 카드 리스팅은 아직 등록 전 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `baek-il` | 7 | 8 | `백일` | 2 |
| 2 | `100 days` | 8 | 9 | `bilingual card` | 14 |
| 3 | `korean 100 days` | 15 | 10 | `korean english` | 14 |
| 4 | `baekil` | 6 | 11 | `printable card` | 14 |
| 5 | `100 day card` | 12 | 12 | `100th day` | 9 |
| 6 | `korean baby` | 11 | 13 | `no canva` | 8 |
| 7 | `table card` | 10 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 122자)**
```
#baekil #100days #korean100days #koreanbaby #koreanenglish #bilingualcard #tablecard #백일 #printablecard #seoulweddingpaper
```

**ALT 텍스트**
```
Baek-il 100 days checklist and table card pin: watercolor pastel still life on warm hanji — a blank ivory folding tent card with a gold border standing on a dark wood tray, printed in Korean and English with BAEK-IL · 100 DAYS, 100일을 축하해요, 사랑하는 우리 아기, 100 days of you, and every day after, 엄마 · 아빠가, with love, from Mom and Dad — beside a white porcelain bowl, a plate of snow-white baekseolgi and red bean rice cakes, a pink camellia and pine sprig, a navy silk bojagi tied with gold ribbon — under a cream checklist panel with three sections D-60 · 두 달 전 · PLAN AHEAD, D-14 · 2주 전 · TWO WEEKS BEFORE and D-DAY · 백일 당일 · THE DAY, six bilingual items with gold checkboxes, headline Baek-il · 100 Days Checklist & Table Card, 백일 가족 모임 · 한영 준비 체크리스트 · 테이블 카드, navy badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 백일은 사계절 내내 있지만 **겨울 출생 아기 백일이 1~3월에 몰린다**. **1월 21일(목)** 발행을 권한다(아래 3번 발행 순서).
- 카드 앞면 문구(`100일을 축하해요` 등)는 샘플이다. "아기 이름(한글·로마자)·날짜를 받아 두 언어로 다시 조판한다"로 안내한다.
- 꽃·보자기 팔레트를 #12(베이지 단색 타이포)와 다르게 크림·네이비·골드로 잡았다. 같은 아트를 1000×1000 크롭으로 백일 리스팅 2번 컷에 재활용할 수 있다.
- `baek-il`·`baekil`·`100 days` 태그를 함께 넣어 띄어쓰기·로마자 표기 검색을 둘 다 잡았다.

---

## 3. 발행 순서 (핀 #15~#20)

| 날짜 | 핀 | 링크 | 이유 |
|---|---|---|---|
| **1/16(토)** | **#19 설날 세배 예절·세뱃돈/감사 봉투** | 샵 홈 | 설날 2/7 전 3주 — Pinterest 인덱싱 구간. #13(12/19)과 28일 간격 |
| **1/21(목)** | **#20 백일 100일 체크리스트·테이블 카드** | 샵 홈 | 겨울 백일 시즌. #19와 5일, #12(12/18)와 34일 간격 |
| 1/27(수) | #15 설날 부모님 감사장 | 샵 홈 | 기존 계획(설날 2/7 전 11일). #20과 6일 간격 |
| 2/2(화) | #16 폐백(paebaek / pyebaek) 가이드 & 3세대 번들 | 샵 홈 | 기존 계획 |
| 2/7(일) | #17 돌잔치·돌잡이 한영 테이블 가이드 | 샵 홈 | 기존 계획 |
| 2/12(금) | #18 환갑·칠순 한영 감사장 | 샵 홈 | 기존 계획 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #19는 1/16 발행 후 설날 직전(1/30~2/3)에 다른 보드로 재저장하지 않는다 — 같은 기간 #15(1/27)·#16(2/2)이 이미 예약돼 있어 3일 간격이 깨진다. 대신 발행 시점을 원한다면 12/27~1/12 사이로 당겨 #15와 간격을 벌릴 수 있다.
- #20은 4월 초(봄 백일)에 한 번 더 재저장해 조회를 노릴 수 있다.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/KoreanAmerican` (대안: `r/korea`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 1/16 #19 발행과 같은 주(또는 그 다음 날). 가급적 1월 첫째 주~설날 3주 전.
**제목**
```
Sebae for Seollal 2027: the bow, the blessing, and how the envelope actually works
```
**본문**
```
Seollal is February 7, 2027, so here is a plain rundown of the sebae part, mostly because the envelope side gets asked about a lot in mixed families.

On Seollal morning, younger family members visit the elders — usually parents and grandparents — and do a deep bow called 세배 (sebae): hands together in front, right hand over left. The elders answer with a blessing called 덕담 (deongdam); the standard line is 새해 복 많이 받으세요, "receive much luck in the new year." Children then receive 세뱃돈 (sebaetdon) — New Year money.

The envelope part:
- The money is normally given in a new envelope, not loose bills. The simple ones say 새해 복 많이 받으세요 or 세뱃돈. Red and cream envelopes are both common now.
- If you are giving it, the usual courtesy is to hand it over with both hands.
- If you are receiving it, take it with both hands and a small bow.
- Grown-ups who are past "child age" often bring a small envelope or gift for the elders instead — some families call that a 감사 봉투 (thank-you envelope), a thank-you envelope.

For mixed families, a short bilingual label on the envelope (Korean above, English below) or a small card tucked in is the usual fix — the Korean side reads it as their own and the other side can follow.

Every family does the steps a little differently — some skip the money, some meet at a restaurant, some bow at home before breakfast. None of that is wrong.

Disclosure: I typeset bilingual Korean/English ceremony paper for a living — a Seollal bow card with sebae envelope labels is one of mine, at SeoulWeddingPaper. No link in this post and no pitch. Happy to answer wording questions in the comments.

Korean Americans: did you grow up with envelopes for sebae, or cash in a plain white envelope, or no envelope at all? What does your family do now?
```
**게시 메모·규정 준수**
- `r/KoreanAmerican`은 문화·언어 질문이 오가는 곳이라 정보 공유형 글이 맞는다. **게시 전 서브레딧 규칙을 확인**하고, 홍보 성격이 문제가 되면 Disclosure 문단을 빼고 순수 세배·봉투 정보 글로 올린다. 샵 언급은 "어디서 구하냐"는 댓글이 왔을 때만.
- `r/korea`에 올릴 경우 제목을 `Seollal sebae (세배) and the New Year envelope: how it actually works`로 바꿔 같은 본문을 쓴다. 서브레딧 간 크로스포스트는 3~5일 간격, 각 규칙을 따로 확인.
- `r/AsianParentStories`는 지원·공감 중심 커뮤니티라 상점 언급이 큰 반감을 산다 — **여기에는 홍보성 글을 올리지 않는다.** 그 서브레딧 계열의 담백한 정보 톤만 참고한다.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음 — 돌 관련 단어 자체를 쓰지 않았다.
- 다섯 줄 예절(오른손이 위, 두 손으로 받기 등)은 널리 알려진 일반 예절이고, 가족마다 다르다는 점을 본문에 명시해 단정하지 않았다.

### 글 2 — Facebook 한인육아·국제커플 가족 커뮤니티 (예: `Korean American Parents` · `Half Korean` · 다문화 가족 그룹)

**이미지**: `promo/etsy/pin-20-baekil-100days-checklist.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 1/21 #20 발행과 같은 주. 설날 글과 3~5일 간격.

**본문**
```
백일 (baek-il) is the 100th day after a baby is born — in Korea it is the first family gathering after birth. A table is usually set for it: 백설기 (baekseolgi) white steamed rice cake, 수수팥떡 (red bean rice cakes), often fruit, and family from both sides.

If you are planning a 100-day family gathering across two languages, here is a short checklist:
• Two months out: book the 백일상 (baek-il table) or plan a home table; order the rice cakes you want to share.
• Two weeks out: send the 100-day card in Korean and English; get one table card (5×7) with the baby's name and date typeset in both languages.
• On the day: put the table card where both sets of grandparents can read it; take the photo with the card, then share out the rice cakes.

Small things that make a mixed family's table easier:
• Korean first, English underneath on the SAME card — not two separate printouts.
• Write the baby's name in Hangul and romanized, and check the spelling with the Korean side before printing.
• Ask each grandmother how she wants to be addressed on the card (할머니 / 어머니 etc.) before anything is printed.

Disclosure: I typeset bilingual Korean and English family ceremony paper for a living — baek-il cards and table cards are mine, at SeoulWeddingPaper. No link in this post; happy to answer wording questions in the comments.

How did your family mark the 100th day — a big 상, just the immediate family, or no table at all?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- 아이 사진이 올라온 댓글에는 우리 이미지를 다시 붙이지 않는다.
- 회원 개인의 실명·사례를 만들지 않았고, 일반적인 100일 풍습 설명만 인용했다.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-22)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.**
- **#19**: `Sebae Etiquette &` 573px / `New Year Envelope` 633px(한도 900), 한글 줄 794px(한도 900), 캡션 426px, 패널 A 제목 469px, 항목 4종 제목 116~228px·한글 113~208px·설명 219~243px(한도 350), 패널 B 제목 506px, 봉투 라벨 텍스트 131~210px, 캡션 210~236px(한도 380), 메모 300px(한도 800), 배지 523px(한도 800), 최하단 URL y=1360 → 끝 y≈1374(**≤1390**). 패널(342~748)은 빈 한지 구간만 덮고, 아트 속 봉투·귤·동전접시·보자기는 y 757~1200에서 온전히 보인다. 붉은 봉투 세로글 `새해복많이받으세요` 9자가 봉투 금선 안에서 줄겹침 없이 읽힘(크롭 `_envcrop19.png`로 확인). 패널 크롭(`_panelcrop19.png`)으로 아이콘 4종·봉투 라벨 겹침 재확인. 첫 렌더에서 합장 손 아이콘 테두리 두께 계산 오류로 손이 보이지 않던 것을 스크립트 수정 후 재확인했다.
- **#20**: `Baek-il · 100 Days` 549px / `Checklist & Table Card` 726px(한도 900), 한글 줄 711px, 캡션 432px, 체크리스트 항목 영문 430~564px·한글 179~216px(한도 740), 메모 353px(한도 800), 배지 523px(한도 800), 최하단 URL y=1360 → 끝 y≈1374(**≤1390**). 카드 앞면 6줄 폭 133~357px(한도 540), 카드 크롭(`_cardcrop20.png`)으로 원근 조판·줄간격 재확인(금선 안에 여유 있게 들어옴, 줄 겹침 없음). 패널(342~806)은 카드 상단(y≈868) 위에서 끝나 카드·쟁반·공기·동백·보자기가 온전히 보인다.
- **236×354 축소 가독성**: #19 헤드라인·한글 줄·패널 섹션 제목·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄 읽힘, 붉은 봉투 세로글은 봉투 형태로 인지. #20 헤드라인·한글 줄·체크리스트 영문 항목·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄 읽힘, 카드 앞면은 `100일을 축하해요`가 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인).
- 금지·필수 표기 자체 점검(문서·스크립트 문자열·이미지 문구 전체): `$19` 신규 샵 개설 제안 없음(문구 자체는 금지 규칙을 적은 머리말·검수 줄에만 등장) / 새 핀 두 장 이미지·제목·설명·ALT·커뮤니티 글에 **가격·세일·할인 숫자 0건**(문서 안 타 핀 비교표·아트 여백 비율 같은 기하 수치 제외) / `paebaek`·`pyebaek`·폐백은 머리말·#16 참조·검수 줄에만 등장(새 두 핀·커뮤니티 글에는 없음) / `dol` 단독 영단어 토큰은 금지 규칙을 적은 머리말·검수 줄과 스크립트 docstring에만 등장(새 핀 이미지·설명·ALT·커뮤니티 글에는 0건, `Doljanchi`·`Doljabi`는 기존 핀 참조 설명에만 등장) / `No Canva` 가치: 두 핀 배지·설명·캡션, 커뮤니티 글 / 두 아트 원본 모두 글자·숫자·워터마크 없음(생성 직후 `read_file`로 확인).
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)

---

## 6. 핵심 파일 경로

- `promo/etsy/pin-19-seollal-sebae-envelope-guide.png` (핀 #19, 1000×1500)
- `promo/etsy/pin-20-baekil-100days-checklist.png` (핀 #20, 1000×1500)
- `promo/etsy/source/compose_pin19.py` · `promo/etsy/source/compose_pin20.py` (재출력용)
- `promo/etsy/source/sebae-envelope-2027-art.png` · `promo/etsy/source/baekil-100days-table-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin19_pin20_2026-12-22.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10)
