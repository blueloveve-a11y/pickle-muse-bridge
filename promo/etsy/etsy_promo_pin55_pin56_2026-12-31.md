# Etsy `SeoulWeddingPaper` — Pinterest 핀 #55·#56 + 커뮤니티 홍보글 패키지 (2026-12-31)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-31 (세컨드 폰 17:32 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건** · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·free·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **폐백 언급 없음**(PAEBAEK · PYEBAEK 병기 규칙 해당 없음) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위, 최하단 URL 글자 끝 y=1376) · **미국식 영어 철자 통일**(`neighbor`·`color`·`honor` 등 — 영국식 철자 0건) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-55-korean-coming-of-age-gwallye-gyerye-guide.png` | **핀 #55** — Korean Coming-of-Age Ceremony: Gwallye & Gyerye (관례와 계례 — 어른이 되는 첫 의례) | 1000×1500 (2:3), RGB PNG, 1,024,674 bytes |
| `promo/etsy/pin-56-korean-traditional-knots-maedeup-guide.png` | **핀 #56** — Korean Traditional Knots: Maedeup (한국 전통 매듭 — 실로 맺는 여덟 가지 이름) | 1000×1500 (2:3), RGB PNG, 973,900 bytes |
| `promo/etsy/source/korean-coming-of-age-art.png` | 핀 #55 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/korean-knots-art.png` | 핀 #56 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin55.py` | 핀 #55 조판 스크립트 (패널·성년 의례 8칸 원형 번호 배지 2열 4행) | Pillow |
| `promo/etsy/source/compose_pin56.py` | 핀 #56 조판 스크립트 (패널·전통 매듭 8칸 원형 번호 배지 2열 4행) | Pillow |
| `promo/etsy/etsy_promo_pin55_pin56_2026-12-31.md` | 이 문서 | — |

> git에는 **완성 핀 PNG 2장 + 이 문서 1개 = 신규 3개 파일만** 스테이징한다. 아트 원본·조판 스크립트·검수용 크롭(`_thumb55.png`·`_panelcrop55.png`·`_boundary55.png`·`_bottom55.png`·`_zoombot55.png`, `_thumb56.png`·`_panelcrop56.png`·`_boundary56.png`·`_bottom56.png`·`_zoombot56.png`, `_dbg55.png`·`_dbg56.png`)은 로컬(`promo/etsy/source/`)에만 두고 커밋하지 않는다.

### 만든 방식
- **핀 #55**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **나무 관모대 위에 놓인 검은 갓(갓끈 포함)**, **분홍 비단 천 위에 놓인 은비녀**, **작은 놋 술잔과 흰 사기 술병**, **청홍실로 묶은 빈 크림 접지 카드**, **붉은 매화 가지가 꽂힌 흰 도자기 화병**이 밝은 나무 탁자 위에 놓인 모습. 864×1152(정물 띠 art y=480~1040) 아트가 패널과 배지 사이 빈 띠(핀 y 727~1180)보다 세로로 길어, **아트를 0.80배(691×922)로 줄여 가운데에 놓고** 사방 가장자리를 페더링(좌우 40px·상단 160px·하단 60px)해, 아트의 빈 상단 한지(0~420행)를 좌우·상하 반전 타일링한 **한지 배경(1000×1500)** 위에 합성했다(정물 콘텐츠 맨 위 pin y=726). 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~718)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **성년 의례 8가지**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지 + 한글·한자 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).
- **핀 #56**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **크림 비단 천 위에 놓인 매듭 노리개(붉은·푸른 술)**, **놋 접시에 담긴 여러 색 실 매듭(붉은·푸른·노란·초록)**, **진홍실로 묶은 빈 크림 카드**, **작은 술 두 개**, **연분홍 동백이 꽂힌 흰 도자기 화병**이 밝은 나무 탁자 위에 놓인 모습. 864×1152(정물 띠 art y=456~1092) 아트를 **0.70배(605×806)로 줄여 가운데에 놓고** 사방을 페더링(좌우 26·30px·상단 160px·하단 24px)해 같은 방식의 한지 배경 위에 합성했다(정물 콘텐츠 맨 위 pin y=726). 상단 크림 베일(300→450, alpha 214). 패널(y 334~718)에는 **전통 매듭 8가지**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지 + 한글 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것 — 최종 확정본)

**핀 #55 — `pin-55-korean-coming-of-age-gwallye-gyerye-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Coming-of-Age` / `Gwallye & Gyerye`
- 한글 줄 `관례와 계례 — 어른이 되는 첫 의례`
- 캡션 `SAMGARYE · CHORYE · ADULT NAME · KOREAN + ENGLISH`
- 패널 제목 `성년 의례 8가지 · FROM GWALLYE TO THE COMING-OF-AGE DAY`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 관례 冠禮 GWALLYE · FOR BOYS` — `남자아이가 상투를 틀고 갓을 써서 성인이 됩니다` / `Boys tied up their hair and put on a hat to become adults.`
  - `02 계례 笄禮 GYERYE · FOR GIRLS` — `여자아이가 쪽을 찌고 비녀를 꽂아 성인이 됩니다` / `Girls pinned up their hair and set a hairpin to become adults.`
  - `03 시가례 始加禮 THE FIRST ROUND` — `첫 번째 관을 씌우고 옷을 갖춰 입습니다` / `The first of three rounds gives the first cap and robe.`
  - `04 재가례 再加禮 THE SECOND ROUND` — `두 번째 관을 씌워 한 단계 더 갖춥니다` / `The second round adds a new cap and a higher robe.`
  - `05 삼가례 三加禮 THE THIRD ROUND` — `세 번째 관을 씌워 어른의 차림을 마칩니다` / `The third cap completes the full adult dress.`
  - `06 초례 醮禮 THE FIRST CUP` — `빈이 내린 술 한 잔을 받아 마십니다` / `The guest of honor offers a cup of wine to drink.`
  - `07 자 字 THE ADULT NAME` — `빈이 지어 주는 새 이름, 자로 불립니다` / `The guest of honor gives a new adult name, the 자.`
  - `08 성년의 날 COMING-OF-AGE DAY` — `5월 셋째 월요일, 오늘날의 성년례입니다` / `The third Monday of May — Korea's modern coming-of-age day.`
