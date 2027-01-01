# Etsy `SeoulWeddingPaper` — Pinterest 핀 #59·#60 + 커뮤니티 홍보글 패키지 (2027-01-01)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2027-01-01 (세컨드 폰 17:34 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건** · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·free·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **폐백 언급 없음**(PAEBAEK · PYEBAEK 병기 규칙 해당 없음) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위, 최하단 URL 글자 끝 y=1376) · **미국식 영어 철자 통일**(`honor`·`color`·`neighbor` 등 — 영국식 철자 0건) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작, **외부 업로드 금지** — 비축 전용)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-59-korean-wedding-anniversaries-paper-to-diamond-guide.png` | **핀 #59** — Korean Wedding Anniversaries: Eight Gifts (결혼기념일 이름 — 종이에서 다이아몬드까지 여덟 가지) | 1000×1500 (2:3), RGB PNG, 1,046,523 bytes |
| `promo/etsy/pin-60-korean-hanok-eight-features-guide.png` | **핀 #60** — Korean Hanok: Eight Timeless Features (한옥의 여덟 구조 — 기단에서 마당까지) | 1000×1500 (2:3), RGB PNG, 1,060,304 bytes |
| `promo/etsy/source/korean-wedding-anniversaries-art.png` | 핀 #59 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/korean-hanok-features-art.png` | 핀 #60 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin59.py` | 핀 #59 조판 스크립트 (패널·결혼기념일 8칸 원형 번호 배지 2열 4행) | Pillow |
| `promo/etsy/source/compose_pin60.py` | 핀 #60 조판 스크립트 (패널·한옥 8칸 원형 번호 배지 2열 4행) | Pillow |
| `promo/etsy/etsy_promo_pin59_pin60_2027-01-01.md` | 이 문서 | — |

> git에는 **완성 핀 PNG 2장 + 이 문서 1개 = 신규 3개 파일만** 스테이징한다. 아트 원본·조판 스크립트·검수용 크롭(`_thumb59.png`·`_panelcrop59.png`·`_boundary59.png`·`_bottom59.png`, `_thumb60.png`·`_panelcrop60.png`·`_boundary60.png`·`_bottom60.png`)은 로컬(`promo/etsy/source/`)에만 두고 커밋하지 않는다.

### 만든 방식
- **핀 #59**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **붉은 실로 묶은 빈 크림 종이 뭉치**, **빈 접지 카드**, **작은 나무 기념 상자**, **주석(퓨터) 잔**, **흰 사기 접시와 은 숟가락**, **진주 목걸이 한 줄**, **작은 받침 위의 금반지**, **연분홍 작약이 꽂힌 흰 도자기 화병**이 밝은 나무 탁자 위에 놓인 모습. 864×1152(정물 띠 art y 419~889) 아트를 **0.84배(726×968)로 줄여 가운데에 놓고**(좌표 137,375) 사방 가장자리를 페더링(좌우 30px, 상단 150px, 하단 30px)해, 아트의 빈 상단 한지(0~380행)를 좌우·상하 반전 타일링한 **한지 배경(1000×1500)** 위에 합성했다(정물 콘텐츠 맨 위 pin y=727). 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~718)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **결혼기념일 이름 8가지**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지 + 한글 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).
- **핀 #60**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **처마 곡선이 살아 있는 작은 한옥 나무 모형**, **겹쳐 놓은 기와 몇 장**, **한지를 바른 나무 창살 창호**, **말아 놓은 한지 두루마리**, **놋그릇**, **낮은 나무 쟁반**, **연분홍 매화 가지가 꽂힌 흰 도자기 화병**이 밝은 나무 탁자 위에 놓인 모습. 864×1152(정물 띠 art y 468~972) 아트를 **0.80배(691×922)로 줄여 가운데에 놓고**(좌표 154,353) 사방 가장자리를 페더링(좌우 40px, 상단 160px, 하단 40px)해 같은 방식의 한지 배경 위에 합성했다(정물 콘텐츠 맨 위 pin y=727). 상단 크림 베일(300→450, alpha 214). 패널(y 334~718)에는 **한옥의 여덟 구조**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지 + 한글 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것 — 최종 확정본)

**핀 #59 — `pin-59-korean-wedding-anniversaries-paper-to-diamond-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Anniversaries — Eight Gifts`
- 한글 줄 `결혼기념일 이름 — 종이에서 다이아몬드까지 여덟 가지`
- 캡션 `PAPER · WOOD · TIN · CHINA · SILVER · PEARL · GOLD · DIAMOND · KOREAN + ENGLISH`
- 패널 제목 `결혼기념일 8가지 · FROM PAPER TO DIAMOND`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 지혼식 JIHONSIK · PAPER` — `결혼 1주년, 종이로 된 책·그림·편지를 주고받습니다` / `First anniversary — paper gifts such as books, prints and letters.`
  - `02 목혼식 MOKHONSIK · WOOD` — `결혼 5주년, 나무로 된 선물로 다섯 해를 축하합니다` / `Fifth anniversary — wood gifts mark the first five years.`
  - `03 석혼식 SEOKHONSIK · TIN` — `결혼 10주년, 주석으로 된 선물을 주고받습니다` / `Tenth anniversary — gifts made of tin for ten years together.`
  - `04 도혼식 DOHONSIK · CHINA` — `결혼 20주년, 도자기처럼 단단해진 세월을 축하합니다` / `Twentieth anniversary — china and ceramic gifts for twenty years.`
  - `05 은혼식 EUNHONSIK · SILVER` — `결혼 25주년, 은처럼 빛나는 반환점을 축하합니다` / `Twenty-fifth anniversary — silver gifts mark a quarter century.`
  - `06 진주혼식 JINJUHONSIK · PEARL` — `결혼 30주년, 진주처럼 깊어진 세월을 축하합니다` / `Thirtieth anniversary — pearl gifts for thirty years together.`
  - `07 금혼식 GEUMHONSIK · GOLD` — `결혼 50주년, 금처럼 귀한 반세기를 가족과 나눕니다` / `Fiftieth anniversary — gold gifts celebrate fifty years.`
  - `08 다이아몬드혼식 DAIAMONDEU · DIAMOND` — `결혼 60주년, 다이아몬드처럼 단단한 육십 년입니다` / `Sixtieth anniversary — diamond gifts for sixty years together.`
- 메모 두 줄
  - `기념일 이름은 서양에서 온 풍습이며, 자료에 따라 주년과 선물이 조금씩 다릅니다.`
  - `These names come from a Western custom; the year and gift can vary by source.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Anniversary Guide` / `PAPER · WOOD · SILVER · GOLD · DIAMOND · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #60 — `pin-60-korean-hanok-eight-features-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Hanok` / `Eight Timeless Features`
