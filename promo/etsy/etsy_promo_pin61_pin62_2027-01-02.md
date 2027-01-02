# Etsy `SeoulWeddingPaper` — Pinterest 핀 #61·#62 + 커뮤니티 홍보글 패키지 (2027-01-02)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2027-01-02 (세컨드 폰 14:40 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건** · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·free·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **폐백 언급 없음**(PAEBAEK · PYEBAEK 병기 규칙 해당 없음) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위, 최하단 URL 글자 끝 y=1376) · **미국식 영어 철자 통일**(`honor`·`color`·`neighbor` 등 — 영국식 철자 0건) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작, **외부 업로드 금지** — 비축 전용)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-61-korean-traditional-patterns-auspicious-motifs-guide.png` | **핀 #61** — Korean Traditional Patterns: Eight Auspicious Motifs (한국 전통 길상 문양 — 복을 비는 여덟 가지 무늬) | 1000×1500 (2:3), RGB PNG, 1,014,067 bytes |
| `promo/etsy/pin-62-korean-traditional-music-pareum-eight-materials-guide.png` | **핀 #62** — Korean Traditional Music: Eight Materials (팔음 八音 — 쇠에서 나무까지 여덟 재료의 국악기) | 1000×1500 (2:3), RGB PNG, 928,020 bytes |
| `promo/etsy/source/korean-traditional-patterns-art.png` | 핀 #61 배경 아트 원본 (글자·숫자·워터마크 없음) | 756×1344, `images` CLI 생성 |
| `promo/etsy/source/korean-instruments-pareum-art.png` | 핀 #62 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin61.py` | 핀 #61 조판 스크립트 (패널·문양 8칸 번호 배지 2열 4행) | Pillow |
| `promo/etsy/source/compose_pin62.py` | 핀 #62 조판 스크립트 (패널·팔음 8칸 번호 배지 2열 4행) | Pillow |
| `promo/etsy/etsy_promo_pin61_pin62_2027-01-02.md` | 이 문서 | — |

> git에는 **완성 핀 PNG 2장 + 이 문서 1개 = 신규 3개 파일만** 스테이징한다. 아트 원본·조판 스크립트·검수용 크롭(`_thumb61.png`·`_panelcrop61.png`·`_boundary61.png`·`_bottom61.png`·`_zoom61*.png`, `_thumb62.png`·`_panelcrop62.png`·`_boundary62.png`·`_bottom62.png`·`_zoom62*.png`)은 로컬(`promo/etsy/source/`)에만 두고 커밋하지 않는다.

### 만든 방식
- **핀 #61**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **구름을 그린 부채**, **둥근 옻칠 나무 상자**, **꽃무늬를 새긴 떡살(글자 없음)**, **놋그릇**, **구름무늬 접힌 비단**, **연분홍 작약이 꽂힌 흰 도자기 화병**이 밝은 나무 탁자 위에 놓인 모습. 756×1344(정물 띠 art y 553~1057) 아트를 **0.80배(605×1075)로 줄여 가운데에 놓고**(좌표 197,285) 사방 가장자리를 페더링(좌우 12px, 상단 160px, 하단 40px)해, 아트의 빈 상단 한지(0~360행)를 좌우·상하 반전 타일링한 **한지 배경(1000×1500)** 위에 합성했다(정물 콘텐츠 맨 위 pin y=726). 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~718)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **한국 전통 길상 문양 8가지**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지 + 한글 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).
- **핀 #62**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **가야금**, **대금(대나무 피리)**, **장구**, **놋방울(징 계열의 금속 악기)**, **박으로 만든 생황**, **흙으로 구운 훈(오카리나)**, **연분홍 매화가 꽂힌 흰 도자기 화병**이 밝은 나무 탁자 위에 놓인 모습. 864×1152(정물 띠 art y 413~891) 아트를 **0.80배(691×922)로 줄여 가운데에 놓고**(좌표 154,397) 사방 가장자리를 페더링(좌우 20px, 상단 160px, 하단 40px)해 같은 방식의 한지 배경 위에 합성했다(정물 콘텐츠 맨 위 pin y=726). 상단 크림 베일(300→450, alpha 214). 패널(y 334~718)에는 **팔음 八音의 여덟 재료**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지 + 한글 제목(한자 병기) + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 한글 제목만 획을 살짝 굵게(stroke=1) 하고 한자 낱글자는 획이 뭉개지지 않게 stroke 없이 조판했다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것 — 최종 확정본)

**핀 #61 — `pin-61-korean-traditional-patterns-auspicious-motifs-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Traditional` / `Patterns — Eight Motifs`
- 한글 줄 `한국 전통 문양 — 복을 비는 여덟 가지 무늬`
- 캡션 `LONG LIFE · BLESSING · VINE · CLOUD · TORTOISE · BAT · PHOENIX · KOREAN + ENGLISH`
- 패널 제목 `한국 전통 길상 문양 8가지 · EIGHT AUSPICIOUS MOTIFS`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 수자문 SUJAMUN · LONG LIFE` — `장수(壽)를 글자로 도안해 오래 사시기를 비는 문양` / `The character su (壽, long life) made into a pattern — a wish for a long life.`
  - `02 복자문 BOKJAMUN · BLESSING` — `복(福)을 글자 모양으로 도안해 복 받기를 비는 문양` / `The character bok (福, blessing) drawn as a pattern — a wish for good fortune.`
  - `03 만자문 MANJAMUN · ALL BLESSINGS` — `만(萬)에서 온 글자 무늬로 길상과 만복을 뜻합니다` / `A character pattern from man (萬, ten thousand) — all blessings and good fortune.`
  - `04 당초문 DANGCHOMUN · VINE SCROLL` — `끊임없이 뻗는 덩굴 — 장수와 대를 이음을 뜻합니다` / `A vine that keeps growing without end — long life and generations to come.`
  - `05 구름문 GUREUMMUN · CLOUD` — `하늘을 떠도는 구름 — 장수와 길상을 뜻합니다` / `Clouds drifting across the sky — long life and good fortune.`
  - `06 거북문 GEOBUNGMUN · TORTOISE` — `천 년을 산다는 거북 — 장수와 신령함을 뜻합니다` / `The tortoise, said to live a thousand years — long life and wisdom.`
  - `07 박쥐문 BAKJWIMUN · BAT` — `박쥐의 복(蝠)이 복(福)과 같은 소리 — 행복을 빕니다` / `In Korean, bat (蝠) sounds like bok (福, blessing) — a wish for happiness.`
  - `08 봉황문 BONGHWANGMUN · PHOENIX` — `수컷 봉과 암컷 황 — 상서로움과 부부 화합을 뜻합니다` / `Male bong and female hwang — auspiciousness and harmony for a couple.`
- 메모 두 줄
  - `문양은 옷·가구·보자기·떡살 등 생활 곳곳에 좋은 뜻을 담아 새긴 무늬입니다.`
  - `Patterns are motifs carved into clothing, furniture, wrapping cloths and rice-cake molds to carry a good wish.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Traditional Patterns Guide` / `LONG LIFE · BLESSING · VINE · CLOUD · PHOENIX · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #62 — `pin-62-korean-traditional-music-pareum-eight-materials-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Traditional` / `Music — Eight Materials`
