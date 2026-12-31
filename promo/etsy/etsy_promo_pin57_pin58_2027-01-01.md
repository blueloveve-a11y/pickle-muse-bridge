# Etsy `SeoulWeddingPaper` — Pinterest 핀 #57·#58 + 커뮤니티 홍보글 패키지 (2027-01-01)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2027-01-01 (세컨드 폰 08:34 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건** · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·free·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **폐백 언급 없음**(PAEBAEK · PYEBAEK 병기 규칙 해당 없음) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위, 최하단 URL 글자 끝 y=1376) · **미국식 영어 철자 통일**(`honor`·`color`·`neighbor` 등 — 영국식 철자 0건) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작, **외부 업로드 금지** — 비축 전용)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-57-korean-seasonal-customs-sesi-pungsok-guide.png` | **핀 #57** — Korean Seasonal Customs: Sesi Pungsok (세시풍속 — 한 해의 절기를 따라 이어지는 여덟 풍습) | 1000×1500 (2:3), RGB PNG, 1,039,493 bytes |
| `promo/etsy/pin-58-korean-traditional-fabrics-eight-weaves-guide.png` | **핀 #58** — Korean Traditional Fabrics: Eight Weaves (한국 전통 옷감 — 삼베에서 비단까지 여덟 가지) | 1000×1500 (2:3), RGB PNG, 966,911 bytes |
| `promo/etsy/source/korean-seasonal-customs-art.png` | 핀 #57 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/korean-traditional-fabrics-art.png` | 핀 #58 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin57.py` | 핀 #57 조판 스크립트 (패널·세시풍속 8칸 원형 번호 배지 2열 4행) | Pillow |
| `promo/etsy/source/compose_pin58.py` | 핀 #58 조판 스크립트 (패널·전통 옷감 8칸 원형 번호 배지 2열 4행) | Pillow |
| `promo/etsy/etsy_promo_pin57_pin58_2027-01-01.md` | 이 문서 | — |

> git에는 **완성 핀 PNG 2장 + 이 문서 1개 = 신규 3개 파일만** 스테이징한다. 아트 원본·조판 스크립트·검수용 크롭(`_thumb57.png`·`_panelcrop57.png`·`_boundary57.png`·`_bottom57.png`, `_thumb58.png`·`_panelcrop58.png`·`_boundary58.png`·`_bottom58.png`)은 로컬(`promo/etsy/source/`)에만 두고 커밋하지 않는다.

### 만든 방식
- **핀 #57**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **흰 사기그릇에 담긴 떡국(떡과 달걀 지단)**, **놋그릇에 담긴 붉은 팥죽(흰 경단)**, **흰 접시에 담긴 조개 모양 송편(쑥·흰쌀·분홍)**, **놋그릇에 담긴 오곡밥**, **청홍·노랑·초록 색실을 묶은 실 뭉치**, **진달래 가지가 꽂힌 흰 도자기 화병**이 밝은 나무 탁자 위에 놓인 모습. 864×1152(정물 띠 art y 504~1101) 아트를 **0.70배(605×806)로 줄여 가운데에 놓고**(좌표 197,374) 사방 가장자리를 페더링(좌우 26·30px, 상단 160px, 하단 40px)해, 아트의 빈 상단 한지(0~420행)를 좌우·상하 반전 타일링한 **한지 배경(1000×1500)** 위에 합성했다(정물 콘텐츠 맨 위 pin y=727). 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~718)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **세시풍속 8가지**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지 + 한글 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).
- **핀 #58**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **접어 놓은 옷감 더미(거친 베 색 삼베·아이보리 모시·흰 무명·연분홍빛 흰 명주·연한 초록 여름 견직물·진녹색·쪽빛 단)**, **명주실이 감긴 나무 실패 셋(자홍·쪽빛·연두)**, **나무 북(베틀 북)**, **청홍실로 묶은 빈 크림 접지 카드**, **연분홍 꽃가지가 꽂힌 흰 도자기 화병**이 밝은 나무 탁자 위에 놓인 모습. 864×1152(정물 띠 art y 599~1069) 아트를 **0.88배(760×1014)로 줄여 가운데에 놓고**(좌표 120,200) 사방을 페더링(좌우 26·30px, 상단 160px, 하단 26px)해 같은 방식의 한지 배경 위에 합성했다(정물 콘텐츠 맨 위 pin y=727). 상단 크림 베일(300→450, alpha 214). 패널(y 334~718)에는 **전통 옷감 8가지**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지 + 한글 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것 — 최종 확정본)

**핀 #57 — `pin-57-korean-seasonal-customs-sesi-pungsok-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Seasonal` / `Customs — Sesi Pungsok`
- 한글 줄 `세시풍속 — 한 해의 절기를 따라 이어지는 여덟 풍습`
- 캡션 `THE LUNAR YEAR · EIGHT FESTIVALS · KOREAN + ENGLISH`
- 패널 제목 `세시풍속 8가지 · FROM SEOLNAL TO DONGJI`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 설날 SEOLNAL · NEW YEAR'S DAY` — `한 해의 첫날, 어른께 세배하고 떡국을 먹습니다` / `The first day of the year — bows to elders and a bowl of rice cake soup.`
  - `02 정월대보름 DAEBOREUM · FIRST FULL MOON` — `첫 보름달 아래 오곡밥과 부럼으로 건강을 빕니다` / `Under the first full moon, five-grain rice and cracked nuts for good health.`
  - `03 삼짇날 SAMJINNAL · THIRD MOON, THIRD DAY` — `제비가 돌아오는 날, 진달래 화전을 지져 봄놀이합니다` / `When the swallows return — azalea pancakes and a spring outing.`
  - `04 단오 DANO · FIFTH MOON, FIFTH DAY` — `창포물에 머리를 감고 그네와 씨름을 즐깁니다` / `Hair washed in iris water, with swings, wrestling and surichwi rice cakes.`
  - `05 유두 YUDU · SIXTH MOON, SIXTH DAY` — `동쪽으로 흐르는 물에 머리를 감고 유두면을 먹습니다` / `Hair rinsed in eastward-flowing water, and a bowl of yudu noodles.`
  - `06 칠석 CHILSEOK · SEVENTH MOON, SEVENTH DAY` — `견우와 직녀가 만나는 밤, 바느질 솜씨를 빌었습니다` / `The night the cowherd and weaver girl meet — a wish for deft sewing hands.`
  - `07 추석 CHUSEOK · EIGHTH MOON, FULL MOON` — `햇곡식 송편을 빚어 풍요를 나누는 가을의 큰 명절` / `The great autumn harvest holiday — songpyeon of new rice, shared with all.`
  - `08 동지 DONGJI · WINTER SOLSTICE` — `붉은 팥죽으로 액을 물리치고 작은 설이라 불렀습니다` / `Red bean porridge to keep bad luck away — called the little New Year.`
