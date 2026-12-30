# Etsy `SeoulWeddingPaper` — Pinterest 핀 #53·#54 + 커뮤니티 홍보글 패키지 (2026-12-31)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-31 (세컨드 폰 08:32 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건** · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·free·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **폐백 언급 없음**(PAEBAEK · PYEBAEK 병기 규칙 해당 없음) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위, 최하단 URL 글자 끝 y=1376) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-53-korean-milestone-birthday-names-guide.png` | **핀 #53** — Korean Birthday Milestone Names (환갑에서 백수까지 — 한자로 읽는 여덟 이름) | 1000×1500 (2:3), RGB PNG, 1,083,851 bytes |
| `promo/etsy/pin-54-korean-wedding-matchmaking-matseon-guide.png` | **핀 #54** — Korean Wedding Matchmaking & Matseon (중매와 맞선 — 옛 혼담에서 오늘의 첫 만남까지) | 1000×1500 (2:3), RGB PNG, 1,035,561 bytes |
| `promo/etsy/source/korean-birthday-names-art.png` | 핀 #53 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/korean-matchmaking-art.png` | 핀 #54 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin53.py` | 핀 #53 조판 스크립트 (패널·나이 이름 8칸 원형 번호 배지 2열 4행) | Pillow |
| `promo/etsy/source/compose_pin54.py` | 핀 #54 조판 스크립트 (패널·중매·맞선 8칸 원형 번호 배지 2열 4행) | Pillow |
| `promo/etsy/etsy_promo_pin53_pin54_2026-12-31.md` | 이 문서 | — |

> git에는 **완성 핀 PNG 2장 + 이 문서 1개 = 신규 3개 파일만** 스테이징한다. 아트 원본·조판 스크립트·검수용 크롭(`_thumb53.png`·`_panelcrop53.png`·`_boundary53.png`·`_bottom53.png`, `_thumb54.png`·`_panelcrop54.png`·`_boundary54.png`·`_bottom54.png`)은 로컬(`promo/etsy/source/`)에만 두고 커밋하지 않는다.

### 만든 방식
- **핀 #53**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **작은 전통 생신상**(교자상)에 **백설기 떡 더미**(청자 접시), **약과와 강정이 담긴 나무 쟁반**, **사과·배가 담긴 흰 사기 그릇**, 흩어진 **대추와 밤**, **놋그릇**, **분홍 국화와 붉은 동백이 꽂힌 흰 도자기 화병**, **금 리본을 묶은 빈 크림 카드**가 밝은 나무 탁자 위에 놓인 모습. 세로 3:4 구도로 요청해 864×1152를 받았다(정물 띠 art y≈495~920). 아트를 1000×1333으로 확대해 **12px 위로 이동**(shift=−12, 상단 155px은 상단 빈 한지를 상하 반전해 이어 붙임)해 패널 아래 간격을 맞췄다(첫 정물 pin y=727, 패널 하단 718 → 간격 9px). 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~718)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **한국 나이 이름 8가지**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지 + 한글·한자 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).
- **핀 #54**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **둘을 위해 차린 밝은 나무 탁자**에 **김이 오르는 흰 찻잔 두 개**, **흰 도자기 작은 주전자**, **청홍실로 묶은 빈 크림 접지 쪽지**, **꼭지 매듭을 얹은 진홍 실크 보자기 소포**, **작은 놋잔 두 개**, **분홍 동백이 꽂힌 흰 도자기 화병**이 놓인 모습. 864×1152(정물 띠 art y≈447~903) 아트를 1000×1333으로 확대해 **44px 아래로 이동**(shift=44, 상단 211px은 상단 빈 한지 반전으로 채움)해 동백 가지 끝(pin y=726)과 패널 하단(718) 사이 간격 8px을 만들었다. 상단 크림 베일(300→450, alpha 214). 패널(y 334~718)에는 **중매와 맞선 8가지**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지 + 한글(한자) 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1140→1205).

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것 — 최종 확정본)

**핀 #53 — `pin-53-korean-milestone-birthday-names-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Birthday` / `Milestone Names`
- 한글 줄 `환갑에서 백수까지 — 한자로 읽는 여덟 이름`
- 캡션 `AGE NAMES · HANJA MEANINGS · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `한국 나이 이름 8가지 · FROM HWANGAP TO BAEKSU`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 환갑 還甲 HWANGAP · THE CYCLE RETURNS` — `육십갑자가 한 바퀴 돌아온 생일 — 만 60세` / `The 60-year zodiac cycle comes round to your birth year again.`
  - `02 진갑 進甲 JINGAP · THE YEAR AFTER` — `환갑 이듬해 맞는 생일` / `The birthday that follows hwangap, one year later.`
  - `03 고희 古稀 GOHUI · SEVENTY` — `두보의 시 '인생 칠십 고래희'에서 온 이름` / `From Du Fu's line: seventy years has been rare since old times.`
  - `04 희수 喜壽 HUISU · SEVENTY-SEVEN` — `기쁠 희(喜)의 흘림 글씨가 77처럼 보여` / `The cursive stroke of 喜 (joy) looks like 七十七.`
  - `05 산수 傘壽 SANSU · EIGHTY` — `우산 산(傘)의 약자가 여든처럼 보여` / `The short form of 傘 (umbrella) reads as 八十.`
  - `06 미수 米壽 MISU · EIGHTY-EIGHT` — `쌀 미(米)를 풀면 여든여덟(八十八)` / `Unfold the character 米 (rice) and you get 八十八.`
  - `07 졸수 卒壽 JOLSU · NINETY` — `마칠 졸(卒)의 약자가 아흔처럼 보여` / `The short form of 卒 (to finish) reads as 九十.`
  - `08 백수 白壽 BAEKSU · NINETY-NINE` — `백(百)에서 일(一)을 빼면 흰 백(白)` / `Take the top stroke from 百 (a hundred) and 白 is left.`