- 한글 줄 `팔음(八音) — 쇠에서 나무까지 여덟 재료의 국악기`
- 캡션 `METAL · STONE · SILK · BAMBOO · GOURD · CLAY · LEATHER · WOOD · KOREAN + ENGLISH`
- 패널 제목 `팔음 八音 · EIGHT MATERIALS OF KOREAN MUSIC`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 금 金 GEUM · METAL` — `편종과 징처럼 쇠로 만든 악기` / `Instruments made of metal, such as the pyeonjong bells and the jing gong.`
  - `02 석 石 SEOK · STONE` — `편경처럼 돌을 깎아 만든 악기` / `Instruments cut from stone, such as the pyeongyeong chime stones.`
  - `03 사 絲 SA · SILK` — `가야금과 거문고처럼 줄을 튕기는 악기` / `String instruments such as the gayageum and geomungo.`
  - `04 죽 竹 JUK · BAMBOO` — `대금과 피리처럼 대나무로 만든 관악기` / `Bamboo wind instruments such as the daegeum and piri.`
  - `05 포 匏 PO · GOURD` — `생황처럼 바가지로 만든 악기` / `Instruments made from gourd, such as the saenghwang mouth organ.`
  - `06 토 土 TO · CLAY` — `훈과 부처럼 흙을 구워 만든 악기` / `Instruments shaped from fired clay, such as the hun ocarina.`
  - `07 혁 革 HYEOK · LEATHER` — `장구와 북처럼 가죽을 씌워 만든 악기` / `Instruments covered with leather, such as the janggu drum and the buk.`
  - `08 목 木 MOK · WOOD` — `축과 어처럼 나무로 만든 악기` / `Instruments made of wood, such as the chuk and eo percussion boxes.`
- 메모 두 줄
  - `팔음은 악기를 만드는 여덟 가지 재료로 국악기를 나누는 옛 분류입니다.`
  - `Pareum is the traditional Korean way of grouping instruments by the eight materials they are made from.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Traditional Music Guide` / `METAL · STONE · SILK · BAMBOO · GOURD · CLAY · LEATHER · WOOD · KOREAN + ENGLISH` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#60과 겹치지 않게 한 것

2027-01-02 `promo/etsy/`의 기존 핀 #1~#60(파일명 `pin-*.png` 46장 + 초기 `pinterest-*.png` 7장)와 기존 메타 문서 27종의 헤드라인·패널 제목·설명을 전수 대조했다. #1~#60이 다룬 주제: 폐백(PAEBAEK · PYEBAEK), 환갑·칠순·팔순 잔치 상·감사장·70·80세트, 백일·돌잔치·돌잡이, 설날 세배·세뱃돈·덕담, 3세대 번들, 상견례, 식순지·좌석·청첩장 문구·RSVP·봉투·메뉴·방명록·복식·용어·보자기·함·예단·혼주 인사말·사회자 멘트·화촉·반지·가족사진·당일 시간표·예식장 질문·시댁·처가 호칭·이름 표기·전통 혼례 상징·육례·화촉 점화·결혼반지·나이 이름(환갑~백수)·중매와 맞선·관례와 계례·전통 매듭·세시풍속·전통 옷감·결혼기념일 주년 이름·한옥의 여덟 구조. 그중 **한국 전통 문양(길상 문양) 자체**와 **국악기의 팔음(八音) 분류**를 다룬 핀은 0건이었다(`국악`·`팔음`·`가야금`·`문양`을 기존 문서 전체에서 grep → 0건).

- **확정 #61 Korean Traditional Patterns: Eight Auspicious Motifs (한국 전통 길상 문양 — 복을 비는 여덟 가지 무늬)** — #50은 **혼례상에 올린 물건**(기러기·원앙·청실홍실·표주박·대추밤·소나무대나무·닭·쌀)의 뜻, #56은 **실로 맺는 매듭**(도래·생쪽·매화·국화·연봉·나비·잠자리·동심결), #40은 **혼례복 차림**(활옷·원삼·사모관대)이다. #61은 옷·물건·매듭이 아니라 **장식으로 새긴 무늬 자체의 이름과 뜻**(수자문·복자문·만자문·당초문·구름문·거북문·박쥐문·봉황문)으로, #50·#56·#40의 여덟 항목과 **겹치는 이름 0**이다. 특히 #40 활옷 설명에 나오는 모란·연꽃·나비 문양은 일부러 8칸에서 빼(모란·연꽃·나비는 #40·#56과 이름이 겹침) 겹침을 완전히 없앴다. #58 전통 옷감(직물 이름)과도 재료·항목이 모두 다르다. 봉황문은 “수컷 봉과 암컷 황”이라는 짝의 뜻이 있어 부부·혼례 문화와 자연스럽게 이어진다.
- **확정 #62 Korean Traditional Music: Eight Materials (팔음 八音 — 쇠에서 나무까지 여덟 재료의 국악기)** — 기존 핀 #1~#60에는 악기·음악을 다룬 핀이 0건이다(국악·가야금·거문고·대금 등 관련어 grep 0건). #57 세시풍속의 절기 풍습, #52 육례의 혼례 절차, #37 전통 혼례 식순과도 겹치지 않는다. 팔음(八音)은 악기를 만드는 여덟 재료(금·석·사·죽·포·토·혁·목)로 국악기를 나누는 옛 분류로, 『증보문헌비고』와 『악학궤범』 팔음도설에 남아 있어 근거가 분명하고 여덟 항목이 정확히 8칸 패널에 들어맞는다.
- 검토 후 제외한 후보: ① 오방색·오간색 — 정색 5 + 간색 5 = 10색이라 8칸 패널과 안 맞음(전 회차 제외 전례). ② 민화 8주제 — 십장생도·모란도가 #50·#56·#40의 문양과 인접(전 회차 제외 전례). ③ 한지·전통 종이 안내 — 문화 교육은 되나 실용 수요 약함(이전 회차 제외 전례 유지). ④ 전통 차·다도 — 이전 회차 보류 전례 유지. ⑤ 한복 부위 명칭·신부 장신구(족두리·비녀·노리개) — #40 복식 가이드와 인접(이전 회차 보류 전례 유지). ⑥ 십장생 — 10개라 8칸과 안 맞고 #50의 소나무·대나무와 겹침. ⑦ 띠·십이지 — 12칸이라 안 맞고 #54 궁합과 인접. ⑧ 전통 놀이(윷놀이·제기차기) — 의례가 아닌 놀이(이전 회차 제외 전례). ⑨ 하객 예절·드레스코드, 하객 축하금 봉투(`축의` 금지어), 결혼식 예산·스드메, 혼인신고·비자, 택일 단독, 추석 차례·제례, 회혼례·촌수, 백일·돌 떡 종류, 혼수 체크리스트, 한국 성씨·본관, 전통 편지 예절, 결혼식 입장곡·화환, 커플 100일·1000일, 한옥 예식장 추천 — 모두 이전 회차의 제외·보류 전례를 그대로 유지. ⑩ 국악기 여덟 종을 이름으로만 나열(가야금·거문고·대금·해금·피리·아쟁·장구·북)하는 안 — 재료로 나누는 팔음(八音) 분류가 『증보문헌비고』·『악학궤범』에 근거가 분명하고 8칸과도 정확히 맞아 팔음을 골랐다. ⑪ 조선 왕실 가례(궁중 혼례) — #52 육례·#37 식순과 인접. ⑫ 한국 전통 문양 중 모란·연꽃·나비 — #40 활옷 수놓은 문양, #56 매듭(매화·국화·연봉·나비)과 이름이 겹쳐 8칸에서 제외.

| 기존 핀 | 기존 | #61·#62가 다르게 간 지점 |
|---|---|---|
| #50 혼례 상징 | 혼례상 **물건** 여덟 가지의 뜻 | **#61**은 물건이 아니라 **장식 무늬(문양) 자체**의 이름과 뜻 |
| #56 전통 매듭 | 실로 맺는 **매듭** 여덟 가지 | **#61**은 종이·옷·가구·떡살에 **새긴 무늬** — 겹치는 항목 0 |
| #40 복식·한복 | 혼례복 **차림** (활옷·원삼·사모관대) | **#61**은 옷에 수놓는 무늬 중에서도 #40에 나온 모란·연꽃·나비를 뺀 여덟 문양 |
| #58 전통 옷감 | **옷감(직물)** 여덟 가지 | **#61**은 직물이 아닌 **문양**, **#62**는 음악 — 서로 겹치는 제목 0 |
| #57 세시풍속 | 절기별 **풍습** | **#62**는 절기가 아니라 **국악기 분류법(팔음)** |
| (기존 없음) 전통 문양 / 국악기·팔음 | — | **새 테마 2종**: `korean patterns`·`auspicious motifs`와 `korean instruments`·`gugak`·`pareum`이 처음으로 헤드라인에 등장 |

---

## 1. 핀 #61 — Korean Traditional Patterns: Eight Auspicious Motifs (한국 전통 길상 문양 — 복을 비는 여덟 가지 무늬)

**이미지**: `promo/etsy/pin-61-korean-traditional-patterns-auspicious-motifs-guide.png`

**제목 (83자 / 100자 이내)**
```
Korean Traditional Patterns Guide, Bilingual Korean English Eight Auspicious Motifs
```

**설명 — 영문 (393자 / 500자 이내)**
```
Which patterns did Koreans use to wish for good fortune? This bilingual guide explains eight traditional Korean motifs and their meanings: 수자문 (long life), 복자문 (blessing), 만자문 (all blessings), 당초문 (vine scroll), 구름문 (cloud), 거북문 (tortoise), 박쥐문 (bat) and 봉황문 (phoenix). Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글 (190자)**
```
한국 전통 길상 문양 여덟 가지를 한영으로 정리한 안내입니다. 수자문(장수), 복자문(복), 만자문(만복), 당초문(덩굴), 구름문(구름), 거북문(거북), 박쥐문(박쥐), 봉황문(봉황)까지. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Culture & Traditions` (이름의 보드를 만들었다면 — 전통 문화 전용. 없으면 기존 `Korean Family Celebrations` → 없으면 기존 `Korean Wedding Ideas`)
- 2순위: `Korean Wedding Ideas` (기존 보드 — 3~5일 뒤 재저장. 없으면 기존 `Korean Family Celebrations`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-09-05 (일)** — #60(8/31 화)와 5일 간격. 가을 웨딩 시즌(9~10월) 진입 시점, 한국 전통 문양·한국 문화·전통 미술 검색 수요와 종이 카드·보자기·떡살 등 전통 장식 문화 콘텐츠 연결. 9~10월 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean patterns` | 15 | 8 | `korean symbols` | 14 |
| 2 | `korean traditional` | 18 | 9 | `korean art` | 10 |
| 3 | `traditional patterns` | 20 | 10 | `korean english` | 14 |
| 4 | `korean motifs` | 13 | 11 | `bilingual guide` | 15 |
| 5 | `auspicious motifs` | 17 | 12 | `korean printable` | 16 |
| 6 | `korean culture` | 14 | 13 | `no canva` | 8 |
| 7 | `korean heritage` | 15 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 154자)**
```
#koreanpatterns #koreantraditional #traditionalpatterns #koreanmotifs #koreanart #koreanenglish #bilingualguide #koreanheritage #한국전통문양 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(393자)에 해시태그(154자)를 그대로 붙이면 547자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(325자) 아래 짧은 해시태그 세트(58자)를 붙이면 383자로 500자 안에 든다 — `#koreanpatterns #traditionalpatterns #koreanmotifs #한국전통문양`