- 메모 두 줄
  - `세시풍속은 음력 정월부터 섣달까지 해마다 같은 시기에 되풀이되던 계절의 풍습입니다.`
  - `Sesi pungsok — the seasonal customs that came round again each year by the lunar calendar.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Seasonal Customs Guide` / `SESI PUNGSOK · SEOLNAL · DANO · CHUSEOK · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #58 — `pin-58-korean-traditional-fabrics-eight-weaves-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Traditional` / `Fabrics — Eight Weaves`
- 한글 줄 `한국 전통 옷감 — 삼베에서 비단까지 여덟 가지`
- 캡션 `HEMP · RAMIE · COTTON · SILK · KOREAN + ENGLISH`
- 패널 제목 `전통 옷감 8가지 · FROM HEMP TO SATIN`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 삼베 SAMBE · HEMP` — `대마 껍질로 짠 거칠고 시원한 여름 옷감` / `Woven from hemp bark — a coarse, cool cloth for summer.`
  - `02 모시 MOSI · RAMIE` — `모시풀 섬유로 짠 여름 옷감, 한산모시가 유명합니다` / `A summer cloth from ramie fiber; Hansan mosi is the most famous.`
  - `03 무명 MUMYEONG · COTTON` — `목화솜으로 짠 평직 면포, 서민의 일상복이었습니다` / `Plain-weave cotton from cotton bolls — everyday cloth for ordinary families.`
  - `04 명주 MYEONGJU · SILK` — `누에고치 실로 짠 부드럽고 윤기 나는 평직 견직물` / `A soft, lustrous plain silk woven from silkworm cocoon threads.`
  - `05 갑사 GAPSA · SUMMER SILK` — `두 올의 경사를 꼬아 짠 여름용 얇은 견직물` / `A thin summer silk woven with twisted pairs of warp threads.`
  - `06 숙고사 SUKGOSA · SPRING & FALL SILK` — `생사와 연사로 짜 봄·가을에 입던 견직물` / `A spring and autumn silk woven from raw warp and boiled weft threads.`
  - `07 노방 NOBANG · SHEER SILK` — `생사로 빳빳하고 비치는 듯 얇게 짠 여름 견직물` / `A crisp, semi-sheer summer silk woven from unboiled thread.`
  - `08 단 DAN · SATIN` — `수자직으로 짜 윤기가 흐르는 비단, 양단·공단이 있습니다` / `A lustrous satin weave, as in yangdan and gongdan.`
