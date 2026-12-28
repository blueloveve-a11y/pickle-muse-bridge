# Etsy `SeoulWeddingPaper` — Pinterest 핀 #43·#44 + 커뮤니티 홍보글 패키지 (2026-12-28)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-28 (세컨드 폰 11:40 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(이번 두 핀·본문 모두 사용 안 함) · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **폐백(PAEBAEK · PYEBAEK) 표기 병기**(이번 두 핀 이미지에는 폐백 언급 없음; 이 문서의 비교표에서만 `PAEBAEK · PYEBAEK` 병기) · **함 = 신랑 측 → 신부 측, 예단 = 신부 측 → 신랑 측** 방향 유지(이번 두 핀 이미지에는 함·예단 방향 언급 없음) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위, 최하단 URL 끝 y=1376) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-43-korean-wedding-candle-lighting-guide.png` | **핀 #43** — Korean Wedding Candle Lighting Guide (화촉 점화 한영 가이드 — 누가, 어떤 초를, 어떤 순서로) | 1000×1500 (2:3), RGB PNG, 1,033,045 bytes |
| `promo/etsy/pin-44-korean-wedding-ring-exchange-guide.png` | **핀 #44** — Korean Wedding Ring Exchange Guide (결혼반지 · 예물 교환 한영 가이드 — 누가, 언제, 어느 손가락에) | 1000×1500 (2:3), RGB PNG, 998,685 bytes |
| `promo/etsy/source/korean-wedding-hwachok-art.png` | 핀 #43 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성, 1,150,112 bytes |
| `promo/etsy/source/korean-wedding-ring-exchange-art.png` | 핀 #44 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성, 1,105,269 bytes |
| `promo/etsy/source/compose_pin43.py` | 핀 #43 조판 스크립트 (패널·화촉 점화 6칸 2열 3행) | Pillow, 12,023 bytes |
| `promo/etsy/source/compose_pin44.py` | 핀 #44 조판 스크립트 (패널·반지 교환 6칸 2열 3행) | Pillow, 12,160 bytes |
| `promo/etsy/etsy_promo_pin43_pin44_2026-12-28.md` | 이 문서 | — |

### 만든 방식
- **핀 #43**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 놋쇠 촛대 두 개에 꽂힌 **푸른 초 한 자와 붉은 초 한 자**(둘 다 불이 켜져 있음), 옆에 놓인 **가느다란 놋쇠 점화 도구**, 금선 두른 **빈 크림 카드**, 청자 접시에 담긴 대추와 밤, 흰 동백과 솔가지를 꽂은 흰 도자기 화병, 진홍 실크 리본. 정물 전체가 한 줄 띠 안에 들어오고 상단은 빈 한지(아트 첫 물체 y≈487 → pin y≈731). 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~696)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **화촉 점화 6가지**(2열 3행: 01 화촉 HWACHOK · 02 누가 WHO LIGHTS · 03 촛불 CANDLES · 04 순서 ORDER · 05 의미 MEANING · 06 언제 WHEN)와 메모 두 줄을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1178→1214 — 아트 정물 끝 pin y≈1174를 살리기 위해 시작점을 1178로 늦춤).
- **핀 #44**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 금실과 진홍 술로 묶은 **빈 크림 링 필로우** 위의 금반지 한 개, **아이보리 비단 안감의 열린 크림 반지 상자** 안의 금반지 한 개, 금선 두른 **빈 크림 카드**가 놓인 작은 거치대, 금 만년필, 작은 흰 도자기 접시, 흰 동백과 솔가지를 꽂은 흰 도자기 화병, 진홍 실크 리본. 아트 첫 물체 y≈517 → pin y≈765, 정물 끝 pin y≈1153. 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(y 334~716)에는 **결혼반지 교환 6가지**(2열 3행: 01 교환 EXCHANGE · 02 누가 WHO BRINGS · 03 어느 손 FINGER · 04 의미 MEANING · 05 순서 FLOW · 06 오늘날 TODAY)와 메모 두 줄을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #43 — `pin-43-korean-wedding-candle-lighting-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Candle Lighting Guide`
- 한글 `화촉 점화 한영 가이드 — 양가 어머니가 밝히는 첫 불빛`
- 캡션 `HWACHOK · CANDLE LIGHTING · WHO LIGHTS · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `화촉 점화 6가지 · HWACHOK CANDLE LIGHTING`
  - `01 화촉 HWACHOK` — `빛날 화 · 촛불 촉 — 혼인을 '화촉을 밝힌다'고 합니다` / `“Bright candle” — “to light the hwachok” also means to get married.`
  - `02 누가 WHO LIGHTS` — `양가 어머니가 한 자씩 — 오늘은 네 분이 함께하기도` / `Each mother lights one candle — today all four parents may join.`
  - `03 촛불 CANDLES` — `신랑 측 푸른 초 · 신부 측 붉은 초 — 흰 초도 흔합니다` / `Blue for the groom's side, red for the bride's — white is common too.`
  - `04 순서 ORDER` — `입장 → 점화 → 맞절 → 하객 인사 → 혼주석 착석` / `Walk in → light → bow to each other → greet guests → take seats.`
  - `05 의미 MEANING` — `두 집안이 만나 하나의 빛 — 두 사람의 앞날을 밝힙니다` / `Two families become one light — a blessing on the couple's future.`
  - `06 언제 WHEN` — `개식 직후 첫 순서 — 예식장에 따라 생략하기도 합니다` / `Right after the opening — some venues skip it or change the order.`
