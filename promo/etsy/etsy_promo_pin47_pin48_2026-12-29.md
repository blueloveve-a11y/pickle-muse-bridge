# Etsy `SeoulWeddingPaper` — Pinterest 핀 #47·#48 + 커뮤니티 홍보글 패키지 (2026-12-29)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-29 (세컨드 폰 14:32 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(이번 두 핀·본문 모두 사용 안 함) · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·free·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **폐백 언급 0건** · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위, 최하단 URL 끝 y=1376) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-47-korean-wedding-venue-questions-checklist.png` | **핀 #47** — Korean Wedding Venue Questions Checklist (예식장 투어·계약 전 질문 8가지 한영 체크리스트) | 1000×1500 (2:3), RGB PNG, 1,056,358 bytes |
| `promo/etsy/pin-48-korean-wedding-in-law-titles-guide.png` | **핀 #48** — Korean Wedding In-Law Titles Guide (시댁·처가 호칭 한영 가이드) | 1000×1500 (2:3), RGB PNG, 1,013,765 bytes |
| `promo/etsy/source/korean-wedding-venue-questions-art.png` | 핀 #47 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성, 1,186,687 bytes |
| `promo/etsy/source/korean-in-law-titles-art.png` | 핀 #48 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성, 1,170,943 bytes |
| `promo/etsy/source/compose_pin47.py` | 핀 #47 조판 스크립트 (패널·질문 8칸 체크박스형 2열 4행) | Pillow, 12,221 bytes |
| `promo/etsy/source/compose_pin48.py` | 핀 #48 조판 스크립트 (패널·호칭 8칸 원형 번호 배지 2열 4행) | Pillow, 12,169 bytes |
| `promo/etsy/etsy_promo_pin47_pin48_2026-12-29.md` | 이 문서 | — |

### 만든 방식
- **핀 #47**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: 금선 두른 **빈 크림 체크리스트 카드**를 놋쇠 집게가 달린 작은 나무 클립보드에 물린 모습, 작은 놋쇠 열쇠, 뒤에 세워 둔 **빈 크림 접지 리플릿**, 금 만년필, 흰 동백과 솔가지를 꽂은 흰 도자기 화병, 진홍 실크 리본. 정물 전체가 한 줄 띠 안에 들어오고(아트 첫 물체 art y≈502 → pin y≈748) 상단은 빈 한지. 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~718)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **예식장에서 물어볼 것 8가지**(2열 4행: 01 예식 시간 · 02 보증인원 · 03 식사·피로연 · 04 주차·셔틀 · 05 꽃·장식 · 06 음향·영상 · 07 대기실·편의 · 08 계약금·취소)를 번호별 **체크박스(□) + 번호 + 한글 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식으로 통일해 넣고, 메모 두 줄을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210 — 정물 밑동·리본 끝 pin y≈1160을 살림). 정물이 화면 아래까지 꽉 차 하단 배지·푸터와 겹치던 첫 생성 아트는 "가로 띠 정물, 위 45%·아래 20% 빈 한지" 프롬프트로 다시 생성해 사용했다.
- **핀 #48**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: 금선 두른 **빈 크림 접지 카드 두 장**이 마주 보며 진홍 실크 리본으로 묶인 모습, 흰 도자기 찻잔 두 잔과 받침, 흰 찻접시에 담긴 흰 떡(백설기 모양), 금 만년필, 흰 동백과 솔가지를 꽂은 흰 도자기 화병. 아트 첫 물체(꽃) art y≈626 → pin y≈892로 너무 낮게 생성돼 콘텐츠가 푸터까지 내려왔기 때문에, **아트를 pin 기준 45px 아래로 이동**해 첫 물체가 pin y≈732에서 시작하도록 맞췄다(아트 아래 45px은 빈 한지라 잘림 손실 없음). 아트를 1000×1333으로 확대해 붙이고 상단은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1210). 패널(y 334~718)에는 **새 가족 호칭 8가지**(2열 4행: 왼쪽 열 시댁 01~04, 오른쪽 열 처가 05~08)를 번호별 **원형 금선 배지(01~08) + 한글 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식으로 통일해 넣고, 메모 두 줄을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것 — 최종 확정본)

**핀 #47 — `pin-47-korean-wedding-venue-questions-checklist.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Venue Questions Checklist`
- 한글 `예식장 투어·계약 전 질문 한영 체크리스트 — 8가지를 한눈에`
- 캡션 `TOUR CHECKLIST · 8 QUESTIONS · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `예식장에서 꼭 물어볼 것 8가지 · QUESTIONS TO ASK`
  - `□ 01 예식 시간 TIME SLOT` — `예식은 몇 시부터 몇 시까지?` / `When does our ceremony start, and how long do we have?`
  - `□ 02 보증인원 GUARANTEED MINIMUM` — `최소 보증인원은 몇 명인가?` / `What is the minimum guaranteed headcount?`
  - `□ 03 식사·피로연 MEAL & RECEPTION` — `식사가 포함인지 따로인지` / `Is the meal included, or billed per guest?`
  - `□ 04 주차·셔틀 PARKING & SHUTTLE` — `주차 대수와 셔틀 운행 여부` / `How many cars can park, and is there a shuttle?`
  - `□ 05 꽃·장식 FLOWERS & DECOR` — `기본 꽃장식에 무엇이 드나?` / `What flowers and decor come with the room?`
  - `□ 06 음향·영상 SOUND & SCREEN` — `마이크·스크린·음악 준비 여부` / `Are mics, screen and music ready to use?`
  - `□ 07 대기실·편의 BRIDAL ROOM & FACILITIES` — `신부 대기실·수유실이 있나?` / `Is there a bridal room and a nursing room?`
  - `□ 08 계약금·취소 DEPOSIT & CANCELLATION` — `계약금과 취소 규정은 어떻게?` / `What deposit is due, and what if plans change?`
- 메모 두 줄
  - `예식장마다 포함 범위가 다릅니다 — 투어 때 답을 적어 두고 견적을 비교하세요.`
  - `Every venue includes different things — note the answers on your tour and compare quotes.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Venue Questions Checklist` / `TOUR CHECKLIST · 8 QUESTIONS · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #48 — `pin-48-korean-wedding-in-law-titles-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `In-Law Titles Guide`