- 메모 두 줄
  - `삼베·모시·무명은 집집마다 짜 입었고, 명주와 비단은 명절과 혼례에 쓰였습니다.`
  - `Hemp, ramie and cotton were woven at home; silk was kept for festivals and weddings.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Traditional Fabrics Guide` / `SAMBE · MOSI · MUMYEONG · MYEONGJU · SILK · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#56과 겹치지 않게 한 것

2027-01-01 `promo/etsy/`의 기존 핀 #1~#56(파일명 `pin-*.png` 42장 + 초기 `pinterest-*.png` 7장 = 49장)와 기존 메타 문서 25종의 헤드라인·패널 제목·설명을 전수 대조했다. #1~#56이 다룬 주제: 폐백(PAEBAEK · PYEBAEK), 환갑·칠순·팔순 잔치 상·감사장·70·80세트, 백일·돌잔치·돌잡이, 설날 세배·세뱃돈·덕담, 3세대 번들, 상견례, 식순지·좌석·청첩장 문구·RSVP·봉투·메뉴·방명록·복식·용어·보자기·함·예단·혼주 인사말·사회자 멘트·화촉·반지·가족사진·당일 시간표·예식장 질문·시댁·처가 호칭·이름 표기·전통 혼례 상징·육례·화촉 점화·결혼반지·나이 이름(환갑~백수)·중매와 맞선·관례와 계례·전통 매듭. 그중 **한 해의 절기를 따라 이어지는 세시풍속 달력**과 **한복을 짓는 전통 옷감 자체(삼베·모시·무명·명주·갑사·숙고사·노방·단)**를 다룬 핀은 0건이었다.

- **확정 #57 Korean Seasonal Customs: Sesi Pungsok (세시풍속 — 한 해의 절기를 따라 이어지는 여덟 풍습)** — 지금까지 핀은 대부분 **혼인·출생·생신** 의례이고, 설날 핀 #13·#15·#19는 **설날 카드·봉투 상품**(덕담 카드·감사장·세뱃돈/감사 봉투)이다. #57은 상품이 아니라 **음력 정월부터 동지까지 한 해를 따라 이어지는 여덟 계절 풍습(설날·정월대보름·삼짇날·단오·유두·칠석·추석·동지)**을 한 장에 놓은 달력형 문화 가이드다. #14(백일·돌잔치·환갑·칠순·팔순 의례 가이드), #28(가족 의례 준비 타임라인)은 **집안 행사 준비 일정**이라 절기 풍습과 다르다. #53은 나이 이름, #54는 중매, #55는 성년 의례, #56은 매듭 공예로 주제가 겹치지 않는다. **추석 항목은 차례·제사·성묘를 싣지 않고 송편·풍요·보름달 풍습만 담았다**(이전 회차 `추석 차례·제례` 제외 전례와 계절 보류를 지켰다). `설날` 항목 하나가 #13·#15·#19의 소재 낱말(`세배`)과 만나지만, #57은 여덟 절기 중 첫 항목으로 풍습(세배·떡국)만 두 줄로 적은 달력형 가이드이고 카드·봉투 상품 설명이 아니다.
- **확정 #58 Korean Traditional Fabrics: Eight Weaves (한국 전통 옷감 — 삼베에서 비단까지 여덟 가지)** — #40 복식·한복 가이드는 **활옷·원삼·사모관대 같은 혼례복 차림(옷의 종류)**, #41 함·예단은 **예물 품목**, #31 보자기 포장은 **선물 포장 4단계**다. #58은 옷이나 예물이 아니라 **옷감(직물) 자체의 여덟 이름과 짜임(삼베·모시·무명·명주·갑사·숙고사·노방·단)**이다. #56 매듭은 실로 맺는 공예(도래·생쪽·매화·국화·연봉·나비·잠자리·동심결), #50 전통 혼례 상징은 혼례상 물건 8가지의 뜻이라 겹치는 제목 0. #36 용어 8개에도 옷감 이름은 없다.
- 검토 후 제외한 후보: ① 한지·전통 종이 안내 — 문화 교육은 되나 실용 수요 약함(#51·#52·#53 회차 제외 전례 유지). ② 궁중 잔치 음식·전통 과자·다식 — #33 피로연 메뉴판과 인접(#53 회차 제외 전례). ③ 한복 부위 명칭(저고리·깃·고름) — #40 복식·한복 가이드와 인접(#55 회차 보류 전례). ④ 신부 장신구(족두리·비녀·노리개·은장도) — #40 인접(#53·#55 회차 보류 전례). ⑤ 십장생(열 가지 불로장생 상징) — 항목이 10개라 8칸 패널과 안 맞고 #50의 소나무·대나무와 겹침(#55 회차 보류 전례). ⑥ 띠·십이지 — 12칸이라 안 맞고 #54 궁합과 인접(#55 회차 제외 전례). ⑦ 한국 성씨·본관·항렬 — 의례·상품 연결 약함(#55 회차 제외 전례). ⑧ 전통 편지 예절 — 의례보다 문장 예절이라 상품 연결 약함(#55 회차 제외 전례). ⑨ 전통 놀이(윷놀이·제기차기) — 의례가 아닌 놀이(#55 회차 제외 전례). ⑩ 결혼식 하객 예절·드레스코드 — #40 인접·제외 전례 유지. ⑪ 하객 축하금 봉투 — `축의` 금지어·금액 화제(#43·#44·#51 회차 전례). ⑫ 결혼식 예산·스드메 체크리스트 — 숫자 금지·영어권 접근성 낮음(#47·#49 회차 전례). ⑬ 혼인신고·비자 안내 — 법·제도 개정 위험·상품 연결 약함. ⑭ 택일(날 고르기) 단독 핀 — #52 청기와 겹침. ⑮ 추석 차례·제례 단독 안내 — 이전 회차 제외·계절 보류 전례 유지(대신 #57 세시풍속 달력 안에서 차례 없이 추석 풍습만 다룸). ⑯ 회혼례·촌수 — 제외·보류 전례 유지. ⑰ 백일·돌 떡 종류 — #17·#20에 백설기·송편이 이미 들어감(#51·#52 회차 제외 전례). ⑱ 신혼 첫 명절·집들이 — 계절·상품 연결 약함. ⑲ 혼수(가전·가구) 체크리스트 — 금액·품목 숫자 화제·#41 인접. ⑳ 중양절(9월 9일) — 세시풍속에 들어가지만 8칸에 맞춰 설날~동지 여덟 항목을 골라 이번 패널에서는 빼고, 사실성 메모에만 남겼다.

| 기존 핀 | 기존 | #57·#58이 다르게 간 지점 |
|---|---|---|
| #13·#15·#19 설날 카드·봉투 | 설날 **상품**(덕담 카드·부모님 감사장·세뱃돈/감사 봉투) | **#57**은 상품이 아닌 **한 해 여덟 절기 풍습 달력**. 설날은 그중 01 항목 하나 |
| #14 의례 가이드 / #28 준비 타임라인 | 백일·돌잔치·환갑·칠순·팔순 **집안 행사** 안내·준비 일정 | **#57**은 집안 행사가 아닌 **음력 절기와 명절 풍습** |
| #53 나이 이름 / #55 관례·계례 | 생신 나이 이름 / 성년 의례 | **#57**은 절기 풍습, **#58**은 옷감 — 사람·의식이 아님 |
| #40 복식·한복 / #41 함·예단 / #31 보자기 | **옷의 종류**·**예물 품목**·**포장법** | **#58**은 옷이 아니라 **옷감(직물)의 여덟 이름과 짜임** |
| #56 매듭 / #50 혼례 상징 | 실로 맺는 **매듭 공예** / 혼례상 **물건의 뜻** | **#58**은 베틀에서 짜는 **천(삼베~단)**, **#57**은 절기 달력 — 겹치는 제목 0 |
| (기존 없음) 세시풍속 / 전통 옷감 | — | **새 테마 2종**: `sesi pungsok`·`seollal`·`dano`·`chuseok`과 `hanbok fabric`·`sambe`·`mosi`·`myeongju`가 처음으로 헤드라인에 등장 |

---

## 1. 핀 #57 — Korean Seasonal Customs: Sesi Pungsok (세시풍속 — 한 해의 절기를 따라 이어지는 여덟 풍습)

**이미지**: `promo/etsy/pin-57-korean-seasonal-customs-sesi-pungsok-guide.png`

**제목 (90자 / 100자 이내)**
```
Korean Seasonal Customs Guide, Bilingual Korean English Sesi Pungsok Eight Festivals Chart
```

**설명 — 영문 (491자 / 500자 이내)**
```
What does Korea celebrate through the year? This bilingual guide explains eight seasonal customs (세시풍속): 설날 (New Year's Day — bows and a bowl of rice cake soup), 정월대보름 (five-grain rice under the first full moon), 삼짇날 (azalea pancakes), 단오 (iris water and swings), 유두 (yudu noodles), 칠석 (the cowherd and weaver girl), 추석 (harvest songpyeon) and 동지 (red bean porridge). Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글 (220자)**
```
한국에서 한 해 동안 지키는 세시풍속 여덟 가지를 한영으로 풀어 쓴 안내입니다. 설날(세배와 떡국), 정월대보름(오곡밥과 부럼), 삼짇날(진달래 화전), 단오(창포물과 그네), 유두(유두면), 칠석(견우와 직녀), 추석(송편), 동지(팥죽)까지. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Culture & Traditions` (이름의 보드를 만들었다면 — 절기·명절 전용. 없으면 기존 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)
- 2순위: `Korean Family Celebrations` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 기존 `Korean Wedding Ideas`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-08-16 (월)** — #56(8/11 수)와 5일 간격. 가을 추석·동지로 이어지는 하반기 절기 콘텐츠와 한국 문화 검색 수요. 설날 전(1~2월)과 추석 전(9월)에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean customs` | 14 | 8 | `korean holidays` | 15 |
| 2 | `sesi pungsok` | 12 | 9 | `korean english` | 14 |
| 3 | `seollal` | 7 | 10 | `bilingual guide` | 15 |
| 4 | `chuseok` | 7 | 11 | `korean printable` | 16 |
| 5 | `dano` | 4 | 12 | `korean heritage` | 15 |
| 6 | `korean traditions` | 17 | 13 | `no canva` | 8 |
| 7 | `korean culture` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 142자)**
```
#koreanseasonal #sesipungsok #seollal #chuseok #dano #koreantraditions #koreanenglish #bilingualguide #koreanheritage #세시풍속 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(491자)에 해시태그(142자)를 그대로 붙이면 633자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(423자) 아래 짧은 해시태그 세트(52자)를 붙이면 475자로 500자 안에 든다 — `#koreanseasonal #sesipungsok #seollal #chuseok #세시풍속`