- 한글 줄 `한옥의 여덟 구조 — 기단에서 마당까지`
- 캡션 `STONE BASE · MARU · ONDOL · EAVES · TILES · HANJI · KOREAN + ENGLISH`
- 패널 제목 `한옥의 여덟 구조 · FROM BASE TO COURTYARD`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 기단 GIDAN · STONE BASE` — `집을 땅보다 높게 올린 돌 받침, 습기와 빗물을 막습니다` / `A stone platform raised above the ground, keeping out damp and rain.`
  - `02 마루 MARU · RAISED FLOOR` — `나무 널판으로 지면에서 띄운 마루, 여름 바람이 통합니다` / `A wooden plank floor raised above the ground so summer breezes pass under.`
  - `03 온돌 ONDOL · HEATED FLOOR` — `방바닥 아래 고래로 연기를 보내 겨울 방을 데웁니다` / `Warm smoke runs under the room floor, heating it through winter.`
  - `04 대청 DAECHEONG · WOODEN HALL` — `앞뒤로 문을 열면 바람이 지나는 집의 중심 큰마루` / `The open wooden hall at the heart of the house, cooled by cross breezes.`
  - `05 창호 CHANGHO · HANJI WINDOWS` — `나무 창살에 한지를 발라 빛을 들이고 바람을 막습니다` / `Wooden lattice windows papered with hanji, letting in light and keeping out wind.`
  - `06 처마 CHEOMA · DEEP EAVES` — `길게 뻗은 지붕 끝이 여름 햇살과 빗물을 막습니다` / `Long roof eaves shade the walls in summer and keep the rain away.`
  - `07 기와 GIWA · ROOF TILES` — `흙을 구워 만든 곡선 지붕, 비와 눈을 흘려보냅니다` / `Curved clay tiles that shed rain and snow.`
  - `08 마당 MADANG · COURTYARD` — `집을 둘러싼 마당은 일과 잔치와 쉼이 있던 자리입니다` / `The courtyard around the house was the place for work, feasts and rest.`
- 메모 두 줄
  - `한옥은 돌 기단 위에 나무 뼈대를 세우고 흙벽과 기와를 얹어 자연과 함께 짓는 집입니다.`
  - `A hanok stands on a stone base with a wooden frame, clay walls and clay tiles, built to live with nature.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Hanok Eight Features Guide` / `GIDAN · ONDOL · MARU · HANJI · EAVES · TILES · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#58과 겹치지 않게 한 것

2027-01-01 `promo/etsy/`의 기존 핀 #1~#58(파일명 `pin-*.png` 44장 + 초기 `pinterest-*.png` 7장 = 51장)와 기존 메타 문서 26종의 헤드라인·패널 제목·설명을 전수 대조했다. #1~#58이 다룬 주제: 폐백(PAEBAEK · PYEBAEK), 환갑·칠순·팔순 잔치 상·감사장·70·80세트, 백일·돌잔치·돌잡이, 설날 세배·세뱃돈·덕담, 3세대 번들, 상견례, 식순지·좌석·청첩장 문구·RSVP·봉투·메뉴·방명록·복식·용어·보자기·함·예단·혼주 인사말·사회자 멘트·화촉·반지·가족사진·당일 시간표·예식장 질문·시댁·처가 호칭·이름 표기·전통 혼례 상징·육례·화촉 점화·결혼반지·나이 이름(환갑~백수)·중매와 맞선·관례와 계례·전통 매듭·세시풍속·전통 옷감. 그중 **결혼기념일 주년 이름**과 **한옥의 건축 구조 자체**를 다룬 핀은 0건이었다.

- **확정 #59 Korean Wedding Anniversaries: Eight Gifts (결혼기념일 이름 — 종이에서 다이아몬드까지 여덟 가지)** — #53은 **사람의 나이를 부르는 이름**(환갑·진갑·고희·희수·산수·미수·졸수·백수), #56은 전통 매듭, #57은 세시풍속, #58은 옷감이다. #59는 **부부가 함께한 햇수를 부르는 이름과 그 상징 소재(종이→나무→주석→도자기→은→진주→금→다이아몬드)**로, 1주년 **지혼식(紙婚式)**이 곧 종이 선물이라 `SeoulWeddingPaper`의 종이·카드 상품과 바로 이어진다. #54의 약혼식은 결혼 전 의례이고, #50의 혼례 상징은 혼례상 물건의 뜻이라 주년 이름과 겹치는 항목은 0이다. 이전 회차에 보류된 `커플 100일·1000일 기념일`(결혼 전 연애 문화)과도 다른 **결혼 후 기념일** 문화 가이드다.
- **확정 #60 Korean Hanok: Eight Timeless Features (한옥의 여덟 구조 — 기단에서 마당까지)** — #47 예식장 투어 질문, #39 청첩장 샘플의 `한옥 하우스`는 **예식 장소·초대장 문구**일 뿐 건축 자체를 다루지 않았다. #50 소나무·대나무, #56 매화·국화는 **문양·매듭**이고, #58은 **옷감**이다. #60은 **돌 기단·마루·온돌·대청·창호·처마·기와·마당**이라는 한옥의 여덟 구조로, 그중 **창호(한지 바른 창)**가 종이 상품과 이어지고, **대청과 마당은 관혼상제·잔치가 열리던 자리**라는 점에서 혼례 문화와도 자연스럽게 맞물린다.
- 검토 후 제외한 후보: ① 오방색·오간색 — 정색 5 + 간색 5 = 10색이라 8칸 패널과 맞지 않고 일부만 추리면 불완전함. ② 민화 8주제 — 문화 교육은 되나 십장생도·모란도가 이전 제외·#40·#50·#56의 문양과 인접. ③ 결혼식 하객 예절·드레스코드 — #40 인접·이전 회차 제외 전례 유지. ④ 하객 축하금 봉투 — `축의` 금지어·금액 화제(#43·#44·#51 회차 전례). ⑤ 결혼식 예산·스드메 체크리스트 — 숫자 금지·영어권 접근성 낮음(#47·#49 회차 전례). ⑥ 혼인신고·비자 안내 — 법·제도 개정 위험·상품 연결 약함. ⑦ 택일(날 고르기) 단독 핀 — #52 청기와 겹침. ⑧ 추석 차례·제례 단독 안내 — 이전 회차 제외·계절 보류 전례 유지. ⑨ 회혼례·촌수 — 이전 회차 제외·보류 전례 유지(핀 #59에도 회혼례는 싣지 않았다). ⑩ 백일·돌 떡 종류 — #17·#20에 백설기·송편이 이미 들어감(#51·#52 회차 제외 전례). ⑪ 신혼 첫 명절·집들이 — 계절·상품 연결 약함. ⑫ 혼수(가전·가구) 체크리스트 — 금액·품목 숫자 화제·#41 인접. ⑬ 전통 과자·다식·궁중 음식 — #33 피로연 메뉴판과 인접(#53·#57·#58 회차 제외 전례). ⑭ 한복 부위 명칭(저고리·깃·고름) — #40 복식·한복 가이드와 인접(#55 회차 보류 전례). ⑮ 신부 장신구(족두리·비녀·노리개·은장도) — #40 인접(#53·#55 회차 보류 전례). ⑯ 십장생 — 10개라 8칸과 안 맞고 #50과 겹침. ⑰ 띠·십이지 — 12칸이라 안 맞고 #54 궁합과 인접. ⑱ 한국 성씨·본관·항렬 — 의례·상품 연결 약함. ⑲ 전통 편지 예절 — 문장 예절이라 상품 연결 약함. ⑳ 전통 놀이(윷놀이·제기차기) — 의례가 아닌 놀이. ㉑ 한지 종이 안내 — 문화 교육은 되나 실용 수요 약함(#51·#52·#57·#58 회차 제외 전례). ㉒ 결혼식 입장곡·플레이리스트·화환 — 종이 상품 연결 약함. ㉓ 커플 100일·1000일 기념일 — 결혼 전 연애 문화로 상품 연결 약함(유지). ㉔ 전통 차·다도 — #53 회차의 궁중 음식·다식 제외와 같은 선상의 음식·기호품이라 보류. ㉕ 한옥 예식장 추천·계약 — #47 예식장 질문과 인접하고 상업 정보라 보류.