- 한글 `시댁·처가 호칭 한영 가이드 — 결혼 후 새 가족을 어떻게 부르나`
- 캡션 `WHO TO CALL WHAT · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `호칭 8가지 · HOW TO ADDRESS THEM`
  - `01 시부모님 HUSBAND'S PARENTS` — `아버님 · 어머님` / `Call them 아버님 and 어머님.`
  - `02 시아주버니 HUSBAND'S OLDER BROTHER` — `아주버님` / `Call him 아주버님.`
  - `03 시동생 HUSBAND'S YOUNGER BROTHER` — `도련님(미혼) · 서방님(기혼)` / `Unmarried: 도련님. Married: 서방님.`
  - `04 시누이 HUSBAND'S SISTERS` — `형님(손위) · 아가씨(손아래)` / `Older sister: 형님. Younger sister: 아가씨.`
  - `05 장인·장모 WIFE'S PARENTS` — `장인어른 · 장모님` / `Call them 장인어른 and 장모님.`
  - `06 처형·처제 WIFE'S SISTERS` — `처형(손위) · 처제(손아래)` / `Older sister: 처형. Younger sister: 처제.`
  - `07 처남 WIFE'S BROTHERS` — `형님(손위) · 처남(손아래)` / `Older brother: 형님. Younger brother: 처남.`
  - `08 동서 SISTERS' HUSBANDS` — `동서 (손위면 형님)` / `Husbands of sisters call each other 동서; an older one may be 형님.`