**대체텍스트 (ALT)**
```
Korean seasonal customs guide pin: watercolor still life on warm hanji — a white porcelain bowl of rice cake soup (tteokguk) with sliced rice cakes and egg garnish, a small brass bowl of red bean porridge with white rice cake balls, a white plate of half-moon songpyeon in green, white and pink, a small brass bowl of five-grain rice, a bundle of red, blue, yellow and green silk threads tied together, and a white porcelain vase of pink azaleas on a light wooden table — under a cream guide panel titled 세시풍속 8가지 · FROM SEOLNAL TO DONGJI with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 설날 SEOLNAL · NEW YEAR'S DAY — 한 해의 첫날, 어른께 세배하고 떡국을 먹습니다 / The first day of the year — bows to elders and a bowl of rice cake soup.; 02 정월대보름 DAEBOREUM · FIRST FULL MOON — 첫 보름달 아래 오곡밥과 부럼으로 건강을 빕니다 / Under the first full moon, five-grain rice and cracked nuts for good health.; 03 삼짇날 SAMJINNAL · THIRD MOON, THIRD DAY — 제비가 돌아오는 날, 진달래 화전을 지져 봄놀이합니다 / When the swallows return — azalea pancakes and a spring outing.; 04 단오 DANO · FIFTH MOON, FIFTH DAY — 창포물에 머리를 감고 그네와 씨름을 즐깁니다 / Hair washed in iris water, with swings, wrestling and surichwi rice cakes.; 05 유두 YUDU · SIXTH MOON, SIXTH DAY — 동쪽으로 흐르는 물에 머리를 감고 유두면을 먹습니다 / Hair rinsed in eastward-flowing water, and a bowl of yudu noodles.; 06 칠석 CHILSEOK · SEVENTH MOON, SEVENTH DAY — 견우와 직녀가 만나는 밤, 바느질 솜씨를 빌었습니다 / The night the cowherd and weaver girl meet — a wish for deft sewing hands.; 07 추석 CHUSEOK · EIGHTH MOON, FULL MOON — 햇곡식 송편을 빚어 풍요를 나누는 가을의 큰 명절 / The great autumn harvest holiday — songpyeon of new rice, shared with all.; 08 동지 DONGJI · WINTER SOLSTICE — 붉은 팥죽으로 액을 물리치고 작은 설이라 불렀습니다 / Red bean porridge to keep bad luck away — called the little New Year. — a note 세시풍속은 음력 정월부터 섣달까지 해마다 같은 시기에 되풀이되던 계절의 풍습입니다. / Sesi pungsok — the seasonal customs that came round again each year by the lunar calendar., headline Korean Seasonal / Customs — Sesi Pungsok, 세시풍속 — 한 해의 절기를 따라 이어지는 여덟 풍습, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- "한국은 한 해 동안 무엇을 기념할까?"라는 질문에 **음력 절기 여덟 풍습**으로 답하는 달력형 문화 가이드 — 8칸을 **설날 → 정월대보름 → 삼짇날 → 단오 → 유두 → 칠석 → 추석 → 동지** 순으로 읽히게 해, 한 해의 절기가 봄·여름·가을·겨울 순서로 이어지게 했다.
- 상단 정물의 **떡국·팥죽·송편·오곡밥·색실 뭉치·진달래**가 각각 설날·동지·추석·대보름·칠석·삼짇날을 한 화면으로 보여 준다(청홍 색실=칠석 걸교, 떡과 그릇=절식, 꽃=봄 절기).
- #53·#55·#56처럼 "이름 → 뜻"을 번호로 훑는 형식을 이어, 2열 4행 **행 우선(왼쪽→오른쪽) 번호순**으로 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 한국 문화·명절·국제가정·한인 2세·교사에게 통하는 문화 카드. **8/16(월)** 발행을 권한다(#56 8/11과 5일 간격). 설날 전(1~2월)과 추석 전(9월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(세시풍속 안내 1종·한글/영문 병기·8항목·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(세시풍속 재확인)**: ① **세시풍속** — 음력 정월부터 섣달까지 해마다 같은 시기에 반복되는 주기전승의례. 음력을 중심에 두고 양력을 가미한 태음태양력을 기준으로 했다. 조선시대에는 설날·한식·단오·추석을 4대 명절로 꼽았고, 명절 외에도 계절별 세시풍속이 있었다(한국민족문화대백과 `세시풍속`). ② **설날** — 음력 1월 1일. 세배는 생존해 계신 어른에게 드리는 새해 인사이고, 설날 절식의 대표가 떡국이다(한국민족문화대백과 `세시풍속`, 한국민속대백과 `절식`). 핀 01은 "어른께 세배하고 떡국을 먹습니다"만 적고 차례·성묘는 싣지 않았다. ③ **정월대보름** — 음력 1월 15일(상원). 오곡밥(찰밥)과 묵은나물, 부럼 깨기(생밤·은행·잣·땅콩 같은 견과로 부럼을 깨면 이가 튼튼해지고 부스럼이 나지 않는다는 믿음), 귀밝이술, 복쌈, 약밥, 쥐불놀이·달맞이 등(한국민속대백과 `세시풍속` 봄, 한국민족문화대백과 `세시풍속`). ④ **삼짇날** — 음력 3월 3일. 강남 갔던 제비가 돌아오는 날이라 하고, 진달래꽃을 찹쌀 반죽에 붙여 화전을 지져 먹으며 봄놀이(화전놀이)를 했다(한국민속대백과 `세시풍속` 봄). ⑤ **단오** — 음력 5월 5일. 창포 삶은 물에 머리를 감고 창포뿌리로 비녀를 만들어 꽂았으며, 그네뛰기·씨름을 즐기고 쑥떡·수리취떡·앵두화채를 먹었다. 강릉단오제는 국가무형유산 제13호이자 2005년 유네스코 인류구전 및 세계무형문화유산이다(한국민족문화대백과 `세시풍속`, 한국민속대백과 `세시풍속` 여름). 핀 04 영문 설명의 `surichwi rice cakes`가 수리취떡이다. ⑥ **유두** — 음력 6월 15일. 동류수두목욕(東流水頭沐浴)의 준말로, 동쪽으로 흐르는 물에 머리를 감고 목욕하면 부정을 가신다는 뜻이 담겨 있다. 유두면·수단·건단 같은 절식이 있었다(한국민속대백과 `세시풍속` 여름·`절식`, 한국민족문화대백과 `세시풍속`). ⑦ **칠석** — 음력 7월 7일. 견우와 직녀의 전설로 알려졌고, 처녀들은 별을 보며 바느질 솜씨가 좋아지기를 빌었다(걸교, 乞巧)(한국민족문화대백과 `세시풍속`, 한국민속대백과 `세시풍속` 가을). ⑧ **추석** — 음력 8월 15일. 한가위·가윗날·중추절이라고도 하며 연중 최대의 명절이다. 햇곡식으로 송편을 빚고 강강술래·줄다리기·탈놀이를 즐겼다(한국민족문화대백과 `세시풍속`, 한국민속대백과 `세시풍속` 가을). ⑨ **동지** — 24절기의 하나로 양력 12월 22일 무렵에 든다. '작은 설'이라는 뜻의 아세(亞歲)라 불렀고, 팥죽을 쑤어 집안고사에 올리고 대문에 뿌려 액을 막았다. 붉은 팥은 벽사(辟邪)의 기능을 한다고 여겼다(한국민족문화대백과 `세시풍속`, 한국민속대백과 `세시풍속` 가을·겨울). ⑩ **중양절**(음력 9월 9일)은 세시풍속에 들지만 8칸 패널에는 넣지 않았고, **한식·차례·성묘·제사·동제·고사**는 이 핀에 싣지 않았다. ⑪ 날짜는 해마다 달라지므로 핀에는 음력 날짜를 숫자로 확정해 적지 않고(설날·정월대보름·삼짇날·단오·유두·칠석·추석·동지 이름과 계절 풍습만) 적었다.
- 폐백(PAEBAEK · PYEBAEK)·`축의`·`축의금`·`dol`·가격·할인 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #58 — Korean Traditional Fabrics: Eight Weaves (한국 전통 옷감 — 삼베에서 비단까지 여덟 가지)

**이미지**: `promo/etsy/pin-58-korean-traditional-fabrics-eight-weaves-guide.png`

**제목 (90자 / 100자 이내)**
```
Korean Traditional Fabrics Guide, Bilingual Korean English Eight Weaves Hanbok Cloth Chart
```

**설명 — 영문 (439자 / 500자 이내)**
```
What was hanbok cloth made of? This bilingual guide explains eight traditional Korean fabrics: 삼베 (hemp, cool and coarse for summer), 모시 (ramie, famous from Hansan), 무명 (plain-weave cotton), 명주 (soft plain silk), 갑사 (thin summer silk), 숙고사 (spring and autumn silk), 노방 (crisp, semi-sheer summer silk) and 단 (satin). Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글 (223자)**
```
한국 전통 옷감 여덟 가지를 한영으로 정리한 안내입니다. 삼베(대마 껍질), 모시(모시풀 섬유), 무명(목화솜), 명주(누에고치 실), 갑사(여름용 얇은 견직물), 숙고사(봄·가을 견직물), 노방(비치는 듯 얇은 여름 견직물), 단(수자직 비단)까지. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Culture & Traditions` (이름의 보드를 만들었다면 — 전통 공예 전용. 없으면 기존 `Korean Wedding Ideas`)
- 2순위: `Korean Wedding Ideas` (기존 보드 — 3~5일 뒤 재저장. 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-08-21 (토)** — #57(8/16 월)와 5일 간격. 가을 웨딩 시즌(9~10월) 한복·혼례복 수요와 한복을 짓는 옷감 문화 콘텐츠. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean fabrics` | 14 | 8 | `korean craft` | 12 |
| 2 | `traditional fabric` | 18 | 9 | `korean traditions` | 17 |
| 3 | `hanbok fabric` | 13 | 10 | `korean culture` | 14 |
| 4 | `sambe` | 5 | 11 | `korean english` | 14 |
| 5 | `mosi` | 4 | 12 | `korean printable` | 16 |
| 6 | `myeongju` | 8 | 13 | `no canva` | 8 |
| 7 | `korean silk` | 11 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 151자)**
```
#koreanfabrics #hanbokfabric #koreansilk #koreancraft #koreantraditions #koreanenglish #traditionalcloth #koreanheritage #한국전통옷감 #옷감 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(439자)에 해시태그(151자)를 그대로 붙이면 590자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(371자) 아래 짧은 해시태그 세트(66자)를 붙이면 437자로 500자 안에 든다 — `#koreanfabrics #hanbokfabric #koreansilk #koreantraditions #한국전통옷감`