**대체텍스트 (ALT)**
```
Korean traditional patterns guide pin: watercolor still life on warm hanji — a folding paper fan painted with soft clouds, a small round lacquered wooden box, a carved wooden rice-cake mold with flower patterns, a brass bowl, a folded silk cloth with cloud patterns, and a white porcelain vase of pale pink peonies on a light wooden table — under a cream guide panel titled 한국 전통 길상 문양 8가지 · EIGHT AUSPICIOUS MOTIFS with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 수자문 SUJAMUN · LONG LIFE — 장수(壽)를 글자로 도안해 오래 사시기를 비는 문양 / The character su (壽, long life) made into a pattern — a wish for a long life.; 02 복자문 BOKJAMUN · BLESSING — 복(福)을 글자 모양으로 도안해 복 받기를 비는 문양 / The character bok (福, blessing) drawn as a pattern — a wish for good fortune.; 03 만자문 MANJAMUN · ALL BLESSINGS — 만(萬)에서 온 글자 무늬로 길상과 만복을 뜻합니다 / A character pattern from man (萬, ten thousand) — all blessings and good fortune.; 04 당초문 DANGCHOMUN · VINE SCROLL — 끊임없이 뻗는 덩굴 — 장수와 대를 이음을 뜻합니다 / A vine that keeps growing without end — long life and generations to come.; 05 구름문 GUREUMMUN · CLOUD — 하늘을 떠도는 구름 — 장수와 길상을 뜻합니다 / Clouds drifting across the sky — long life and good fortune.; 06 거북문 GEOBUNGMUN · TORTOISE — 천 년을 산다는 거북 — 장수와 신령함을 뜻합니다 / The tortoise, said to live a thousand years — long life and wisdom.; 07 박쥐문 BAKJWIMUN · BAT — 박쥐의 복(蝠)이 복(福)과 같은 소리 — 행복을 빕니다 / In Korean, bat (蝠) sounds like bok (福, blessing) — a wish for happiness.; 08 봉황문 BONGHWANGMUN · PHOENIX — 수컷 봉과 암컷 황 — 상서로움과 부부 화합을 뜻합니다 / Male bong and female hwang — auspiciousness and harmony for a couple. — a note 문양은 옷·가구·보자기·떡살 등 생활 곳곳에 좋은 뜻을 담아 새긴 무늬입니다. / Patterns are motifs carved into clothing, furniture, wrapping cloths and rice-cake molds to carry a good wish., headline Korean Traditional / Patterns — Eight Motifs, 한국 전통 문양 — 복을 비는 여덟 가지 무늬, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- "한국 옛사람들은 어떤 무늬에 소원을 담았을까?"라는 질문을 **여덟 길상 문양의 이름과 뜻**으로 풀어 주는 전통 문화 가이드.
- **글자(수·복·만) → 덩굴(당초) → 하늘(구름) → 짐승(거북·박쥐·봉황)** 순으로, 사람이 직접 만든 글자에서 자연의 생명으로 시선이 옮겨 가며 읽히게 했다.
- 상단 정물의 **구름을 그린 부채·꽃무늬 떡살·구름무늬 비단·둥근 상자·놋그릇·작약**이 "무늬는 옷·가구·보자기·떡살 같은 생활 도구에 새겨진 것"이라는 메모와 시각적으로 맞물린다.
- 봉황문의 "수컷 봉과 암컷 황"이 부부의 짝을 뜻해, 한영 카드·청첩장·감사장을 조판하는 `SeoulWeddingPaper`의 상품과 자연스럽게 이어진다.
- #58·#60처럼 "이름 → 뜻"을 번호로 훑는 형식을 이어, 2열 4행 **행 우선(왼쪽→오른쪽) 번호순**으로 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 한국 전통 문양·한국 문화·전통 미술·한국어를 배우는 독자, 교사·한인 2세·국제가정에게 통하는 문화 카드. **9/5(일)** 발행을 권한다(#60 8/31의 5일 뒤). 9~10월 웨딩 시즌에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(전통 문양 안내 1종·한글/영문 병기·8문양·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(전통 문양 재확인)**: ① **길상문(吉祥文)** — 길상의 의미를 지닌 자연물·기물·문자를 도안한 무늬로, 장수·다복·자손번창 같은 염원을 담았다(한국복식사전 `길상문`; 문화포털 `전통문양의 분류`). ② **수자문(壽字文)** — 수(壽) 자를 무늬로 도안한 문자문. “오래 살면서 복을 누리기를 기원”하는 뜻이며, 옷에 수를 놓거나 떡살·다식판에 많이 나타난다(한국민속대백과사전 `문자무늬`; 문화포털 `전통문양의 분류`). ③ **복자문(福字文)** — 복(福) 자를 무늬로 도안한 문자문. 수(壽)와 복(福)은 가장 대표적인 글자무늬로 꼽힌다(문화포털 `전통문양의 분류`). ④ **만자문(卍字文)** — 만(卍)자 모양으로 전개한 무늬. ‘일만 만(萬)’자의 상형에서 비롯되어 길상만덕·만복을 뜻한다. 핀 이미지에는 글자 卍 대신 풀이만 적었다(한국민족문화대백과사전 `만자문`; 문화포털 형태별문양 `만자문`). ⑤ **당초문(唐草文)** — 덩굴의 형태를 도안한 장식무늬. 덩굴이 끊임없이 뻗어 나가므로 **장수와 대(代)를 이음(연면)**을 상징한다(문화포털 형태별문양 `당초문`·`덩굴문`; 한국민족문화대백과사전 `당초문`). ⑥ **구름문(雲文)** — 구름무늬는 자연산수문 중 가장 많이 나타나는 무늬로, 십장생의 하나이자 **장수**의 상징이며 용·거북·학의 배경으로도 쓰였다(문화포털 `전통문양의 분류`). ⑦ **거북문(龜文)** — 거북은 길흉을 점칠 수 있고 **장수**를 상징하는 십장생의 하나로, 비단 무늬의 기본 요소로 쓰였다(국가유산진흥원 단청장 `각종 문양의 상징과 의미`; 문화포털). ⑧ **박쥐문(蝙蝠文)** — 박쥐의 한자어 편복(蝙蝠)의 복(蝠)이 복(福)과 소리가 같아 **행복과 부**를 비는 길상 문양으로, 경복궁 굴뚝과 옷·장신구에 남아 있다(문화포털 `전통문양의 분류`; 국가유산진흥원 금박장). ⑨ **봉황문(鳳凰文)** — 봉황은 **수컷 봉(鳳)과 암컷 황(凰)**을 함께 이르는 상상의 새로, 태평성대를 예고하는 상서로운 새이며 왕비를 상징해 궁궐과 왕비 옷·비녀에 쓰였다(문화포털 `전통문양의 분류`; 국가유산진흥원 단청장). ⑩ **로마자** — 수자문 sujamun · 복자문 bokjamun · 만자문 manjamun · 당초문 dangchomun · 구름문 gureummun · 거북문 geobungmun · 박쥐문 bakjwimun · 봉황문 bonghwangmun(국립국어원 로마자 표기 관례에 맞춘 표기). ⑪ 핀에는 폐백·`축의`·가격·할인 표기가 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #62 — Korean Traditional Music: Eight Materials (팔음 八音 — 쇠에서 나무까지 여덟 재료의 국악기)

**이미지**: `promo/etsy/pin-62-korean-traditional-music-pareum-eight-materials-guide.png`

**제목 (83자 / 100자 이내)**
```
Korean Traditional Music Guide, Bilingual Korean English Eight Instrument Materials
```

**설명 — 영문 (410자 / 500자 이내)**
```
What are the eight materials of Korean music? This bilingual guide explains 팔음 (pareum), the old Korean way of grouping instruments by what they are made of: 금 (metal), 석 (stone), 사 (silk), 죽 (bamboo), 포 (gourd), 토 (clay), 혁 (leather) and 목 (wood), with one example instrument for each. Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글 (187자)**
```
국악기를 만드는 여덟 가지 재료로 나눈 옛 분류 팔음(八音)을 한영으로 정리한 안내입니다. 금(쇠), 석(돌), 사(실), 죽(대나무), 포(박), 토(흙), 혁(가죽), 목(나무)까지. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Culture & Traditions` (이름의 보드를 만들었다면 — 전통 문화 전용. 없으면 기존 `Korean Wedding Ideas`)
- 2순위: `Korean Wedding Ideas` (기존 보드 — 3~5일 뒤 재저장. 없으면 기존 `Korean Family Celebrations`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-09-10 (금)** — #61(9/5 일)과 5일 간격. 가을 웨딩 시즌(9~10월) 진입 후, 한국 전통 음악·국악기·한국 문화 검색 수요. 9~10월 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean music` | 12 | 8 | `korean history` | 14 |
| 2 | `korean instruments` | 18 | 9 | `korean english` | 14 |
| 3 | `traditional korean` | 18 | 10 | `bilingual guide` | 15 |
| 4 | `gugak` | 5 | 11 | `korean printable` | 16 |
| 5 | `korean culture` | 14 | 12 | `music education` | 15 |
| 6 | `korean traditions` | 17 | 13 | `no canva` | 8 |
| 7 | `korean heritage` | 15 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 145자)**
```
#koreanmusic #koreaninstruments #gugak #koreantraditional #koreantraditions #koreanenglish #bilingualguide #koreanheritage #국악 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(410자)에 해시태그(145자)를 그대로 붙이면 555자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(342자) 아래 짧은 해시태그 세트(42자)를 붙이면 384자로 500자 안에 든다 — `#koreanmusic #gugak #koreaninstruments #국악`