- 메모 두 줄
  - `순서 · 촛불 색 · 생략 여부는 예식장과 집안에 따라 다릅니다.`
  - `Order, candle colors and whether it is included vary by venue and family.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Candle Lighting Guide` / `HWACHOK · CANDLE COLORS · ORDER · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #44 — `pin-44-korean-wedding-ring-exchange-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Ring Exchange Guide`
- 한글 `결혼반지 · 예물 교환 한영 가이드 — 누가 언제 어느 손가락에`
- 캡션 `RING EXCHANGE · WHO · WHICH FINGER · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `결혼반지 교환 6가지 · RING EXCHANGE`
  - `01 교환 EXCHANGE` — `혼인서약 뒤, 성혼선언 앞에서 서로의 반지를 끼워 줍니다` / `After the vows and before the declaration, each puts on the other's ring.`
  - `02 누가 WHO BRINGS` — `보통 예도나 화동이 쟁반·링 필로우에 담아 전합니다` / `Usually the hall attendant or a flower child brings a tray or ring pillow.`
  - `03 어느 손 FINGER` — `왼손 약지(넷째 손가락) — 끝 없는 원처럼 영원한 사랑` / `The left ring finger, the fourth — a circle with no end.`
  - `04 의미 MEANING` — `끝이 없는 원 — 변하지 않는 사랑을 뜻합니다` / `A ring is a circle with no end — a sign of lasting love.`
  - `05 순서 FLOW` — `신랑이 신부에게 먼저, 이어서 신부가 신랑에게` / `The groom goes first, then the bride slips the ring on him.`
  - `06 오늘날 TODAY` — `반지를 미리 끼고 오거나 예물 교환을 생략하기도 합니다` / `Many wear their rings in, or skip the exchange entirely.`