**대체텍스트 (ALT)**
```
Korean traditional fabrics guide pin: watercolor still life on warm hanji — folded stacks of cloth on a light wooden table (coarse beige hemp, ivory ramie, white cotton, pale ivory silk, sheer pale sage silk, green silk and deep indigo satin), three wooden spools wound with crimson, blue and pale green silk thread, a small wooden weaving shuttle, a blank cream folded card tied with a red and blue silk cord, and a white porcelain vase holding a branch of pale pink blossoms — under a cream guide panel titled 전통 옷감 8가지 · FROM HEMP TO SATIN with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 삼베 SAMBE · HEMP — 대마 껍질로 짠 거칠고 시원한 여름 옷감 / Woven from hemp bark — a coarse, cool cloth for summer.; 02 모시 MOSI · RAMIE — 모시풀 섬유로 짠 여름 옷감, 한산모시가 유명합니다 / A summer cloth from ramie fiber; Hansan mosi is the most famous.; 03 무명 MUMYEONG · COTTON — 목화솜으로 짠 평직 면포, 서민의 일상복이었습니다 / Plain-weave cotton from cotton bolls — everyday cloth for ordinary families.; 04 명주 MYEONGJU · SILK — 누에고치 실로 짠 부드럽고 윤기 나는 평직 견직물 / A soft, lustrous plain silk woven from silkworm cocoon threads.; 05 갑사 GAPSA · SUMMER SILK — 두 올의 경사를 꼬아 짠 여름용 얇은 견직물 / A thin summer silk woven with twisted pairs of warp threads.; 06 숙고사 SUKGOSA · SPRING & FALL SILK — 생사와 연사로 짜 봄·가을에 입던 견직물 / A spring and autumn silk woven from raw warp and boiled weft threads.; 07 노방 NOBANG · SHEER SILK — 생사로 빳빳하고 비치는 듯 얇게 짠 여름 견직물 / A crisp, semi-sheer summer silk woven from unboiled thread.; 08 단 DAN · SATIN — 수자직으로 짜 윤기가 흐르는 비단, 양단·공단이 있습니다 / A lustrous satin weave, as in yangdan and gongdan. — a note 삼베·모시·무명은 집집마다 짜 입었고, 명주와 비단은 명절과 혼례에 쓰였습니다. / Hemp, ramie and cotton were woven at home; silk was kept for festivals and weddings., headline Korean Traditional / Fabrics — Eight Weaves, 한국 전통 옷감 — 삼베에서 비단까지 여덟 가지, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- "한복은 무슨 천으로 지었을까?"라는 질문을 **여덟 옷감의 이름과 짜임**으로 풀어 주는 직물 어휘 가이드.
- **삼베·모시·무명(풀과 솜) → 명주·갑사·숙고사·노방(누에실) → 단(수자직 비단)** 순으로, 값싼 일상 옷감에서 고운 비단까지 한 줄로 이어지게 했다. 05~07의 영문 라벨(`SUMMER SILK`·`SPRING & FALL SILK`·`SHEER SILK`)이 계절 쓰임을 짧게 짚는다.
- 상단 정물의 **접힌 옷감 더미·실패·북·청홍실 카드·꽃가지**가 "베틀에서 짜는 천"과 "혼례에 오가는 옷감과 종이"를 시각적으로 보여 준다(청홍실 카드=종이 상품 연결).
- 8칸은 **행 우선(왼쪽→오른쪽) 번호순**으로 채워 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 한복·전통 공예·직물·한국문화를 검색하는 독자, 교사·공예 관심자·한인 2세에게 통하는 문화 카드. **8/21(토)** 발행을 권한다(#57 8/16과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(전통 옷감 안내 1종·한글/영문 병기·8옷감·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(전통 옷감 재확인)**: ① **옷감 분류** — 우리나라 전통 직물은 견직물·면직물·마직물이 중심이고, 마직물의 베와 모시, 면직물의 무명, 견직물의 명주·사·단 등이 한복 재료로 쓰였다(한국민속대백과 `직물`, 한국민족문화대백과 `옷감`). ② **삼베(베)** — 대마(大麻)의 껍질 인피 섬유로 짠 직물로 여름 옷감으로 가장 많이 쓰였다. 지역에 따라 함경도 베는 북포, 강원도 베는 강포, 경상도 베는 영포, 안동 베는 안동포라 불렀다(한국민족문화대백과 `옷감`, 우리역사넷 `직물`). ③ **모시** — 모시풀(쐐기풀과)의 인피 섬유로 짠 여름 직물. 충청남도 서천·한산 일대의 한산모시가 유명하며, 한산모시짜기는 국가무형유산이고 2011년 유네스코 인류무형문화유산에 등재되었다(한국민족문화대백과 `모시`·`옷감`). ④ **무명** — 목화에서 실을 뽑아 짠 평직 면직물. 조선시대에는 대부분의 가정에서 계절을 가리지 않고 무명을 짜 서민의 일상복으로 입었다(한국민족문화대백과 `옷감`, 우리역사넷 `직물`). ⑤ **명주** — 누에고치에서 뽑은 실(주, 紬)로 짠 평직 견직물로, 부드럽고 아름다운 느낌을 준다(한국민족문화대백과 `견직`·`옷감`, 우리역사넷 `직물`). ⑥ **갑사** — 이웃한 두 올의 경사를 서로 꼬아 짠 얇고 가벼운 사직물(사, 紗)로 여름 옷감. 직물 조직은 사조직, 무늬는 평조직이다(한국민족문화대백과 `사`·`옷감`). ⑦ **숙고사** — 경사는 생사, 위사는 연사로 짜 지조직은 평직이고 무늬는 사조직인 봄·가을용 견직물. 늦은 봄과 이른 가을 옷감으로 많이 썼다(한국민족문화대백과 `옷감`·`견직`). ⑧ **노방(노방주)** — 정련하지 않은 생사로 빳빳하고 가벼우며 반투명하게 짠 평견 직물. 여름철 한복의 적삼이나 깨끼 치맛감, 고급 한복의 안감으로 쓴다. 1900년 무렵부터 쓰이기 시작했다(한국민족문화대백과 `노방주`). ⑨ **단** — 수자직(주자직)으로 짠 문직물로, 흔히 양단·공단이라 부른다. 우리나라에서는 고려시대 이후부터 쓰였다(한국민족문화대백과 `옷감`, 한국민속대백과 `직물`). ⑩ **메모 문구** — "삼베·모시·무명은 집집마다 짜 입었고, 명주와 비단은 명절과 혼례에 쓰였습니다"는 조선시대에 베·모시·무명 짜기가 집집마다 이어진 일상이었고(우리역사넷 `직물`), 견직물은 상류층과 명절·혼례 예복에 쓰인 고급 옷감이었던 일반 서술을 담은 것이다. ⑪ **로마자** — 삼베 sambe · 모시 mosi · 무명 mumyeong · 명주 myeongju · 갑사 gapsa · 숙고사 sukgosa · 노방 nobang · 단 dan(국립국어원 로마자 표기 관례에 맞춘 표기). ⑫ 핀에는 옷(활옷·원삼·사모관대)이나 예단 품목을 싣지 않았다 — #40·#41과 겹치지 않게 하기 위해서다.
- 폐백(PAEBAEK · PYEBAEK)·`축의`·`축의금`·`dol`·가격·할인 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#58)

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
| 8/6(금) | #55 관례와 계례 (Coming-of-Age: Gwallye & Gyerye) | 샵 홈 | #54와 5일 간격. 가을 웨딩 준비·한국 전통 의례 문화 콘텐츠 |
| 8/11(수) | #56 전통 매듭 (Traditional Knots: Maedeup) | 샵 홈 | #55와 5일 간격. 가을 웨딩 시즌 한복·혼례 예물·노리개 수요 |
| **8/16(월)** | **#57 세시풍속 (Seasonal Customs: Sesi Pungsok)** | 샵 홈 | #56과 5일 간격. 하반기 추석·동지 절기와 한국 문화 콘텐츠 수요 |
| **8/21(토)** | **#58 전통 옷감 (Traditional Fabrics: Eight Weaves)** | 샵 홈 | #57과 5일 간격. 가을 웨딩 시즌 한복·혼례복 옷감 문화 콘텐츠 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38·#39·#40·#41·#42·#43·#44·#45·#46·#47·#48·#49·#50·#51·#52·#54·#56·#58은 가을 웨딩 시즌(9~10월)에, #32·#53은 가을(9~10월) 추석·가족 모임 시즌에, #55는 겨울 졸업·성년 시즌과 5월 성년의 날 전에 재저장 1회. #48·#50은 추석·설 전 가족 모임 시즌에 한 번 더. **#57은 설날 전(1~2월)과 추석 전(9월)에 각각 재저장 1회.**

---

## 4. 커뮤니티 홍보글 초안 2종 (Facebook 1 · Reddit 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Facebook 한인 가족·국제가정 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-57-korean-seasonal-customs-sesi-pungsok-guide.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 8/16 #57 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Which of the Korean seasonal days do you still keep in your family?

I was putting together the names of the old seasonal customs (세시풍속) and it struck me how many sit on the lunar calendar rather than the wall one. On 설날 we bow to elders and eat a bowl of 떡국. On 정월대보름 there is 오곡밥 and cracking 부럼. 삼짇날 is when the swallows come back — azalea pancakes (화전) and a walk in the hills. 단오 brings 창포 hair washing, swings and 씨름. 유두 has yudu noodles, 칠석 is the cowherd and weaver girl night, 추석 is songpyeon made from the new rice, and 동지 is the red bean porridge day people used to call the little New Year.

I'm curious: which of these did your parents or grandparents actually keep, and which ones have you kept going?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English family cards for a living — guides like this are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실례·사례를 만들지 않았고, 세시풍속 내용은 한국민족문화대백과·한국민속대백과에서 확인되는 내용만 썼다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 표현 없음. 구체 금액·할인율은 본문에 넣지 않았다.
- Reddit 글과 3~5일 간격으로 올린다.

### 글 2 — Reddit `r/korea` (대안: `r/AsianAmerican` · `r/Korean-American` · `r/craft`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 8/21 #58 발행과 같은 주.

**제목**
```
For anyone who grew up around hanbok: which cloth names do you still hear?
```
**본문**
```
I've been reading up on the traditional Korean fabrics hanbok was made from and trying to learn the names, and I'd like to check my understanding with people who know more than I do.