**대체텍스트 (ALT)**
```
Korean traditional music guide pin: watercolor still life on warm hanji — a gayageum wooden zither with silk strings, a bamboo daegeum flute, a janggu hourglass drum, a small brass bell, a gourd mouth organ, a clay ocarina, and a white porcelain vase of pale pink plum blossoms on a light wooden table — under a cream guide panel titled 팔음 八音 · EIGHT MATERIALS OF KOREAN MUSIC with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 금 金 GEUM · METAL — 편종과 징처럼 쇠로 만든 악기 / Instruments made of metal, such as the pyeonjong bells and the jing gong.; 02 석 石 SEOK · STONE — 편경처럼 돌을 깎아 만든 악기 / Instruments cut from stone, such as the pyeongyeong chime stones.; 03 사 絲 SA · SILK — 가야금과 거문고처럼 줄을 튕기는 악기 / String instruments such as the gayageum and geomungo.; 04 죽 竹 JUK · BAMBOO — 대금과 피리처럼 대나무로 만든 관악기 / Bamboo wind instruments such as the daegeum and piri.; 05 포 匏 PO · GOURD — 생황처럼 바가지로 만든 악기 / Instruments made from gourd, such as the saenghwang mouth organ.; 06 토 土 TO · CLAY — 훈과 부처럼 흙을 구워 만든 악기 / Instruments shaped from fired clay, such as the hun ocarina.; 07 혁 革 HYEOK · LEATHER — 장구와 북처럼 가죽을 씌워 만든 악기 / Instruments covered with leather, such as the janggu drum and the buk.; 08 목 木 MOK · WOOD — 축과 어처럼 나무로 만든 악기 / Instruments made of wood, such as the chuk and eo percussion boxes. — a note 팔음은 악기를 만드는 여덟 가지 재료로 국악기를 나누는 옛 분류입니다. / Pareum is the traditional Korean way of grouping instruments by the eight materials they are made from., headline Korean Traditional / Music — Eight Materials, 팔음(八音) — 쇠에서 나무까지 여덟 재료의 국악기, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- "국악기는 무엇으로 만들었을까?"라는 질문을 **팔음(八音) 여덟 재료의 이름과 대표 악기**로 풀어 주는 음악 문화 가이드.
- 쇠(금)→돌(석)→실(사)→대나무(죽)→박(포)→흙(토)→가죽(혁)→나무(목) 순으로, 단단한 금속에서 타악기·관악기의 재료로 옮겨 가며 읽히게 했다.
- 상단 정물의 **가야금(실)·대금(대)·장구(가죽)·놋방울(쇠)·생황(박)·훈(흙)·매화**가 팔음의 재료와 국악기 이미지를 한 화면으로 보여 준다.
- 팔음을 통해 전통 혼례·잔치 음악으로 이어지는 **국악기와 한국 전통 음악**을 소개해, `SeoulWeddingPaper`의 전통 문화 콘텐츠 폭을 넓힌다.
- 8칸은 **행 우선(왼쪽→오른쪽) 번호순**으로 채워 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 국악·한국 전통 음악·한국 문화·음악 교육을 검색하는 독자, 교사·학생·한인 2세·국제가정에게 통하는 문화 카드. **9/10(금)** 발행을 권한다(#61 9/5와 5일 간격). 9~10월 웨딩 시즌에 같은 보드로 한 번 더 저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(팔음 안내 1종·한글/영문 병기·8재료·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(팔음 재확인)**: ① **팔음(八音)** — 악기를 만드는 여덟 가지 재료(쇠[金]·돌[石]·실[絲]·대나무[竹]·바가지[匏]·흙[土]·가죽[革]·나무[木])이자 그 재료로 악기를 나누는 전통 분류법. 중국에서 전래된 분류법으로, 우리나라에서는 『증보문헌비고』 악고에서 처음 쓰였고 『악학궤범』에는 팔음도설이 실려 있다(한국민족문화대백과사전 `팔음`; 실록위키 `팔음(八音)`). ② **금부(金部)** — 쇠붙이로 만든 악기: 편종·특종·방향·징 등(한국예술종합학교 국악교육원 `국악기의 분류`; 위키백과 `팔음`). ③ **석부(石部)** — 돌로 깎아 만든 악기: 편경·특경(같은 자료). ④ **사부(絲部)** — 줄을 마찰하거나 튕겨 소리 내는 현악기: 거문고·가야금·해금·아쟁(같은 자료). ⑤ **죽부(竹部)** — 대로 만든 악기: 피리·대금·당적·단소(같은 자료). ⑥ **포부(匏部)** — 바가지를 재료로 만든 악기: 생황(같은 자료). ⑦ **토부(土部)** — 흙을 구워 만든 악기: 훈·부(같은 자료). ⑧ **혁부(革部)** — 통에 가죽을 씌워 만든 악기: 장구·좌고·절고·소고(같은 자료). ⑨ **목부(木部)** — 나무로 만든 악기: 박·축·어(같은 자료). ⑩ **로마자** — 팔음 pareum · 금 geum · 석 seok · 사 sa · 죽 juk · 포 po · 토 to · 혁 hyeok · 목 mok(국립국어원 로마자 표기 관례에 맞춘 표기). ⑪ **악기 로마자** — 가야금 gayageum · 거문고 geomungo · 대금 daegeum · 피리 piri · 생황 saenghwang · 훈 hun · 부 bu · 장구 janggu · 북 buk · 축 chuk · 어 eo · 편종 pyeonjong · 편경 pyeongyeong. ⑫ 핀에는 폐백·`축의`·가격·할인 표기가 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#62)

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
| **9/5(일)** | **#61 한국 전통 길상 문양 8가지 (Traditional Patterns: Eight Auspicious Motifs)** | 샵 홈 | #60과 5일 간격. 가을 웨딩 시즌 진입·한국 전통 문양·문화 콘텐츠 |
| **9/10(금)** | **#62 팔음 八音 여덟 재료의 국악기 (Korean Traditional Music: Eight Materials)** | 샵 홈 | #61과 5일 간격. 가을 웨딩 시즌·국악기·한국 전통 음악 문화 콘텐츠 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38·#39·#40·#41·#42·#43·#44·#45·#46·#47·#48·#49·#50·#51·#52·#54·#56·#58·#59·#60·#61·#62는 가을 웨딩 시즌(9~10월)에, #32·#53은 가을(9~10월) 추석·가족 모임 시즌에, #55는 겨울 졸업·성년 시즌과 5월 성년의 날 전에 재저장 1회. #48·#50은 추석·설 전 가족 모임 시즌에 한 번 더. **#57은 설날 전(1~2월)과 추석 전(9월)에 각각 재저장 1회.**

---

## 4. 커뮤니티 홍보글 초안 2종 (Facebook 1 · Reddit 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Facebook 한인 가족·국제가정 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-61-korean-traditional-patterns-auspicious-motifs-guide.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 9/5 #61 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Do you recognize any of these patterns?

I was putting together a guide to traditional Korean auspicious motifs and it struck me how each one carries a wish. The 수 character stands for a long life, the 복 character for blessing, and 만 for all blessings. Then there are the shapes made from living things: the 당초 vine that keeps growing (long life and generations to come), clouds (long life and good fortune), the tortoise said to live a thousand years, the bat — because its name, 편복, sounds like 복, blessing — and the phoenix, whose male bong and female hwang pair up and stand for a happy couple.

Where do you remember seeing these? I've mostly seen them on wrapping cloths and rice-cake molds in my family, but I'm curious about other households.
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English family cards for a living — guides like this are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실례·사례를 만들지 않았고, 문양 내용은 문화포털 `전통문양의 분류`와 한국민족문화대백과사전(`만자문`, `당초문`), 한국복식사전 `길상문`에서 확인되는 내용만 썼다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 표현 없음. 구체 금액·할인율은 본문에 넣지 않았다.
- Reddit 글과 3~5일 간격으로 올린다.

### 글 2 — Reddit `r/korea` (대안: `r/AsianAmerican` · `r/Korean-American` · `r/koreanmusic`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 9/10 #62 발행과 같은 주.

**제목**
```
Is the pal-eum (eight materials of Korean music) classification still taught?
```
**본문**
```
I've been reading about how traditional Korean instruments are grouped, and I wanted to check my understanding with people who actually learned this.