- 메모 두 줄
  - `국립국어원 표준 언어 예절 기준 — 집안·지역에 따라 다르며, 가족끼리 정해도 됩니다.`
  - `Based on National Institute of Korean Language guidance — families and regions differ, and families may agree on their own terms.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding In-Law Titles Guide` / `WHO TO CALL WHAT · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#46과 겹치지 않게 한 것

2026-12-29 `git pull origin main`(788fc37) 뒤 `promo/etsy/`의 기존 핀 #1~#46(파일명 32장 + 초기 `pinterest-*.png` 7장)과 메타 문서 19종의 헤드라인·패널 제목을 전수 대조했다. #1~#46은 폐백(PAEBAEK · PYEBAEK), 환갑·칠순·팔순, 백일·돌잔치, 설날 세배, 감사장, 3세대 번들, 돌잡이, 상견례, 식순지·좌석·청첩장·RSVP·메뉴·방명록·복식·용어·보자기·함·예단·혼주 인사말·사회자 멘트·화촉·반지·가족사진·당일 시간표까지 다뤘고, **예식장 투어·계약 전 질문**과 **시댁·처가 호칭**을 다룬 핀은 0건이었다.

- **확정 #47 예식장 투어·계약 전 질문 체크리스트 (Venue Questions Checklist)** — #1~#46에 `예식장`·`웨딩홀`·`투어`·`보증인원`·`계약금`·`주차`·`셔틀`을 다룬 핀이 0건이다. #28은 백일·돌잔치·환갑·폐백(PAEBAEK · PYEBAEK)의 12/8/6/4주 **준비 카운트다운**, #46은 **당일 시간표**, #27은 하객용 식순지, #42는 사회자 멘트라 예식장 **상담·계약 전 질문**은 처음이다. #47의 `신부 대기실`은 `대기실이 있나?` 한 질문일 뿐 #46의 당일 시간표·#45의 사진 순서와 겹치지 않는다.
- **확정 #48 시댁·처가 호칭 한영 가이드 (In-Law Titles Guide)** — #36은 혼주·상견례·예단·함·폐백(PAEBAEK · PYEBAEK)·피로연·예물·혼인서약 **용어 8개**를 다뤘고 가족 호칭은 없다. #34는 상견례 **진행**, #35는 혼주 인사말·축사, #40은 복식, #41은 함·예단이라 결혼 후 **새 가족을 어떻게 부르는지**를 다룬 핀은 0건이다.
- 검토 후 제외한 후보: ① 결혼식 예산 항목 체크리스트 — 예산은 비율·금액 숫자가 핵심이라 숫자 금지 원칙과 충돌. ② 스드메(스튜디오·드레스·메이크업) 체크리스트 — 한국 특유 용어라 영어권 국제커플 검색 접근성이 낮음. ③ 결혼식 입장곡·플레이리스트 — 종이 카드 상품과 연결이 약함. ④ 신랑·신부 스냅 포즈 리스트 — #45 가족사진 촬영 순서와 인접. ⑤ 혼인신고 안내 — 법·제도 정보라 개정 위험이 있고 상품 연결이 약함. ⑥ 하객 식권·식사 안내 — 종이 상품 연결이 약함. ⑦ 예식 리허설 체크리스트 — 수요가 좁음. ⑧ 결혼식 답례품·감사 카드·드레스코드·축가 — #41·#42 회차와 #45 회차에 이미 제외된 전례.

| 기존 핀 | 기존 | #47·#48이 다르게 간 지점 |
|---|---|---|
| #28 가족 의례 준비 타임라인 | 백일·돌잔치·환갑·폐백(PAEBAEK · PYEBAEK) 12/8/6/4주 카운트다운 | **#47**은 주 단위 준비가 아니라 예식장 상담·계약 전 질문 8가지 — 날짜·주차 없음. **#48**은 행사 준비와 무관한 가족 호칭 |
| #46 결혼식 당일 시간표 | 예식 3~4시간 전부터 직후까지 시간 흐름 | **#47**은 당일 시간이 아니라 계약 전 질문 — `대기실이 있나?` 한 항목만 인접. **#48**은 시간표 없음 |
| #27 식순지·테이블 사인 / #42 사회자 멘트 | 식순·진행 멘트 | **#47**은 식순·멘트 없음 — 예식장 시설·포함 범위 질문. **#48**은 예식 진행과 무관 |
| #34 상견례 / #35 혼주 인사말·축사 | 상견례 진행·인사말 | **#48**은 만나는 자리·인사말이 아니라 **결혼 후 부르는 말** — 상견례·인사말 없음 |
| #36 한영 전통 혼례 용어집 | 혼주·상견례·예단·함·폐백·피로연·예물·혼인서약 | **#48**은 전통 혼례 용어가 아니라 새 가족 호칭 8가지 — 용어 정의 없음 |
| #41 함·예단 체크리스트 / #31 보자기·예단·함 포장 | 선물 방향·품목·포장 | **#47·#48**은 선물·예단·포장과 무관 |
| #45 가족사진 촬영 순서 / #43 화촉 / #44 반지 | 예식 당일 의식·사진 | **#47·#48**은 당일 의식·사진 없음 |
| (기존 없음) 예식장 투어 질문 / 시댁·처가 호칭 | — | **새 테마 2종**: `venue questions`·`wedding venue checklist`·`보증인원`과 `in-law titles`·`시댁 처가 호칭`이 처음으로 헤드라인에 등장 |

---

## 1. 핀 #47 — Korean Wedding Venue Questions Checklist (예식장 투어·계약 전 질문 8가지)

**이미지**: `promo/etsy/pin-47-korean-wedding-venue-questions-checklist.png`

**제목 (81자 / 100자 이내)**
```
Korean Wedding Venue Questions Checklist, Bilingual Korean English Tour Questions
```

**설명 — 영문 (496자 / 500자 이내)**
```
Bring these eight questions to your Korean venue tour: how long is the ceremony slot, what is the minimum guaranteed headcount, is the meal included, how many cars can park and is there a shuttle, what flowers come with the room, are mics and a screen ready, is there a bridal room, and what deposit and cancellation rules apply. A bilingual Korean-English checklist card. Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글**
```
한국 예식장 투어·계약 전에 꼭 물어볼 것 8가지를 한영 체크리스트 카드 한 장에 정리했습니다. 예식 시간, 최소 보증인원, 식사 포함 여부, 주차·셔틀, 꽃장식, 음향·영상, 신부 대기실, 계약금·취소 규정까지. 이름과 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #46이 6/22에 간 보드. 6/27 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-06-27 (일)** — #46(6/22 화)과 5일 간격. 봄 웨딩 시즌 마무리 + 가을 웨딩 시즌(9~10월) 예식장 상담·계약 준비. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding` | 14 | 8 | `wedding checklist` | 17 |
| 2 | `wedding venue` | 13 | 9 | `printable wedding` | 17 |
| 3 | `venue checklist` | 15 | 10 | `wedding guide` | 13 |
| 4 | `wedding questions` | 17 | 11 | `korean american` | 15 |
| 5 | `wedding planning` | 16 | 12 | `international couple` | 20 |
| 6 | `bilingual wedding` | 17 | 13 | `no canva` | 8 |
| 7 | `korean english` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 141자)**
```
#koreanwedding #weddingvenue #venuechecklist #weddingplanning #bilingualwedding #koreanenglish #weddingchecklist #결혼식 #예식장 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(496자)에 해시태그(141자)를 그대로 붙이면 637자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(428자) 아래 짧은 해시태그 세트(66자)를 붙이면 494자로 500자 안에 든다 — `#koreanwedding #weddingvenue #bilingualwedding #koreanenglish #결혼식`