- 메모 두 줄
  - `나이는 세는나이 기준이며, 환갑은 만 60세 생일로 셈하기도 합니다. 회갑·화갑으로 적기도 하고 70세는 칠순, 80세는 팔순으로도 부릅니다.`
  - `Ages follow traditional counting age; many families keep 환갑 as the 60th birthday (만 60세). 회갑 or 화갑 are also written, and 70 and 80 are often called 칠순 and 팔순.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Milestone Birthday Names Guide` / `AGE NAMES · HANJA MEANINGS · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #54 — `pin-54-korean-wedding-matchmaking-matseon-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Matchmaking & Matseon`
- 한글 줄 `중매와 맞선 — 옛 혼담에서 오늘의 첫 만남까지`
- 캡션 `FROM MATCHMAKER TO FIRST MEETING · KOREAN + ENGLISH`
- 패널 제목 `중매와 맞선 8가지 · HOW COUPLES MET IN KOREA`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 중매 中媒 JUNGMAE · THE CUSTOM` — `중매인이 양가 사이에서 혼사를 잇습니다` / `A matchmaker carries the marriage talk between two families.`
  - `02 중신아비 THE GO-BETWEEN` — `나이 지긋한 이웃이 중신어미와 함께 중매를 섰습니다` / `An older neighbour — 중신아비 or 중신어미 — spoke for the family.`
  - `03 혼담 婚談 MARRIAGE TALK` — `양가가 살림과 사람됨을 은근히 알아봅니다` / `Both families quietly ask about home, health and character.`
  - `04 간선 看選 THE ELDERS' LOOK` — `집안 어른이 상대 사람됨을 살펴봅니다` / `The elders looked over the prospective partner and family.`
  - `05 궁합 宮合 READING THE CHARTS` — `두 사람의 생년월일시를 오행에 맞춰 봅니다` / `Birth dates and hours are read against the five elements.`
  - `06 맞선 MATSEON · FACE TO FACE` — `오늘날에는 두 사람이 직접 만나 이야기합니다` / `Today the two people meet face to face, often over coffee.`
  - `07 약혼식 約婚式 THE ENGAGEMENT` — `신식혼례에서는 양가 친척이 모여 약혼식을 했습니다` / `In modern-style weddings, both families met for an engagement.`
  - `08 커플매니저 TODAY'S COUNSELOR` — `결혼정보회사의 전문가가 중매를 맡기도 합니다` / `Today a matchmaking company's counselor often does this work.`