- 메모 두 줄
  - `조선시대에는 남자는 15~20세에 관례를, 여자는 15세 무렵에 계례를 치렀습니다.`
  - `In Joseon, boys had 관례 between 15 and 20 and girls had 계례 around 15.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Coming-of-Age Ceremony Guide` / `GWALLYE & GYERYE · SAMGARYE · CHORYE · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #56 — `pin-56-korean-traditional-knots-maedeup-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Traditional` / `Knots — Maedeup`
- 한글 줄 `한국 전통 매듭 — 실로 맺는 여덟 가지 이름`
- 캡션 `NORIGAE · SILK CORD · TASSELS · KOREAN + ENGLISH`
- 패널 제목 `전통 매듭 8가지 · NAMED AFTER FLOWERS, INSECTS & THINGS`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 도래매듭 DORAE · THE FIRST KNOT` — `모든 매듭의 시작과 마무리를 잇는 둥근 매듭` / `The round basic knot that begins and ends every piece.`
  - `02 생쪽매듭 SAENGJJOK · GINGER SLICE` — `생강의 한 쪽을 닮아 기쁨을 뜻하는 매듭` / `Shaped like a slice of ginger, it stands for joy.`
  - `03 매화매듭 MAEHWA · PLUM BLOSSOM` — `순결과 청순을 뜻하며 노리개에 쓰였습니다` / `The plum blossom knot stands for purity; used on norigae.`
  - `04 국화매듭 GUKHWA · CHRYSANTHEMUM` — `생쪽매듭을 이어 국화 꽃송이처럼 엮은 매듭` / `Saengjjok knots joined into a chrysanthemum bloom.`
  - `05 연봉매듭 YEONBONG · LOTUS BUD` — `연꽃 봉오리를 닮아 옛 적삼의 단추로 쓰였습니다` / `Shaped like a lotus bud; a button on old jackets.`
  - `06 나비매듭 NABI · BUTTERFLY` — `나비 날개처럼 활짝 펼쳐지는 매듭` / `Loops that open wide like butterfly wings.`
  - `07 잠자리매듭 JAMJARI · DRAGONFLY` — `잠자리를 닮아 주머니끈에 자주 쓰였습니다` / `A dragonfly knot often tied onto pouch strings.`
  - `08 동심결매듭 DONGSIMGYEOL · TWO HEARTS` — `두 고리가 맞물려 사주보 등 길일에 쓰였습니다` / `Two linked rings — one heart; tied on 사주보 cloth for auspicious days.`