From what I read, everyday summer cloths were 삼베 (hemp bark) and 모시 (ramie, with Hansan mosi being the famous one), and 무명 was plain-weave cotton from cotton bolls. The silk side is where I lose track: 명주 is the soft plain silk, 갑사 a thin summer silk, 숙고사 a spring and autumn silk, 노방 a crisp sheer summer silk, and 단 is the satin weave (the one behind 양단 and 공단). I know hanbok cloth is also sorted by season, which is why some names show up only for summer.

If anyone grew up with a sewing family or hanbok: which of these names do you still hear, and did I get the distinctions right?
```
**게시 메모·규정 준수**
- `r/korea`는 자기홍보·판매 규칙이 따로 있으니 **질문 중심으로만 올리고**, `r/AsianAmerican`에 올릴 경우 제목을 `Which hanbok cloth names do you still hear?`로 바꿔 같은 본문을 쓴다. `r/craft`에 올릴 경우 제목을 `Traditional Korean fabrics (hanbok cloth) — are these eight names right?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — bilingual culture guides like this are some of mine, at SeoulWeddingPaper.)`
- 자기 가족 경험을 지어내지 않았다 — "I've been reading", "I'd like to check" 같은 일반적 서술만 사용하고, 실제 손님·가족 사례를 만들지 않았다.

---

## 5. 검수 기록 (2027-01-01)

### 이미지 문구 최종 확정 — 문서 ↔ 이미지 100% 일치 검수표

| 항목 | 핀 #57 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Seasonal` / `Customs — Sesi Pungsok` | 같음 (§0·§1) | ✅ |
| 한글 줄 | `세시풍속 — 한 해의 절기를 따라 이어지는 여덟 풍습` | 같음 | ✅ |
| 캡션 | `THE LUNAR YEAR · EIGHT FESTIVALS · KOREAN + ENGLISH` | 같음 | ✅ |
| 패널 제목 | `세시풍속 8가지 · FROM SEOLNAL TO DONGJI` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§1) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `설날 SEOLNAL · NEW YEAR'S DAY` / `한 해의 첫날, 어른께 세배하고 떡국을 먹습니다` / `The first day of the year — bows to elders and a bowl of rice cake soup.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `정월대보름 DAEBOREUM · FIRST FULL MOON` / `첫 보름달 아래 오곡밥과 부럼으로 건강을 빕니다` / `Under the first full moon, five-grain rice and cracked nuts for good health.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `삼짇날 SAMJINNAL · THIRD MOON, THIRD DAY` / `제비가 돌아오는 날, 진달래 화전을 지져 봄놀이합니다` / `When the swallows return — azalea pancakes and a spring outing.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `단오 DANO · FIFTH MOON, FIFTH DAY` / `창포물에 머리를 감고 그네와 씨름을 즐깁니다` / `Hair washed in iris water, with swings, wrestling and surichwi rice cakes.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `유두 YUDU · SIXTH MOON, SIXTH DAY` / `동쪽으로 흐르는 물에 머리를 감고 유두면을 먹습니다` / `Hair rinsed in eastward-flowing water, and a bowl of yudu noodles.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `칠석 CHILSEOK · SEVENTH MOON, SEVENTH DAY` / `견우와 직녀가 만나는 밤, 바느질 솜씨를 빌었습니다` / `The night the cowherd and weaver girl meet — a wish for deft sewing hands.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `추석 CHUSEOK · EIGHTH MOON, FULL MOON` / `햇곡식 송편을 빚어 풍요를 나누는 가을의 큰 명절` / `The great autumn harvest holiday — songpyeon of new rice, shared with all.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `동지 DONGJI · WINTER SOLSTICE` / `붉은 팥죽으로 액을 물리치고 작은 설이라 불렀습니다` / `Red bean porridge to keep bad luck away — called the little New Year.` | 같음 | ✅ |
| 메모 | `세시풍속은 음력 정월부터 섣달까지 해마다 같은 시기에 되풀이되던 계절의 풍습입니다.` / `Sesi pungsok — the seasonal customs that came round again each year by the lunar calendar.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Seasonal Customs Guide` / `SESI PUNGSOK · SEOLNAL · DANO · CHUSEOK · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