- 메모 두 줄
  - `지역과 시대에 따라 이름과 풍속이 달랐습니다 — 오늘날에는 연애로 만나는 경우가 더 많습니다.`
  - `Customs and words varied by region and era — today most Korean couples meet through dating, friends or work.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Matchmaking Guide` / `FROM MATCHMAKER TO FIRST MEETING · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#52와 겹치지 않게 한 것

2026-12-31 `promo/etsy/`의 기존 핀 #1~#52(파일명 47장 + 초기 `pinterest-*.png` 7장)와 메타 문서 22종의 헤드라인·패널 제목·설명을 전수 대조했다. #1~#52는 폐백(PAEBAEK · PYEBAEK), 환갑·칠순·팔순 잔치 상·감사장, 백일·돌잔치·돌잡이, 설날 세배, 3세대 번들, 상견례, 식순지·좌석·청첩장 문구·RSVP·봉투·메뉴·방명록·복식·용어·보자기·함·예단·혼주 인사말·사회자 멘트·화촉·반지·가족사진·당일 시간표·예식장 질문·시댁·처가 호칭·이름 표기·전통 혼례 상징·육례·화촉 점화·결혼반지·예식장 질문까지 다뤘고, **환갑·진갑·고희·희수·산수·미수·졸수·백수라는 '나이 이름(한자 뜻풀이)' 자체**와 **중매인이 혼사를 잇고 양가가 혼담·간선·궁합을 거쳐 맞선·약혼식으로 이어지던 '중매와 맞선'의 사람과 절차**를 다룬 핀은 0건이었다.

- **확정 #53 Korean Birthday Milestone Names (환갑에서 백수까지 — 한자로 읽는 여덟 이름)** — #18은 **환갑·칠순 감사장 카드**, #21은 **생신상 차림·가족 토스트**, #32는 **칠순·팔순 70·80 잔치 세트(상품)** 로 모두 *잔치·카드·상차림*이 주제다. #53은 잔치 준비물이 아니라 **60·61·70·77·80·88·90·99세를 부르는 여덟 이름과 한자 파자의 유래**를 읽는 어휘·문화 가이드다. #36 용어 8개는 **결혼식 한영 용어**이고, #50은 **전통 혼례상의 물건 8가지 뜻**이라 나이 이름과 겹치는 낱말이 0이다. #24 양가 부모님 감사장, #15·#19·#13 설날 시리즈와도 대상이 다르다.
- **확정 #54 Korean Wedding Matchmaking & Matseon (중매와 맞선 — 옛 혼담에서 오늘의 첫 만남까지)** — #52 육례는 **혼인이 정해진 뒤의 공식 여섯 절차**(납채·문명·납길·납폐·청기·친영, 모두 한자어 의례명)이고, #54는 **그 전에 누가, 어떻게 두 사람을 이었는가**다: 중매인(중매쟁이·중신아비·중신어미), 양가가 서로를 살피던 **혼담**, 집안 어른이 상대를 보던 **간선**, 사주를 오행에 맞춰 보던 **궁합**, 1990년대부터 당사자끼리 만나는 **맞선**, 신식혼례의 **약혼식**, 오늘날의 **커플매니저** — #52의 여섯 절차명과 겹치는 제목이 0이다. #34 상견례는 **결혼을 정한 뒤 양가 부모가 처음 만나는 자리**고, #48 시댁·처가 호칭은 **결혼 후 호칭**, #41 함·예단은 **예물 품목**, #37 전통 혼례 네 가지 예는 **당일 의례**라 모두 다르다. #36 용어 8개에는 `혼담·중매·맞선·궁합` 계열 낱말이 없다.
- 검토 후 제외한 후보: ① 결혼식 하객 예절·드레스코드 — #40 복식·#35·#38 인접, 이전 회차 제외 전례 유지. ② 하객 축하금 봉투 — `축의` 금지어·금액 화제로 제외(#43·#44·#51 회차 전례). ③ 결혼식 예산·스드메 체크리스트 — 숫자 금지·영어권 접근성 낮음(#47·#49 회차 전례). ④ 결혼식 입장곡·플레이리스트·화환 — 종이 상품 연결 약함. ⑤ 혼인신고·비자 안내 — 법·제도 개정 위험과 상품 연결 약함. ⑥ 택일(날 고르기) 단독 핀 — #52 청기 항목과 겹침. ⑦ 신혼 첫 명절·집들이 — 계절·상품 연결 약함(#51·#52 회차 제외 전례). ⑧ 백일·돌 떡 종류 — #17·#20에 백설기·송편이 이미 들어감(#51·#52 회차 제외 전례). ⑨ 한지 종이 안내 — 문화 교육은 되나 실용 수요 약함(#51·#52 회차 제외 전례). ⑩ 혼수(가전·가구) 체크리스트 — 금액·품목 숫자 화제와 #41 예단·함과 인접. ⑪ 신부 장신구(족두리·비녀·노리개·은장도) — 예쁘지만 #40 복식·한복 가이드와 인접해 보류. ⑫ 회혼례·촌수·추석 차례 — 이전 회차 제외·계절 보류 전례 유지. ⑬ 커플 100일·1000일 기념일 — 결혼 전 연애 문화로, 샵 상품(의례 종이)과의 연결이 약해 보류.

| 기존 핀 | 기존 | #53·#54가 다르게 간 지점 |
|---|---|---|
| #18 환갑·칠순 감사장 / #21 생신상·토스트 / #32 칠순·팔순 세트 | 잔치 **카드·상차림·상품 구성** | **#53**은 잔치가 아니라 **나이를 부르는 여덟 이름과 한자 뜻(파자·고사 유래)**. **#54**는 결혼문화 |
| #36 전통 혼례 용어 미니 가이드 | 결혼식 한영 **용어 8개** | **#53**은 혼례가 아닌 **생신 나이 이름**. **#54**는 용어가 아니라 **사람(중매인·중신아비·커플매니저)과 만남의 절차**(혼담·간선·궁합·맞선·약혼식) |
| #50 전통 혼례 상징 8가지 | 혼례상 **물건**의 뜻 | **#53**은 사물이 아닌 **숫자(나이)의 이름**. **#54**는 물건이 아닌 **사람과 절차** |
| #52 전통 혼례 육례 六禮 | 혼인이 정해진 뒤 **공식 여섯 의례**(납채·문명·납길·납폐·청기·친영) | **#54**는 그 전의 **중매·혼담·간선·궁합·맞선·약혼식·커플매니저** — 겹치는 제목 0 |
| #34 상견례 / #48 시댁·처가 호칭 / #41 함·예단 / #37 네 가지 예 | 예식·호칭·예물·당일 의례 | **#54**는 **결혼 전 상대를 만나는 과정**. **#53**은 결혼과 무관 |
| (기존 없음) 나이 이름 / 중매·맞선 | — | **새 테마 2종**: `hwangap`·`birthday names`·`milestone birthday`와 `matchmaking`·`matseon`·`jungmae`가 처음으로 헤드라인에 등장 |

---

## 1. 핀 #53 — Korean Birthday Milestone Names (환갑에서 백수까지 — 나이 이름 한영 가이드)

**이미지**: `promo/etsy/pin-53-korean-milestone-birthday-names-guide.png`

**제목 (79자 / 100자 이내)**
```
Korean Milestone Birthday Names Guide, Bilingual Korean English Age Names Chart
```

**설명 — 영문 (431자 / 500자 이내)**
```
Do you know what to call a Korean parent's 70th or 80th birthday? This bilingual guide explains eight traditional age names: 환갑 (the 60-year zodiac cycle returns), 진갑, 고희 (seventy), 희수 (seventy-seven), 산수 (eighty), 미수 (eighty-eight), 졸수 (ninety) and 백수 (ninety-nine) — with the hanja puzzle behind each one. Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글**
```
한국 어른의 70세·80세 생신을 어떤 이름으로 부를지 정리한 한영 안내입니다. 환갑(육십갑자가 돌아온 60세 생일), 진갑, 고희(일흔), 희수(일흔일곱), 산수(여든), 미수(여든여덟), 졸수(아흔), 백수(아흔아홉)까지 8가지 나이 이름과 한자에 담긴 뜻을 풀었습니다. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Family Celebrations` (이름의 보드를 만들었다면 그쪽 — 백일~환갑 가족 의례 전용. 없으면 기존 `Korean First Birthday & Doljanchi`)
- 2순위: `Korean 60th & 70th Birthday` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Wedding Ideas` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-07-27 (화)** — #52(7/22 목)와 5일 간격. 여름 생신·가을 가족 모임(추석) 시즌 앞. 가을 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean birthday` | 15 | 8 | `korean culture` | 14 |
| 2 | `birthday names` | 14 | 9 | `korean english` | 14 |
| 3 | `korean names` | 12 | 10 | `bilingual card` | 14 |
| 4 | `milestone birthday` | 18 | 11 | `korean american` | 15 |
| 5 | `hwangap` | 7 | 12 | `korean printable` | 16 |
| 6 | `korean 70th` | 11 | 13 | `no canva` | 8 |
| 7 | `korean 80th` | 11 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 138자)**
```
#koreanbirthday #birthdaynames #hwangap #korean70th #korean80th #koreanculture #koreanenglish #koreanamerican #나이이름 #환갑 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(431자)에 해시태그(138자)를 그대로 붙이면 569자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(363자) 아래 짧은 해시태그 세트(58자)를 붙이면 421자로 500자 안에 든다 — `#koreanbirthday #birthdaynames #hwangap #koreanculture #환갑`