- 메모 두 줄
  - `혼례 노리개와 가마 장식에 쓰였고, 매듭장은 1968년 국가무형유산이 되었습니다.`
  - `Used on wedding norigae and palanquin tassels; maedeupjang became a National Intangible Heritage in 1968.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Traditional Knots Guide` / `MAEDEUP · NORIGAE · SILK CORD · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#54와 겹치지 않게 한 것

2026-12-31 `promo/etsy/`의 기존 핀 #1~#54(파일명 47장 + 초기 `pinterest-*.png` 7장)와 메타 문서 23종의 헤드라인·패널 제목·설명을 전수 대조했다. #1~#54가 다룬 주제: 폐백(PAEBAEK · PYEBAEK), 환갑·칠순·팔순 잔치 상·감사장, 백일·돌잔치·돌잡이, 설날 세배, 3세대 번들, 상견례, 식순지·좌석·청첩장 문구·RSVP·봉투·메뉴·방명록·복식·용어·보자기·함·예단·혼주 인사말·사회자 멘트·화촉·반지·가족사진·당일 시간표·예식장 질문·시댁·처가 호칭·이름 표기·전통 혼례 상징·육례·화촉 점화·결혼반지·나이 이름(환갑~백수)·중매와 맞선. 그중 **성년이 되는 의례(관례·계례)**와 **전통 매듭 공예(매듭 이름 8가지)**를 다룬 핀은 0건이었다.

- **확정 #55 Korean Coming-of-Age Ceremony: Gwallye & Gyerye (관례와 계례 — 어른이 되는 첫 의례)** — 지금까지 핀은 모두 **혼인·출생·생신·명절** 의례였고, 관혼상제의 첫 관문인 **관(冠) — 성년 의례**는 처음이다. #52 육례는 혼인 절차, #54 중매·맞선은 배우자를 만나는 과정, #40 복식은 혼례복이라 모두 다르다. #53 나이 이름 8가지는 60·70·80세 생신을 부르는 이름이고, #55는 **15~20세에 어른이 되는 관례·계례 절차(시가례·재가례·삼가례·초례·자)와 오늘날의 성년의 날**이다. 겹치는 제목 낱말 0.
- **확정 #56 Korean Traditional Knots: Maedeup (한국 전통 매듭 — 실로 맺는 여덟 가지 이름)** — #40 복식은 활옷·원삼·사모관대라는 **옷**, #41 함·예단은 **예물 품목**, #31 보자기 포장은 **선물 포장 4단계**다. #56은 옷·예물이 아니라 **실(다회)로 맺는 매듭 자체의 여덟 이름과 모양(도래·생쪽·매화·국화·연봉·나비·잠자리·동심결)**이다. #26 답례품 태그의 `전통 매듭` 모티프 3종(아이콘)과 #31의 `03 매듭 묶기` 단계와는 대상이 다르다. #50 전통 혼례 상징 8가지는 **혼례상 물건(기러기·원앙·청실홍실·표주박·대추밤·소나무대나무·닭·쌀)**의 뜻이라 겹치는 제목 0.
- 검토 후 제외한 후보: ① 십장생(열 가지 불로장생 상징) — 항목이 10개이고 #50의 소나무·대나무와 겹쳐 보류. ② 한복 부위 명칭(저고리·치고리·고름) — #40 복식·한복 가이드와 인접. ③ 신부 장신구(족두리·비녀·노리개·은장도) — 이전 회차 보류 전례 유지(#40 인접). ④ 한국 성씨·본관·항렬 — 문화 교육은 되나 의례·상품 연결이 약함. ⑤ 전통 편지 예절 — 의례보다 문장 예절이라 상품 연결 약함. ⑥ 띠·십이지 — #54 궁합과 인접하고 12칸이라 8칸 패널과 안 맞음. ⑦ 궁중 잔치 음식·다과 — #33 피로연 메뉴판과 겹침. ⑧ 전통 놀이(윷놀이·제기차기) — 의례가 아닌 놀이. ⑨ 결혼식 하객 예절·드레스코드 — 이전 회차 제외 전례 유지. ⑩ 하객 축하금 봉투 — `축의` 금지어·금액 화제로 제외. ⑪ 결혼식 예산·스드메 체크리스트 — 숫자 금지. ⑫ 혼인신고·비자 안내 — 법·제도 개정 위험. ⑬ 택일(날 고르기) — #52 청기 항목과 겹침. ⑭ 추석 차례·제례 — 이전 회차 제외·계절 보류.

| 기존 핀 | 기존 | #55·#56이 다르게 간 지점 |
|---|---|---|
| #52 육례 六禮 / #54 중매와 맞선 | 혼인이 정해진 뒤의 여섯 의례 / 배우자를 만나는 과정 | **#55**는 혼인이 아닌 **성년 의례(관례·계례)**. **#56**은 사람이 아닌 **실 매듭 공예** |
| #53 나이 이름 8가지 | 60·70·80·90세를 부르는 **나이 이름**(한자 뜻풀이) | **#55**는 나이 이름이 아니라 **15~20세에 치르는 어른이 되는 의식 절차**. **#56**은 실 공예 |
| #40 전통 혼례 복식 / #41 함·예단 / #31 보자기 포장 | **옷**·**예물 품목**·**선물 포장 4단계** | **#56**은 옷이 아니라 **매듭의 이름과 모양**, **#55**는 복식이 아닌 의식 절차 |
| #50 전통 혼례 상징 8가지 | 혼례상 **물건**(기러기·원앙·청실홍실·표주박·대추밤·소나무·닭·쌀)의 뜻 | **#55**는 상징물이 아닌 **의례 절차**. **#56**은 상징이 아닌 **매듭 이름**(도래·생쪽·매화·국화·연봉·나비·잠자리·동심결 — 겹침 0) |
| #26 답례품 태그 모티프 3종 | 태그에 넣는 아이콘 소재로 `전통 매듭` 1컷 | **#56**은 모티프 아이콘이 아니라 **매듭 8종의 이름·모양·뜻을 읽는 문화 가이드** |
| (기존 없음) 관례·계례·성년의 날 / 매듭 공예 | — | **새 테마 2종**: `coming of age`·`gwallye`·`gyerye`와 `knots`·`maedeup`·`norigae`가 처음으로 헤드라인에 등장 |

---

## 1. 핀 #55 — Korean Coming-of-Age Ceremony: Gwallye & Gyerye (관례와 계례 — 어른이 되는 첫 의례)

**이미지**: `promo/etsy/pin-55-korean-coming-of-age-gwallye-gyerye-guide.png`

**제목 (82자 / 100자 이내)**
```
Korean Coming-of-Age Ceremony Guide, Bilingual Korean English Gwallye Gyerye Chart
```

**설명 — 영문 (454자 / 500자 이내)**
```
Curious how a Korean child became an adult? This bilingual guide explains eight words of the traditional coming-of-age rite: 관례 (boys tied up their hair and put on a hat), 계례 (girls pinned up their hair with a hairpin), the three cap rounds 시가례·재가례·삼가례, 초례 (the first cup of wine), the adult name 자, and today's Coming-of-Age Day. Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글 (242자)**
```
한국에서 아이가 어른이 되는 전통 의례를 정리한 한영 안내입니다. 관례(남자아이가 상투를 틀고 갓을 쓰는 예), 계례(여자아이가 쪽을 찌고 비녀를 꽂는 예), 세 번 관을 바꿔 쓰는 시가례·재가례·삼가례, 술 한 잔을 받는 초례, 성인 이름 자, 그리고 오늘날의 성년의 날까지 8가지. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Rites of Passage` (이름의 보드를 만들었다면 — 관례·계례·성년의 날 전용. 없으면 기존 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)
- 2순위: `Korean Culture & Traditions` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 기존 `Korean Wedding Ideas`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-08-06 (금)** — #54(8/1 일)와 5일 간격. 가을 웨딩 시즌(9~10월) 준비·한국 전통 의례 문화 콘텐츠 수요. 겨울 졸업·성년 시즌과 5월 성년의 날 전에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean coming of age` | 20 | 8 | `bilingual card` | 14 |
| 2 | `gwallye` | 7 | 9 | `korean american` | 15 |
| 3 | `gyerye` | 6 | 10 | `coming of age day` | 17 |
| 4 | `korean ceremony` | 15 | 11 | `korean printable` | 16 |
| 5 | `korean traditions` | 17 | 12 | `korean heritage` | 15 |
| 6 | `korean culture` | 14 | 13 | `no canva` | 8 |
| 7 | `korean english` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 142자)**
```
#koreancomingofage #gwallye #gyerye #koreanceremony #koreantraditions #koreanenglish #bilingualcard #koreanamerican #관례 #계례 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(454자)에 해시태그(142자)를 그대로 붙이면 596자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(386자) 아래 짧은 해시태그 세트(54자)를 붙이면 440자로 500자 안에 든다 — `#koreancomingofage #gwallye #gyerye #koreanenglish #관례`