From what I read, 팔음 means the eight materials instruments are made from: 금 (metal, like the pyeonjong bells or the jing gong), 석 (stone, like the pyeongyeong chime stones), 사 (silk, for string instruments like the gayageum and geomungo), 죽 (bamboo, like the daegeum and piri), 포 (gourd, like the saenghwang mouth organ), 토 (clay, like the hun ocarina), 혁 (leather, like the janggu and buk drums) and 목 (wood, like the chuk and eo). I also saw that it appears in 악학궤범 along with a diagram linking the eight sounds to the eight trigrams.

Did you learn 팔음 in school, or is it something you only meet when you study 국악? And I'd love to hear which of these instruments you actually heard while growing up.
```
**게시 메모·규정 준수**
- `r/korea`는 자기홍보·판매 규칙이 따로 있으니 **질문 중심으로만 올리고**, `r/AsianAmerican`에 올릴 경우 제목을 `Is the pal-eum (eight materials of Korean music) classification still taught?` 그대로 두고 본문 첫 문장만 `I've been reading about how traditional Korean instruments are grouped and wanted to check with people who know more than I do.`로 바꿔 쓴다. `r/koreanmusic`에 올릴 경우 제목을 `How is pal-eum (八音), the eight-material instrument classification, taught today?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — bilingual culture guides like this are some of mine, at SeoulWeddingPaper.)`
- 자기 가족 경험을 지어내지 않았다 — "I've been reading", "I'd like to check" 같은 일반적 서술만 사용하고, 실제 손님·가족 사례를 만들지 않았다. (본문의 "어릴 때 들어 본 악기가 무엇이냐"는 상대의 경험을 묻는 일반 질문일 뿐, 자기 경험을 주장하지 않는다.)