**대체텍스트 (ALT)**
```
Korean birthday milestone names guide pin: watercolor still life on warm hanji — a small low traditional Korean birthday table with a tall stack of white rice cakes (baekseolgi) on a celadon plate, a wooden tray of golden yakgwa honey cookies and puffed rice sweets, a white porcelain bowl of apples and pears, scattered chestnuts and jujubes, a small brass bowl, a white porcelain vase of pale pink chrysanthemums with a red camellia branch, and a folded blank cream card tied with a thin gold ribbon on a light wooden table — under a cream guide panel titled 한국 나이 이름 8가지 · FROM HWANGAP TO BAEKSU with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 환갑 還甲 HWANGAP · THE CYCLE RETURNS — 육십갑자가 한 바퀴 돌아온 생일 — 만 60세 / The 60-year zodiac cycle comes round to your birth year again.; 02 진갑 進甲 JINGAP · THE YEAR AFTER — 환갑 이듬해 맞는 생일 / The birthday that follows hwangap, one year later.; 03 고희 古稀 GOHUI · SEVENTY — 두보의 시 '인생 칠십 고래희'에서 온 이름 / From Du Fu's line: seventy years has been rare since old times.; 04 희수 喜壽 HUISU · SEVENTY-SEVEN — 기쁠 희(喜)의 흘림 글씨가 77처럼 보여 / The cursive stroke of 喜 (joy) looks like 七十七.; 05 산수 傘壽 SANSU · EIGHTY — 우산 산(傘)의 약자가 여든처럼 보여 / The short form of 傘 (umbrella) reads as 八十.; 06 미수 米壽 MISU · EIGHTY-EIGHT — 쌀 미(米)를 풀면 여든여덟(八十八) / Unfold the character 米 (rice) and you get 八十八.; 07 졸수 卒壽 JOLSU · NINETY — 마칠 졸(卒)의 약자가 아흔처럼 보여 / The short form of 卒 (to finish) reads as 九十.; 08 백수 白壽 BAEKSU · NINETY-NINE — 백(百)에서 일(一)을 빼면 흰 백(白) / Take the top stroke from 百 (a hundred) and 白 is left. — a note 나이는 세는나이 기준이며, 환갑은 만 60세 생일로 셈하기도 합니다. 회갑·화갑으로 적기도 하고 70세는 칠순, 80세는 팔순으로도 부릅니다. / Ages follow traditional counting age; many families keep 환갑 as the 60th birthday (만 60세). 회갑 or 화갑 are also written, and 70 and 80 are often called 칠순 and 팔순., headline Korean Birthday Milestone Names, 환갑에서 백수까지 — 한자로 읽는 여덟 이름, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- 초대장·감사장에 어른의 생신을 적을 때 막히는 지점("70세·80세 생신을 고희라고 써야 하나, 칠순이라고 써야 하나?")을 **여덟 이름의 뜻과 유래**로 풀어 주는 어휘 카드.
- #50(혼례 상징 8가지)·#36(혼례 용어)처럼 "물건·단어 → 뜻"을 번호로 훑는辞典 형식을 이어, **환갑 → 진갑 → 고희 → 희수 → 산수 → 미수 → 졸수 → 백수**를 나이 순으로 읽히게 했다.
- 상단 정물의 **백설기·약과·과일·대추·밤·국화·동백·빈 카드**가 생신상을 차린 모습을 그대로 보여 주어 "생신 카드·감사장"과 시각적으로 바로 연결된다.
- 8칸은 **행 우선(왼쪽→오른쪽) 번호순**으로 채워 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 부모님·조부모님 생신 카드와 감사장을 한영으로 만드는 한인 2세·국제가정·행사 플래너에게 통하는 문화 카드. **7/27(화)** 발행을 권한다(#52 7/22와 5일 간격). 추석 전 가족 모임 시즌에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(나이 이름 안내 1종·한글/영문 병기·8이름·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(나이 이름 재확인)**: ① **환갑(還甲)·회갑(回甲)·화갑(華甲)** — 태어난 해의 간지(육십갑자)가 60년 만에 한 바퀴 돌아오는 해. 만 60세 생일이 곧 세는나이 61세 생신(위키백과 `나이`, 살림마당 2026-12-13, 더팩트 2017-02-24). 핀은 01을 `육십갑자가 한 바퀴 돌아온 생일 — 만 60세`로 적고, 메모에 "세는나이 기준이며 환갑은 만 60세 생일로 셈하기도 합니다"를 달았다. ② **진갑(進甲)** — 환갑 이듬해(세는나이 62세). ③ **고희(古稀)·칠순(七旬)** — 70세. 두보 「곡강」의 `인생칠십고래희(人生七十古來稀)`에서 온 말(살림마당, 더경남뉴스 2022-04-27, 위키백과). ④ **희수(喜壽)** — 77세. `喜`의 초서체가 七十七처럼 보인다는 파자 풀이(위키백과, 더팩트, newsform 2024-09-23). ⑤ **산수(傘壽)** — 80세. `傘`의 약자가 八十처럼 보임. ⑥ **미수(米壽)** — 88세. `米`를 풀면 八十八. 66세를 `美壽`라 적기도 하나 핀에는 넣지 않았다. ⑦ **졸수(卒壽)** — 90세. `卒`의 약자 `卆`이 九十처럼 보임. ⑧ **백수(白壽)** — 99세. `百`에서 `一`을 빼면 `白`. 100세는 `상수(上壽)`라 적기도 하나 핀은 99세 백수에서 끝냈다. ⑨ 핀 메모의 `70세는 칠순, 80세는 팔순으로도 부릅니다`는 널리 쓰는 이름을 함께 안내한 것이다. 지역·집안에 따라 다르게 부를 수 있다는 점은 문구를 과하게 단정하지 않는 선에서 메모에 담았다.
- 폐백(PAEBAEK · PYEBAEK)·`축의`·`축의금`·`dol`·가격·할인 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #54 — Korean Wedding Matchmaking & Matseon (중매와 맞선 — 옛 혼담에서 오늘의 첫 만남까지)

**이미지**: `promo/etsy/pin-54-korean-wedding-matchmaking-matseon-guide.png`

**제목 (80자 / 100자 이내)**
```
Korean Wedding Matchmaking Guide, Bilingual Korean English Jungmae Matseon Chart
```

**설명 — 영문 (490자 / 500자 이내)**
```
How did Korean couples meet before dating apps? This bilingual guide explains eight words from the matchmaking tradition: 중매 (a matchmaker carries the marriage talk), 중신아비·중신어미 (the older go-between), 혼담 (the families quietly ask about each other), 간선 (the elders' look), 궁합 (reading the birth charts), 맞선 (the first meeting), 약혼식 (the engagement) and today's 커플매니저. Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글**
```
한국에서 결혼 상대를 어떻게 만났는지 정리한 한영 안내입니다. 중매인을 통한 중매, 나이 지긋한 중신아비·중신어미, 양가가 서로를 알아보던 혼담, 집안 어른이 살피던 간선, 생년월일시로 보던 궁합, 두 사람이 직접 만나는 맞선, 신식혼례의 약혼식, 오늘날의 커플매니저까지 8가지. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #52가 7/22에 간 보드. 8/1 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-08-01 (일)** — #53(7/27 화)과 5일 간격. 가을 웨딩 시즌 준비·문화 콘텐츠 수요. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding` | 14 | 8 | `bilingual wedding` | 17 |
| 2 | `matchmaking` | 11 | 9 | `korean american` | 15 |
| 3 | `matseon` | 7 | 10 | `wedding guide` | 13 |
| 4 | `jungmae` | 7 | 11 | `korean heritage` | 15 |
| 5 | `korean traditions` | 17 | 12 | `wedding printable` | 17 |
| 6 | `korean culture` | 14 | 13 | `no canva` | 8 |
| 7 | `korean english` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 139자)**
```
#koreanwedding #matchmaking #matseon #jungmae #koreantraditions #koreanenglish #bilingualwedding #koreanamerican #중매 #맞선 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(490자)에 해시태그(139자)를 그대로 붙이면 629자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(422자) 아래 짧은 해시태그 세트(55자)를 붙이면 477자로 500자 안에 든다 — `#koreanwedding #matchmaking #matseon #koreanenglish #중매`