**대체텍스트 (ALT)**
```
Korean coming-of-age ceremony guide pin: watercolor still life on warm hanji — a black horsehair hat (gat) resting on a wooden hat stand with its braided silk chin cord, a silver hairpin (binyeo) lying on a folded pale pink silk cloth, a small brass wine cup beside a white porcelain bottle, a blank cream folded card tied with a red and blue silk cord, and a white porcelain vase holding a branch of red plum blossoms on a light wooden table — under a cream guide panel titled 성년 의례 8가지 · FROM GWALLYE TO THE COMING-OF-AGE DAY with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 관례 冠禮 GWALLYE · FOR BOYS — 남자아이가 상투를 틀고 갓을 써서 성인이 됩니다 / Boys tied up their hair and put on a hat to become adults.; 02 계례 笄禮 GYERYE · FOR GIRLS — 여자아이가 쪽을 찌고 비녀를 꽂아 성인이 됩니다 / Girls pinned up their hair and set a hairpin to become adults.; 03 시가례 始加禮 THE FIRST ROUND — 첫 번째 관을 씌우고 옷을 갖춰 입습니다 / The first of three rounds gives the first cap and robe.; 04 재가례 再加禮 THE SECOND ROUND — 두 번째 관을 씌워 한 단계 더 갖춥니다 / The second round adds a new cap and a higher robe.; 05 삼가례 三加禮 THE THIRD ROUND — 세 번째 관을 씌워 어른의 차림을 마칩니다 / The third cap completes the full adult dress.; 06 초례 醮禮 THE FIRST CUP — 빈이 내린 술 한 잔을 받아 마십니다 / The guest of honor offers a cup of wine to drink.; 07 자 字 THE ADULT NAME — 빈이 지어 주는 새 이름, 자로 불립니다 / The guest of honor gives a new adult name, the 자.; 08 성년의 날 COMING-OF-AGE DAY — 5월 셋째 월요일, 오늘날의 성년례입니다 / The third Monday of May — Korea's modern coming-of-age day. — a note 조선시대에는 남자는 15~20세에 관례를, 여자는 15세 무렵에 계례를 치렀습니다. / In Joseon, boys had 관례 between 15 and 20 and girls had 계례 around 15., headline Korean Coming-of-Age / Gwallye & Gyerye, 관례와 계례 — 어른이 되는 첫 의례, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- "한국에서 어른이 되는 일이 결혼식뿐인가?"라는 질문에 답하는 **성년 의례 어휘 가이드** — 8칸을 **관례 → 계례 → 시가례 → 재가례 → 삼가례 → 초례 → 자 → 성년의 날** 순으로 읽히게 해, 의식의 순서가 끝까지 이어지고 오늘날의 성년의 날로 닫히게 했다.
- 상단 정물의 **갓·은비녀·술잔·청홍실 카드·매화**가 "관을 쓰고 비녀를 꽂아 어른이 되는 자리"를 시각적으로 보여 준다(청홍실 카드=종이 상품 연결).
- #50(혼례 상징)·#36(혼례 용어)처럼 "단어 → 뜻"을 번호로 훑는 형식을 이어, 2열 4행 **행 우선(왼쪽→오른쪽) 번호순**으로 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 부모·교사·한인 2세·국제가정·한국문화를 검색하는 독자와 전통문화 교육 콘텐츠에 통하는 문화 카드. **8/6(금)** 발행을 권한다(#54 8/1과 5일 간격). 겨울 졸업 시즌·5월 성년의 날 전에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(성년 의례 안내 1종·한글/영문 병기·8항목·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(관례·계례 재확인)**: ① **관례(冠禮)** — 전통시대 남자 성인식. 남자아이가 15세가 넘으면(15~20세 사이) 상투를 틀고 갓(관)을 씌워 어른으로 대우했다(한국민족문화대백과 `관례`, 한국민속대백과 `성년의 날`, 국가유산진흥원 국유정담 2016.04 「관례의 어제와 오늘」). ② **계례(笄禮)** — 여자는 쪽을 찌고 비녀를 꽂는 의식으로, 15세 무렵 혼인 전에 치렀다. 족두리를 씌우고 당의·배자로 한 번 갈아입는 단가례였다(지역N문화 `사대부가의 성년식`, 한국민족문화대백과 `관례`). ③ **절차** — 택일 → 준비 → 초가례(시가례) → 재가례 → 삼가례 → 초례 → 자관자례 → 현우사당 순(국가유산진흥원, 지역N문화). 핀의 03~07은 이 가운데 **시가례·재가례·삼가례(세 번 관을 바꿔 씀) → 초례(술 한 잔) → 자관자례(자)** 를 차례로 담았다. ④ **관 이름** — 문헌·시대에 따라 시가 치관·재가 초립·삼가 복두(한국민족문화대백과) 또는 치포관·복건·망건·갓(국가유산진흥원) 등으로 달라, 핀에는 관 이름을 단정하지 않고 "첫 번째 관/두 번째 관/세 번째 관"으로 적었다. ⑤ **초례(醮禮)** — 빈이 술잔을 내리면 두 번 절하고 받아 마시는 의례(한국민족문화대백과 `관례`). ⑥ **자(字)** — 빈이 지어 주는 성인이 된 뒤의 새 이름. 계례에서는 자 대신 당호(堂號)를 지어 주기도 했다(유교문화 관례 안내). ⑦ **빈(賓)** — 관례를 주관하는 어질고 예법을 아는 손님(종손 중에서 고름). ⑧ **1894 갑오개혁·1895 단발령** 이후 전통 관례는 약화·소멸했고 성년의례는 혼례에 흡수되었다. ⑨ **성년의 날** — 1973년 4월 20일 지정 → 1975년 5월 6일 → 1985년부터 **5월 셋째 월요일**(한국민속대백과 `성년의 날`). 핀 08은 이 마지막 사실만 적었다. ⑩ 지역·집안에 따라 달랐다는 점을 감안해 핀 문구는 특정 가문 예법으로 단정하지 않았다.
- 폐백(PAEBAEK · PYEBAEK)·`축의`·`축의금`·`dol`·가격·할인 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #56 — Korean Traditional Knots: Maedeup (한국 전통 매듭 — 실로 맺는 여덟 가지 이름)

**이미지**: `promo/etsy/pin-56-korean-traditional-knots-maedeup-guide.png`

**제목 (83자 / 100자 이내)**
```
Korean Traditional Knots Guide, Bilingual Korean English Maedeup Norigae Knot Chart
```

**설명 — 영문 (449자 / 500자 이내)**
```
What is a norigae tied with, and what are those silk knots called? This bilingual guide explains eight traditional Korean knots: 도래매듭 (the round basic knot), 생쪽매듭 (ginger slice), 매화매듭 (plum blossom), 국화매듭 (chrysanthemum), 연봉매듭 (lotus bud), 나비매듭 (butterfly), 잠자리매듭 (dragonfly) and 동심결매듭 (two hearts as one, tied on 사주보 cloth). Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글 (220자)**
```
노리개에 달린 실 매듭의 이름을 정리한 한영 안내입니다. 도래매듭(모든 매듭의 시작인 둥근 매듭), 생쪽매듭(생강 쪽), 매화매듭, 국화매듭, 연봉매듭(연꽃 봉오리), 나비매듭, 잠자리매듭, 동심결매듭(두 고리가 맞물린 길일의 매듭)까지 8가지. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Culture & Traditions` (이름의 보드를 만들었다면 — 전통 공예 전용. 없으면 기존 `Korean Wedding Ideas`)
- 2순위: `Korean Wedding Ideas` (기존 보드 — 3~5일 뒤 재저장. 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-08-11 (수)** — #55(8/6 금)와 5일 간격. 가을 웨딩 시즌(9~10월) 한복·혼례 예물·노리개 수요. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean knots` | 12 | 8 | `korean english` | 14 |
| 2 | `maedeup` | 7 | 9 | `bilingual guide` | 15 |
| 3 | `norigae` | 7 | 10 | `korean wedding` | 14 |
| 4 | `korean traditional` | 18 | 11 | `korean printable` | 16 |
| 5 | `korean craft` | 12 | 12 | `tassel craft` | 12 |
| 6 | `korean heritage` | 15 | 13 | `no canva` | 8 |
| 7 | `korean culture` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 136자)**
```
#koreanknots #maedeup #norigae #koreancraft #koreantraditions #koreanenglish #koreanheritage #koreanamerican #매듭 #노리개 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(449자)에 해시태그(136자)를 그대로 붙이면 585자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(381자) 아래 짧은 해시태그 세트(49자)를 붙이면 430자로 500자 안에 든다 — `#koreanknots #maedeup #norigae #koreanenglish #매듭`