| 항목 | 핀 #58 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Traditional` / `Fabrics — Eight Weaves` | 같음 (§0·§2) | ✅ |
| 한글 줄 | `한국 전통 옷감 — 삼베에서 비단까지 여덟 가지` | 같음 | ✅ |
| 캡션 | `HEMP · RAMIE · COTTON · SILK · KOREAN + ENGLISH` | 같음 | ✅ |
| 패널 제목 | `전통 옷감 8가지 · FROM HEMP TO SATIN` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§2) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `삼베 SAMBE · HEMP` / `대마 껍질로 짠 거칠고 시원한 여름 옷감` / `Woven from hemp bark — a coarse, cool cloth for summer.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `모시 MOSI · RAMIE` / `모시풀 섬유로 짠 여름 옷감, 한산모시가 유명합니다` / `A summer cloth from ramie fiber; Hansan mosi is the most famous.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `무명 MUMYEONG · COTTON` / `목화솜으로 짠 평직 면포, 서민의 일상복이었습니다` / `Plain-weave cotton from cotton bolls — everyday cloth for ordinary families.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `명주 MYEONGJU · SILK` / `누에고치 실로 짠 부드럽고 윤기 나는 평직 견직물` / `A soft, lustrous plain silk woven from silkworm cocoon threads.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `갑사 GAPSA · SUMMER SILK` / `두 올의 경사를 꼬아 짠 여름용 얇은 견직물` / `A thin summer silk woven with twisted pairs of warp threads.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `숙고사 SUKGOSA · SPRING & FALL SILK` / `생사와 연사로 짜 봄·가을에 입던 견직물` / `A spring and autumn silk woven from raw warp and boiled weft threads.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `노방 NOBANG · SHEER SILK` / `생사로 빳빳하고 비치는 듯 얇게 짠 여름 견직물` / `A crisp, semi-sheer summer silk woven from unboiled thread.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `단 DAN · SATIN` / `수자직으로 짜 윤기가 흐르는 비단, 양단·공단이 있습니다` / `A lustrous satin weave, as in yangdan and gongdan.` | 같음 | ✅ |
| 메모 | `삼베·모시·무명은 집집마다 짜 입었고, 명주와 비단은 명절과 혼례에 쓰였습니다.` / `Hemp, ramie and cotton were woven at home; silk was kept for festivals and weddings.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Traditional Fabrics Guide` / `SAMBE · MOSI · MUMYEONG · MYEONGJU · SILK · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

### 배치(행 우선 vs 열 우선) 검증 — 직전 #48 피드백 반영
- 두 스크립트 모두 `for i, cue in enumerate(cues): col, row = i % 2, i // 2` — 좌표는 두 핀 모두 `cols_x=[98, 512]`, `rows_y=[380, 452, 524, 596]`(8칸).
- 이는 **행 우선(왼쪽→오른쪽)** 채움이다: i=0→(왼쪽,1행)=01, i=1→(오른쪽,1행)=02, i=2→(왼쪽,2행)=03, i=3→(오른쪽,2행)=04, i=4→(왼쪽,3행)=05, i=5→(오른쪽,3행)=06, i=6→(왼쪽,4행)=07, i=7→(오른쪽,4행)=08.
- 즉 **위에서 읽으면 두 핀 모두 01·02 → 03·04 → 05·06 → 07·08** 순이고, **왼쪽 열만 세로로 읽으면 01·03·05·07**, **오른쪽 열만 세로로 읽으면 02·04·06·08**이다. 이 문서의 §0·§1·§2·§5 표·ALT 문구는 모두 이 **행 우선** 좌표를 그대로 적었다(열 우선 서술 0건).
- `read_file`로 두 PNG 원본과 패널 크롭(`_panelcrop57.png`·`_panelcrop58.png`)을 열어 #57은 1행 01 설날|02 정월대보름, 2행 03 삼짇날|04 단오, 3행 05 유두|06 칠석, 4행 07 추석|08 동지 배치를, #58은 1행 01 삼베|02 모시, 2행 03 무명|04 명주, 3행 05 갑사|06 숙고사, 4행 07 노방|08 단 배치를 눈으로 재확인했다.