**대체텍스트 (ALT)**
```
Korean wedding matchmaking and matseon guide pin: watercolor still life on warm hanji — a light wooden table set for two with two white porcelain tea cups on saucers with faint steam, a small white porcelain teapot, a folded blank cream paper slip tied with red and blue silk cord, a small crimson silk-wrapped parcel with a knotted top, a pair of small brass cups, and a white porcelain vase with pale pink camellia flowers and buds — under a cream guide panel titled 중매와 맞선 8가지 · HOW COUPLES MET IN KOREA with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 중매 中媒 JUNGMAE · THE CUSTOM — 중매인이 양가 사이에서 혼사를 잇습니다 / A matchmaker carries the marriage talk between two families.; 02 중신아비 THE GO-BETWEEN — 나이 지긋한 이웃이 중신어미와 함께 중매를 섰습니다 / An older neighbour — 중신아비 or 중신어미 — spoke for the family.; 03 혼담 婚談 MARRIAGE TALK — 양가가 살림과 사람됨을 은근히 알아봅니다 / Both families quietly ask about home, health and character.; 04 간선 看選 THE ELDERS' LOOK — 집안 어른이 상대 사람됨을 살펴봅니다 / The elders looked over the prospective partner and family.; 05 궁합 宮合 READING THE CHARTS — 두 사람의 생년월일시를 오행에 맞춰 봅니다 / Birth dates and hours are read against the five elements.; 06 맞선 MATSEON · FACE TO FACE — 오늘날에는 두 사람이 직접 만나 이야기합니다 / Today the two people meet face to face, often over coffee.; 07 약혼식 約婚式 THE ENGAGEMENT — 신식혼례에서는 양가 친척이 모여 약혼식을 했습니다 / In modern-style weddings, both families met for an engagement.; 08 커플매니저 TODAY'S COUNSELOR — 결혼정보회사의 전문가가 중매를 맡기도 합니다 / Today a matchmaking company's counselor often does this work. — a note 지역과 시대에 따라 이름과 풍속이 달랐습니다 — 오늘날에는 연애로 만나는 경우가 더 많습니다. / Customs and words varied by region and era — today most Korean couples meet through dating, friends or work., headline Korean Wedding Matchmaking & Matseon, 중매와 맞선 — 옛 혼담에서 오늘의 첫 만남까지, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- #52(육례)를 읽고 "그럼 그 전에 두 사람은 어떻게 만났나?"를 묻는 독자를 위해 **중매인·양가 어른·당사자**가 만나는 과정을 **여덟 단어**로 잡은 문화 가이드.
- 옛 순서대로 **중매 → 중신아비 → 혼담 → 간선 → 궁합 → 맞선 → 약혼식 → 커플매니저**를 한 줄씩 읽히게 해, "중매가 결혼정보회사로 이어졌다"는 흐름이 끝에서 자연스럽게 닫히게 했다.
- 상단 정물의 **찻잔 둘·주전자·청홍실로 묶은 빈 쪽지·진홍 보자기 소포·동백**이 "두 사람이 마주 앉는 자리"와 "종이로 오가던 혼담"을 시각적으로 보여준다.
- 8칸은 **행 우선(왼쪽→오른쪽) 번호순**으로 채워 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- "한국 전통 결혼"을 검색하는 국제커플·한인 2세·교사·웨딩 플래너에게 통하는 문화 카드. **8/1(일)** 발행을 권한다(#53 7/27과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(중매·맞선 안내 1종·한글/영문 병기·8단어·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(중매·맞선 재확인)**: ① **중매·중매인** — 혼인 당사자 집 대신 중매인을 통해 혼담이 오갔고, 나이 지긋하고 양가 집안을 잘 아는 이가 맡았다. 지역에 따라 중매쟁이·중신아비·매파 등으로 불렸고 여성은 중신어미·매파라 했다(한국민속대백과 `맞선`·`중매혼`·`혼담`). ② **중신아비·중신어미** — 혼담을 오가게 한 남·여 중매인을 가리키는 말(한국민속대백과 `혼담`). 핀 02는 제목을 `중신아비`로, 설명에서 `중신어미`를 함께 언급했다. ③ **혼담(婚談)** — 상대 집안의 살림·건강·사람됨·가업 등을 은근히 알아보는 이야기(한국민속대백과 `혼담`). ④ **간선(看選)** — 부모·친척 등 집안 어른이 신랑·신부의 사람됨과 집안을 살펴보던 일(한국민족문화대백과 `선`·`의혼`). ⑤ **궁합(宮合)** — 당사자의 사주(생년월일시)를 오행에 맞추어 보던 일(한국민족문화대백과 `의혼`). ⑥ **맞선** — 혼인을 전제로 남녀가 직접 만나 가정환경·가치관·용모·태도 등을 알아보는 과정. 1980년대까지는 집안 어른이 주선하고 부모가 동석하기도 했으나 **1990년대부터는 당사자들만 만나는 것**으로 바뀌었고, 호텔 커피숍·레스토랑에서 만나는 경우가 많았다(한국민속대백과 `맞선`). 핀 06의 `often over coffee`는 이 대목을 담은 것이다. ⑦ **약혼식** — 신식혼례에서 양가 가까운 친척이 모여 약혼식을 거행하고 신랑 혼주가 신부 혼주에게 사주를 전하며 예물을 교환했다(한국민족문화대백과 `혼례`). ⑧ **커플매니저** — 오늘날 결혼상담사·커플매니저로 불리고, 2000년대 이후 결혼정보회사의 커플매니저가 중매를 맡기도 한다(한국민속대백과 `맞선`·`중매혼`). ⑨ 옛 절차(납채·문명·납길·납폐·청기·친영)는 #52가 다루므로 이 핀에는 싣지 않았다. ⑩ 지역·시대에 따라 이름과 풍속이 다르고, 오늘날에는 연애로 만나는 경우가 더 많다는 점을 메모로 달았다.
- 폐백(PAEBAEK · PYEBAEK)·`축의`·`축의금`·`dol`·가격·할인 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#54)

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
| **7/27(화)** | **#53 나이 이름 8가지 (Birthday Milestone Names)** | 샵 홈 | #52와 5일 간격. 여름 생신·추석 가족 모임 시즌 |
| **8/1(일)** | **#54 중매와 맞선 (Matchmaking & Matseon)** | 샵 홈 | #53과 5일 간격. 가을 웨딩 준비·한국 결혼 문화 콘텐츠 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38·#39·#40·#41·#42·#43·#44·#45·#46·#47·#48·#49·#50·#51·#52·#54은 가을 웨딩 시즌(9~10월)에, #32·#53은 가을(9~10월) 추석·가족 모임 시즌에 재저장 1회. #48·#50은 추석·설 전 가족 모임 시즌에 한 번 더.

---

## 4. 커뮤니티 홍보글 초안 2종 (Facebook 1 · Reddit 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Facebook 국제커플·한인 가족 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-53-korean-milestone-birthday-names-guide.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 7/27 #53 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Does anyone else get tripped up by the Korean names for milestone birthdays?

We always said 환갑 for a parent's 60th, but when invitations came for a 70th and an 80th I realized there were more names than I knew. The traditional ones I've since read up on: 환갑 (the sixty-year zodiac cycle comes round to the year you were born), 진갑 (the year after), 고희 or 칠순 (70, from Du Fu's line that seventy years has been rare since old times), 희수 (77), 산수 (80), 미수 (88), 졸수 (90) and 백수 (99). Most of the names past 70 come from a little word puzzle on the Chinese character for that number — 喜 for 77, 傘 for 80, 米 for 88, 卒 for 90, and 百 minus its top stroke for 99.

Which name does your family use for a 70th or 80th — 칠순 and 팔순, or 고희 and 산수? And has anyone seen a card that gets the name right?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English family cards for a living — guides like this are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실례·사례를 만들지 않았고, 나이 이름과 유래는 위키백과 `나이`·국내 언론·문화 안내에서 공통으로 확인되는 내용만 썼다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 표현 없음. 구체 금액·할인율은 본문에 넣지 않았다.
- Reddit 글과 3~5일 간격으로 올린다.

### 글 2 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican` · `r/korea` · `r/Korean-American`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 8/1 #54 발행과 같은 주.