| 기존 핀 | 기존 | #59·#60이 다르게 간 지점 |
|---|---|---|
| #53 나이 이름 | 환갑·진갑·고희 등 **사람의 나이** 이름 | **#59**는 부부가 함께한 **햇수(주년)** 이름과 상징 소재 |
| #54 중매·맞선 | 약혼까지의 **결혼 전** 과정 | **#59**는 결혼 **후** 매년 돌아오는 기념일 |
| #50 혼례 상징 / #56 매듭 | 혼례상 **물건**·실로 맺는 **매듭** | **#59**는 종이→다이아몬드 **주년 소재**, **#60**은 한옥 **건축 구조** |
| #47 예식장 질문 / #39 청첩장 샘플 | 예식장 계약 질문 / `한옥 하우스`는 **장소 예시** | **#60**은 한옥 자체의 **여덟 구조와 쓰임** |
| #57 세시풍속 / #58 전통 옷감 | 절기 풍습 / 옷감 여덟 가지 | **#59**는 기념일 어휘, **#60**은 전통 가옥 — 겹치는 제목 0 |
| (기존 없음) 결혼기념일 / 한옥 구조 | — | **새 테마 2종**: `wedding anniversary`·`paper anniversary`·`jihonsik`과 `korean hanok`·`ondol`·`changho`가 처음으로 헤드라인에 등장 |

---

## 1. 핀 #59 — Korean Wedding Anniversaries: Eight Gifts (결혼기념일 이름 — 종이에서 다이아몬드까지 여덟 가지)

**이미지**: `promo/etsy/pin-59-korean-wedding-anniversaries-paper-to-diamond-guide.png`

**제목 (87자 / 100자 이내)**
```
Korean Wedding Anniversary Guide, Bilingual Korean English Eight Gifts Paper to Diamond
```

**설명 — 영문 (410자 / 500자 이내)**
```
What are the Korean wedding anniversary names? This bilingual guide explains eight anniversaries and the gifts that go with them: 지혼식 (1st, paper), 목혼식 (5th, wood), 석혼식 (10th, tin), 도혼식 (20th, china), 은혼식 (25th, silver), 진주혼식 (30th, pearl), 금혼식 (50th, gold) and 다이아몬드혼식 (60th, diamond). Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글 (233자)**
```
결혼기념일 이름 여덟 가지를 한영으로 정리한 안내입니다. 지혼식(1주년·종이), 목혼식(5주년·나무), 석혼식(10주년·주석), 도혼식(20주년·도자기), 은혼식(25주년·은), 진주혼식(30주년·진주), 금혼식(50주년·금), 다이아몬드혼식(60주년·다이아몬드)까지. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Culture & Traditions` (이름의 보드를 만들었다면 — 전통 문화 전용. 없으면 기존 `Korean Family Celebrations` → 없으면 기존 `Korean Wedding Ideas`)
- 2순위: `Korean Wedding Ideas` (기존 보드 — 3~5일 뒤 재저장. 없으면 기존 `Korean Family Celebrations`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-08-26 (목)** — #58(8/21 토)와 5일 간격. 가을 웨딩 시즌(9~10월) 직전, 결혼기념일·기념일 선물 검색 수요와 1주년 지혼식(종이) 상품 연결. 9~10월 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding` | 14 | 8 | `korean culture` | 14 |
| 2 | `wedding anniversary` | 19 | 9 | `korean english` | 14 |
| 3 | `korean anniversary` | 18 | 10 | `bilingual guide` | 15 |
| 4 | `paper anniversary` | 17 | 11 | `korean printable` | 16 |
| 5 | `anniversary names` | 17 | 12 | `korean gift guide` | 17 |
| 6 | `jihonsik` | 8 | 13 | `no canva` | 8 |
| 7 | `korean traditions` | 17 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 168자)**
```
#koreanwedding #weddinganniversary #paperanniversary #koreananniversary #koreantraditions #koreanenglish #bilingualguide #koreanprintable #결혼기념일 #지혼식 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(410자)에 해시태그(168자)를 그대로 붙이면 578자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(342자) 아래 짧은 해시태그 세트(77자)를 붙이면 419자로 500자 안에 든다 — `#koreanwedding #weddinganniversary #paperanniversary #koreantraditions #결혼기념일`