### 육안 검수
- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림·오탈자 0건.** 패널 크롭(`_panelcrop57.png`·`_panelcrop58.png`), 경계 크롭(`_boundary57.png`·`_boundary58.png`), 하단 띠 크롭(`_bottom57.png`·`_bottom58.png`), 236×354 썸네일(`_thumb57.png`·`_thumb58.png`)로 재확인했다.
- **철자 통일(미국식)**: 두 핀의 영문 문구에 `honor`(美), `color` 계열 없음, `-our/-re/-ise` 계열 영국식 철자 0건. 문서 전체 포함 grep으로 재확인했다(아래 §6 — 검사 대상 산문에 영국식 철자 0건, 패턴 열 제외).
- **단어 중복 검수**: #57은 헤드라인 `Seasonal Customs`를 캡션에서 `THE LUNAR YEAR · EIGHT FESTIVALS`, 한글 줄에서 `한 해의 절기`, 패널 제목에서 `FROM SEOLNAL TO DONGJI`로 바꿔 이어 쓰지 않았다. #58은 헤드라인 `Fabrics`를 캡션에서 `HEMP · RAMIE · COTTON · SILK`, 한글 줄에서 `옷감`, 패널 제목에서 `FROM HEMP TO SATIN`으로 피했다. 04·07 영문 라벨의 `SILK`과 04·05·06·07 영문 설명의 `silk`는 항목 라벨과 설명문이라 의미 혼동은 없다.
- **#57 렌더에서 확인한 것**: 아트 원본(864×1152) 정물은 art y 504~1101(진달래 꽃잎 끝 ~ 탁자 앞단). **0.70배(605×806)로 축소해 (197,374)에 합성, 사방 페더링(el 26 · er 30 · et 160 · eb 40)**. 정물 맨 위(진달래 가지 끝) pin y=727 → 패널 하단 718과 **간격 18px**(최종 이미지 픽셀 검사: 첫 정물 행 y=736, 718 이후 첫 4px 이상 행 기준). 정물 밑단은 y≈1145까지 내려오다 하단 페더링과 페이드(1150→1210)로 지워지고, y 1150~1210은 순수 크림(픽셀 검사 개체 0). 배지(y 1218~1282)와 겹침 0, y 1210~1216은 순수 크림(픽셀 검사 최대 편차 0).
- **#58 렌더에서 확인한 것**: 아트 원본(864×1152) 정물은 art y 599~1069(연분홍 꽃가지 끝 ~ 탁자 다리 끝), art x 79~784. **0.88배(760×1014)로 축소해 (120,200)에 합성, 사방 페더링(el 26 · er 30 · et 160 · eb 26)**. 정물 맨 위(꽃가지 끝) pin y=727 → 패널 하단 718과 **간격 10px**(최종 이미지 픽셀 검사: 첫 정물 행 y=728). 정물 밑단은 y≈1141에서 하단 페더링으로 지워지고, y 1150~1210은 순수 크림(픽셀 검사 개체 0). 배지와 겹침 0, y 1210~1216은 순수 크림(픽셀 검사 최대 편차 0). 옷감 더미가 프레임 좌우에 닿지 않고(art x 79~784 → pin x≈190~810) 양옆에 한지 여백이 남는다.
- **236×354 축소 가독성**: #57 헤드라인·한글 줄·패널 제목·여덟 항목 제목(설날·정월대보름·삼짇날·단오·유두·칠석·추석·동지)·배지·하단 첫 줄이 읽힘. #58 헤드라인·한글 줄·패널 제목·여덟 항목 제목(삼베·모시·무명·명주·갑사·숙고사·노방·단)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #57 아트는 떡국 그릇·팥죽 놋그릇·송편 접시·오곡밥 놋그릇·색실 뭉치·진달래 화병만, #58 아트는 접힌 옷감 더미·실패 셋·나무 북·청홍실 빈 카드·꽃가지 화병만 그려져 있다. 손·사람 없음(기형 0건). 카드는 글자 없이 비어 있다.
- 치수·모드·용량: 두 PNG 모두 1000×1500, RGB. (#57 1,039,493 bytes · #58 966,911 bytes)
- 임시 크롭(`_thumb57.png`·`_panelcrop57.png`·`_boundary57.png`·`_bottom57.png`, `_thumb58.png`·`_panelcrop58.png`·`_boundary58.png`·`_bottom58.png` — `promo/etsy/source/`에 출력)은 확인용으로만 쓰고 커밋하지 않는다.

### 폭 실측 (스크립트 check() 출력 그대로)
- **#57**: `Korean Seasonal` 523.0px / `Customs — Sesi Pungsok` 778.5px(한도 900), 한글 줄 653.6px(한도 900), 캡션 401.0px(한도 880), 패널 제목 477.6px(한도 800), 8칸 한글 제목 42.4·106.6·63.8·42.4·42.4·42.4·42.4·42.4px(한도 190), 영문 라벨 146.7·171.4·202.8·166.3·169.3·228.5·204.9·145.7px(한도 240), 한글 설명 297.5·306.5·339.8·288.3·334.7·325.7·310.6·334.7px, 영문 설명 338.1·359.5·325.2·355.3·328.5·367.3·370.3·332.8px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 399.0·445.8px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 398.2·576.3·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#58**: `Korean Traditional` 601.5px / `Fabrics — Eight Weaves` 754.5px(한도 900), 한글 줄 589.0px(한도 900), 캡션 369.2px(한도 880), 패널 제목 432.2px(한도 800), 8칸 한글 제목 42.4·42.4·42.4·42.4·42.4·63.8·42.4·21.0px(한도 190), 영문 라벨 77.9·71.9·114.4·92.6·118.2·164.3·117.2·65.0px(한도 240), 한글 설명 250.1·325.7·321.6·310.6·268.3·251.1·296.5·359.0px, 영문 설명 279.4·320.3·365.5·309.2·297.9·351.8·296.8·255.9px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 364.6·413.6px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 419.4·590.5·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).

---

## 6. 금지어 grep 0건 확인표 (2027-01-01)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #57·#58 제목·설명(영문/한글)·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문. (아래 표의 '패턴' 열 자체는 검사 대상에서 제외)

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

- `promo/etsy/pin-57-korean-seasonal-customs-sesi-pungsok-guide.png` (핀 #57, 1000×1500, 1,039,493 bytes)
- `promo/etsy/pin-58-korean-traditional-fabrics-eight-weaves-guide.png` (핀 #58, 1000×1500, 966,911 bytes)
- `promo/etsy/source/compose_pin57.py` · `promo/etsy/source/compose_pin58.py` (재출력용)
- `promo/etsy/source/korean-seasonal-customs-art.png` · `promo/etsy/source/korean-traditional-fabrics-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin57_pin58_2027-01-01.md` (이 문서)