**대체텍스트 (ALT)**
```
Korean wedding venue questions checklist pin: watercolor still life on warm hanji — a blank cream checklist card with a thin gold border clipped to a small wooden clipboard with a brass clip, a small vintage brass key, a blank cream folded venue leaflet standing behind it, a gold fountain pen, a white porcelain vase of white camellias and pine sprigs, and a crimson silk ribbon on a light wooden table — under a cream guide panel titled 예식장에서 꼭 물어볼 것 8가지 · QUESTIONS TO ASK with eight numbered checkbox items in two columns: □ 01 예식 시간 TIME SLOT — 예식은 몇 시부터 몇 시까지? / When does our ceremony start, and how long do we have?; □ 02 보증인원 GUARANTEED MINIMUM — 최소 보증인원은 몇 명인가? / What is the minimum guaranteed headcount?; □ 03 식사·피로연 MEAL & RECEPTION — 식사가 포함인지 따로인지 / Is the meal included, or billed per guest?; □ 04 주차·셔틀 PARKING & SHUTTLE — 주차 대수와 셔틀 운행 여부 / How many cars can park, and is there a shuttle?; □ 05 꽃·장식 FLOWERS & DECOR — 기본 꽃장식에 무엇이 드나? / What flowers and decor come with the room?; □ 06 음향·영상 SOUND & SCREEN — 마이크·스크린·음악 준비 여부 / Are mics, screen and music ready to use?; □ 07 대기실·편의 BRIDAL ROOM & FACILITIES — 신부 대기실·수유실이 있나? / Is there a bridal room and a nursing room?; □ 08 계약금·취소 DEPOSIT & CANCELLATION — 계약금과 취소 규정은 어떻게? / What deposit is due, and what if plans change? — a note 예식장마다 포함 범위가 다릅니다 — 투어 때 답을 적어 두고 견적을 비교하세요. / Every venue includes different things — note the answers on your tour and compare quotes., headline Korean Wedding Venue Questions Checklist, 예식장 투어·계약 전 질문 한영 체크리스트 — 8가지를 한눈에, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- 결혼식 준비의 **계약 전 단계**를 한 장으로 잡는 실용 체크리스트. 예식장마다 포함 범위가 달라 견적을 비교하기 어렵다는 점(한국소비자원·공정위 보도에서 반복 확인되는 불만)을 "같은 질문을 적어 가서 비교하라"는 메시지로 풀었다.
- 체크박스(□) + 01~08 번호로 "출력해서 들고 가는 카드"임을 시각적으로 바로 읽히게 했다. 상단 정물도 빈 클립보드 체크 카드·열쇠·리플릿으로 '예식장 투어'를 상징한다.
- 모든 항목은 **질문 한 문장(한글) + 영문 설명 한 문장**으로 통일하고, 금액·비율·법령 수치는 넣지 않았다(지역·시기·홀마다 다르고 변동되므로).

**발행 메모**
- 결혼식 준비 시작 단계와 가을 웨딩 시즌 예식장 상담에 통하는 체크리스트. **6/27(일)** 발행을 권한다(#46 6/22와 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(예식장 질문 체크리스트 1종·한글/영문 병기·8문항·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(예식장 질문 재확인)**: ① 업계 체크리스트는 공통으로 **대관료에 포함된 범위(꽃장식·음향·조명)**, **최소 보증인원과 감축 가능 여부**, **1인 식대**, **예식 간격(앞뒤 타임)**, **주차 대수·셔틀**, **신부 대기실·수유실 등 대기 공간**, **계약금·위약금·환불 규정**을 먼저 묻는다(2026-12-29 교차 확인: 웨딩페어 매거진 `웨딩홀 투어 체크리스트, 상담 질문 20가지`(2026-12-19), 웨딩노트 `웨딩홀 체크리스트: 투어·상담 때 꼭 물어볼 질문`, 진짜웨딩 `웨딩홀 상담·투어 체크리스트 15가지`, 썸데이 `웨딩홀 투어 체크리스트`, wedding-expo.kr 웨딩홀 Q&A 36). ② 한국소비자원 조사(2026, 예식장 350곳 대상)에서 239곳(63.8%)이 최소 보증인원을 나중에 줄일 수 없다고 답했고, 식대가 계약금액의 72.5%를 차지했다는 보도가 있어 **보증인원**을 02번에 따로 세웠다. 핀에는 이런 수치·비율을 넣지 않고 질문만 적었다. ③ 공정위 고시로 예식장은 기본서비스 구성·선택품목 요금·위약금·환급기준을 계약서 표지와 홈페이지 등에 표시해야 하지만, 정확한 조건은 홀마다 다르므로 핀은 질문만 제시한다. ④ 폐백(PAEBAEK · PYEBAEK)실은 상품과 연결이 약하고 폐백 표기 병기 부담이 있어 핀에 넣지 않았고 대신 `신부 대기실·수유실`을 넣었다.
- 로마자 표기 없음(한글·영문만 사용). 미국식 영어 철자를 썼다.
- `축의`·`축의금`·폐백·함·예단·`dol` 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #48 — Korean Wedding In-Law Titles Guide (시댁·처가 호칭 한영 가이드)

**이미지**: `promo/etsy/pin-48-korean-wedding-in-law-titles-guide.png`

**제목 (76자 / 100자 이내)**
```
Korean In-Law Titles Guide, Bilingual Korean English Family Call Names Chart
```

**설명 — 영문 (489자 / 500자 이내)**
```
After the wedding, what do you call your new family in Korean? A bilingual guide lays out eight in-law titles in two columns: the husband's parents (아버님, 어머님), his older brother (아주버님), younger brother (도련님 if unmarried, 서방님 if married) and sisters (형님, 아가씨); the wife's parents (장인어른, 장모님), sisters (처형, 처제), brothers (형님, 처남) and the husbands of sisters (동서). Send your family list; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글**
```
결혼 후 새 가족을 한국어로 어떻게 부를까요? 시댁·처가 호칭 8가지를 두 열로 정리한 한영 가이드입니다. 시부모님(아버님·어머님), 시아주버니(아주버님), 시동생(미혼 도련님·기혼 서방님), 시누이(형님·아가씨), 장인·장모(장인어른·장모님), 처형·처제, 처남(형님·처남), 동서까지. 가족 명단을 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #47이 6/27에 간 보드. 7/2 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-07-02 (금)** — #47(6/27 일)과 5일 간격. 여름 신혼·가을 웨딩 시즌 준비 및 명절(추석) 앞 가족 모임 대비. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding` | 14 | 8 | `korean american` | 15 |
| 2 | `in law titles` | 13 | 9 | `wedding guide` | 13 |
| 3 | `korean in laws` | 14 | 10 | `korean titles` | 13 |
| 4 | `korean family` | 13 | 11 | `family titles` | 13 |
| 5 | `korean culture` | 14 | 12 | `international couple` | 20 |
| 6 | `bilingual wedding` | 17 | 13 | `no canva` | 8 |
| 7 | `korean english` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 131자)**
```
#koreanwedding #inlawtitles #koreaninlaws #koreanfamily #koreanenglish #bilingualwedding #koreanamerican #결혼 #호칭 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(489자)에 해시태그(131자)를 그대로 붙이면 620자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(421자) 아래 짧은 해시태그 세트(60자)를 붙이면 481자로 500자 안에 든다 — `#koreanwedding #inlawtitles #koreanfamily #koreanenglish #결혼`