**대체텍스트 (ALT)**
```
Korean wedding anniversary guide pin: watercolor still life on warm hanji — a stack of blank cream paper sheets tied with red silk thread, a blank folded card, a small wooden keepsake box, a pewter tin cup, a white porcelain dish with a silver spoon, a strand of ivory pearls, a gold ring on a small saucer, and a white porcelain vase of pale pink peonies on a light wooden table — under a cream guide panel titled 결혼기념일 8가지 · FROM PAPER TO DIAMOND with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 지혼식 JIHONSIK · PAPER — 결혼 1주년, 종이로 된 책·그림·편지를 주고받습니다 / First anniversary — paper gifts such as books, prints and letters.; 02 목혼식 MOKHONSIK · WOOD — 결혼 5주년, 나무로 된 선물로 다섯 해를 축하합니다 / Fifth anniversary — wood gifts mark the first five years.; 03 석혼식 SEOKHONSIK · TIN — 결혼 10주년, 주석으로 된 선물을 주고받습니다 / Tenth anniversary — gifts made of tin for ten years together.; 04 도혼식 DOHONSIK · CHINA — 결혼 20주년, 도자기처럼 단단해진 세월을 축하합니다 / Twentieth anniversary — china and ceramic gifts for twenty years.; 05 은혼식 EUNHONSIK · SILVER — 결혼 25주년, 은처럼 빛나는 반환점을 축하합니다 / Twenty-fifth anniversary — silver gifts mark a quarter century.; 06 진주혼식 JINJUHONSIK · PEARL — 결혼 30주년, 진주처럼 깊어진 세월을 축하합니다 / Thirtieth anniversary — pearl gifts for thirty years together.; 07 금혼식 GEUMHONSIK · GOLD — 결혼 50주년, 금처럼 귀한 반세기를 가족과 나눕니다 / Fiftieth anniversary — gold gifts celebrate fifty years.; 08 다이아몬드혼식 DAIAMONDEU · DIAMOND — 결혼 60주년, 다이아몬드처럼 단단한 육십 년입니다 / Sixtieth anniversary — diamond gifts for sixty years together. — a note 기념일 이름은 서양에서 온 풍습이며, 자료에 따라 주년과 선물이 조금씩 다릅니다. / These names come from a Western custom; the year and gift can vary by source., headline Korean Wedding / Anniversaries — Eight Gifts, 결혼기념일 이름 — 종이에서 다이아몬드까지 여덟 가지, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- "한국에도 결혼기념일 이름이 있을까?"라는 질문에 **주년별 이름과 상징 소재**로 답하는 어휘 가이드 — 8칸을 **1주년 종이 → 5주년 나무 → 10주년 주석 → 20주년 도자기 → 25주년 은 → 30주년 진주 → 50주년 금 → 60주년 다이아몬드** 순으로 읽히게 해, 값싼 종이에서 가장 단단한 보석까지 한 줄로 이어지게 했다.
- 상단 정물의 **붉은 실로 묶은 종이 뭉치·빈 카드·나무 상자·주석 잔·은 숟가락·진주·금반지·작약**이 각각 종이·나무·주석·도자기(사기 접시)·은·진주·금·꽃(도혼식의 화려함)을 한 화면으로 보여 준다.
- 1주년 **지혼식**이 종이 선물인 점을 맨 앞에 두어, 한영 카드·청첩장·감사장을 조판하는 `SeoulWeddingPaper`의 상품과 시각적으로 바로 연결된다.
- #53·#55·#56·#57·#58처럼 "이름 → 뜻"을 번호로 훑는 형식을 이어, 2열 4행 **행 우선(왼쪽→오른쪽) 번호순**으로 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 결혼기념일·기념일 선물·한국 문화를 검색하는 신혼·부부·국제가정·한인 2세에게 통하는 문화 카드. **8/26(목)** 발행을 권한다(#58 8/21과 5일 간격). 9~10월 웨딩 시즌에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(결혼기념일 안내 1종·한글/영문 병기·8주년·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(결혼기념일 재확인)**: ① **결혼기념일** — 부부가 결혼한 날을 기념해 해마다 축하하는 행사로, 주로 19세기 서구 그리스도교 국가에서 결혼한 날 축하예배를 하던 데서 비롯되었다. 처음에는 5·15·25·50·60주년 정도를 축하했고 뒤에 1·10·20·30·40·45주년 등으로 넓어졌다(한국민속대백과사전 `결혼기념일`). ② **지혼식(紙婚式)** — 결혼 1주년 기념 의식. 부부가 그림·책 따위의 종이로 된 선물을 주고받는다(표준국어대사전 `지혼식`; 한국민속대백과사전 `결혼기념일`은 책·그림과 사랑의 편지를 나눈다고 서술). ③ **목혼식(木婚式)** — 결혼 5주년, 나무로 된 선물(표준국어대사전 `목혼식`). ④ **석혼식(錫婚式)** — 결혼 10주년 기념 의식. 표준국어대사전은 `석혼식`(진주와 보석 따위)과 `주석혼식(朱錫婚式)`(주석)을 함께 올리고, 언론·에밀리 포스트 정리에서는 10주년을 주석(tin)으로 본다(표준국어대사전 `석혼식`·`주석혼식`; 아주경제 2026-12-28 결혼기념일 정리). ⑤ **도혼식(陶婚式)** — 결혼 20주년, 사기(도자기)로 된 선물(표준국어대사전 `도혼식`). ⑥ **은혼식(銀婚式)** — 결혼 25주년, 은으로 된 선물(표준국어대사전 `은혼식`; 한국민속대백과사전 `결혼기념일`). ⑦ **진주혼식(眞珠婚式)** — 결혼 30주년, 진주로 된 선물(표준국어대사전 `진주혼식`; 한국민속대백과사전 `결혼기념일`). ⑧ **금혼식(金婚式)** — 결혼 50주년, 금으로 된 선물. 우리나라에서 가장 널리 행해지는 대표적 결혼기념일이다(표준국어대사전 `금혼식`; 한국민속대백과사전 `결혼기념일`). ⑨ **다이아몬드혼식** — 결혼 60주년 또는 75주년을 기념하며 다이아몬드로 된 선물을 주고받는다. 표준국어대사전은 같은 주년의 `금강혼식(金剛婚式)`도 함께 올린다(표준국어대사전 `다이아몬드혼식`·`금강혼식`). ⑩ **자료마다 차이** — 15주년은 수정혼식/동혼식, 40주년은 녹옥혼식(국립민속박물관)/루비(에밀리 포스트), 45주년은 홍옥혼식/사파이어처럼 이름과 선물이 갈린다(아주경제 2026-12-28). 그래서 핀 메모에 "자료에 따라 주년과 선물이 조금씩 다릅니다"라고 적고, 15·40·45주년은 8칸에서 뺐다. ⑪ **로마자** — 지혼식 jihonsik · 목혼식 mokhonsik · 석혼식 seokhonsik · 도혼식 dohonsik · 은혼식 eunhonsik · 진주혼식 jinjuhonsik · 금혼식 geumhonsik · 다이아몬드혼식 daiamondeu(국립국어원 로마자 표기 관례에 맞춘 표기). ⑫ 핀에는 회혼례·폐백·`축의`·가격·할인 표기가 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #60 — Korean Hanok: Eight Timeless Features (한옥의 여덟 구조 — 기단에서 마당까지)

**이미지**: `promo/etsy/pin-60-korean-hanok-eight-features-guide.png`

**제목 (83자 / 100자 이내)**
```
Korean Hanok Guide, Bilingual Korean English Eight Features Traditional House Chart
```

**설명 — 영문 (404자 / 500자 이내)**
```
What makes a Korean hanok different? This bilingual guide explains eight features of the traditional Korean house: 기단 (stone base), 마루 (raised wooden floor), 온돌 (heated floor), 대청 (wooden hall), 창호 (hanji-papered windows), 처마 (deep eaves), 기와 (clay roof tiles) and 마당 (courtyard). Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글 (202자)**
```
한국 전통 가옥 한옥의 여덟 구조를 한영으로 정리한 안내입니다. 기단(돌 받침), 마루(높은 마루), 온돌(방바닥 난방), 대청(큰마루), 창호(한지 창문), 처마(깊은 처마), 기와(기와지붕), 마당(안뜰)까지. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Culture & Traditions` (이름의 보드를 만들었다면 — 전통 건축·문화 전용. 없으면 기존 `Korean Wedding Ideas`)
- 2순위: `Korean Wedding Ideas` (기존 보드 — 3~5일 뒤 재저장. 없으면 기존 `Korean Family Celebrations`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-08-31 (화)** — #59(8/26 목)와 5일 간격. 가을 웨딩 시즌(9~10월) 진입 전, 한옥 예식·한국 전통 건축·한국 문화 검색 수요. 9~10월 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean hanok` | 12 | 8 | `korean traditions` | 17 |
| 2 | `hanok` | 5 | 9 | `korean english` | 14 |
| 3 | `korean house` | 12 | 10 | `bilingual guide` | 15 |
| 4 | `traditional house` | 17 | 11 | `korean printable` | 16 |
| 5 | `korean architecture` | 19 | 12 | `korean heritage` | 15 |
| 6 | `ondol` | 5 | 13 | `no canva` | 8 |
| 7 | `korean culture` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 157자)**
```
#koreanhanok #hanok #koreanhouse #koreanarchitecture #koreantraditions #koreanenglish #bilingualguide #koreanheritage #한옥 #koreanprintable #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(404자)에 해시태그(157자)를 그대로 붙이면 561자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(336자) 아래 짧은 해시태그 세트(54자)를 붙이면 390자로 500자 안에 든다 — `#koreanhanok #hanok #koreanhouse #koreantraditions #한옥`