**제목**
```
For those who know Korean wedding customs: how did 중매 and 맞선 work in your family?
```
**본문**
```
I've been reading about how Korean couples met before dating apps and wanted to check my understanding with people who know the customs.

From what I've read, a matchmaker (중매인 — also called 중신아비 or 중신어미 depending on who it was) carried word between two families. The families exchanged 혼담, quietly asking about each other's home, health and character, and the elders might have a look at the prospective partner themselves (간선). 궁합 was read from the couple's birth dates and hours. Then there is 맞선 — the face-to-face meeting — which I read used to happen with parents present but mostly became a meeting between the two people from the 1990s, often over coffee. And in modern-style weddings the families held a 약혼식, an engagement where the groom's side passed the 사주 and gifts to the bride's family. Today there are also matchmaking companies with 커플매니저.

I'm curious how much of this is still around: did your parents or grandparents meet through 중매 or 맞선, and what did the first meeting actually look like?
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 벤더 자기홍보 규칙이 따로 있으니 **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고**, 메인에는 질문 중심으로 올린다. `r/AsianAmerican`에 올릴 경우 제목을 `How did 중매 and 맞선 work in your family?`로 바꿔 같은 본문을 쓴다. `r/korea`에 올릴 경우 제목을 `How did 중매 and 맞선 work in your family — and does any of it still happen?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — bilingual culture guides like this are some of mine, at SeoulWeddingPaper.)`
- 자기 가족 경험을 지어내지 않았다 — "I've been reading", "I'm curious" 같은 일반적 서술만 사용하고, 실제 손님·가족 사례를 만들지 않았다.

---

## 5. 검수 기록 (2026-12-31)

### 이미지 문구 최종 확정 — 문서 ↔ 이미지 100% 일치 검수표

| 항목 | 핀 #53 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Birthday` / `Milestone Names` | 같음 (§0·§1) | ✅ |
| 한글 줄 | `환갑에서 백수까지 — 한자로 읽는 여덟 이름` | 같음 | ✅ |
| 캡션 | `AGE NAMES · HANJA MEANINGS · KOREAN + ENGLISH · PRINTABLE` | 같음 | ✅ |
| 패널 제목 | `한국 나이 이름 8가지 · FROM HWANGAP TO BAEKSU` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§1) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `환갑 還甲 HWANGAP · THE CYCLE RETURNS` / `육십갑자가 한 바퀴 돌아온 생일 — 만 60세` / `The 60-year zodiac cycle comes round to your birth year again.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `진갑 進甲 JINGAP · THE YEAR AFTER` / `환갑 이듬해 맞는 생일` / `The birthday that follows hwangap, one year later.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `고희 古稀 GOHUI · SEVENTY` / `두보의 시 '인생 칠십 고래희'에서 온 이름` / `From Du Fu's line: seventy years has been rare since old times.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `희수 喜壽 HUISU · SEVENTY-SEVEN` / `기쁠 희(喜)의 흘림 글씨가 77처럼 보여` / `The cursive stroke of 喜 (joy) looks like 七十七.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `산수 傘壽 SANSU · EIGHTY` / `우산 산(傘)의 약자가 여든처럼 보여` / `The short form of 傘 (umbrella) reads as 八十.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `미수 米壽 MISU · EIGHTY-EIGHT` / `쌀 미(米)를 풀면 여든여덟(八十八)` / `Unfold the character 米 (rice) and you get 八十八.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `졸수 卒壽 JOLSU · NINETY` / `마칠 졸(卒)의 약자가 아흔처럼 보여` / `The short form of 卒 (to finish) reads as 九十.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `백수 白壽 BAEKSU · NINETY-NINE` / `백(百)에서 일(一)을 빼면 흰 백(白)` / `Take the top stroke from 百 (a hundred) and 白 is left.` | 같음 | ✅ |
| 메모 | `나이는 세는나이 기준이며, 환갑은 만 60세 생일로 셈하기도 합니다. 회갑·화갑으로 적기도 하고 70세는 칠순, 80세는 팔순으로도 부릅니다.` / `Ages follow traditional counting age; many families keep 환갑 as the 60th birthday (만 60세). 회갑 or 화갑 are also written, and 70 and 80 are often called 칠순 and 팔순.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Milestone Birthday Names Guide` / `AGE NAMES · HANJA MEANINGS · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