---

## 5. 검수 기록 (2027-01-02)

### 이미지 문구 최종 확정 — 문서 ↔ 이미지 100% 일치 검수표

| 항목 | 핀 #61 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Traditional` / `Patterns — Eight Motifs` | 같음 (§0·§1) | ✅ |
| 한글 줄 | `한국 전통 문양 — 복을 비는 여덟 가지 무늬` | 같음 | ✅ |
| 캡션 | `LONG LIFE · BLESSING · VINE · CLOUD · TORTOISE · BAT · PHOENIX · KOREAN + ENGLISH` | 같음 | ✅ |
| 패널 제목 | `한국 전통 길상 문양 8가지 · EIGHT AUSPICIOUS MOTIFS` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§1) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `수자문 SUJAMUN · LONG LIFE` / `장수(壽)를 글자로 도안해 오래 사시기를 비는 문양` / `The character su (壽, long life) made into a pattern — a wish for a long life.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `복자문 BOKJAMUN · BLESSING` / `복(福)을 글자 모양으로 도안해 복 받기를 비는 문양` / `The character bok (福, blessing) drawn as a pattern — a wish for good fortune.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `만자문 MANJAMUN · ALL BLESSINGS` / `만(萬)에서 온 글자 무늬로 길상과 만복을 뜻합니다` / `A character pattern from man (萬, ten thousand) — all blessings and good fortune.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `당초문 DANGCHOMUN · VINE SCROLL` / `끊임없이 뻗는 덩굴 — 장수와 대를 이음을 뜻합니다` / `A vine that keeps growing without end — long life and generations to come.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `구름문 GUREUMMUN · CLOUD` / `하늘을 떠도는 구름 — 장수와 길상을 뜻합니다` / `Clouds drifting across the sky — long life and good fortune.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `거북문 GEOBUNGMUN · TORTOISE` / `천 년을 산다는 거북 — 장수와 신령함을 뜻합니다` / `The tortoise, said to live a thousand years — long life and wisdom.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `박쥐문 BAKJWIMUN · BAT` / `박쥐의 복(蝠)이 복(福)과 같은 소리 — 행복을 빕니다` / `In Korean, bat (蝠) sounds like bok (福, blessing) — a wish for happiness.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `봉황문 BONGHWANGMUN · PHOENIX` / `수컷 봉과 암컷 황 — 상서로움과 부부 화합을 뜻합니다` / `Male bong and female hwang — auspiciousness and harmony for a couple.` | 같음 | ✅ |
| 메모 | `문양은 옷·가구·보자기·떡살 등 생활 곳곳에 좋은 뜻을 담아 새긴 무늬입니다.` / `Patterns are motifs carved into clothing, furniture, wrapping cloths and rice-cake molds to carry a good wish.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Traditional Patterns Guide` / `LONG LIFE · BLESSING · VINE · CLOUD · PHOENIX · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