- 메모 두 줄
  - `순서와 진행은 주례·예식장에 따라 다릅니다 — 반지는 식 전에 맡겨 두세요.`
  - `Order and handling vary by officiant and venue — hand over the rings before the ceremony.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Ring Exchange Guide` / `RING EXCHANGE · ORDER · FINGER · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#42와 겹치지 않게 한 것

직전 핀 #42의 사실성 메모에서 "웨딩홀 예식에서는 여기에 **화촉 점화·주례 소개·예물 교환·축가·예식 5분 전 착석 안내** 등을 더하거나 빼서 진행한다"고 적어 두었던 두 요소 — **화촉 점화**와 **예물(반지) 교환** — 를 각각 독립된 한영 가이드 핀으로 꺼내 왔다. 둘 다 기존 핀 #1~#42의 헤드라인·본문에 한 번도 주제로 등장하지 않았다.

- **확정 #43 화촉 점화 (Hwachok Candle Lighting)** — #1~#42에 **예식 첫 순서인 촛불 점화 의식**을 다룬 핀이 0건이다. #36 용어집의 `화촉`은 없고, #37은 전통 혼례 네 가지 예(전안례·교배례·합근례·폐백 PAEBAEK · PYEBAEK)이며, #42는 사회자 멘트(착석 안내·개식·신부 입장·혼인서약·성혼 선언·피로연 안내)만 다뤘다 — 화촉은 #42의 6장에 없는 요소.
- **확정 #44 결혼반지·예물 교환 (Wedding Ring Exchange)** — #36 용어집에 `예물 YEMUL — 신랑·신부가 서로 주고받는 예 — 반지·시계 등` 한 줄 정의만 있었을 뿐, **반지 교환의 순서·전달자·손가락·의미**를 다룬 핀이 0건이다. #25는 신랑·신부가 낭독하는 혼인서약서 카드, #42는 서약·성혼 선언 멘트(반지 교환은 없음), #41은 양가 간 함·예단 체크리스트로 대상과 방향이 다르다.
- 검토 후 제외한 후보: ① 혼인서약 카드·Vow Booklet — #25가 이미 다룸. ② 결혼식 답례품 태그 — #31·#26이 이미 다룸. ③ 행사 안내 표지판·드레스코드 — #27·#40과 겹침. ④ 결혼식 후 감사 카드 — #30(돌잔치·백일 초대장 속 감사 카드)·#24·#26과 결이 겹침. ⑤ 하객 축하 봉투 예절 — 한국어 명칭에 금지어 `축의`가 들어가고 금액·봉투 글씨가 화제가 되어 제외. ⑥ 돌잔치 사회자 멘트 — #42의 변형으로 신규성 낮음.

| 기존 핀 | 기존 | #43·#44가 다르게 간 지점 |
|---|---|---|
| #37 전통 혼례 네 가지 예 | 전안례·교배례·합근례·폐백(PAEBAEK · PYEBAEK) | **#43**은 전통 예법 절차가 아니라 **오늘날 웨딩홀 예식의 첫 순서인 화촉 점화**(뜻·점화자·촛불 색·순서·생략) — 전통 혼례 절차·폐백(PAEBAEK · PYEBAEK) 없음 |
| #42 결혼식 사회자 멘트 카드 6장 | 착석 안내·개식·신부 입장·혼인서약·성혼 선언·피로연 안내 멘트 | **#43**은 사회자 멘트가 아니라 **화촉 의식 해설 카드** — 인용 멘트 없음. **#44**는 사회자 멘트가 아니라 **반지 교환 순서·전달자·손가락 해설 카드** — 인용 멘트 없음 |
| #36 한영 전통 혼례 용어집 | 용어 8개 정의 한 줄(예물·함·예단 등) | **#43·#44**는 용어 목록이 아니라 **한 가지 의식만 깊게 다룬 6칸 가이드** — 용어 8개 나열 없음 |
| #25 한영 혼인서약서 카드 | 신랑·신부가 낭독하는 서약 원고 | **#44**는 서약 원고가 아니라 **반지를 끼워 주는 순서** — 서약 문구 없음 |
| #41 함·예단 한영 체크리스트 | 양가 간 예물(함 = 신랑 측 → 신부 측, 예단 = 신부 측 → 신랑 측)의 방향·품목·시기 | **#44**의 `예물 교환`은 신랑·신부가 **서로의 왼손 약지에 반지를 끼워 주는 것** — 양가 방향·함·예단·체크박스 없음 |
| #31 보자기·예단·함·답례품 포장 가이드 | 포장 4단계 + 선물 태그 | **#43·#44**는 포장·태그·리본 매는 법 없음 |
| #35 혼주 인사말·축사 카드 | 혼주·신랑신부 인사 원고 | **#43**은 양가 어머니가 **초를 켜는 의식**을 설명할 뿐 인사 원고·축사 없음 |
| #27 한영 식순지·테이블 사인 | 하객용 인쇄 식순지 6순서 + 사인 | **#43·#44**는 하객용 식순지도 사인이도 아님 |
| #40 전통 혼례 복식·한복 가이드 | 활옷·원삼·사모관대·한복 | **#43**은 어머니 한복·복식을 다루지 않음 — 의식과 촛불만 |
| #38 방명록 / #39 청첩장·RSVP / #33 피로연 메뉴 / #34 상견례 / #29 좌석표 | 각 주제 | **#43·#44**는 방명록·청첩장·메뉴·상견례·좌석과 무관한 **예식 첫 순서(촛불)와 중간 순서(반지)** |
| (기존 없음) 화촉 점화 / 결혼반지·예물 교환 | — | **새 테마 2종**: `hwachok`·`candle lighting`과 `ring exchange`·`wedding rings`·`ring bearer`가 처음으로 헤드라인에 등장 |

---

## 1. 핀 #43 — Korean Wedding Candle Lighting Guide (화촉 점화)

**이미지**: `promo/etsy/pin-43-korean-wedding-candle-lighting-guide.png`

**제목 (71자 / 100자 이내)**
```
Korean Wedding Candle Lighting Guide, Hwachok Bilingual Candle Ceremony
```

**설명 (487자 / 500자 이내)**
```
Who lights the candles at a Korean wedding, and what do the colors mean? Hwachok (화촉) is the candle lighting that opens the ceremony: both mothers light a candle each — traditionally blue for the groom's side, red for the bride's — then bow to each other and greet the guests. A bilingual card explains the word, who lights, the order and what it means. Send your names and wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #42가 6/2에 간 보드. 6/7 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**발행 예정일**
- **2027-06-07 (월)** — #42(6/2 수)와 5일 간격. 봄 웨딩 시즌 마무리 + 가을 웨딩 시즌(9~10월) 준비. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding` | 14 | 8 | `wedding candles` | 15 |
| 2 | `hwachok` | 7 | 9 | `wedding guide` | 13 |
| 3 | `candle lighting` | 15 | 10 | `korean culture` | 14 |
| 4 | `wedding ceremony` | 16 | 11 | `wedding planning` | 16 |
| 5 | `korean tradition` | 16 | 12 | `printable wedding` | 17 |
| 6 | `bilingual wedding` | 17 | 13 | `no canva` | 8 |
| 7 | `korean english` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 135자)**
```
#koreanwedding #hwachok #candlelighting #weddingceremony #bilingualwedding #koreanenglish #weddingcandles #결혼식 #화촉점화 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(487자)에 해시태그(135자)를 그대로 붙이면 622자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(419자) 아래 짧은 해시태그 세트(77자)를 붙이면 496자로 500자 안에 든다 — `#koreanwedding #hwachok #candlelighting #bilingualwedding #koreanenglish #결혼식`