| 항목 | 핀 #54 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Wedding` / `Matchmaking & Matseon` | 같음 (§0·§2) | ✅ |
| 한글 줄 | `중매와 맞선 — 옛 혼담에서 오늘의 첫 만남까지` | 같음 | ✅ |
| 캡션 | `FROM MATCHMAKER TO FIRST MEETING · KOREAN + ENGLISH` | 같음 | ✅ |
| 패널 제목 | `중매와 맞선 8가지 · HOW COUPLES MET IN KOREA` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§2) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `중매 中媒 JUNGMAE · THE CUSTOM` / `중매인이 양가 사이에서 혼사를 잇습니다` / `A matchmaker carries the marriage talk between two families.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `중신아비 THE GO-BETWEEN` / `나이 지긋한 이웃이 중신어미와 함께 중매를 섰습니다` / `An older neighbour — 중신아비 or 중신어미 — spoke for the family.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `혼담 婚談 MARRIAGE TALK` / `양가가 살림과 사람됨을 은근히 알아봅니다` / `Both families quietly ask about home, health and character.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `간선 看選 THE ELDERS' LOOK` / `집안 어른이 상대 사람됨을 살펴봅니다` / `The elders looked over the prospective partner and family.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `궁합 宮合 READING THE CHARTS` / `두 사람의 생년월일시를 오행에 맞춰 봅니다` / `Birth dates and hours are read against the five elements.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `맞선 MATSEON · FACE TO FACE` / `오늘날에는 두 사람이 직접 만나 이야기합니다` / `Today the two people meet face to face, often over coffee.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `약혼식 約婚式 THE ENGAGEMENT` / `신식혼례에서는 양가 친척이 모여 약혼식을 했습니다` / `In modern-style weddings, both families met for an engagement.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `커플매니저 TODAY'S COUNSELOR` / `결혼정보회사의 전문가가 중매를 맡기도 합니다` / `Today a matchmaking company's counselor often does this work.` | 같음 | ✅ |
| 메모 | `지역과 시대에 따라 이름과 풍속이 달랐습니다 — 오늘날에는 연애로 만나는 경우가 더 많습니다.` / `Customs and words varied by region and era — today most Korean couples meet through dating, friends or work.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Wedding Matchmaking Guide` / `FROM MATCHMAKER TO FIRST MEETING · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

### 배치(행 우선 vs 열 우선) 검증 — 직전 #48 피드백 반영
- 두 스크립트 모두 `for i, cue in enumerate(cues): col, row = i % 2, i // 2` — 좌표는 두 핀 모두 `cols_x=[98, 512]`, `rows_y=[380, 452, 524, 596]`(8칸).
- 이는 **행 우선(왼쪽→오른쪽)** 채움이다: i=0→(왼쪽,1행)=01, i=1→(오른쪽,1행)=02, i=2→(왼쪽,2행)=03, i=3→(오른쪽,2행)=04, i=4→(왼쪽,3행)=05, i=5→(오른쪽,3행)=06, i=6→(왼쪽,4행)=07, i=7→(오른쪽,4행)=08.
- 즉 **위에서 읽으면 두 핀 모두 01·02 → 03·04 → 05·06 → 07·08** 순이고, **왼쪽 열만 세로로 읽으면 01·03·05·07**, **오른쪽 열만 세로로 읽으면 02·04·06·08**이다. 이 문서의 §0·§1·§2·§5 표·ALT 문구는 모두 이 **행 우선** 좌표를 그대로 적었다(열 우선 서술 0건).
- `read_file`로 두 PNG 원본과 패널 크롭(`_panelcrop53.png`·`_panelcrop54.png`)을 열어 #53은 1행 왼쪽 01 환갑 / 1행 오른쪽 02 진갑, 2행 왼쪽 03 고희 / 2행 오른쪽 04 희수, 3행 왼쪽 05 산수 / 3행 오른쪽 06 미수, 4행 왼쪽 07 졸수 / 4행 오른쪽 08 백수 배치를, #54는 1행 01 중매|02 중신아비, 2행 03 혼담|04 간선, 3행 05 궁합|06 맞선, 4행 07 약혼식|08 커플매니저 배치를 눈으로 재확인했다.