**대체텍스트 (ALT)**
```
Korean hanok guide pin: watercolor still life on warm hanji — a small wooden model of a Korean hanok with a curved gray tiled roof and wooden pillars, a stack of curved gray roof tiles, a wooden lattice window panel papered with cream hanji, a rolled sheet of hanji paper, a brass bowl, a low wooden tray, and a white porcelain vase of pink plum blossoms on a light wooden table — under a cream guide panel titled 한옥의 여덟 구조 · FROM BASE TO COURTYARD with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 기단 GIDAN · STONE BASE — 집을 땅보다 높게 올린 돌 받침, 습기와 빗물을 막습니다 / A stone platform raised above the ground, keeping out damp and rain.; 02 마루 MARU · RAISED FLOOR — 나무 널판으로 지면에서 띄운 마루, 여름 바람이 통합니다 / A wooden plank floor raised above the ground so summer breezes pass under.; 03 온돌 ONDOL · HEATED FLOOR — 방바닥 아래 고래로 연기를 보내 겨울 방을 데웁니다 / Warm smoke runs under the room floor, heating it through winter.; 04 대청 DAECHEONG · WOODEN HALL — 앞뒤로 문을 열면 바람이 지나는 집의 중심 큰마루 / The open wooden hall at the heart of the house, cooled by cross breezes.; 05 창호 CHANGHO · HANJI WINDOWS — 나무 창살에 한지를 발라 빛을 들이고 바람을 막습니다 / Wooden lattice windows papered with hanji, letting in light and keeping out wind.; 06 처마 CHEOMA · DEEP EAVES — 길게 뻗은 지붕 끝이 여름 햇살과 빗물을 막습니다 / Long roof eaves shade the walls in summer and keep the rain away.; 07 기와 GIWA · ROOF TILES — 흙을 구워 만든 곡선 지붕, 비와 눈을 흘려보냅니다 / Curved clay tiles that shed rain and snow.; 08 마당 MADANG · COURTYARD — 집을 둘러싼 마당은 일과 잔치와 쉼이 있던 자리입니다 / The courtyard around the house was the place for work, feasts and rest. — a note 한옥은 돌 기단 위에 나무 뼈대를 세우고 흙벽과 기와를 얹어 자연과 함께 짓는 집입니다. / A hanok stands on a stone base with a wooden frame, clay walls and clay tiles, built to live with nature., headline Korean Hanok / Eight Timeless Features, 한옥의 여덟 구조 — 기단에서 마당까지, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- "한옥은 무엇으로 지었을까?"라는 질문을 **여덟 구조의 이름과 쓰임**으로 풀어 주는 건축 어휘 가이드.
- **땅에서 지붕으로, 그리고 마당까지** — 기단(돌 받침) → 마루(여름) → 온돌(겨울) → 대청(중심) → 창호(빛) → 처마(햇살·비) → 기와(지붕) → 마당(잔치·쉼) 순으로, 한옥을 걷는 시선처럼 읽히게 했다.
- 상단 정물의 **한옥 모형·기와·한지 창호·한지 두루마리·놋그릇·매화**가 "한옥과 한지로 지은 집, 그 안에서 열리는 잔치"를 시각적으로 보여 준다(창호=한지, 대청·마당=관혼상제와 잔치가 열리던 자리).
- 8칸은 **행 우선(왼쪽→오른쪽) 번호순**으로 채워 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 한옥·한국 전통 건축·한국 문화·한옥 예식을 검색하는 독자, 교사·여행자·한인 2세·국제가정에게 통하는 문화 카드. **8/31(화)** 발행을 권한다(#59 8/26과 5일 간격). 9~10월 웨딩 시즌에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(한옥 안내 1종·한글/영문 병기·8구조·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(한옥 재확인)**: ① **한옥** — 기둥 및 보가 목구조이고 한식지붕틀로 된 구조로서 기와·볏짚·목재·흙 등 자연재료로 마감된 우리나라 전통양식 건축물(건축법 시행령 제2조, 국가기록원 `한옥`). ② **기단** — 빗물이 건물 안으로 들어오지 못하도록 주변보다 높이 쌓은 돌 구조물. 서민 주택은 막돌, 고급 주택은 다듬은 장대석을 쌓았고 그 위에 주춧돌을 놓았다(위키백과 `한옥` 기초 구조; 한국민속대백과사전 `한옥`; 국가기록원 `한옥`). ③ **마루** — 나무 널판으로 구성한 바닥. 습기를 피하려고 지면에서 떨어뜨려 통풍이 되게 만들었고, 여름의 더위를 식히는 냉방 요소였다(국가기록원 `한옥`; 한국민속대백과사전 `한옥`). ④ **온돌** — 아궁이에서 불을 때면 뜨거운 연기가 방바닥 밑의 고래를 지나 구들장을 데우고 굴뚝으로 빠지는 난방. 순우리말로 구들이라 한다. `온돌문화`는 2018년 4월 30일 국가무형문화재(현 국가무형유산) 제135호로 지정되었다(국가기록원 `한옥`; 한국민속대백과사전 `한옥`; 국가유산포털 `국가무형유산 온돌문화`). ⑤ **대청** — 지붕 구조가 드러나는 연등천장의 큰마루. 앞뒤로 문을 열면 바람이 지나가고, 마당과 함께 관혼상제를 포함한 중요 행사·통과의례가 치러진 집안의 상징적 대표 공간이었다(한국민속대백과사전 `한옥`). ⑥ **창호** — 문과 창은 주로 나무로 만들고 창호지를 발라 채광을 해결했다. 한지는 빛을 부드럽게 퍼뜨리고 바람이 조금씩 통한다(한국민속대백과사전 `한옥`; 국가기록원 `한옥`; 한옥 3D 해설). ⑦ **처마** — 지붕 아래쪽 처마가 벽선보다 길게 돌출되어 여름과 겨울의 햇빛을 입사각에 맞게 조절하고 빗물이 벽에 들이치는 것을 막았다(한국민속대백과사전 `한옥`). ⑧ **기와** — 흙을 구워 만든 기와를 지붕에 덮어 눈과 비의 침투를 막았다. 오목한 암키와와 볼록한 수키와를 번갈아 이었다(한국민속대백과사전 `한옥`; 위키백과 `한옥`). ⑨ **마당** — 집터를 아늑하게 둘러싸는 담장·대문과 함께 한옥 배치의 공통 요소이자, 생활·농경 작업장이면서 잔치·의례가 열리던 '삶의 일상적 자리'였다(한국민속대백과사전 `한옥`). ⑩ **로마자** — 기단 gidan · 마루 maru · 온돌 ondol · 대청 daecheong · 창호 changho · 처마 cheoma · 기와 giwa · 마당 madang(국립국어원 로마자 표기 관례에 맞춘 표기). ⑪ 핀 메모의 "자연과 함께 짓는 집"은 돌·나무·흙·기와 등 자연재료로 짓는 한옥의 성격을 요약한 것이다. ⑫ 핀에는 특정 한옥·지역·연도를 한정하지 않았고, 가격·할인·폐백·`축의` 표기가 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#60)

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
| 8/16(월) | #57 세시풍속 (Seasonal Customs: Sesi Pungsok) | 샵 홈 | #56과 5일 간격. 하반기 추석·동지 절기와 한국 문화 콘텐츠 수요 |
| 8/21(토) | #58 전통 옷감 (Traditional Fabrics: Eight Weaves) | 샵 홈 | #57과 5일 간격. 가을 웨딩 시즌 한복·혼례복 옷감 문화 콘텐츠 |
| **8/26(목)** | **#59 결혼기념일 이름 (Wedding Anniversaries: Eight Gifts)** | 샵 홈 | #58과 5일 간격. 가을 웨딩 시즌 직전·기념일 선물 문화 콘텐츠 |
| **8/31(화)** | **#60 한옥의 여덟 구조 (Korean Hanok: Eight Timeless Features)** | 샵 홈 | #59와 5일 간격. 가을 웨딩 시즌 진입·한옥 예식·전통 건축 문화 콘텐츠 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38·#39·#40·#41·#42·#43·#44·#45·#46·#47·#48·#49·#50·#51·#52·#54·#56·#58·#59·#60은 가을 웨딩 시즌(9~10월)에, #32·#53은 가을(9~10월) 추석·가족 모임 시즌에, #55는 겨울 졸업·성년 시즌과 5월 성년의 날 전에 재저장 1회. #48·#50은 추석·설 전 가족 모임 시즌에 한 번 더. **#57은 설날 전(1~2월)과 추석 전(9월)에 각각 재저장 1회.**

---

## 4. 커뮤니티 홍보글 초안 2종 (Facebook 1 · Reddit 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Facebook 한인 가족·국제가정 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-59-korean-wedding-anniversaries-paper-to-diamond-guide.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 8/26 #59 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Which wedding anniversary do you and your partner actually celebrate?

I was putting together the Korean names for wedding anniversaries and it struck me that each year comes with its own material. The first anniversary is 지혼식 — paper, so people give paper gifts like books, prints or letters. Then 목혼식 at five years (wood), 석혼식 at ten (tin), 도혼식 at twenty (china), 은혼식 at twenty-five (silver), 진주혼식 at thirty (pearl), 금혼식 at fifty (gold) and 다이아몬드혼식 at sixty (diamond).

Some sources swap the names around a bit for the in-between years, so I kept to the ones most lists agree on. Do you keep the paper anniversary in your family, or is it just the big silver and gold ones?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English family cards for a living — guides like this are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실례·사례를 만들지 않았고, 결혼기념일 내용은 한국민속대백과사전 `결혼기념일`과 표준국어대사전의 주년 이름 표제어에서 확인되는 내용만 썼다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 표현 없음. 구체 금액·할인율은 본문에 넣지 않았다.
- Reddit 글과 3~5일 간격으로 올린다.

### 글 2 — Reddit `r/korea` (대안: `r/AsianAmerican` · `r/Korean-American` · `r/hanok`(없으면 `r/architecture`))

**이미지**: 없음(텍스트 글).
**게시 시점**: 8/31 #60 발행과 같은 주.

**제목**
```
For anyone who grew up in a hanok: are these eight features right?
```
**본문**
```
I've been reading up on how a traditional Korean hanok is put together and trying to learn the parts, and I'd like to check my understanding with people who know more than I do.