**ALT 텍스트**
```
Korean wedding candle lighting guide pin: watercolor still life on warm hanji — two tall taper candles, one pale indigo blue and one soft crimson red, in antique brass candlesticks, both lit with warm flames, a slim brass candle lighter, a folded blank cream card with a thin gold border, a celadon dish of jujubes and chestnuts, a white porcelain vase of white camellias and pine sprigs, and a crimson silk ribbon — under a cream guide panel titled 화촉 점화 6가지 · HWACHOK CANDLE LIGHTING with six cards in two columns: 01 화촉 HWACHOK — 빛날 화 · 촛불 촉 — 혼인을 '화촉을 밝힌다'고 합니다 / “Bright candle” — “to light the hwachok” also means to get married.; 02 누가 WHO LIGHTS — 양가 어머니가 한 자씩 — 오늘은 네 분이 함께하기도 / Each mother lights one candle — today all four parents may join.; 03 촛불 CANDLES — 신랑 측 푸른 초 · 신부 측 붉은 초 — 흰 초도 흔합니다 / Blue for the groom's side, red for the bride's — white is common too.; 04 순서 ORDER — 입장 → 점화 → 맞절 → 하객 인사 → 혼주석 착석 / Walk in → light → bow to each other → greet guests → take seats.; 05 의미 MEANING — 두 집안이 만나 하나의 빛 — 두 사람의 앞날을 밝힙니다 / Two families become one light — a blessing on the couple's future.; 06 언제 WHEN — 개식 직후 첫 순서 — 예식장에 따라 생략하기도 합니다 / Right after the opening — some venues skip it or change the order. — a note 순서 · 촛불 색 · 생략 여부는 예식장과 집안에 따라 다릅니다. / Order, candle colors and whether it is included vary by venue and family., headline Korean Wedding Candle Lighting Guide, 화촉 점화 한영 가이드 — 양가 어머니가 밝히는 첫 불빛, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌 마무리와 가을 웨딩 시즌 준비에 모두 통하는 예식 첫 순서 안내. **6/7(월)** 발행을 권한다(#42 6/2와 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(화촉 점화 가이드 1종·한글/영문 병기·6칸 카드·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(화촉 점화 재확인)**: ① **화촉(華燭)** — "화사하게 물들인 초" 또는 혼례 의식 때 촛불을 밝히는 데서 **혼례를 달리 이르는 말**이며 "화촉을 밝힌다"는 곧 혼인한다는 뜻이다. ② 오늘날 웨딩홀 예식에서는 **개식 직후 첫 순서**로, **양가 어머니가 한 사람씩** 초에 불을 붙이는 형태가 가장 일반적이다(최근에는 양가 부모 네 분이 함께 입장하기도 함). ③ **촛불 색** — 많은 예식장에서 **신랑 측 어머니는 청초(푸른 초), 신부 측 어머니는 홍초(붉은 초)**로 안내하고, 서는 위치는 신랑 어머니 왼쪽·신부 어머니 오른쪽인 곳이 많지만 **예식장·지역·집안에 따라 다르다**. 2026-12-28 교차 확인 결과 일부 예절 칼럼(평택시민신문, 2009)은 홍초·청초의 좌우를 반대로 적어 자료마다 차이가 있어, 핀에는 "전통적으로 신랑 측 푸른 초 · 신부 측 붉은 초"라고만 적고 하단 메모에 "순서·촛불 색·생략 여부는 예식장과 집안에 따라 다릅니다"를 명시했다. 최근에는 흰 초 두 자리를 쓰는 예식장도 많다. ④ **순서** — 양가 어머니 입장(손을 맞잡고) → 단상에서 점화(신랑 어머니 먼저, 이어서 신부 어머니인 곳이 많음) → 단상 앞에서 서로 맞절 → 하객에게 인사 → 혼주석 착석. 점화 도구는 예식장 도우미(예도)가 전달하거나 화촉봉·긴 라이터를 쓴다. ⑤ **유래** — 조선 전통 혼례에는 촛불 점화 의식이 없었고, 근·현대 웨딩홀 예식에서 서양식 촛불 연출과 결합해 자리 잡은 **현대적 관습**이라는 점을 예절 칼럼이 짚고 있다. 종교 예식(교회 등)에서는 순서가 달라질 수 있고, 예식장에 따라 **생략하거나 변형**하기도 한다(2026-12-28 교차 확인: allhoneytip.com `화촉점화 뜻·순서·사회자 멘트`, omusician.com/column/candle-lighting-ceremony-bgm/ `화촉점화 순서와 음악`, m.blog.naver.com/rrrrtttt565/224423658187 `화촉점화 의미·최신 순서`, wedding21.co.kr/news/articleView.html?idxno=9361, blog.dalpeng.com/5623, nobilitium.co.kr/sub/sub06_01.html, dswedding.co.kr/68, pttimes.com/news/articleView.html?idxno=18157).
- 로마자 표기는 국어의 로마자 표기법(Revised Romanization)을 따랐다(화촉 hwachok, 점화 jeomhwa). 미국식 영어 철자를 썼다.
- 폐백(PAEBAEK · PYEBAEK)·함·예단·`축의` 표현은 이 핀 이미지에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #44 — Korean Wedding Ring Exchange Guide (결혼반지 · 예물 교환)

**이미지**: `promo/etsy/pin-44-korean-wedding-ring-exchange-guide.png`

**제목 (75자 / 100자 이내)**
```
Korean Wedding Ring Exchange Guide, Bilingual Korean English Ceremony Cards
```

**설명 (490자 / 500자 이내)**
```
Where do the rings go on at a Korean wedding, and on which finger? After the vows and before the declaration, the groom slips a ring on the bride's left ring finger, then the bride on his. A bilingual card shows who brings them — the hall attendant or a flower child, on a tray or ring pillow — why a circle means lasting love, and how couples do it today. Send your names and wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #43이 6/7에 간 보드. 6/12 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**발행 예정일**
- **2027-06-12 (토)** — #43(6/7 월)과 5일 간격. 봄 웨딩 시즌 마무리·가을 웨딩 시즌(9~10월) 준비. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `wedding rings` | 13 | 8 | `korean english` | 14 |
| 2 | `ring exchange` | 13 | 9 | `wedding ring` | 12 |
| 3 | `korean wedding` | 14 | 10 | `ring bearer` | 11 |
| 4 | `wedding ceremony` | 16 | 11 | `wedding planning` | 16 |
| 5 | `wedding guide` | 13 | 12 | `printable wedding` | 17 |
| 6 | `korean tradition` | 16 | 13 | `no canva` | 8 |
| 7 | `bilingual wedding` | 17 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 136자)**
```
#koreanwedding #ringexchange #weddingrings #weddingceremony #bilingualwedding #koreanenglish #weddingguide #결혼식 #예물교환 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(490자)에 해시태그(136자)를 그대로 붙이면 626자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(422자) 아래 짧은 해시태그 세트(75자)를 붙이면 497자로 500자 안에 든다 — `#koreanwedding #ringexchange #weddingrings #bilingualwedding #koreanenglish`