**대체텍스트 (ALT)**
```
Korean wedding in-law titles guide pin: watercolor still life on warm hanji — two blank cream folded cards with thin gold borders facing each other, tied with a crimson silk ribbon, two white porcelain teacups on saucers, a small white porcelain dish of white rice cakes, a gold fountain pen, and a white porcelain vase of white camellias and pine sprigs on a light wooden table — under a cream guide panel titled 호칭 8가지 · HOW TO ADDRESS THEM with eight numbered items in two columns: 01 시부모님 HUSBAND'S PARENTS — 아버님 · 어머님 / Call them 아버님 and 어머님.; 02 시아주버니 HUSBAND'S OLDER BROTHER — 아주버님 / Call him 아주버님.; 03 시동생 HUSBAND'S YOUNGER BROTHER — 도련님(미혼) · 서방님(기혼) / Unmarried: 도련님. Married: 서방님.; 04 시누이 HUSBAND'S SISTERS — 형님(손위) · 아가씨(손아래) / Older sister: 형님. Younger sister: 아가씨.; 05 장인·장모 WIFE'S PARENTS — 장인어른 · 장모님 / Call them 장인어른 and 장모님.; 06 처형·처제 WIFE'S SISTERS — 처형(손위) · 처제(손아래) / Older sister: 처형. Younger sister: 처제.; 07 처남 WIFE'S BROTHERS — 형님(손위) · 처남(손아래) / Older brother: 형님. Younger brother: 처남.; 08 동서 SISTERS' HUSBANDS — 동서 (손위면 형님) / Husbands of sisters call each other 동서; an older one may be 형님. — a note 국립국어원 표준 언어 예절 기준 — 집안·지역에 따라 다르며, 가족끼리 정해도 됩니다. / Based on National Institute of Korean Language guidance — families and regions differ, and families may agree on their own terms., headline Korean Wedding In-Law Titles Guide, 시댁·처가 호칭 한영 가이드 — 결혼 후 새 가족을 어떻게 부르나, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- 결혼 이후에 바로 부딪히는 실생활 질문("시댁·처가를 뭐라고 부르지?")을 국립국어원 표준 안내로 정리한 문화 가이드 카드. 두 열을 각각 **시댁(아내가 부를 때)·처가(남편이 부를 때)**로 나눠 서로 헷갈리지 않게 했다.
- 관계를 나타내는 한글 명칭(시아주버니·처남 등 지칭어)을 제목으로, **실제로 부를 때 쓰는 말**(아주버님·도련님·서방님 등 호칭어)을 설명 첫 줄에 두어 "부를 때"를 바로 찾게 했다.
- 짝을 잇는 카드 두 장·찻잔 두 잔·떡 접시로 '양가 가족'을 상징하는 정물. 가족마다 다르게 쓰는 경우가 많다는 점을 메모로 반드시 남겼다.

**발행 메모**
- 결혼 후 또는 예식 준비 중 새 가족 호칭이 궁금한 국제커플·한인 2세에게 통하는 문화 카드. **7/2(금)** 발행을 권한다(#47 6/27과 5일 간격). 가을 웨딩 시즌(9~10월)과 추석·설 전에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(새 가족 호칭 카드 1종·한글/영문 병기·8항목·로마자 병기 없음·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(호칭 재확인)**: ① 국립국어원 **『표준 언어 예절』(2011) 가정에서의 호칭·지칭** 기준: 남편의 아버지 → 부를 때 `아버님`, 남편의 어머니 → `어머님`(아버지·어머니는 예의에 어긋남), 남편의 형 → `아주버님`(지칭: 시아주버니), 남편의 남동생 → `도련님`(미혼)·`서방님`(기혼), 남편의 누나 → `형님`, 남편의 여동생 → `아가씨`, 아내의 아버지 → `장인어른`, 아내의 어머니 → `장모님`, 아내의 언니 → `처형`, 아내의 여동생 → `처제`, 아내의 오빠 → `형님`(연상)·`처남`(연하), 아내의 남동생 → `처남`(이름), 아내 언니의 남편 → `형님`(연상)·`동서`, 아내 여동생의 남편 → `동서`. ② 국립국어원 **『우리, 뭐라고 부를까요?』(2020)** 는 도련님·아가씨 같은 호칭에 부담을 느끼는 현실을 반영해 이름+씨 등 **가족이 합의한 호칭**도 쓸 수 있다고 안내하고, 장인·장모에 대해 `아버님`·`어머님`도 표준으로 인정한다. 핀은 전통 표준 호칭을 기본으로 싣고 메모에 "집안·지역에 따라 다르며, 가족끼리 정해도 됩니다"를 명시했다. ③ 핀의 05번은 위 근거가 일관된 `장인어른·장모님`만 실었다(논문·기관 안내에서 아버님·어머님 병기 의견이 갈려 설명을 덧붙이지 않음). ④ `손위/손아래`는 같은 또래·연상 구분이 아니라 배우자 기준 서열(남편의 누나/여동생, 아내의 오빠/남동생)임을 영문 `Older sister / Younger sister / Older brother / Younger brother`로 풀었다. ⑤ `동서`는 자매의 남편 사이 호칭이고, 처가 쪽 서열은 나이 기준이라는 안내에 따라 `(손위면 형님)`을 괄호로 달았다(2026-12-29 교차 확인: korean.go.kr `새국어생활 1991 여름호 — 화법 표준화 사업(6·7항)`, korean.go.kr `표준 언어 예절(2011) — 가정에서의 호칭, 지칭`, `우리, 뭐라고 부를까요?(2020)` 요약표(wedding.smithlab.co.kr/tools/in-law-title-finder, youtil.kr/tools/life/kinship), woorijib.or.kr `호칭과 지칭`).
- 로마자 표기는 이미지·설명 모두 한글 호칭을 그대로 썼다(별도 로마자 없음).
- `축의`·`축의금`·폐백·함·예단·`dol` 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#48)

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
| **6/27(일)** | **#47 예식장 투어·계약 전 질문 한영 체크리스트 (Venue Questions Checklist)** | 샵 홈 | #46과 5일 간격. 봄 웨딩 마무리·가을 웨딩 예식장 상담·계약 준비 |
| **7/2(금)** | **#48 시댁·처가 호칭 한영 가이드 (In-Law Titles Guide)** | 샵 홈 | #47과 5일 간격. 여름 신혼·가을 웨딩 준비 및 가족 모임 대비 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38·#39·#40·#41·#42·#43·#44·#45·#46·#47·#48은 가을 웨딩 시즌(9~10월)에, #32는 가을(9~10월)에 재저장 1회. #48은 추석·설 전 가족 모임 시즌에 한 번 더.

---

## 4. 커뮤니티 홍보글 초안 2종 (Facebook 1 · Reddit 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Facebook 국제커플·한인 가족 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-47-korean-wedding-venue-questions-checklist.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 6/27 #47 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
For couples planning a Korean wedding: when you tour a wedding hall, the quote depends less on the room fee and more on what is or isn't included — the minimum guaranteed headcount, whether the meal is included or billed per guest, flowers and decor, sound and screen, parking and shuttle, and the deposit and cancellation terms.

From what I've read, the usual advice is to ask the same questions at every venue and write the answers down side by side, because each hall includes different things.

For those who've been through a wedding hall tour in Korea: which question turned out to matter most afterward, and what do you wish you had asked before signing?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English celebration paper for a living — bilingual wedding guides like this venue question checklist are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 예식장 질문 항목은 공개 자료(웨딩홀 상담 체크리스트·소비자원 보도 등)로 확인한 내용만 썼다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 표현 없음. 구체 금액·할인율은 본문에 넣지 않았다.
- Reddit 글과 3~5일 간격으로 올린다.

### 글 2 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican` · `r/korea` · `r/Korean-American`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 7/2 #48 발행과 같은 주.