**대체텍스트 (ALT)**
```
Korean traditional knots guide pin: watercolor still life on warm hanji — a traditional norigae ornament with a knotted silk cord and red and blue tassels resting on a folded cream silk cloth, a small brass tray of colorful silk cord knots in crimson, blue, yellow and green, a blank cream card tied with a crimson silk cord, two small silk tassels, and a white porcelain vase with pale pink camellias and buds on a light wooden table — under a cream guide panel titled 전통 매듭 8가지 · NAMED AFTER FLOWERS, INSECTS & THINGS with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 도래매듭 DORAE · THE FIRST KNOT — 모든 매듭의 시작과 마무리를 잇는 둥근 매듭 / The round basic knot that begins and ends every piece.; 02 생쪽매듭 SAENGJJOK · GINGER SLICE — 생강의 한 쪽을 닮아 기쁨을 뜻하는 매듭 / Shaped like a slice of ginger, it stands for joy.; 03 매화매듭 MAEHWA · PLUM BLOSSOM — 순결과 청순을 뜻하며 노리개에 쓰였습니다 / The plum blossom knot stands for purity; used on norigae.; 04 국화매듭 GUKHWA · CHRYSANTHEMUM — 생쪽매듭을 이어 국화 꽃송이처럼 엮은 매듭 / Saengjjok knots joined into a chrysanthemum bloom.; 05 연봉매듭 YEONBONG · LOTUS BUD — 연꽃 봉오리를 닮아 옛 적삼의 단추로 쓰였습니다 / Shaped like a lotus bud; a button on old jackets.; 06 나비매듭 NABI · BUTTERFLY — 나비 날개처럼 활짝 펼쳐지는 매듭 / Loops that open wide like butterfly wings.; 07 잠자리매듭 JAMJARI · DRAGONFLY — 잠자리를 닮아 주머니끈에 자주 쓰였습니다 / A dragonfly knot often tied onto pouch strings.; 08 동심결매듭 DONGSIMGYEOL · TWO HEARTS — 두 고리가 맞물려 사주보 등 길일에 쓰였습니다 / Two linked rings — one heart; tied on 사주보 cloth for auspicious days. — a note 혼례 노리개와 가마 장식에 쓰였고, 매듭장은 1968년 국가무형유산이 되었습니다. / Used on wedding norigae and palanquin tassels; maedeupjang became a National Intangible Heritage in 1968., headline Korean Traditional / Knots — Maedeup, 한국 전통 매듭 — 실로 맺는 여덟 가지 이름, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- "노리개에 달린 저 실 매듭, 이름이 뭐지?"라는 질문을 **여덟 매듭의 이름과 모양**으로 풀어 주는 공예 어휘 가이드.
- **도래(기본) → 생쪽(생강) → 매화 → 국화 → 연봉(연꽃 봉오리) → 나비 → 잠자리 → 동심결(두 고리)** 순으로, 이름이 꽃·곤충·사물에서 왔다는 점(패널 제목 `NAMED AFTER FLOWERS, INSECTS & THINGS`)이 끝까지 이어지게 했다.
- 상단 정물의 **매듭 노리개(붉은·푸른 술)·놋 접시의 색 실 매듭·진홍실 빈 카드·동백**이 "실로 맺는 공예"와 "혼례 예물 노리개"를 시각적으로 보여 준다.
- 8칸은 **행 우선(왼쪽→오른쪽) 번호순**으로 채워 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 한복·노리개·전통 공예·한국문화를 검색하는 독자, 교사·공예 관심자·한인 2세에게 통하는 문화 카드. **8/11(수)** 발행을 권한다(#55 8/6과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(전통 매듭 안내 1종·한글/영문 병기·8매듭·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(매듭 재확인)**: ① **매듭** — 명주실을 염색해 꼬고 합사해 짠 **끈목(다회)** 으로 맺는다(한국민속대백과 `매듭`). ② **도래매듭** — 매듭의 기본이 되는 둥근 매듭으로, 매듭을 맺을 때 처음 시작해 매듭 사이를 잇거나 끝을 고정·마무리할 때 쓴다(전통매듭 안내 자료 공통). ③ **생쪽매듭** — 생강의 한 쪽을 닮아 이름 붙었고 **기쁨**을 상징하며, 가장 역사가 오래된 대표 기법. 매듭 가운데 井자 무늬가 있다(지역N문화 `식물형 매듭의 종류와 쓰임새`). ④ **매화매듭** — **순결·청순**을 상징, 선추·노리개·향집에 썼다(지역N문화). ⑤ **국화매듭** — 국화 모양이며 생쪽매듭의 응용. 매듭 가운데 가장 복잡하고 자손 번창을 상징, 족두리·노리개·수저집·귀주머니에 썼다(지역N문화, 전통매듭 자료). ⑥ **연봉매듭** — 연꽃 봉오리를 닮아 이름 붙었고 **단추매듭**이라고도 하며 옛 적삼의 단추로 썼다(지역N문화, 전통매듭 자료). ⑦ **나비매듭·잠자리매듭** — 동물형 매듭으로 나비·잠자리를 본떴고, 잠자리매듭은 주머니끈 등에 썼다(지역N문화 `30여 가지가 넘는 한국전통매듭공예의 형태와 종류`, 전통매듭 자료). ⑧ **동심결매듭** — 두 고리가 맞물린 同心結 매듭으로 사주보·보석함 등 길일에 쓰는 물건에 이용했다(전통매듭 자료). ⑨ **매듭 이름** — 주변에서 흔히 보는 물건·꽃·곤충에서 따왔고, 매듭은 앞뒤가 같고 좌우가 대칭이며 중심에서 시작해 중심 아래에서 끝난다(한국민속대백과 `매듭`). ⑩ **매듭장** — 1968년 중요무형문화재(현, 국가무형유산)로 지정(한국민족문화대백과 `매듭장`). ⑪ **쓰임** — 노리개·주머니끈·도포끈·가마·상여 등 민간 예식용 장식에 쓰였고, 민간 혼인 때 타는 가마에도 매듭과 술을 달았다(한국민속대백과 `매듭`). 핀 메모의 "혼례 노리개와 가마 장식"은 이 대목을 담았다. ⑫ 핀에는 넣지 않았으나 **노리개 삼작**은 가례·혼례의 대표적 예물로 알려져 있다(국가유산진흥원 매듭장 자료).
- 폐백(PAEBAEK · PYEBAEK)·`축의`·`축의금`·`dol`·가격·할인 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#56)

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
| 7/7(수) | #49 청첩장·자리 카드 이름 표기 가이드 (Name Spelling Guide) | 샵 홈 | #48과 5일 간격. 여름 신혼·가을 웨딩 청첩장·자리 카드 제작 시즌 |
| 7/12(월) | #50 전통 혼례 상징 8가지 뜻풀이 (Symbols & Meanings) | 샵 홈 | #49와 5일 간격. 가을 웨딩 준비·추석·설 가족 모임 대비 |
| 7/17(토) | #51 청첩장 봉투 한영 가이드 (Invitation Envelopes) | 샵 홈 | #50과 5일 간격. 가을 웨딩 청첩장 제작·발송 시즌 |
| 7/22(목) | #52 전통 혼례 육례 六禮 가이드 (Six Traditional Rites) | 샵 홈 | #51과 5일 간격. 가을 웨딩 준비·한국 전통 혼례 문화 콘텐츠 |
| 7/27(화) | #53 나이 이름 8가지 (Birthday Milestone Names) | 샵 홈 | #52와 5일 간격. 여름 생신·추석 가족 모임 시즌 |
| 8/1(일) | #54 중매와 맞선 (Matchmaking & Matseon) | 샵 홈 | #53과 5일 간격. 가을 웨딩 준비·한국 결혼 문화 콘텐츠 |
| **8/6(금)** | **#55 관례와 계례 (Coming-of-Age: Gwallye & Gyerye)** | 샵 홈 | #54와 5일 간격. 가을 웨딩 준비·한국 전통 의례 문화 콘텐츠 |
| **8/11(수)** | **#56 전통 매듭 (Traditional Knots: Maedeup)** | 샵 홈 | #55와 5일 간격. 가을 웨딩 시즌 한복·혼례 예물·노리개 수요 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38·#39·#40·#41·#42·#43·#44·#45·#46·#47·#48·#49·#50·#51·#52·#54·#56은 가을 웨딩 시즌(9~10월)에, #32·#53은 가을(9~10월) 추석·가족 모임 시즌에, #55는 겨울 졸업·성년 시즌과 5월 성년의 날 전에 재저장 1회. #48·#50은 추석·설 전 가족 모임 시즌에 한 번 더.

---

## 4. 커뮤니티 홍보글 초안 2종 (Facebook 1 · Reddit 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Facebook 한인 가족·국제가정 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-55-korean-coming-of-age-gwallye-gyerye-guide.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 8/6 #55 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Does anyone else remember hearing 관례 or 계례 growing up?

I went looking for the Korean words for a coming-of-age ceremony recently and realized how little of it I had heard before. In the Joseon period a boy became an adult through 관례 — his hair was tied up and a hat was set on his head — and a girl through 계례, her hair pinned up with a 비녀. The boy went through three rounds of cap and robe (시가례, 재가례, 삼가례), drank a first cup of wine at 초례, and was given a new adult name, his 자. The old rite faded after the 1895 short-hair order, and since 1985 Korea has kept Coming-of-Age Day on the third Monday of May.

I'm curious how many families still mark 성년의 날 at all. Did your parents or grandparents ever talk about a 관례 or 계례 in the family?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English family cards for a living — guides like this are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실례·사례를 만들지 않았고, 관례·계례·성년의 날 내용은 한국민족문화대백과·한국민속대백과·국가유산진흥원·지역N문화에서 공통으로 확인되는 내용만 썼다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 표현 없음. 구체 금액·할인율은 본문에 넣지 않았다.
- Reddit 글과 3~5일 간격으로 올린다.

### 글 2 — Reddit `r/korea` (대안: `r/AsianAmerican` · `r/Korean-American` · `r/craft`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 8/11 #56 발행과 같은 주.

**제목**
```
For anyone who grew up around hanbok: what are the silk knots on a norigae called?
```
**본문**
```
I've been reading up on traditional Korean knotwork (매듭) and trying to learn the names, and I'd like to check my understanding with people who know it.