**ALT 텍스트**
```
Korean wedding ring exchange guide pin: watercolor still life on warm hanji — a small cream ring pillow with a gold cord and crimson tassel holding a gold wedding band, an open small cream ring box lined with ivory silk holding a second gold ring, a blank cream card with a thin gold border on a small stand, a gold fountain pen, a small white porcelain dish, a white porcelain vase of white camellias and pine sprigs, and a crimson silk ribbon — under a cream guide panel titled 결혼반지 교환 6가지 · RING EXCHANGE with six cards in two columns: 01 교환 EXCHANGE — 혼인서약 뒤, 성혼선언 앞에서 서로의 반지를 끼워 줍니다 / After the vows and before the declaration, each puts on the other's ring.; 02 누가 WHO BRINGS — 보통 예도나 화동이 쟁반·링 필로우에 담아 전합니다 / Usually the hall attendant or a flower child brings a tray or ring pillow.; 03 어느 손 FINGER — 왼손 약지(넷째 손가락) — 끝 없는 원처럼 영원한 사랑 / The left ring finger, the fourth — a circle with no end.; 04 의미 MEANING — 끝이 없는 원 — 변하지 않는 사랑을 뜻합니다 / A ring is a circle with no end — a sign of lasting love.; 05 순서 FLOW — 신랑이 신부에게 먼저, 이어서 신부가 신랑에게 / The groom goes first, then the bride slips the ring on him.; 06 오늘날 TODAY — 반지를 미리 끼고 오거나 예물 교환을 생략하기도 합니다 / Many wear their rings in, or skip the exchange entirely. — a note 순서와 진행은 주례·예식장에 따라 다릅니다 — 반지는 식 전에 맡겨 두세요. / Order and handling vary by officiant and venue — hand over the rings before the ceremony., headline Korean Wedding Ring Exchange Guide, 결혼반지 · 예물 교환 한영 가이드 — 누가 언제 어느 손가락에, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌 마무리와 가을 웨딩 시즌 준비에 맞는 반지 교환 안내. **6/12(토)** 발행을 권한다(#43 6/7과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(결혼반지·예물 교환 가이드 1종·한글/영문 병기·6칸 카드·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(반지 교환 재확인)**: ① 한국 예식에서 **예물 교환**은 보통 **혼인서약 뒤·성혼선언 앞**에 들어가며(성혼선언 뒤나 주례사 뒤에 넣는 예식장도 있음), 신랑이 먼저 신부의 **왼손 약지(넷째 손가락)**에 반지를 끼워 주고 이어서 신부가 신랑의 왼손 약지에 끼워 준다. ② **반지를 전달하는 사람** — 웨딩홀 진행 도우미(**예도**)가 쟁반이나 케이스에 담아 건네는 경우가 가장 흔하고, 어린 친척 아이가 **링 필로우**에 담아 나오는 **화동(링베어러)** 연출도 있다. 반지는 분실을 막기 위해 **예식 전에 예도·도우미에게 맡겨 두는** 경우가 많다. ③ **의미** — 끝이 없는 원은 변치 않는 사랑을 상징하며, 왼손 약지가 심장과 이어졌다는 믿음은 16세기 튜더 왕조 시기 서양에서 유래했다. ④ **오늘날** — 이미 반지를 끼고 입장하거나 예물 교환 순서를 **생략**하는 커플도 많고, 진행 순서·동선은 주례·예식장에 따라 다르다. ⑤ 주의 — 이 핀의 `예물 교환`은 **신랑·신부가 서로 반지를 주고받는 것**이며, 양가가 주고받는 함·예단(#41)과는 다른 말이다(2026-12-28 교차 확인: onkorea.co.kr/plus/lifeinfo/25747 `결혼식 반지 교환 순서`, m.blog.naver.com/wedding-ent/220647596563 `결혼식 순서·대본`, thefore.co.kr/결혼식순서/ `예물교환 생략가능`, signatureconvention.com/36 `주례없는 예식 순서`, m.blog.naver.com/wjd2vna/221575397824 `결혼식 사회 보는 법 11. 예물 교환`, m.blog.naver.com/gga_oyo/222462158875 `예식도우미의 모든 것`, readymarry.com/wiki/glossary/예식-도우미).
- 로마자 표기는 국어의 로마자 표기법(Revised Romanization)을 따랐다(예물 yemul, 예도 yedo, 화동 hwadong). `ring bearer`·`flower child`는 영어권에서 통용되는 표기다.
- 폐백(PAEBAEK · PYEBAEK)·함·예단·`축의` 표기는 이 핀 이미지에 등장하지 않는다(방향 오기 0건).
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#44)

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
| **6/7(월)** | **#43 화촉 점화 한영 가이드 (Hwachok Candle Lighting)** | 샵 홈 | #42와 5일 간격. 봄 웨딩 마무리·가을 웨딩 예식 첫 순서 준비 |
| **6/12(토)** | **#44 결혼반지·예물 교환 한영 가이드 (Ring Exchange)** | 샵 홈 | #43과 5일 간격. 봄 웨딩 마무리·가을 웨딩 예식 중간 순서 준비 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38·#39·#40·#41·#42·#43·#44는 가을 웨딩 시즌(9~10월)에, #32는 가을(9~10월)에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Facebook 1 · Reddit 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Facebook 국제커플·한인 가족 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-43-korean-wedding-candle-lighting-guide.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 6/7 #43 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
For couples who've been to Korean weddings: the very first order on the program is often the candle lighting.

Both mothers walk in together, each lights a candle, bow to each other, then greet the guests before taking their seats. Traditionally the groom's mother lights the blue candle and the bride's mother lights the red one — though many wedding halls today use two white candles instead.

I'm curious how it's done in different families: did only the two mothers light the candles, or did all four parents come in together? And do newer weddings still keep the candle lighting, or has it been dropped from the order?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English celebration paper for a living — bilingual wedding guides like this candle lighting one are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 화촉 점화 설명은 공개 자료(웨딩홀 식순 안내·예절 칼럼 등)로 확인한 내용만 썼다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 표현 없음. "신랑 측 어머니 = 푸른 초, 신부 측 어머니 = 붉은 초"는 "전통적으로"라는 단서를 붙여 적었고, 예식장에 따라 다르다는 점을 본문에 그대로 유지할 것.
- Reddit 글과 3~5일 간격으로 올린다.

### 글 2 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican` · `r/korea` · `r/wedding`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 6/12 #44 발행과 같은 주.