**제목**
```
Bilingual Korean-English wedding — how did you handle in-law titles with your family?
```
**본문**
```
We're a bilingual couple (Korean and English), and now that we're married I'm trying to figure out what to actually call my new family in Korean.

From what I've read, the standard guidance lists 아버님 and 어머님 for the husband's parents, 아주버님 for his older brother, 도련님 or 서방님 for his younger brother depending on whether he's married, 형님 or 아가씨 for his sisters, and on the other side 장인어른 and 장모님 for the wife's parents, 처형 and 처제 for her sisters, 형님 or 처남 for her brothers, with the husbands of sisters calling each other 동서. I also read that families these days often agree on something simpler.

For those in bilingual or international families: did you use the traditional titles, or did your family agree on names or simpler terms? And what did you do when the in-law is younger than you?
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 벤더 자기홍보 규칙이 따로 있으니 **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고**, 메인에는 질문 중심으로 올린다. `r/AsianAmerican`에 올릴 경우 제목을 `Bilingual couple — how do you address your Korean in-laws?`로 바꿔 같은 본문을 쓴다. `r/korea`에 올릴 경우 제목을 `For international couples: how do you address your Korean in-laws?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — bilingual family title cards are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "I'm trying to figure out", "For those in bilingual or international families" 같은 일반적 서술만 사용하고, 실제 손님 사례를 만들지 않았다.

---

## 5. 검수 기록 (2026-12-29)

### 이미지 문구 최종 확정 — 문서 ↔ 이미지 100% 일치 검수표