From what I read, the round basic knot is 도래매듭, and most names come from things around us: 생쪽매듭 looks like a slice of ginger, 매화매듭 and 국화매듭 like plum blossom and chrysanthemum, 연봉매듭 like a lotus bud (it was used as a button on old jackets), 나비매듭 and 잠자리매듭 like a butterfly and a dragonfly, and 동심결매듭 is two linked rings tied on cloths and boxes for auspicious days. They are made from silk cord (다회) and finished with tassels.

If anyone grew up with norigae or hanbok: which knot do you remember first, and is knotwork still taught where you are?
```
**게시 메모·규정 준수**
- `r/korea`는 자기홍보·판매 규칙이 따로 있으니 **질문 중심으로만 올리고**, `r/AsianAmerican`에 올릴 경우 제목을 `What are the silk knots on a norigae called?`로 바꿔 같은 본문을 쓴다. `r/craft`에 올릴 경우 제목을 `Traditional Korean knots (maedeup) — are these knot names right?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — bilingual culture guides like this are some of mine, at SeoulWeddingPaper.)`
- 자기 가족 경험을 지어내지 않았다 — "I've been reading", "I'd like to check" 같은 일반적 서술만 사용하고, 실제 손님·가족 사례를 만들지 않았다.

---

## 5. 검수 기록 (2026-12-31)

### 이미지 문구 최종 확정 — 문서 ↔ 이미지 100% 일치 검수표

| 항목 | 핀 #55 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Coming-of-Age` / `Gwallye & Gyerye` | 같음 (§0·§1) | ✅ |
| 한글 줄 | `관례와 계례 — 어른이 되는 첫 의례` | 같음 | ✅ |
| 캡션 | `SAMGARYE · CHORYE · ADULT NAME · KOREAN + ENGLISH` | 같음 | ✅ |
| 패널 제목 | `성년 의례 8가지 · FROM GWALLYE TO THE COMING-OF-AGE DAY` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§1) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `관례 冠禮 GWALLYE · FOR BOYS` / `남자아이가 상투를 틀고 갓을 써서 성인이 됩니다` / `Boys tied up their hair and put on a hat to become adults.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `계례 笄禮 GYERYE · FOR GIRLS` / `여자아이가 쪽을 찌고 비녀를 꽂아 성인이 됩니다` / `Girls pinned up their hair and set a hairpin to become adults.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `시가례 始加禮 THE FIRST ROUND` / `첫 번째 관을 씌우고 옷을 갖춰 입습니다` / `The first of three rounds gives the first cap and robe.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `재가례 再加禮 THE SECOND ROUND` / `두 번째 관을 씌워 한 단계 더 갖춥니다` / `The second round adds a new cap and a higher robe.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `삼가례 三加禮 THE THIRD ROUND` / `세 번째 관을 씌워 어른의 차림을 마칩니다` / `The third cap completes the full adult dress.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `초례 醮禮 THE FIRST CUP` / `빈이 내린 술 한 잔을 받아 마십니다` / `The guest of honor offers a cup of wine to drink.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `자 字 THE ADULT NAME` / `빈이 지어 주는 새 이름, 자로 불립니다` / `The guest of honor gives a new adult name, the 자.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `성년의 날 COMING-OF-AGE DAY` / `5월 셋째 월요일, 오늘날의 성년례입니다` / `The third Monday of May — Korea's modern coming-of-age day.` | 같음 | ✅ |
| 메모 | `조선시대에는 남자는 15~20세에 관례를, 여자는 15세 무렵에 계례를 치렀습니다.` / `In Joseon, boys had 관례 between 15 and 20 and girls had 계례 around 15.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Coming-of-Age Ceremony Guide` / `GWALLYE & GYERYE · SAMGARYE · CHORYE · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

| 항목 | 핀 #56 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Traditional` / `Knots — Maedeup` | 같음 (§0·§2) | ✅ |
| 한글 줄 | `한국 전통 매듭 — 실로 맺는 여덟 가지 이름` | 같음 | ✅ |
| 캡션 | `NORIGAE · SILK CORD · TASSELS · KOREAN + ENGLISH` | 같음 | ✅ |
| 패널 제목 | `전통 매듭 8가지 · NAMED AFTER FLOWERS, INSECTS & THINGS` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§2) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `도래매듭 DORAE · THE FIRST KNOT` / `모든 매듭의 시작과 마무리를 잇는 둥근 매듭` / `The round basic knot that begins and ends every piece.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `생쪽매듭 SAENGJJOK · GINGER SLICE` / `생강의 한 쪽을 닮아 기쁨을 뜻하는 매듭` / `Shaped like a slice of ginger, it stands for joy.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `매화매듭 MAEHWA · PLUM BLOSSOM` / `순결과 청순을 뜻하며 노리개에 쓰였습니다` / `The plum blossom knot stands for purity; used on norigae.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `국화매듭 GUKHWA · CHRYSANTHEMUM` / `생쪽매듭을 이어 국화 꽃송이처럼 엮은 매듭` / `Saengjjok knots joined into a chrysanthemum bloom.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `연봉매듭 YEONBONG · LOTUS BUD` / `연꽃 봉오리를 닮아 옛 적삼의 단추로 쓰였습니다` / `Shaped like a lotus bud; a button on old jackets.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `나비매듭 NABI · BUTTERFLY` / `나비 날개처럼 활짝 펼쳐지는 매듭` / `Loops that open wide like butterfly wings.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `잠자리매듭 JAMJARI · DRAGONFLY` / `잠자리를 닮아 주머니끈에 자주 쓰였습니다` / `A dragonfly knot often tied onto pouch strings.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `동심결매듭 DONGSIMGYEOL · TWO HEARTS` / `두 고리가 맞물려 사주보 등 길일에 쓰였습니다` / `Two linked rings — one heart; tied on 사주보 cloth for auspicious days.` | 같음 | ✅ |
| 메모 | `혼례 노리개와 가마 장식에 쓰였고, 매듭장은 1968년 국가무형유산이 되었습니다.` / `Used on wedding norigae and palanquin tassels; maedeupjang became a National Intangible Heritage in 1968.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Traditional Knots Guide` / `MAEDEUP · NORIGAE · SILK CORD · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