**제목**
```
Bilingual Korean-English wedding — where does the ring exchange go, and who brings the rings?
```
**본문**
```
We're planning a ceremony that has to work for Korean-speaking grandparents and English-speaking friends. I'm trying to pin down the ring exchange.

From what I've read, in a Korean ceremony it usually comes after the vows and before the declaration: the groom puts the ring on the bride's left ring finger first, then the bride puts it on his. For the bilingual couples here — did your emcee explain the ring exchange in both languages, or just one?

Also, who brings the rings up? I've seen the hall attendant bring a tray, a flower child carry a ring pillow, and a friend hand them over. Where do the rings stay before the ceremony so they don't get lost? And did you keep the ring exchange at all, or skip it because you already wore your rings in?

Curious how bilingual couples here actually did it.
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 벤더 자기홍보 규칙이 따로 있으니 **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고**, 메인에는 질문 중심으로 올린다. `r/AsianAmerican`에 올릴 경우 제목을 `Bilingual Korean-English wedding — who brought the rings, and in which order?`로 바꿔 같은 본문을 쓴다. `r/korea`에 올릴 경우 제목을 `For bilingual couples: how did your Korean wedding handle the ring exchange?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 언급 없음. 함·예단 방향은 등장하지 않는다.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — wedding ring exchange guides are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "I'm trying to pin down", "Curious how bilingual couples here actually did it" 같은 일반적 서술만 사용하고, 실제 손님 사례를 만들지 않았다.