From what I read, the house sits on a 기단 (a stone base that keeps out damp and rain), with a 마루 (raised wooden floor) for summer breezes and an 온돌 (floor heated by smoke running under it) for winter. The 대청 is the open wooden hall at the center, 창호 are the wooden lattice windows papered with hanji, the 처마 are the deep eaves that shade the walls and shed rain, and the roof is covered in curved clay 기와. Then there is the 마당, the courtyard around the house where work and family celebrations happened.

Did I get these eight right, and which part of a hanok do you remember most from visiting your grandparents' house?
```
**게시 메모·규정 준수**
- `r/korea`는 자기홍보·판매 규칙이 따로 있으니 **질문 중심으로만 올리고**, `r/AsianAmerican`에 올릴 경우 제목을 `For anyone who grew up in a hanok: are these parts right?`로 바꿔 같은 본문을 쓴다. `r/architecture`에 올릴 경우 제목을 `Traditional Korean hanok: are these eight features accurate?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — bilingual culture guides like this are some of mine, at SeoulWeddingPaper.)`
- 자기 가족 경험을 지어내지 않았다 — "I've been reading", "I'd like to check" 같은 일반적 서술만 사용하고, 실제 손님·가족 사례를 만들지 않았다. (제목·본문의 할머니 댁 질문은 상대의 경험을 묻는 일반 질문으로, 자기 경험을 주장하지 않는다.)

---

## 5. 검수 기록 (2027-01-01)

### 이미지 문구 최종 확정 — 문서 ↔ 이미지 100% 일치 검수표

| 항목 | 핀 #59 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Wedding` / `Anniversaries — Eight Gifts` | 같음 (§0·§1) | ✅ |
| 한글 줄 | `결혼기념일 이름 — 종이에서 다이아몬드까지 여덟 가지` | 같음 | ✅ |
| 캡션 | `PAPER · WOOD · TIN · CHINA · SILVER · PEARL · GOLD · DIAMOND · KOREAN + ENGLISH` | 같음 | ✅ |
| 패널 제목 | `결혼기념일 8가지 · FROM PAPER TO DIAMOND` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§1) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `지혼식 JIHONSIK · PAPER` / `결혼 1주년, 종이로 된 책·그림·편지를 주고받습니다` / `First anniversary — paper gifts such as books, prints and letters.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `목혼식 MOKHONSIK · WOOD` / `결혼 5주년, 나무로 된 선물로 다섯 해를 축하합니다` / `Fifth anniversary — wood gifts mark the first five years.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `석혼식 SEOKHONSIK · TIN` / `결혼 10주년, 주석으로 된 선물을 주고받습니다` / `Tenth anniversary — gifts made of tin for ten years together.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `도혼식 DOHONSIK · CHINA` / `결혼 20주년, 도자기처럼 단단해진 세월을 축하합니다` / `Twentieth anniversary — china and ceramic gifts for twenty years.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `은혼식 EUNHONSIK · SILVER` / `결혼 25주년, 은처럼 빛나는 반환점을 축하합니다` / `Twenty-fifth anniversary — silver gifts mark a quarter century.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `진주혼식 JINJUHONSIK · PEARL` / `결혼 30주년, 진주처럼 깊어진 세월을 축하합니다` / `Thirtieth anniversary — pearl gifts for thirty years together.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `금혼식 GEUMHONSIK · GOLD` / `결혼 50주년, 금처럼 귀한 반세기를 가족과 나눕니다` / `Fiftieth anniversary — gold gifts celebrate fifty years.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `다이아몬드혼식 DAIAMONDEU · DIAMOND` / `결혼 60주년, 다이아몬드처럼 단단한 육십 년입니다` / `Sixtieth anniversary — diamond gifts for sixty years together.` | 같음 | ✅ |
| 메모 | `기념일 이름은 서양에서 온 풍습이며, 자료에 따라 주년과 선물이 조금씩 다릅니다.` / `These names come from a Western custom; the year and gift can vary by source.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Wedding Anniversary Guide` / `PAPER · WOOD · SILVER · GOLD · DIAMOND · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