### 육안 검수
- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·한자·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림·오탈자 0건.** 패널 크롭(`_panelcrop53.png`·`_panelcrop54.png`), 경계 크롭(`_boundary53.png`·`_boundary54.png`), 하단 띠 크롭(`_bottom53.png`·`_bottom54.png`), 236×354 썸네일(`_thumb53.png`·`_thumb54.png`)로 재확인했다.
- **단어 중복 검수**: 헤드라인·한글 줄·캡션·패널 제목·메모·하단에서 같은 단어를 이어 쓰지 않았다. #53은 헤드라인 `Birthday / Milestone Names`를 캡션에서 `AGE NAMES · HANJA MEANINGS`로, 한글 줄에서 `여덟 이름`으로, 패널 제목에서 `한국 나이 이름 8가지 · FROM HWANGAP TO BAEKSU`로 바꿔 피했다. #54는 헤드라인 `Matchmaking & Matseon`을 캡션에서 `FROM MATCHMAKER TO FIRST MEETING`, 패널 제목에서 `HOW COUPLES MET IN KOREA`로 바꿔 피했고, 01 라벨 `THE CUSTOM`으로 02 `THE GO-BETWEEN`·08 `TODAY'S COUNSELOR`와 겹치지 않게 했다. 03 라벨 `MARRIAGE TALK`은 01 영문 설명의 `marriage talk`와 낱말이 겹치지만 서로 다른 항목(제목 라벨 ↔ 설명문)이라 의미 혼동은 없다.
- **#53 렌더에서 고친 것**: ① 01 한글 설명을 `만 60세 — …`에서 `육십갑자가 한 바퀴 돌아온 생일 — 만 60세`로 다듬어 숫자를 뒤로 보냈다. ② 메모 문구를 "만 나이 기준"으로 적었다가, 나이 이름 대부분이 세는나이 기준이라는 자료(위키백과 `나이` 표: 61세 환갑·62세 진갑·70세 고희)에 맞춰 **"나이는 세는나이 기준이며, 환갑은 만 60세 생일로 셈하기도 합니다"**로 바로잡고 재렌더했다. ③ 한글 줄 `나이 이름과 한자 뜻풀이`가 패널 제목 `한국 나이 이름 8가지`와 낱말이 겹쳐 `한자로 읽는 여덟 이름`으로 바꿨다.
- **#54 렌더에서 고친 것**: ① 05 영문 설명이 392px 한도에 바짝 닿아 `Birth dates and hours are read against the five elements.`로 축약(274.6px). 02 한글 설명을 `나이 지긋한 이웃이 중신어미와 함께 중매를 섰습니다`로 다듬어 한 행에 들어가게 했다(334.7px). ② 08 라벨을 `TODAY'S MATCHMAKER`로 두면 01 헤드라인·설명의 matchmaker와 겹쳐 `TODAY'S COUNSELOR`로 바꿨다.
- **#53**: `Korean Birthday` 521.0px / `Milestone Names` 544.0px(한도 900), 한글 줄 552.6px(한도 900), 캡션 462.2px(한도 880), 패널 제목 552.8px(한도 800), 8칸 한글 제목 전부 93.6px(한도 190), 영문 라벨 171.4·134.8·92.6·132.0·84.7·111.2·83.7·122.1px(한도 240), 한글 설명 269.4·139.1·256.3·246.2·225.9·221.9·225.9·222.1px, 영문 설명 304.1·247.9·300.2·220.4·218.2·235.5·215.3·260.2px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 632.6·781.4px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 506.4·474.0·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#53 배치**: 패널 y 334~718, 아트 첫 물체(동백 꽃봉오리 끝)는 pin y=727 → **간격 9px**(겹침 0, 픽셀 검사 727−718=9). 정물 밑단은 pin y≈1200이고 하단 페이드(1150→1210)로 탁자 앞쪽이 자연스럽게 지워진다(`_bottom53.png` 확인). 배지(y 1218~1282)와 겹침 0, y 1210~1217은 순수 크림(프레임 세로 금선 제외 채도 0). 세로 구분선 y 372~650, 가로 구분선 2~4행 머리 위.
- **#54**: `Korean Wedding` 533.5px / `Matchmaking & Matseon` 792.0px(한도 900), 한글 줄 589.0px(한도 900), 캡션 420.0px(한도 880), 패널 제목 540.8px(한도 800), 8칸 한글 제목 93.6·85.2·93.6·93.6·93.6·42.4·137.4·106.6px(한도 190), 영문 라벨 130.1·91.7·81.8·99.5·114.3·134.9·94.7·112.4px(한도 240), 한글 설명 256.0·334.7·270.1·241.9·274.2·288.3·330.6·298.3px, 영문 설명 295.9·305.6·293.8·283.7·274.6·273.7·312.1·321.0px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 438.2·530.4px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 472.4·525.6·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#54 배치**: 패널 y 334~718, 아트 첫 물체(동백 가지 끝)는 pin y=726 → **간격 8px**(겹침 0, 픽셀 검사 726−718=8). 정물 밑단은 pin y≈1190이고 하단 페이드(1140→1205)로 탁자 앞쪽이 자연스럽게 지워진다(`_bottom54.png` 확인). 배지(y 1218~1282)와 겹침 0, y 1205~1217은 순수 크림. 세로 구분선 y 372~650, 가로 구분선 2~4행 머리 위.
- **236×354 축소 가독성**: #53 헤드라인·한글 줄·패널 제목·여덟 항목 제목(환갑·진갑·고희·희수·산수·미수·졸수·백수)·배지·하단 첫 줄이 읽힘. #54 헤드라인·한글 줄·패널 제목·여덟 항목 제목(중매·중신아비·혼담·간선·궁합·맞선·약혼식·커플매니저)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #53 아트는 백설기 더미·약과·강정 쟁반·사과·배 그릇·대추·밤·놋그릇·분홍 국화와 붉은 동백 화병·금 리본을 묶은 빈 크림 카드만, #54 아트는 찻잔 둘·작은 주전자·청홍실로 묶은 빈 접지 쪽지·진홍 보자기 소포·놋잔 둘·분홍 동백 화병만 그려져 있다. 손·사람 없음(기형 0건). 카드·쪽지는 글자 없이 비어 있다.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인: #53 1,083,851 bytes · #54 1,035,561 bytes)
- 임시 크롭(`_thumb53.png`·`_panelcrop53.png`·`_boundary53.png`·`_bottom53.png`·`_thumb54.png`·`_panelcrop54.png`·`_boundary54.png`·`_bottom54.png` — `promo/etsy/source/`에 출력)은 확인용으로만 쓰고 커밋하지 않는다.

---

## 6. 금지어 grep 0건 확인표 (2026-12-31)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #53·#54 제목·설명(영문/한글)·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문. (아래 표의 '패턴' 열 자체는 검사 대상에서 제외)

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
| `Romanisation` 혼용 | `(?i)romanis` | 0 | 0 | 0 |
| 필수: `NO CANVA · WE TYPESET IT FOR YOU` | 이미지 배지 | 있음(두 핀 배지) | 있음(두 핀 설명 `No Canva`) | 있음(디스클로저 댓글) |

---

## 7. 핵심 파일 경로

- `promo/etsy/pin-53-korean-milestone-birthday-names-guide.png` (핀 #53, 1000×1500, 1,083,851 bytes)
- `promo/etsy/pin-54-korean-wedding-matchmaking-matseon-guide.png` (핀 #54, 1000×1500, 1,035,561 bytes)
- `promo/etsy/source/compose_pin53.py` · `promo/etsy/source/compose_pin54.py` (재출력용)
- `promo/etsy/source/korean-birthday-names-art.png` · `promo/etsy/source/korean-matchmaking-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin53_pin54_2026-12-31.md` (이 문서)