---

## 5. 검수 기록 (2026-12-28)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop43.png`·`_panelcrop44.png`), 경계 크롭(`_boundary43.png`·`_boundary44.png`), 하단 띠 크롭(`_bottom43.png`·`_bottom44.png`), 236×354 썸네일(`_thumb43.png`·`_thumb44.png`)로 재확인했다.
- 1차 렌더에서 폭 검산·배치가 모두 통과해 재렌더 없이 확정했다.
- **#43**: `Korean Wedding` 533.5px / `Candle Lighting Guide` 712.0px(한도 900), 한글 줄 690.0px(한도 900), 캡션 559.6px(한도 880), 패널 제목 519.2px(한도 800), 6칸 한글 327.1·326.8·333.2·308.8·345.0·340.9px, 영문 320.6·299.3·310.8·304.3·305.5·305.5px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 276.0·345.4px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 500.0·522.5·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#43 배치**: 패널 y 334~696, 아트 첫 물체(촛불 불꽃 끝)는 pin y≈731 → **간격 35px**(겹침 0). 정물 본체는 pin y≈1174까지, 바닥 그림자 끝은 1186. 하단 페이드를 1178→1214로 늦춰 정물 밑동을 가리지 않았고(`_bottom43.png` 확인), 배지(y 1218~1282)와 겹침 0.
- **#44**: `Korean Wedding` 533.5px / `Ring Exchange Guide` 680.0px(한도 900), 한글 줄 764.8px(한도 900), 캡션 520.8px(한도 880), 패널 제목 406.8px(한도 800), 6칸 한글 358.0·325.7·339.0·281.4·293.4·352.9px, 영문 349.2·341.3·255.5·248.5·277.8·264.5px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 343.2·427.6px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 485.2·496.4·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#44 배치**: 패널 y 334~716, 아트 첫 물체는 pin y≈765 → **간격 49px**, 아트 마지막 물체(그림자 끝)는 pin y≈1153으로 배지(1218~) 위에 온전히 들어온다(`_boundary44.png`·`_bottom44.png` 확인).
- **236×354 축소 가독성**: #43 헤드라인·한글 줄·`화촉 점화 6가지 · HWACHOK CANDLE LIGHTING`·여섯 항목 제목(화촉·누가·촛불·순서·의미·언제)·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘. #44 헤드라인·한글 줄·`결혼반지 교환 6가지 · RING EXCHANGE`·여섯 항목 제목(교환·누가·어느 손·의미·순서·오늘날)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #43 아트는 푸른 초·붉은 초가 꽂힌 놋쇠 촛대 두 개(둘 다 점화됨), 놋쇠 점화 도구, 빈 크림 카드, 대추·밤 청자 접시, 흰 동백·솔 화병, 진홍 리본만, #44 아트는 금반지가 얹힌 빈 크림 링 필로우, 열린 반지 상자와 금반지, 빈 크림 카드, 금 만년필, 흰 접시, 흰 동백·솔 화병, 진홍 리본만 그려져 있다. 손·사람 없음(기형 0건). 빈 카드 2종은 글자 없이 비어 있다.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb43.png`·`_thumb44.png`·`_panelcrop43.png`·`_panelcrop44.png`·`_boundary43.png`·`_boundary44.png`·`_bottom43.png`·`_bottom44.png`)은 확인용으로만 쓰고 커밋하지 않는다(스크립트가 앞의 6종을 재출력).