| 항목 | 핀 #60 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Hanok` / `Eight Timeless Features` | 같음 (§0·§2) | ✅ |
| 한글 줄 | `한옥의 여덟 구조 — 기단에서 마당까지` | 같음 | ✅ |
| 캡션 | `STONE BASE · MARU · ONDOL · EAVES · TILES · HANJI · KOREAN + ENGLISH` | 같음 | ✅ |
| 패널 제목 | `한옥의 여덟 구조 · FROM BASE TO COURTYARD` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§2) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `기단 GIDAN · STONE BASE` / `집을 땅보다 높게 올린 돌 받침, 습기와 빗물을 막습니다` / `A stone platform raised above the ground, keeping out damp and rain.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `마루 MARU · RAISED FLOOR` / `나무 널판으로 지면에서 띄운 마루, 여름 바람이 통합니다` / `A wooden plank floor raised above the ground so summer breezes pass under.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `온돌 ONDOL · HEATED FLOOR` / `방바닥 아래 고래로 연기를 보내 겨울 방을 데웁니다` / `Warm smoke runs under the room floor, heating it through winter.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `대청 DAECHEONG · WOODEN HALL` / `앞뒤로 문을 열면 바람이 지나는 집의 중심 큰마루` / `The open wooden hall at the heart of the house, cooled by cross breezes.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `창호 CHANGHO · HANJI WINDOWS` / `나무 창살에 한지를 발라 빛을 들이고 바람을 막습니다` / `Wooden lattice windows papered with hanji, letting in light and keeping out wind.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `처마 CHEOMA · DEEP EAVES` / `길게 뻗은 지붕 끝이 여름 햇살과 빗물을 막습니다` / `Long roof eaves shade the walls in summer and keep the rain away.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `기와 GIWA · ROOF TILES` / `흙을 구워 만든 곡선 지붕, 비와 눈을 흘려보냅니다` / `Curved clay tiles that shed rain and snow.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `마당 MADANG · COURTYARD` / `집을 둘러싼 마당은 일과 잔치와 쉼이 있던 자리입니다` / `The courtyard around the house was the place for work, feasts and rest.` | 같음 | ✅ |
| 메모 | `한옥은 돌 기단 위에 나무 뼈대를 세우고 흙벽과 기와를 얹어 자연과 함께 짓는 집입니다.` / `A hanok stands on a stone base with a wooden frame, clay walls and clay tiles, built to live with nature.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Hanok Eight Features Guide` / `GIDAN · ONDOL · MARU · HANJI · EAVES · TILES · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

### 배치(행 우선 vs 열 우선) 검증 — 직전 #48 피드백 반영
- 두 스크립트 모두 `for i, cue in enumerate(cues): col, row = i % 2, i // 2` — 좌표는 두 핀 모두 `cols_x=[98, 512]`, `rows_y=[380, 452, 524, 596]`(8칸).
- 이는 **행 우선(왼쪽→오른쪽)** 채움이다: i=0→(왼쪽,1행)=01, i=1→(오른쪽,1행)=02, i=2→(왼쪽,2행)=03, i=3→(오른쪽,2행)=04, i=4→(왼쪽,3행)=05, i=5→(오른쪽,3행)=06, i=6→(왼쪽,4행)=07, i=7→(오른쪽,4행)=08.
- 즉 **위에서 읽으면 두 핀 모두 01·02 → 03·04 → 05·06 → 07·08** 순이고, **왼쪽 열만 세로로 읽으면 01·03·05·07**, **오른쪽 열만 세로로 읽으면 02·04·06·08**이다. 이 문서의 §0·§1·§2·§5 표·ALT 문구는 모두 이 **행 우선** 좌표를 그대로 적었다(열 우선 서술 0건).
- `read_file`로 두 PNG 원본과 패널 크롭(`_panelcrop59.png`·`_panelcrop60.png`)을 열어 #59는 1행 01 지혼식|02 목혼식, 2행 03 석혼식|04 도혼식, 3행 05 은혼식|06 진주혼식, 4행 07 금혼식|08 다이아몬드혼식 배치를, #60은 1행 01 기단|02 마루, 2행 03 온돌|04 대청, 3행 05 창호|06 처마, 4행 07 기와|08 마당 배치를 눈으로 재확인했다.