### 배치(행 우선 vs 열 우선) 검증 — 직전 #48 피드백 반영
- 두 스크립트 모두 `for i, cue in enumerate(cues): col, row = i % 2, i // 2` — 좌표는 두 핀 모두 `cols_x=[98, 512]`, `rows_y=[380, 452, 524, 596]`(8칸).
- 이는 **행 우선(왼쪽→오른쪽)** 채움이다: i=0→(왼쪽,1행)=01, i=1→(오른쪽,1행)=02, i=2→(왼쪽,2행)=03, i=3→(오른쪽,2행)=04, i=4→(왼쪽,3행)=05, i=5→(오른쪽,3행)=06, i=6→(왼쪽,4행)=07, i=7→(오른쪽,4행)=08.
- 즉 **위에서 읽으면 두 핀 모두 01·02 → 03·04 → 05·06 → 07·08** 순이고, **왼쪽 열만 세로로 읽으면 01·03·05·07**, **오른쪽 열만 세로로 읽으면 02·04·06·08**이다. 이 문서의 §0·§1·§2·§5 표·ALT 문구는 모두 이 **행 우선** 좌표를 그대로 적었다(열 우선 서술 0건).
- `read_file`로 두 PNG 원본과 패널 크롭(`_panelcrop55.png`·`_panelcrop56.png`)을 열어 #55는 1행 01 관례|02 계례, 2행 03 시가례|04 재가례, 3행 05 삼가례|06 초례, 4행 07 자|08 성년의 날 배치를, #56은 1행 01 도래매듭|02 생쪽매듭, 2행 03 매화매듭|04 국화매듭, 3행 05 연봉매듭|06 나비매듭, 4행 07 잠자리매듭|08 동심결매듭 배치를 눈으로 재확인했다.