---

## 6. 금지어 grep 0건 확인표 (2026-12-28)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #43·#44 제목·설명·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문.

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
| `paebaek`/`pyebaek` 단독 표기 | 두 표기 중 하나만 있는 줄 | 해당 없음(핀 이미지 언급 0) | 해당 없음(이 문서는 전부 `PAEBAEK · PYEBAEK` 병기) | 해당 없음(언급 0) |
| `Romanisation` 혼용 | `(?i)romanis` | 0 | 0 (`Revised Romanization`) | 0 |
| 필수: `NO CANVA · WE TYPESET IT FOR YOU` | 이미지 배지 | 있음(두 핀 배지) | 있음(두 핀 설명 `No Canva`) | 있음(디스클로저 댓글) |

---

## 7. 핵심 파일 경로

- `promo/etsy/pin-43-korean-wedding-candle-lighting-guide.png` (핀 #43, 1000×1500, 1,033,045 bytes)
- `promo/etsy/pin-44-korean-wedding-ring-exchange-guide.png` (핀 #44, 1000×1500, 998,685 bytes)
- `promo/etsy/source/compose_pin43.py` (12,023 bytes) · `promo/etsy/source/compose_pin44.py` (12,160 bytes) (재출력용)
- `promo/etsy/source/korean-wedding-hwachok-art.png` (1,150,112 bytes) · `promo/etsy/source/korean-wedding-ring-exchange-art.png` (1,105,269 bytes) (아트 원본)
- `promo/etsy/etsy_promo_pin43_pin44_2026-12-28.md` (이 문서)