| 항목 | 핀 #47 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Wedding` / `Venue Questions Checklist` | 같음 (§0·§1) | ✅ |
| 한글 줄 | `예식장 투어·계약 전 질문 한영 체크리스트 — 8가지를 한눈에` | 같음 | ✅ |
| 캡션 | `TOUR CHECKLIST · 8 QUESTIONS · KOREAN + ENGLISH · PRINTABLE` | 같음 | ✅ |
| 패널 제목 | `예식장에서 꼭 물어볼 것 8가지 · QUESTIONS TO ASK` | 같음 | ✅ |
| 01 | `예식 시간 TIME SLOT` / `예식은 몇 시부터 몇 시까지?` / `When does our ceremony start, and how long do we have?` | 같음 | ✅ |
| 02 | `보증인원 GUARANTEED MINIMUM` / `최소 보증인원은 몇 명인가?` / `What is the minimum guaranteed headcount?` | 같음 | ✅ |
| 03 | `식사·피로연 MEAL & RECEPTION` / `식사가 포함인지 따로인지` / `Is the meal included, or billed per guest?` | 같음 | ✅ |
| 04 | `주차·셔틀 PARKING & SHUTTLE` / `주차 대수와 셔틀 운행 여부` / `How many cars can park, and is there a shuttle?` | 같음 | ✅ |
| 05 | `꽃·장식 FLOWERS & DECOR` / `기본 꽃장식에 무엇이 드나?` / `What flowers and decor come with the room?` | 같음 | ✅ |
| 06 | `음향·영상 SOUND & SCREEN` / `마이크·스크린·음악 준비 여부` / `Are mics, screen and music ready to use?` | 같음 | ✅ |
| 07 | `대기실·편의 BRIDAL ROOM & FACILITIES` / `신부 대기실·수유실이 있나?` / `Is there a bridal room and a nursing room?` | 같음 | ✅ |
| 08 | `계약금·취소 DEPOSIT & CANCELLATION` / `계약금과 취소 규정은 어떻게?` / `What deposit is due, and what if plans change?` | 같음 | ✅ |
| 메모 | `예식장마다 포함 범위가 다릅니다 — 투어 때 답을 적어 두고 견적을 비교하세요.` / `Every venue includes different things — note the answers on your tour and compare quotes.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Wedding Venue Questions Checklist` / `TOUR CHECKLIST · 8 QUESTIONS · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

| 항목 | 핀 #48 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Wedding` / `In-Law Titles Guide` | 같음 (§0·§2) | ✅ |
| 한글 줄 | `시댁·처가 호칭 한영 가이드 — 결혼 후 새 가족을 어떻게 부르나` | 같음 | ✅ |
| 캡션 | `WHO TO CALL WHAT · KOREAN + ENGLISH · PRINTABLE` | 같음 | ✅ |
| 패널 제목 | `호칭 8가지 · HOW TO ADDRESS THEM` | 같음 | ✅ |
| 01 | `시부모님 HUSBAND'S PARENTS` / `아버님 · 어머님` / `Call them 아버님 and 어머님.` | 같음 | ✅ |
| 02 | `시아주버니 HUSBAND'S OLDER BROTHER` / `아주버님` / `Call him 아주버님.` | 같음 | ✅ |
| 03 | `시동생 HUSBAND'S YOUNGER BROTHER` / `도련님(미혼) · 서방님(기혼)` / `Unmarried: 도련님. Married: 서방님.` | 같음 | ✅ |
| 04 | `시누이 HUSBAND'S SISTERS` / `형님(손위) · 아가씨(손아래)` / `Older sister: 형님. Younger sister: 아가씨.` | 같음 | ✅ |
| 05 | `장인·장모 WIFE'S PARENTS` / `장인어른 · 장모님` / `Call them 장인어른 and 장모님.` | 같음 | ✅ |
| 06 | `처형·처제 WIFE'S SISTERS` / `처형(손위) · 처제(손아래)` / `Older sister: 처형. Younger sister: 처제.` | 같음 | ✅ |
| 07 | `처남 WIFE'S BROTHERS` / `형님(손위) · 처남(손아래)` / `Older brother: 형님. Younger brother: 처남.` | 같음 | ✅ |
| 08 | `동서 SISTERS' HUSBANDS` / `동서 (손위면 형님)` / `Husbands of sisters call each other 동서; an older one may be 형님.` | 같음 | ✅ |
| 메모 | `국립국어원 표준 언어 예절 기준 — 집안·지역에 따라 다르며, 가족끼리 정해도 됩니다.` / `Based on National Institute of Korean Language guidance — families and regions differ, and families may agree on their own terms.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Wedding In-Law Titles Guide` / `WHO TO CALL WHAT · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

### 육안 검수
- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림·오탈자 0건.** 패널 크롭(`_panelcrop47.png`·`_panelcrop48.png`), 경계 크롭(`_boundary47.png`·`_boundary48.png`), 하단 띠 크롭(`_bottom47.png`·`_bottom48.png`), 236×354 썸네일(`_thumb47.png`·`_thumb48.png`)로 재확인했다.
- **단어 중복 검수**: 헤드라인·한글 줄·캡션·패널 제목·메모·하단에서 같은 단어를 이어 쓰지 않았다. #47은 패널 제목의 `8가지`와 영문 `QUESTIONS TO ASK`에서 숫자 반복(`8 QUESTIONS`)을 덜어내고 `8가지`만 남겼고, 캡션은 `TOUR CHECKLIST`로 헤드라인의 `Venue` 반복을 피했다. #48은 캡션을 `WHO TO CALL WHAT`으로 헤드라인 `In-Law Titles` 반복을 피했다. 두 핀 모두 번호별 형식을 **한글 제목 + 영문 라벨(골드 캡션) → 한글 설명 한 줄 → 영문 설명 한 줄**로 #44~#46과 똑같이 통일했고, #47은 번호마다 체크박스(□), #48은 번호마다 원형 금선 배지(01~08)를 두었다.
- 1차 렌더에서 고친 것: ① #47 패널 제목 `8 QUESTIONS TO ASK`의 숫자 반복 → `QUESTIONS TO ASK` ② #47 04번 `How many cars park free…`의 `free`가 금지어 패턴에 걸릴 수 있어 `can park`로 수정 ③ #47 02번을 일반 `하객 인원 GUEST CAPACITY / 최대 몇 명까지…`에서 실제 상담 핵심인 `보증인원 GUARANTEED MINIMUM / 최소 보증인원은 몇 명인가?`로 교체 ④ #48 아트 첫 생성본이 정물을 화면 아래까지 크게 그려 하단 배지·푸터와 겹쳤고(art y 102~1151 → pin 285~1499), 두 번째 생성본도 첫 물체가 pin y≈892로 너무 낮아 **아트를 pin 기준 45px 아래로 이동**(shift=45)해 첫 물체 pin y≈732·밑동 pin y≈1233으로 맞췄다.
- **#47**: `Korean Wedding` 533.5px / `Venue Questions Checklist` 848.0px(한도 900), 한글 줄 765.6px(한도 900), 캡션 471.6px(한도 880), 패널 제목 537.0px(한도 800), 8칸 한글 제목 91.6·85.2·114.0·92.6·71.2·92.6·114.0·114.0px(한도 170), 영문 라벨 54.2·123.3·100.5·105.4·97.6·92.7·141.7·137.9px(한도 210), 한글 설명 178.5·174.4·163.2·171.4·174.4·187.5·175.4·188.5px, 영문 설명 283.3·227.0·198.1·235.6·219.1·198.9·208.1·234.5px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 363.6·430.6px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 548.6·484.2·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#47 배치**: 패널 y 334~718, 아트 첫 물체(클립보드 집게·리플릿 윗변)는 pin y≈748 → **간격 30px**(겹침 0). 정물 밑동·리본 끝은 pin y≈1160 전후로 하단 페이드(1150→1210)에 옅게 스며든다(`_boundary47.png`·`_bottom47.png` 확인). 배지(y 1218~1282)와 겹침 0. 세로 구분선은 행 사이 3구간(y 372~648)만, 가로 구분선은 2~4행 머리 위에만 그어 메모 줄과 겹치지 않는다.
- **#48**: `Korean Wedding` 533.5px / `In-Law Titles Guide` 622.0px(한도 900), 한글 줄 793.0px(한도 900), 캡션 382.2px(한도 880), 패널 제목 411.6px(한도 800), 8칸 한글 제목 85.2·106.6·63.8·63.8·92.6·92.6·42.4·42.4px(한도 170), 영문 라벨 113.4·152.8·167.6·109.4·86.7·82.7·94.6·109.4px(한도 230), 한글 설명 97.8·56.3·176.6·176.6·111.9·162.5·162.5·118.0px, 영문 설명 131.1·82.3·163.8·188.7·140.2·179.6·199.8·316.2px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 390.4·616.6px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 461.2·397.0·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#48 배치**: 패널 y 334~718, 아트 첫 물체(동백 꽃잎·솔가지 끝)는 pin y≈732 → **간격 14px**(겹침 0, `_boundary48.png` 확인). 정물 밑동은 pin y≈1233까지이고 하단 페이드(1150→1210)로 접시·테이블 아래쪽이 자연스럽게 지워진다(`_bottom48.png` 확인). 배지(y 1218~1282)와 겹침 0. 세로 구분선 y 372~650, 가로 구분선 2~4행 머리 위.
- **236×354 축소 가독성**: #47 헤드라인·한글 줄·패널 제목·여덟 항목 제목(예식 시간·보증인원·식사·피로연·주차·셔틀·꽃·장식·음향·영상·대기실·편의·계약금·취소)·배지·하단 첫 줄이 읽힘. #48 헤드라인·한글 줄·패널 제목·여덟 항목 제목(시부모님·시아주버니·시동생·시누이·장인·장모·처형·처제·처남·동서)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #47 아트는 빈 클립보드 체크 카드·놋쇠 열쇠·빈 접지 리플릿·금 만년필·흰 동백·솔 화병·진홍 리본만, #48 아트는 빈 접지 카드 두 장(리본 묶음)·흰 찻잔 두 잔·흰 떡 접시·금 만년필·흰 동백·솔 화병만 그려져 있다. 손·사람 없음(기형 0건). 빈 카드·리플릿은 글자 없이 비어 있다.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb47.png`·`_thumb48.png`·`_panelcrop47.png`·`_panelcrop48.png`·`_boundary47.png`·`_boundary48.png`·`_bottom47.png`·`_bottom48.png` — 스크립트가 `/tmp`에 출력)은 확인용으로만 쓰고 커밋하지 않는다.