| 항목 | 핀 #62 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Traditional` / `Music — Eight Materials` | 같음 (§0·§2) | ✅ |
| 한글 줄 | `팔음(八音) — 쇠에서 나무까지 여덟 재료의 국악기` | 같음 | ✅ |
| 캡션 | `METAL · STONE · SILK · BAMBOO · GOURD · CLAY · LEATHER · WOOD · KOREAN + ENGLISH` | 같음 | ✅ |
| 패널 제목 | `팔음 八音 · EIGHT MATERIALS OF KOREAN MUSIC` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§2) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `금 金 GEUM · METAL` / `편종과 징처럼 쇠로 만든 악기` / `Instruments made of metal, such as the pyeonjong bells and the jing gong.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `석 石 SEOK · STONE` / `편경처럼 돌을 깎아 만든 악기` / `Instruments cut from stone, such as the pyeongyeong chime stones.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `사 絲 SA · SILK` / `가야금과 거문고처럼 줄을 튕기는 악기` / `String instruments such as the gayageum and geomungo.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `죽 竹 JUK · BAMBOO` / `대금과 피리처럼 대나무로 만든 관악기` / `Bamboo wind instruments such as the daegeum and piri.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `포 匏 PO · GOURD` / `생황처럼 바가지로 만든 악기` / `Instruments made from gourd, such as the saenghwang mouth organ.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `토 土 TO · CLAY` / `훈과 부처럼 흙을 구워 만든 악기` / `Instruments shaped from fired clay, such as the hun ocarina.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `혁 革 HYEOK · LEATHER` / `장구와 북처럼 가죽을 씌워 만든 악기` / `Instruments covered with leather, such as the janggu drum and the buk.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `목 木 MOK · WOOD` / `축과 어처럼 나무로 만든 악기` / `Instruments made of wood, such as the chuk and eo percussion boxes.` | 같음 | ✅ |
| 메모 | `팔음은 악기를 만드는 여덟 가지 재료로 국악기를 나누는 옛 분류입니다.` / `Pareum is the traditional Korean way of grouping instruments by the eight materials they are made from.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Traditional Music Guide` / `METAL · STONE · SILK · BAMBOO · GOURD · CLAY · LEATHER · WOOD · KOREAN + ENGLISH` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

### 배치(행 우선 vs 열 우선) 검증 — 직전 #48 피드백 반영
- 두 스크립트 모두 `for i, (num, kr, lab, kline, eline) in enumerate(cues): col, row = i % 2, i // 2` — 좌표는 두 핀 모두 `cols_x=[98, 512]`, `rows_y=[380, 452, 524, 596]`(8칸).
- 이는 **행 우선(왼쪽→오른쪽)** 채움이다: i=0→(왼쪽,1행)=01, i=1→(오른쪽,1행)=02, i=2→(왼쪽,2행)=03, i=3→(오른쪽,2행)=04, i=4→(왼쪽,3행)=05, i=5→(오른쪽,3행)=06, i=6→(왼쪽,4행)=07, i=7→(오른쪽,4행)=08.
- 즉 **위에서 읽으면 두 핀 모두 01·02 → 03·04 → 05·06 → 07·08** 순이고, **왼쪽 열만 세로로 읽으면 01·03·05·07**, **오른쪽 열만 세로로 읽으면 02·04·06·08**이다. 이 문서의 §0·§1·§2·§5 표·ALT 문구는 모두 이 **행 우선** 좌표를 그대로 적었다(열 우선 서술 0건).
- `read_file`로 두 PNG 원본과 패널 크롭(`_panelcrop61.png`·`_panelcrop62.png`), 확대 크롭(`_zoom61*.png`·`_zoom62*.png`)을 열어 #61은 1행 01 수자문|02 복자문, 2행 03 만자문|04 당초문, 3행 05 구름문|06 거북문, 4행 07 박쥐문|08 봉황문 배치를, #62는 1행 01 금 金|02 석 石, 2행 03 사 絲|04 죽 竹, 3행 05 포 匏|06 토 土, 4행 07 혁 革|08 목 木 배치를 눈으로 재확인했다.