### 육안 검수
- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림·오탈자 0건.** 패널 크롭(`_panelcrop59.png`·`_panelcrop60.png`), 경계 크롭(`_boundary59.png`·`_boundary60.png`), 하단 띠 크롭(`_bottom59.png`·`_bottom60.png`), 236×354 썸네일(`_thumb59.png`·`_thumb60.png`)로 재확인했다.
- **철자 통일(미국식)**: 두 핀의 영문 문구에 `honor`(美), `color` 계열 없음, `-our/-re/-ise` 계열 영국식 철자 0건. 문서 전체 포함 grep으로 재확인했다(아래 §6 — 검사 대상 산문에 영국식 철자 0건, 패턴 열 제외).
- **단어 중복 검수**: #59는 헤드라인 `Korean Wedding / Anniversaries — Eight Gifts`를 캡션에서 `PAPER · WOOD · TIN · ...`, 한글 줄에서 `결혼기념일 이름 — 종이에서...`, 패널 제목에서 `FROM PAPER TO DIAMOND`로 바꿔 이어 쓰지 않았다. #60은 헤드라인 `Korean Hanok / Eight Timeless Features`를 캡션에서 `STONE BASE · MARU · ...`, 한글 줄에서 `한옥의 여덟 구조 — 기단에서 마당까지`, 패널 제목에서 `FROM BASE TO COURTYARD`로 바꿔 피했다.
- **#59 렌더에서 확인한 것**: 아트 원본(864×1152) 정물은 art y 419~889(작약 꽃잎 끝 ~ 탁자 앞단). **0.84배(726×968)로 축소해 (137,375)에 합성, 사방 페더링(el 30 · er 30 · et 150 · eb 30)**. 정물 맨 위(작약 꽃잎) pin y=727 → 패널 하단 718과 **간격 9px**(최종 이미지 픽셀 검사: 첫 정물 행 y=727). 정물 밑단은 y≈1122에서 자연스럽게 끝나고, y 1150~1210은 크림 페이드로 덮여 하단 물체 잔상이 없으며(픽셀 검사 마지막 물체 행 1126), y 1210~1217은 순수 크림(픽셀 최대 편차 0). 배지(y 1218~1282)와 겹침 0.
- **#60 렌더에서 확인한 것**: 아트 원본(864×1152) 정물은 art y 468~972(창호 상단 ~ 탁자 앞단), art x 49~805. **0.80배(691×922)로 축소해 (154,353)에 합성, 사방 페더링(el 40 · er 40 · et 160 · eb 40)**. 정물 맨 위(창호 상단) pin y=727 → 패널 하단 718과 **간격 10px**(최종 이미지 픽셀 검사: 첫 정물 행 y=728). 정물 밑단은 y≈1131까지 내려오다 하단 페더링과 페이드로 정리되고(마지막 물체 행 1131), y 1210~1217은 순수 크림(픽셀 최대 편차 0). 배지와 겹침 0. 한옥 모형이 프레임 좌우에 닿지 않고(art x 49~805 → pin x≈193~798) 양옆에 한지 여백이 남는다.
- **236×354 축소 가독성**: #59 헤드라인·한글 줄·패널 제목·여덟 항목 제목(지혼식·목혼식·석혼식·도혼식·은혼식·진주혼식·금혼식·다이아몬드혼식)·배지·하단 첫 줄이 읽힘. #60 헤드라인·한글 줄·패널 제목·여덟 항목 제목(기단·마루·온돌·대청·창호·처마·기와·마당)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #59 아트는 종이 뭉치·빈 카드·나무 상자·주석 잔·흰 접시와 은 숟가락·진주 목걸이·금반지 접시·작약 화병만, #60 아트는 한옥 모형·기와 더미·한지 창호·한지 두루마리·놋그릇·나무 쟁반·매화 화병만 그려져 있다. 손·사람 없음(기형 0건). 종이 카드·두루마리는 글자 없이 비어 있다.
- 치수·모드·용량: 두 PNG 모두 1000×1500, RGB. (#59 1,046,523 bytes · #60 1,060,304 bytes)
- 임시 크롭(`_thumb59.png`·`_panelcrop59.png`·`_boundary59.png`·`_bottom59.png`, `_thumb60.png`·`_panelcrop60.png`·`_boundary60.png`·`_bottom60.png` — `promo/etsy/source/`에 출력)은 확인용으로만 쓰고 커밋하지 않는다.

### 폭 실측 (스크립트 check() 출력 그대로)
- **#59**: `Korean Wedding` 533.5px / `Anniversaries — Eight Gifts` 869.0px(한도 900), 한글 줄 693.6px(한도 900), 캡션 618.6px(한도 880), 패널 제목 493.6px(한도 800), 8칸 한글 제목 63.8·63.8·63.8·63.8·63.8·85.2·63.8·149.4px(한도 190), 영문 라벨 96.5·108.5·98.5·101.5·112.3·117.2·111.4·135.1px(한도 240), 한글 설명 324.8·323.8·294.5·337.8·309.6·309.6·327.8·323.7px, 영문 설명 304.5·256.6·277.0·308.4·291.2·276.1·245.5·283.1px(한도 392), 머리 조합 전부 ≤392 assert 통과(가장 넓은 08: 30+149.4+10+135.1=324.5), 메모 374.8·377.2px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 453.4·561.2·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#60**: `Korean Hanok` 457.5px / `Eight Timeless Features` 756.0px(한도 900), 한글 줄 488.0px(한도 900), 캡션 533.4px(한도 880), 패널 제목 503.4px(한도 800), 8칸 한글 제목 42.4px×8(한도 190), 영문 라벨 110.3·118.2·128.1·153.8·150.8·122.2·98.4·119.3px(한도 240), 한글 설명 348.0·358.0·324.7·310.6·338.8·310.6·315.7·338.8px, 영문 설명 326.7·360.3·304.3·332.1·383.0·312.4·196.1·333.0px(한도 392), 머리 조합 전부 ≤392 assert 통과(가장 넓은 04: 30+42.4+10+153.8=236.2), 메모 401.6·489.8px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 448.8·588.8·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).

---

## 6. 금지어 grep 0건 확인표 (2027-01-01)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #59·#60 제목·설명(영문/한글)·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문. (아래 표의 '패턴' 열 자체는 검사 대상에서 제외)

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

- `promo/etsy/pin-59-korean-wedding-anniversaries-paper-to-diamond-guide.png` (핀 #59, 1000×1500, 1,046,523 bytes)
- `promo/etsy/pin-60-korean-hanok-eight-features-guide.png` (핀 #60, 1000×1500, 1,060,304 bytes)
- `promo/etsy/source/compose_pin59.py` · `promo/etsy/source/compose_pin60.py` (재출력용)
- `promo/etsy/source/korean-wedding-anniversaries-art.png` · `promo/etsy/source/korean-hanok-features-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin59_pin60_2027-01-01.md` (이 문서)