### 육안 검수
- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·한자·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림·오탈자 0건.** 패널 크롭(`_panelcrop55.png`·`_panelcrop56.png`), 경계 크롭(`_boundary55.png`·`_boundary56.png`), 하단 띠 크롭(`_bottom55.png`·`_bottom56.png`), 하단 확대(`_zoombot55.png`·`_zoombot56.png`), 236×354 썸네일(`_thumb55.png`·`_thumb56.png`)로 재확인했다.
- **철자 통일(미국식)**: 두 핀의 영문 문구에 `honor`(美), `color` 계열 없음, `-our/-re/-ise` 계열 영국식 철자 0건. 직전 #54 참고 메모의 영국식 표기(`-our` 계열)를 반면교사로 삼아 `neighbor`·`color`·`honor`·`center` 등 미국식만 썼는지 grep으로 재확인했다(문서 전체 포함, 아래 §6 — 검사 대상 산문에 영국식 철자 0건, 패턴 열 제외).
- **단어 중복 검수**: #55는 헤드라인 `Coming-of-Age`를 캡션에서 `SAMGARYE · CHORYE · ADULT NAME`, 한글 줄에서 `어른이 되는 첫 의례`, 패널 제목에서 `FROM GWALLYE TO THE COMING-OF-AGE DAY`로 풀어 썼다. #56은 헤드라인 `Knots — Maedeup`을 캡션에서 `NORIGAE · SILK CORD · TASSELS`, 패널 제목에서 `NAMED AFTER FLOWERS, INSECTS & THINGS`로 바꿔 피했다. 06 나비매듭 라벨 `NABI · BUTTERFLY`는 01 영문 설명의 `knot`과 낱말이 겹치지만 항목 라벨과 설명문이라 의미 혼동은 없다.
- **#55 렌더에서 확인한 것**: 아트가 패널~배지 사이(727~1180)보다 세로로 길어(원본 정물 y 480~1040 = 560px → 1.157배 시 648px) **0.80배로 축소·가운데 합성·사방 페더링**했다. 정물 맨 위(매화 가지 끝) pin y=726 → 패널 하단 718과 **간격 8px**, 정물 맨 아래(접지 카드·탁자 앞)는 y≈1115~1175으로 페이드(1150→1210) 안에서 자연스럽게 지워진다(`_bottom55.png`·`_zoombot55.png` 확인). 배지(y 1218~1282)와 겹침 0, y 1210~1216은 순수 크림(픽셀 검사 최대 편차 0).
- **#56 렌더에서 확인한 것**: 같은 이유로 **0.70배로 축소·가운데 합성·사방 페더링**했다(원본 정물 y 456~1092 = 636px). 정물 맨 위(동백 가지 끝) pin y=726 → **간격 8px**, 큰 술 끝은 y≈1165에서 페이드 안으로 들어가고 탁자 앞은 y≈1132~1172에서 지워진다(`_bottom56.png`·`_zoombot56.png` 확인). 배지와 겹침 0, y 1210~1216은 순수 크림.
- **236×354 축소 가독성**: #55 헤드라인·한글 줄·패널 제목·여덟 항목 제목(관례·계례·시가례·재가례·삼가례·초례·자·성년의 날)·배지·하단 첫 줄이 읽힘. #56 헤드라인·한글 줄·패널 제목·여덟 항목 제목(도래매듭·생쪽매듭·매화매듭·국화매듭·연봉매듭·나비매듭·잠자리매듭·동심결매듭)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #55 아트는 갓·관모대·갓끈·은비녀·분홍 천·놋 술잔·흰 술병·청홍실 빈 카드·매화 화병만, #56 아트는 매듭 노리개(붉은·푸른 술)·놋 접시 색 실 매듭·진홍실 빈 카드·작은 술 둘·동백 화병만 그려져 있다. 손·사람 없음(기형 0건). 카드는 글자 없이 비어 있다.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인: #55 1,024,674 bytes · #56 973,900 bytes)
- 임시 크롭(`_thumb55.png`·`_panelcrop55.png`·`_boundary55.png`·`_bottom55.png`·`_zoombot55.png`·`_dbg55.png`, `_thumb56.png`·`_panelcrop56.png`·`_boundary56.png`·`_bottom56.png`·`_zoombot56.png`·`_dbg56.png` — `promo/etsy/source/`에 출력)은 확인용으로만 쓰고 커밋하지 않는다.

### 폭 실측 (스크립트 check() 출력 그대로)
- **#55**: `Korean Coming-of-Age` 726.5px / `Gwallye & Gyerye` 561.5px(한도 900), 한글 줄 439.8px(한도 900), 캡션 402.6px(한도 880), 패널 제목 705.4px(한도 800), 8칸 한글 제목 93.6·93.6·137.4·137.4·137.4·93.6·49.8·91.6px(한도 190), 영문 라벨 109.3·104.3·93.6·108.5·96.6·76.8·90.7·107.4px(한도 240), 한글 설명 306.5·306.5·250.1·240.1·264.2·221.9·241.1·255.1px, 영문 설명 282.7·302.1·253.4·259.9·217.4·231.8·243.8·306.8px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 368.0·344.4px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 495.6·555.0·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#56**: `Korean Traditional` 601.5px / `Knots — Maedeup` 566.0px(한도 900), 한글 줄 540.8px(한도 900), 캡션 381.4px(한도 880), 패널 제목 695.4px(한도 800), 8칸 한글 제목 85.2·85.2·85.2·85.2·85.2·85.2·106.6·106.6px(한도 190), 영문 라벨 131.9·145.7·141.0·151.9·129.1·94.5·118.2·161.6px(한도 240), 한글 설명 278.3·250.1·270.1·274.2·306.5·213.7·270.1·292.4px, 영문 설명 269.3·217.8·288.6·261.9·238.8·204.1·228.6·340.7px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 373.8·527.8px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 397.6·491.3·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).

---

## 6. 금지어 grep 0건 확인표 (2026-12-31)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #55·#56 제목·설명(영문/한글)·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문. (아래 표의 '패턴' 열 자체는 검사 대상에서 제외)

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
| 폐백(PAEBAEK · PYEBAEK) | `폐백`·`paebaek`·`pyebaek` | 0(두 핀 모두 폐백 언급 없음 — 병기 규칙 해당 없음) | 0(이 문서의 폐백 표기는 모두 폐백(PAEBAEK · PYEBAEK) 병기) | 0(언급 없음) |
| 영국식 철자 혼용 | `(?i)colour|favour|honour|neighbour|centre|theatre|grey|behaviour|jewellery|programme|travell|cancell|organis|recognis|realis|analys|licence|practise|defence` | 0 | 0 | 0 |
| `Romanisation` 혼용 | `(?i)romanis` | 0 | 0 | 0 |
| 필수: `NO CANVA · WE TYPESET IT FOR YOU` | 이미지 배지 | 있음(두 핀 배지) | 있음(두 핀 설명 `No Canva`) | 있음(디스클로저 댓글) |

---

## 7. 핵심 파일 경로

- `promo/etsy/pin-55-korean-coming-of-age-gwallye-gyerye-guide.png` (핀 #55, 1000×1500, 1,024,674 bytes)
- `promo/etsy/pin-56-korean-traditional-knots-maedeup-guide.png` (핀 #56, 1000×1500, 973,900 bytes)
- `promo/etsy/source/compose_pin55.py` · `promo/etsy/source/compose_pin56.py` (재출력용)
- `promo/etsy/source/korean-coming-of-age-art.png` · `promo/etsy/source/korean-knots-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin55_pin56_2026-12-31.md` (이 문서)