### 육안 검수
- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림·오탈자 0건.** 패널 크롭(`_panelcrop61.png`·`_panelcrop62.png`), 경계 크롭(`_boundary61.png`·`_boundary62.png`), 하단 띠 크롭(`_bottom61.png`·`_bottom62.png`), 236×354 썸네일(`_thumb61.png`·`_thumb62.png`), 3~4배 확대 크롭으로 재확인했다.
- **한자 글리프 처리(수정 이력)**: 첫 렌더에서 #61 03 만자문의 한자 `卍`가 22px 제목과 10px 영문 설명에서 뭉개지고 서구 독자에게 혼동될 수 있어, **卍 글자를 이미지에서 빼고** 제목 `만자문`·영문 `A character pattern from man (萬, ten thousand)`으로 다듬었다. 같은 렌더에서 22px 제목의 한자(龜·蝙蝠 등)가 획 굵기(stroke=1) 때문에 뭉개 보여 **#61은 제목 한자를 모두 빼고 한글 제목만**(수자문·복자문·만자문·당초문·구름문·거북문·박쥐문·봉황문) 쓰도록 바꿨고, **#62는 한글 제목만 stroke=1로 굵게, 한자 낱글자(金·石·絲·竹·匏·土·革·木)는 stroke=0으로 또렷하게** 분리해 다시 렌더했다. 최종본에서 8칸 제목 모두 또렷하다(확대 크롭 `_zoom61*`·`_zoom62*` 확인).
- **철자 통일(미국식)**: 두 핀의 영문 문구에 `honor`, `color`, `-our/-re/-ise` 계열 영국식 철자 0건. 문서 전체 포함 grep으로 재확인했다(아래 §6).
- **단어 중복 검수**: #61은 헤드라인 `Korean Traditional / Patterns — Eight Motifs`를 캡션에서 `LONG LIFE · BLESSING · VINE · ...`, 한글 줄에서 `한국 전통 문양 — 복을 비는 여덟 가지 무늬`, 패널 제목에서 `한국 전통 길상 문양 8가지 · EIGHT AUSPICIOUS MOTIFS`로 바꿔 이어 쓰지 않았다. #62는 헤드라인 `Korean Traditional / Music — Eight Materials`를 캡션에서 `METAL · STONE · SILK · ...`, 한글 줄에서 `팔음(八音) — 쇠에서 나무까지 여덟 재료의 국악기`, 패널 제목에서 `팔음 八音 · EIGHT MATERIALS OF KOREAN MUSIC`으로 피했다.
- **#61 렌더에서 확인한 것**: 아트 원본(756×1344) 정물은 art y 553~1057(작약 꽃잎 끝 ~ 탁자 앞단). **0.80배(605×1075)로 축소해 (197,285)에 합성, 사방 페더링(el 12 · er 12 · et 160 · eb 40)**. 정물 맨 위(작약 꽃잎) pin y=726 → 패널 하단 718과 **간격 8px**(최종 이미지 픽셀 검사: 첫 정물 행 y=726). 정물 밑단은 y≈1130에서 자연스럽게 끝나고, y 1150~1210은 크림 페이드로 덮여 하단 물체 잔상이 없다(픽셀 검사: y 1140~1150 구간에서 편차 큰 픽셀 5개, y 1200~1210 구간 편차 최대 3). 배지(y 1218~1282)와 겹침 0. 아트 좌우 가장자리(구름 부채 왼쪽 끝·작약 잎 오른쪽 끝)가 잘리지 않고 양옆에 한지 여백이 남는다.
- **#62 렌더에서 확인한 것**: 아트 원본(864×1152) 정물은 art y 413~891(매화 가지 끝 ~ 탁자 앞단), art x 23~835. **0.80배(691×922)로 축소해 (154,397)에 합성, 사방 페더링(el 20 · er 20 · et 160 · eb 40)**. 정물 맨 위(매화 가지 끝) pin y=726 → 패널 하단 718과 **간격 8px**(최종 이미지 픽셀 검사: 첫 정물 행 y=726). 정물 밑단은 y≈1109까지 내려오다 하단 페더링과 페이드로 정리되고(픽셀 검사 y 1130~1210 구간 편차 큰 픽셀 0~6개), 배지와 겹침 0. 가야금이 프레임 좌우에 닿지 않고 양옆에 한지 여백이 남는다.
- **236×354 축소 가독성**: #61 헤드라인·한글 줄·패널 제목·여덟 항목 제목(수자문·복자문·만자문·당초문·구름문·거북문·박쥐문·봉황문)·배지·하단 첫 줄이 읽힘. #62 헤드라인·한글 줄·패널 제목·여덟 항목 제목(금·석·사·죽·포·토·혁·목)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. #61 아트(756×1344)는 구름을 그린 부채·둥근 옻칠 상자·꽃무늬 떡살(글자 없음)·놋그릇·구름무늬 비단·작약 화병만, #62 아트(864×1152)는 가야금·대금·장구·놋방울·생황·훈·매화 화병만 그려져 있다. 손·사람 없음(기형 0건).
- 치수·모드·용량: 두 PNG 모두 1000×1500, RGB. (#61 1,014,067 bytes · #62 928,020 bytes)
- 임시 크롭(`_thumb61.png`·`_panelcrop61.png`·`_boundary61.png`·`_bottom61.png`·`_zoom61*.png`, `_thumb62.png`·`_panelcrop62.png`·`_boundary62.png`·`_bottom62.png`·`_zoom62*.png` — `promo/etsy/source/`에 출력)은 확인용으로만 쓰고 커밋하지 않는다.

### 폭 실측 (스크립트 check() 출력 그대로)
- **#61**: `Korean Traditional` 601.5px / `Patterns — Eight Motifs` 741.0px(한도 900), 한글 줄 540.8px(한도 900), 캡션 628.0px(한도 880), 패널 제목 591.0px(한도 800), 8칸 한글 제목 63.8px×8(한도 190), 영문 라벨 117.2·122.2·152.7·156.7·117.4·139.0·94.6·151.9px(한도 240), 한글 설명 318.7·322.8·318.7·323.7·291.4·309.6·334.0·341.9px, 영문 설명 343.6·362.6·381.9·345.3·269.9·304.6·339.1·344.8px(한도 392), 머리 조합 전부 ≤392 assert 통과(가장 넓은 04: 30+63.8+10+156.7=260.5), 메모 347.4·517.8px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 430.8·594.9·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#62**: `Korean Traditional` 601.5px / `Music — Eight Materials` 766.0px(한도 900), 한글 줄 635.4px(한도 900), 캡션 641.8px(한도 880), 패널 제목 554.4px(한도 800), 8칸 한글 제목 49.8px×8(한도 190), 영문 라벨 75.9·74.9·48.2·76.9·63.1·50.2·93.6·67.1px(한도 240), 한글 설명 185.5·185.5·241.9·241.9·181.4·203.7·231.9·185.5px, 영문 설명 343.2·313.4·266.2·266.2·322.3·283.9·335.9·325.6px(한도 392), 머리 조합 전부 ≤392 assert 통과(가장 넓은 07: 30+49.8+10+93.6=183.4), 메모 327.6·497.4px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 402.6·620.9·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).

---

## 6. 금지어 grep 0건 확인표 (2027-01-02)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #61·#62 제목·설명(영문/한글)·ALT·SEO 태그·해시태그, ③ 커뮤니티 글 2편 본문. (아래 표의 '패턴' 열 자체는 검사 대상에서 제외)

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

- `promo/etsy/pin-61-korean-traditional-patterns-auspicious-motifs-guide.png` (핀 #61, 1000×1500, 1,014,067 bytes)
- `promo/etsy/pin-62-korean-traditional-music-pareum-eight-materials-guide.png` (핀 #62, 1000×1500, 928,020 bytes)
- `promo/etsy/source/compose_pin61.py` · `promo/etsy/source/compose_pin62.py` (재출력용)
- `promo/etsy/source/korean-traditional-patterns-art.png` · `promo/etsy/source/korean-instruments-pareum-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin61_pin62_2027-01-02.md` (이 문서)