---

## 6. 금지어 grep 0건 확인표 (2026-12-29)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #47·#48 제목·설명(영문/한글)·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문.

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
| `paebaek`/`pyebaek` 단독 표기 | 두 표기 중 하나만 있는 줄 | 해당 없음(핀 이미지 언급 0) | 해당 없음(이 문서 §3 표의 폐백(PAEBAEK · PYEBAEK) 표기는 모두 병기) | 해당 없음(언급 0) |
| `Romanisation` 혼용 | `(?i)romanis` | 0 | 0 | 0 |
| 필수: `NO CANVA · WE TYPESET IT FOR YOU` | 이미지 배지 | 있음(두 핀 배지) | 있음(두 핀 설명 `No Canva`) | 있음(디스클로저 댓글) |

---

## 7. 핵심 파일 경로

- `promo/etsy/pin-47-korean-wedding-venue-questions-checklist.png` (핀 #47, 1000×1500, 1,056,358 bytes)
- `promo/etsy/pin-48-korean-wedding-in-law-titles-guide.png` (핀 #48, 1000×1500, 1,013,765 bytes)
- `promo/etsy/source/compose_pin47.py` (12,221 bytes) · `promo/etsy/source/compose_pin48.py` (12,169 bytes) (재출력용)
- `promo/etsy/source/korean-wedding-venue-questions-art.png` (1,186,687 bytes) · `promo/etsy/source/korean-in-law-titles-art.png` (1,170,943 bytes) (아트 원본)
- `promo/etsy/etsy_promo_pin47_pin48_2026-12-29.md` (이 문서)
