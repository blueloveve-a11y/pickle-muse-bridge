# Etsy `SeoulWeddingPaper` — Pinterest 핀 #39·#40 + 커뮤니티 홍보글 패키지 (2026-12-27)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-27 (세컨드 폰 11:40 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(이번 두 핀·본문 모두 사용 안 함) · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **`paebaek`/`pyebaek`은 항상 두 표기 병기**(핀 #40 패널·설명·커뮤니티 글) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-39-korean-wedding-invitation-rsvp-wording.png` | **핀 #39** — Korean Wedding Invitation & RSVP Wording (한영 청첩장 문구 + RSVP 회신 카드 샘플) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-40-korean-wedding-attire-hanbok-guide.png` | **핀 #40** — Korean Wedding Attire & Hanbok Guide (전통 혼례 복식 — 활옷·원삼·사모관대·오늘날 한복) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/korean-wedding-invitation-art.png` | 핀 #39 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/korean-wedding-attire-art.png` | 핀 #40 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin39.py` | 핀 #39 조판 스크립트 (패널·청첩장 샘플 카드 + RSVP 카드 + 메모) | Pillow |
| `promo/etsy/source/compose_pin40.py` | 핀 #40 조판 스크립트 (패널·복식 4종 2열 2행) | Pillow |
| `promo/etsy/etsy_promo_pin39_pin40_2026-12-27.md` | 이 문서 | — |

### 만든 방식
- **핀 #39**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 진홍·금 이중 테두리의 **빈 아이보리 청첩장 카드**, 붉은 밀랍 인장으로 봉한 아이보리 봉투, 옥 구슬이 달린 진홍 실크 노리개 술, 붉은 인주 위에 놓인 나무 도장, 금색 만년필, 흰 동백과 홍매화 가지를 꽂은 흰 도자기 화병, 놋쇠 접시에 담긴 대추와 밤. 세로 3:4(864×1152), 상단 절반은 빈 한지(아트 첫 물체 y=510 → pin y≈757). 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~738)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **청첩장 문구 샘플 카드**(INVITATION · 청첩장 — 도윤 & 수아 · DOYUN & SUA / 저희 두 사람이 하나가 되려 합니다 / We're getting married — and we would love for you to be there. / 2027.09.18 SAT 12:00 · 서울 한옥 하우스 · HANOK HOUSE, SEOUL / 함께해 주시면 큰 기쁨이겠습니다 · It would be our joy to share the day with you.)와 **RSVP 회신 카드 샘플**(RSVP · 회신 — 참석 여부를 9월 4일까지 알려 주세요 / Kindly reply by September 4 / □ 참석합니다 Yes, I'll be there □ 참석이 어렵습니다 Sorry, I can't make it / 성함 Name · 동반 인원 Guests), 그 아래 메모 두 줄을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1215).
- **핀 #40**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물을 **한 줄로 나란히** 놓은 전통 혼례복: 꽃·나비를 수놓은 진홍 활옷, 색동 소매가 있는 초록 원삼, 아이보리 저고리와 다홍 치마, 흉배와 검은 사모가 놓인 남색 단령, 진홍 술 노리개, 붉은 끈이 달린 금 비녀, 꽃 수놓은 아이보리 꽃신. 세로 3:4(864×1152), 상단 절반은 빈 한지(아트 첫 물체 y=565 → pin y≈875, 마지막 물체 y=1070 → pin y≈1137). 1차 생성 아트는 옷을 두 줄(상단 pin y 821~1104, 하단 pin y 1116~1405)로 커다랗게 그려서 **아래 줄 절반이 하단 페이드(1150~)에 가려지는 문제**가 있어, 정물 전체가 47~72% 높이의 한 줄 띠 안에 들어오도록 다시 생성한 아트를 사용했다. 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(y 334~716)에는 **전통 혼례 복식 네 가지**(01 활옷 HWAROT · 02 원삼 WONSAM · 03 사모관대 SAMOGWANDAE · 04 오늘날 TODAY)를 2열 2행으로 넣고, 각각 번호·한글 이름·로마자·한글 설명 두 줄·영문 설명 두 줄을 두었다. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #39 — `pin-39-korean-wedding-invitation-rsvp-wording.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Invitation & RSVP`
- 한글 `한영 청첩장 문구 · RSVP 회신 카드 가이드`
- 캡션 `INVITATION WORDING · RSVP CARD · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 1 `청첩장 문구 샘플 · INVITATION WORDING`
  - `INVITATION · 청첩장`
  - `도윤 & 수아 · DOYUN & SUA`
  - `저희 두 사람이 하나가 되려 합니다`
  - `We're getting married — and we would love for you to be there.`
  - `2027.09.18 SAT 12:00 · 서울 한옥 하우스 · HANOK HOUSE, SEOUL`
  - `함께해 주시면 큰 기쁨이겠습니다 · It would be our joy to share the day with you.`
- 패널 제목 2 `RSVP 회신 카드 샘플 · RSVP CARD`
  - `RSVP · 회신`
  - `참석 여부를 9월 4일까지 알려 주세요`
  - `Kindly reply by September 4`
  - `□ 참석합니다 Yes, I'll be there` / `□ 참석이 어렵습니다 Sorry, I can't make it`
  - `성함 Name ______________   ·   동반 인원 Guests __________`
- 메모 두 줄
  - `문구는 예시입니다 — 이름·날짜·장소를 주시면 한글·영문으로 다시 조판합니다.`
  - `Sample wording — send your names, date and venue and we typeset both languages for you.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Invitation & RSVP Wording Guide` / `INVITATION WORDING · RSVP CARD · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #40 — `pin-40-korean-wedding-attire-hanbok-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Attire & Hanbok Guide`
- 한글 `전통 혼례 복식 — 활옷 · 원삼 · 사모관대 · 한복`
- 캡션 `HWAROT · WONSAM · SAMOGWANDAE · HANBOK · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `전통 혼례 복식 네 가지 · WEDDING ATTIRE`
  - `01 활옷 HWAROT` — `신부가 입는 붉은 비단 예복 — 모란·연꽃·나비를` / `수놓아 새 삶의 복을 빕니다` / `The bride's deep red silk robe, embroidered with` / `peonies, lotus and butterflies for a blessed life.`
  - `02 원삼 WONSAM` — `초록 바탕에 색동 소매와 흰 한삼을 단 예복 —` / `족두리와 함께 씁니다` / `A green ceremonial robe with striped sleeves and` / `long white cuffs, worn with a jokduri headpiece.`
  - `03 사모관대 SAMOGWANDAE` — `신랑의 관복 차림 — 사모(검은 관)·단령(둥근 깃` / `옷)·각대(허리띠)·목화(검은 장화)` / `The groom's official-style dress: black gauze hat,` / `round-collar robe, belt and tall black boots.`
  - `04 오늘날 TODAY` — `예식 뒤 폐백(PAEBAEK · PYEBAEK)에서 활옷·단령을` / `입기도 합니다 — 지방·집안마다 다릅니다` / `Today many couples change into hwarot and dallyeong` / `for paebaek / pyebaek, the bows to the elders.`
- 메모 두 줄
  - `조선 시대에는 혼례날만큼은 공주와 부마의 예복을 입을 수 있었습니다 · 지역·집안에 따라 다릅니다.`
  - `In Joseon, a wedding day let ordinary couples dress like a princess and a royal son-in-law — customs differ by family.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Traditional Korean Wedding Attire & Hanbok Guide` / `HWAROT · WONSAM · SAMOGWANDAE · HANBOK · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#38과 겹치지 않게 한 것 (추천안 교체 사유 포함)

브리프의 추천 테마 2안(폐백 차림·소품 가이드 / 칠순·팔순 상차림·인사말·감사장 또는 양가 부모님 감사장·혼주 인사)을 기존 핀 #1~#38과 먼저 전수 대조했다. **두 추천안 모두 기존 핀과 겹쳐 제외**하고, 브리프가 예시로 든 대체 테마 중 **한영 청첩장 문구·RSVP 가이드(#39)** 를 채택했고, #40은 브리프의 두 번째 대체 예시(상견례·일정 체크리스트 / 기프트·보자기 택)마저 기존 핀과 겹쳐, 기존 핀에 전혀 없는 **전통 혼례 복식·한복 가이드(#40)** 로 확정했다.

| 추천안 / 확정 | 대조 결과 | 결정 |
|---|---|---|
| **추천 1** 폐백(PAEBAEK · PYEBAEK) 차림/소품 한영 가이드 (대추·밤·육포·약과 의미) | 폐백은 이미 **네 개 핀**이 다룬다 — #9(폐백 가이드) · #16(2027 봄 웨딩 폐백 가이드) · #22(폐백 절 순서 3단계·덕담 포켓 가이드) · #37(전통 혼례 네 가지 예의 04 폐백 PAEBAEK · PYEBAEK). 게다가 "폐백 단독이 아닌 한영 예식 문구 연결"을 요구해도 #36(혼례 용어집·폐백 포함)과 겹친다. | 기존과 겹쳐 제외 |
| **추천 2a** 칠순·팔순(고희·산수연) 상차림·인사말/감사장 한영 체크리스트 | #32 `Chilsoon & Palsoon Invitation Set, Korean 70th & 80th Birthday Cards`가 70·80 잔치 초대·카드 세트를 이미 다루고, #21 `Hwangap & Chilsoon Birthday Table & Toast: Korean & English 60th 70th Birthday Guide`가 생신상 차림·가족 토스트를, #18 `Hwangap & Chilsoon Tribute Card`가 감사장을 다룬다. | 기존과 겹쳐 제외 |
| **추천 2b** 양가 부모님 감사장·혼주 한영 인사 문구 | #24(양가 부모님 한영 감사장 — 결혼식·환갑·칠순) · #11(양가 부모님 신년 감사장·축사 카드) · #15(설날 부모님 감사장) · #35(혼주 인사말·축사 한영 카드)와 정면으로 겹친다. | 기존과 겹쳐 제외 |
| **대체 예시 ①** 상견례 / 혼례 일정·준비 체크리스트 | #34 `Korean Sanggyeonrye Guide & Place Cards`(상견례) · #28 `Family Celebration Planning Timeline`(준비 타임라인 체크리스트) · #27(현대식 식순지)과 겹친다. | 기존과 겹쳐 제외 |
| **대체 예시 ②** 한영 기프트 / 보자기 택·메시지 카드 | #31 `Korean Wedding Bojagi & Gift Wrapping Guide`가 한영 선물 태그(예단·함·답례품)와 보자기 포장을, #26이 `Baek-il & Doljanchi Thank-You Favor Tags`를 다룬다. | 기존과 겹쳐 제외 |
| **대체 확정 #39** 한영 청첩장 문구 · RSVP 회신 카드 가이드 (Korean Wedding Invitation & RSVP Wording) | #1~#38에 **결혼(청첩장) 초대 문구·RSVP** 를 다룬 핀이 없다. #30은 **돌잔치·백일 초대장**뿐이고, #25는 혼인서약서, #35는 인사말·축사 카드, #27은 식순지다. `rsvp`·`invitation wording`·`청첩장`이 헤드라인·태그에 처음 등장한다. | **채택 (#39)** |
| **대체 확정 #40** 전통 혼례 복식 · 한복 가이드 (Korean Wedding Attire & Hanbok Guide) | #1~#38에 **혼례복(활옷·원삼·사모관대·한복)** 을 다룬 핀이 0건이다. #37은 예법(절차), #36은 용어, #31은 보자기·선물 포장이고, `hanbok`은 #12·#14·#28·#30·#10의 곁가지 언급(아기·조부모 한복 준비, 아기 한복 저고리 아트)에만 나온다. 혼례복 자체를 설명한 핀은 없다. | **채택 (#40)** |

| 기존 핀 | 기존 | #39·#40이 다르게 간 지점 |
|---|---|---|
| #30 돌잔치·백일 한영 초대장 | 아기 백일·돌잔치 초대장 샘플 | **#39**는 **결혼 청첩장** 문구 + **RSVP 회신 카드**(참석/불참 체크·성함·인원) — 아기 의례와 무관 |
| #25 한영 혼인서약서 카드 | 신랑·신부가 읽는 서약 원고 | #39는 하객에게 보내는 **청첩장·회신 카드** — 서약 문구 없음 |
| #35 혼주 인사말·축사 카드 | 예식 당일 인사·축사 | #39는 예식 전 발송하는 초대 문구와 회신 — 축사 없음 |
| #27 한영 식순지·테이블/웰컴 사인 | 예식 당일 식순·사인 | #39는 예식 전 청첩장·RSVP — 식순·사인 없음 |
| #38 방명록 사인·축하 메시지 카드 | 하객이 쓰는 방명록·덕담 카드 | #39는 하객에게 **회신을 요청하는** RSVP 카드 — 방명록·덕담 없음 |
| #37 전통 혼례 예법(전안례·교배례·합근례·폐백) | 예식 절차와 뜻 | **#40**은 절차가 아니라 **옷차림**(활옷·원삼·사모관대) — 예법 순서 없음 |
| #36 한영 전통 혼례 용어집 | 용어 8개 정의 | #40은 용어 정의가 아니라 복식 4종의 **형태·소재·착용법** — 용어 목록 없음 |
| #31 보자기·예단·함·답례품 포장 가이드 | 포장 4단계·선물 태그 | #40은 포장·선물 태그와 무관 — 복식만 |
| #12·#14·#28·#30·#10 백일·돌잔치·밀스톤 핀 | 아기 한복 준비, 아기 한복 저고리 아트 | 두 핀 모두 아기 의례와 무관 — `dol` 계열 표기 자체가 없음 |
| #16·#22·#9·#37 폐백 핀 | 폐백 절차·덕담·포켓 가이드 | #40의 04 항목은 "오늘날 폐백에서 활옷·단령을 입기도 합니다" 한 줄 소개만(PAEBAEK · PYEBAEK 병기) — 절차·덕담 없음 |
| (기존 없음) 청첩장 문구·RSVP / 혼례복·한복 | — | **새 테마 2종**: `rsvp card`·`invitation wording`과 `hwarot`·`wonsam`·`samogwandae`가 처음으로 헤드라인에 등장 |

---

## 1. 핀 #39 — Korean Wedding Invitation & RSVP Wording

**이미지**: `promo/etsy/pin-39-korean-wedding-invitation-rsvp-wording.png`

**제목 (83자 / 100자 이내)**
```
Korean Wedding Invitation & RSVP Wording, Bilingual Korean English Cards, Printable
```

**설명 (446자 / 500자 이내)**
```
Korean and English wording for a wedding invitation and an RSVP reply card in one guide: a sample invitation with names, a greeting line, date and venue, and an RSVP card that asks guests to reply by a date, tick attend or cannot attend, and leave their name and guest count. Send your names, date, venue and wording; we typeset both languages for you. No Canva, no editing app. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #37이 5/8, #38이 5/13에 간 보드. 5/18 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**발행 예정일**
- **2027-05-18 (화)** — #38(5/13 목)과 5일 간격. 봄 웨딩 시즌 막판 + 가을 웨딩 시즌(9~10월) 초대장 준비 수요. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `wedding invitation` | 18 | 8 | `rsvp wording` | 12 |
| 2 | `korean wedding` | 14 | 9 | `korean couple` | 13 |
| 3 | `rsvp card` | 9 | 10 | `printable wedding` | 17 |
| 4 | `korean invitation` | 17 | 11 | `wedding stationery` | 18 |
| 5 | `bilingual wedding` | 17 | 12 | `korean american` | 15 |
| 6 | `korean english` | 14 | 13 | `no canva` | 8 |
| 7 | `wedding wording` | 15 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 151자)**
```
#koreanwedding #weddinginvitation #rsvpcard #invitationwording #bilingualwedding #koreanenglish #koreanweddinginvitation #청첩장 #한영청첩장 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(446자)에 해시태그(151자)를 그대로 붙이면 597자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(378자) 아래 짧은 해시태그 세트(107자)를 붙이면 485자로 500자 안에 든다 — `#koreanwedding #weddinginvitation #rsvpcard #bilingualwedding #koreanenglish #청첩장 #한영청첩장 #seoulweddingpaper`

**ALT 텍스트**
```
Korean wedding invitation and RSVP wording pin: watercolor still life on warm hanji — a blank ivory invitation card with a thin crimson and gold double border, a cream envelope closed with a red wax seal, a crimson silk norigae tassel with a jade bead, a carved wooden seal stamp resting on a red ink pad, a gold fountain pen, a white porcelain vase of white camellias and red plum blossom, and a brass dish of jujubes and chestnuts — under a cream guide panel titled 청첩장 문구 샘플 · INVITATION WORDING with a sample invitation: INVITATION · 청첩장 — 도윤 & 수아 · DOYUN & SUA — 저희 두 사람이 하나가 되려 합니다 — We're getting married — and we would love for you to be there. — 2027.09.18 SAT 12:00 · 서울 한옥 하우스 · HANOK HOUSE, SEOUL — 함께해 주시면 큰 기쁨이겠습니다 · It would be our joy to share the day with you.; then RSVP 회신 카드 샘플 · RSVP CARD with a sample reply card: RSVP · 회신 — 참석 여부를 9월 4일까지 알려 주세요 — Kindly reply by September 4 — □ 참석합니다 Yes, I'll be there □ 참석이 어렵습니다 Sorry, I can't make it — 성함 Name · 동반 인원 Guests — a note 문구는 예시입니다 — 이름·날짜·장소를 주시면 한글·영문으로 다시 조판합니다. / Sample wording — send your names, date and venue and we typeset both languages for you., headline Korean Wedding Invitation & RSVP, 한영 청첩장 문구 · RSVP 회신 카드 가이드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 초대장·회신 카드는 봄 웨딩 시즌(3~5월) 막판과 가을 웨딩 시즌(9~10월) 준비에 모두 통하는 소재. **5/18(화)** 발행을 권한다(#38 5/13과 5일 간격). 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(청첩장 문구 1종·RSVP 회신 카드 1종·한글/영문 병기·로마자·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(청첩장·RSVP 구성)**: 국내 청첩장은 통상 **인사말·신랑 신부와 혼주(양가 부모님) 성함·예식 일시(요일·시간)·장소(예식장·층·홀)·오시는 길**을 담고, 모바일 청첩장에는 **참석 여부 회신·마음 전하실 곳**이 더해진다. 혼주 표기는 전통적으로 "아버지·어머니 성함의 장남/차녀 이름" 순으로 적고 신랑 측을 먼저 쓰지만 최근에는 두 사람 이름만 쓰거나 순서를 양가가 정하기도 한다. 참석 여부 회신은 "식사 준비를 위해 ○월 ○일까지 참석 여부를 알려 주세요"처럼 **이유와 마감일을 함께** 적으면 회신이 잘 온다고 안내된다(2026-12-27 교차 확인: mosim.oncommit.co.kr/m/guide/complete `청첩장 문구 완벽 가이드`, qrinvites.com/ko/blog/wedding-invitation-wording `청첩장 문구 모음`, birevet.com/ko/blog/cheongcheopjang-munggu `청첩장 문구 모음`). 핀의 문구·이름(`도윤 & 수아`)·날짜(`2027.09.18 SAT`, 2027-09-18은 토요일)·장소(`서울 한옥 하우스 · HANOK HOUSE, SEOUL`)·마감일(`9월 4일`, 2027-09-04는 토요일)은 모두 **예시**이며, 핀 메모에 "문구는 예시입니다 — 이름·날짜·장소를 주시면 한글·영문으로 다시 조판합니다"라고 명시했다.
- 로마자 표기는 국어의 로마자 표기법(Revised Romanization)을 따랐다(도윤 Doyun, 수아 Sua). 미국식 영어 철자를 썼다(색·로마자 표기 혼용 없음).
- 예단(YEDAN: 신부 측→신랑 측)·함(HAM: 신랑 측→신부 측) 표기는 이번 핀·문서 본문에 등장하지 않는다(방향 오기 0건).
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #40 — Korean Wedding Attire & Hanbok Guide

**이미지**: `promo/etsy/pin-40-korean-wedding-attire-hanbok-guide.png`

**제목 (84자 / 100자 이내)**
```
Korean Wedding Attire & Hanbok Guide, Hwarot Wonsam Samogwandae, Bilingual Printable
```

**설명 (480자 / 500자 이내)**
```
Traditional Korean wedding attire in one bilingual guide: hwarot, the bride's deep red embroidered robe; wonsam, the green robe with striped sleeves and a jokduri; samogwandae, the groom's black gauze hat, round-collar robe, belt and boots; and the hanbok couples wear today for paebaek / pyebaek, the bows to the elders. Korean above, English below. Send your names and wording; we typeset it for you. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #39가 5/18에 간 보드. 5/23 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**발행 예정일**
- **2027-05-23 (일)** — #39(5/18 화)와 5일 간격. 봄 웨딩 시즌 마무리·가을 웨딩 시즌(9~10월) 준비. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean hanbok` | 13 | 8 | `korean wedding dress` | 20 |
| 2 | `korean wedding` | 14 | 9 | `bilingual wedding` | 17 |
| 3 | `hanbok guide` | 12 | 10 | `korean english` | 14 |
| 4 | `hwarot` | 6 | 11 | `korean tradition` | 16 |
| 5 | `wonsam` | 6 | 12 | `korean culture` | 14 |
| 6 | `wedding hanbok` | 14 | 13 | `no canva` | 8 |
| 7 | `traditional hanbok` | 18 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 134자)**
```
#koreanwedding #hanbok #hwarot #wonsam #samogwandae #koreanweddingattire #bilingualwedding #koreanenglish #한복 #전통혼례 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(480자)에 해시태그(134자)를 그대로 붙이면 614자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(412자) 아래 짧은 해시태그 세트(81자)를 붙이면 493자로 500자 안에 든다 — `#koreanwedding #hanbok #hwarot #wonsam #bilingualwedding #koreanenglish #한복 #전통혼례`

**ALT 텍스트**
```
Korean wedding attire and hanbok guide pin: watercolor still life on warm hanji — a neat row of folded traditional Korean wedding garments: a deep crimson bridal robe embroidered with white blossoms and butterflies, a green ceremonial robe with multicolored striped sleeve ends, an ivory hanbok jacket with a crimson skirt, a navy round-collar groom's robe with an embroidered chest badge and a black gauze hat resting on it, a small silk pendant with a crimson tassel, a gold hairpin with a red ribbon, and ivory flower-embroidered shoes — under a cream guide panel titled 전통 혼례 복식 네 가지 · WEDDING ATTIRE listing four entries in two columns: 01 활옷 HWAROT — 신부가 입는 붉은 비단 예복 — 모란·연꽃·나비를 수놓아 새 삶의 복을 빕니다 / The bride's deep red silk robe, embroidered with peonies, lotus and butterflies for a blessed life.; 02 원삼 WONSAM — 초록 바탕에 색동 소매와 흰 한삼을 단 예복 — 족두리와 함께 씁니다 / A green ceremonial robe with striped sleeves and long white cuffs, worn with a jokduri headpiece.; 03 사모관대 SAMOGWANDAE — 신랑의 관복 차림 — 사모(검은 관)·단령(둥근 깃 옷)·각대(허리띠)·목화(검은 장화) / The groom's official-style dress: black gauze hat, round-collar robe, belt and tall black boots.; 04 오늘날 TODAY — 예식 뒤 폐백(PAEBAEK · PYEBAEK)에서 활옷·단령을 입기도 합니다 — 지방·집안마다 다릅니다 / Today many couples change into hwarot and dallyeong for paebaek / pyebaek, the bows to the elders. — a note 조선 시대에는 혼례날만큼은 공주와 부마의 예복을 입을 수 있었습니다 · 지역·집안에 따라 다릅니다. / In Joseon, a wedding day let ordinary couples dress like a princess and a royal son-in-law — customs differ by family., headline Korean Wedding Attire & Hanbok Guide, 전통 혼례 복식 — 활옷 · 원삼 · 사모관대 · 한복, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌 마무리와 가을 웨딩 시즌 준비에 맞는 복식 가이드. **5/23(일)** 발행을 권한다(#39 5/18과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(복식 4종 안내 카드 1종·한글/영문 병기·로마자·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(혼례복 재확인)**: 조선 시대에는 혼례날만큼은 신분을 넘어 공주·부마의 예복을 입게 허락하는 **섭성(攝盛)** 관례가 있었다. ① **활옷(Hwarot)** — 붉은 비단 위에 길상무늬를 수놓은 신부 예복. 모란·연꽃·나비·봉황·물결·바위 무늬와 길상어문을 수놓고, **화관**을 함께 썼다. 궁중 **홍장삼**에서 유래했으며 민간에서도 입었다. ② **원삼(Wonsam)** — 신부 예복으로, 민간에서는 **초록 원삼**을 주로 입었고 **색동 소매와 흰 한삼(소매 끝 연장)** 이 달리며 **족두리**와 함께 썼다. ③ **사모관대(Samogwandae)** — 신랑의 관복 차림: **사모**(검은 관)·**단령**(둥근 깃 관복)·**각대**(허리띠)·**목화**(검은 장화), 가슴·등에 **흉배**를 달았다. ④ 오늘날에는 서구식 예식을 올린 뒤 **폐백(Paebaek / Pyebaek)** 에서 신랑은 단령, 신부는 활옷으로 갈아입고 어른들께 절을 올리는 방식이 일반화되었다(2026-12-27 교차 확인: 한국민속대백과사전 `혼례복` folkency.nfm.go.kr/topic/detail/7265, `활옷` folkency.nfm.go.kr/topic/detail/12242, 국립민속박물관 한국문화상자 `혼례복` nfm.go.kr/k-box/ui/hanbok/wedding.do, 한국민속대백과사전 영문 `Hollyebok` folkency.nfm.go.kr/en/topic/detail/7265). 지역·집안에 따라 다를 수 있다는 점을 핀 하단 메모에 명시했다.
- 로마자 표기는 국어의 로마자 표기법(Revised Romanization)을 따랐다(활옷 hwarot, 원삼 wonsam, 사모관대 samogwandae, 족두리 jokduri, 단령 dallyeong, 한복 hanbok, 한삼 hansam). 미국식 영어 철자를 썼다.
- 예단(YEDAN: 신부 측→신랑 측)·함(HAM: 신랑 측→신부 측) 표기는 이번 핀·문서 본문에 등장하지 않는다(방향 오기 0건).
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#40)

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
| 4/28(수) | #35 혼주 인사말·축사 한영 카드 | 샵 홈 | #34와 5일 간격. 봄 웨딩 시즌 — 인사·축사 |
| 5/3(월) | #36 한영 전통 혼례 용어 미니 가이드 | 샵 홈 | #35와 5일 간격. 봄 웨딩 시즌 — 용어 안내 |
| 5/8(토) | #37 전통 혼례 식순 가이드 (전안례·교배례·합근례·폐백) | 샵 홈 | #36과 5일 간격. 봄 웨딩 시즌 — 전통 예법 |
| 5/13(목) | #38 결혼식 방명록 사인·축하 메시지 카드 | 샵 홈 | #37과 5일 간격. 봄 웨딩 시즌 — 방명록 |
| **5/18(화)** | **#39 한영 청첩장 문구·RSVP 회신 카드 가이드** | 샵 홈 | #38과 5일 간격. 봄 웨딩 시즌 막판·가을 웨딩 초대장 준비 |
| **5/23(일)** | **#40 전통 혼례 복식·한복 가이드 (활옷·원삼·사모관대)** | 샵 홈 | #39와 5일 간격. 봄 웨딩 시즌 마무리·가을 웨딩 준비 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38·#39·#40은 가을 웨딩 시즌(9~10월)에, #32는 가을(9~10월)에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `paebaek`/`pyebaek`은 항상 병기 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican` · `r/korea` · `r/wedding`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 5/18 #39 발행과 같은 주.
**제목**
```
Bilingual wedding invitation — what goes on the Korean side, and what goes on the English side?
```
**본문**
```
For couples sending one invitation that has to be read in Korean by grandparents and in English by friends: what actually goes on each side?

On the Korean side, our sample card carries the greeting line, both names, the date with the weekday, and the venue with the hall. The English side says the same thing in one clean sentence — and a separate RSVP card does the rest: reply by a date, tick attend or cannot attend, and write your name and guest count.

Two things I keep wondering about:
- Do you put both families' parents' names on the Korean side, or only the couple's names?
- On the English side, do you keep the parents' names, or leave them out for a shorter card?

Curious what other bilingual couples did — and whether you added a separate RSVP card with a reply date, or left replies to text messages.
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 벤더 자기홍보 규칙이 따로 있으니 **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고**, 메인에는 질문 중심으로 올린다. `r/AsianAmerican`에 올릴 경우 제목을 `Bilingual wedding invitations — Korean side vs English side?`로 바꿔 같은 본문을 쓴다. `r/korea`에 올릴 경우 제목을 `For bilingual couples: how did you split a Korean-English wedding invitation?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. `paebaek`/`pyebaek` 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — wedding invitation and RSVP wording cards are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "our sample card", "I keep wondering" 같은 일반적 서술만 사용하고, 실제 손님 사례를 만들지 않았다.

### 글 2 — Facebook 국제커플·한인 가족 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-40-korean-wedding-attire-hanbok-guide.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 5/23 #40 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
A small thing that helped guests at a bilingual Korean wedding: one page in both languages that says what the couple is wearing.

At a traditional ceremony the bride wears hwarot (활옷), a deep red silk robe embroidered with peonies, lotus and butterflies, with a flower crown; the groom wears samogwandae (사모관대) — black gauze hat, round-collar robe, belt and tall black boots. Many couples today marry in a dress and suit, then change into hwarot and dallyeong for paebaek / pyebaek, the first deep bows to the elders.

If grandparents grew up with these clothes and friends from abroad have never seen them, a one-line caption in both languages saves a lot of whispering.

Did you wear hanbok at your wedding — for the ceremony, or only for the bows to the elders?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English celebration paper for a living — bilingual Korean wedding guides like this one are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 복식 설명은 공개 자료(한국민속대백과사전·국립민속박물관)로 확인한 내용만 썼다. `dol` 단독 표기 없음. `paebaek / pyebaek`은 병기.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-27)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop39.png`·`_panelcrop40.png`), 경계 크롭(`_boundary39.png`·`_boundary40.png`), 236×354 썸네일(`_thumb39.png`·`_thumb40.png`)로 재확인했다.
- 1차 렌더 후 다듬은 것 — **#39**: 메모 두 줄이 패널 밖(y 722·738)에 있어 매화 가지 끝(pin y≈757)과 거의 붙었다. 패널을 334~738로 늘리고 카드 높이를 조금 줄여(청첩장 카드 376~540, RSVP 카드 580~692) 메모를 패널 안(y 702·718)으로 옮겼다. RSVP 카드 아래 여백을 채우려 `성함 Name · 동반 인원 Guests` 줄을 넣었다. 재렌더 후 패널-아트 간격 19px(패널 끝 738 → 아트 첫 물체 757), 겹침 0. **#40**: 1차 아트가 옷을 두 줄로 커다랗게 그려 아래 줄(원삼·한복·노리개·꽃신)이 하단 페이드(pin y 1150~)에 가려졌다(pin y 821~1405). 정물 전체가 47~72% 높이의 한 줄 띠 안에 들어오도록 아트를 **재생성**해, 모든 복식이 pin y 875~1137에서 온전히 보이고 페이드·배지 위에 들어오게 했다. 재렌더 후 겹침 0.
- **#39**: `Korean Wedding` 533.5px / `Invitation & RSVP` 572.0px(한도 900), 한글 줄 542.0px(한도 900), 캡션 492.0px(한도 880), 패널 제목 450.2·356.2px(한도 800), 청첩장 샘플 129.0·337.0·251.2·357.3·355.6·469.5px(한도 760), RSVP 샘플 71.0·271.0·154.8·376.5·305.4px(한도 780), 메모 360.4·436.2px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 642.0·517.8·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1380**). 패널(334~738)은 빈 한지 구간만 덮고, 아트 첫 물체(매화 가지 끝)는 pin y≈757에서 시작해 온전히 보인다(`_boundary39.png`로 확인, 간격 19px).
- **#40**: `Korean Wedding` 533.5px / `Attire & Hanbok Guide` 726.0px(한도 900), 한글 줄 587.8px(한도 900), 캡션 584.6px(한도 880), 패널 제목 445.2px, 번호 20.5·22.5·22.5·23.5px·제목 52.5·52.5·105.5·79.0px·로마자 51.0·51.0·90.0·39.0px(머리 조합 전부 ≤ 392 assert 통과), 한글 설명 277.2/157.8 · 262.0/125.0 · 275.4/195.8 · 322.8/240.2px(한도 392), 영문 설명 253.4/242.8 · 258.4/254.4 · 259.8/230.8 · 300.0/240.0px(한도 392), 메모 455.8·553.4px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 650.8·588.0·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1380**). 패널(334~716)은 빈 한지 구간만 덮고, 아트 첫 물체는 pin y≈875(패널과 간격 159px), 마지막 물체는 pin y≈1137로 하단 페이드(1150~)·배지(1218~) 위에 온전히 들어온다(`_boundary40.png`·원본으로 확인).
- **236×354 축소 가독성**: #39 헤드라인·한글 줄·`청첩장 문구 샘플 · INVITATION WORDING`·이름 줄·`RSVP 회신 카드 샘플 · RSVP CARD`·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘. #40 헤드라인·한글 줄·`전통 혼례 복식 네 가지 · WEDDING ATTIRE`·네 항목 이름(활옷·원삼·사모관대·오늘날)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #39 아트는 빈 청첩장 카드·밀랍 인장 봉투·노리개·도장·금펜·동백과 홍매화 화병·대추와 밤 접시만, #40 아트는 활옷·원삼·저고리와 치마·단령과 사모·노리개·비녀·꽃신만 그려져 있다. 손·사람 없음(기형 0건).
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb39.png`·`_thumb40.png`·`_panelcrop39.png`·`_panelcrop40.png`·`_boundary39.png`·`_boundary40.png`)은 확인용으로만 쓰고 커밋하지 않는다(스크립트가 재출력).

---

## 6. 금지어 grep 0건 확인표 (2026-12-27)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #39·#40 제목·설명·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문.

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
| `paebaek`/`pyebaek` 단독 표기 | 두 표기 중 하나만 있는 줄 | 0 (항상 `PAEBAEK · PYEBAEK` 병기) | 0 (항상 `paebaek / pyebaek` 병기) | 0 (항상 `paebaek / pyebaek` 병기) |
| `Romanisation` 혼용 | `(?i)romanis` | 0 | 0 (`Revised Romanization`) | 0 |
| 필수: `NO CANVA · WE TYPESET IT FOR YOU` | 이미지 배지 | 있음(두 핀 배지) | 있음(두 핀 설명 `No Canva`) | 있음(디스클로저 댓글) |

---

## 7. 핵심 파일 경로

- `promo/etsy/pin-39-korean-wedding-invitation-rsvp-wording.png` (핀 #39, 1000×1500)
- `promo/etsy/pin-40-korean-wedding-attire-hanbok-guide.png` (핀 #40, 1000×1500)
- `promo/etsy/source/compose_pin39.py` · `promo/etsy/source/compose_pin40.py` (재출력용)
- `promo/etsy/source/korean-wedding-invitation-art.png` · `promo/etsy/source/korean-wedding-attire-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin39_pin40_2026-12-27.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin37_pin38_2026-12-26.md`(#37·#38), `etsy_promo_pin35_pin36_2026-12-26.md`(#35·#36), `etsy_promo_pin33_pin34_2026-12-25.md`(#33·#34), `etsy_promo_pin31_pin32_2026-12-25.md`(#31·#32), `etsy_promo_pin29_pin30_2026-12-24.md`(#29·#30), `etsy_promo_pin27_pin28_2026-12-24.md`(#27·#28), `etsy_promo_pin25_pin26_2026-12-23.md`(#25·#26), `etsy_promo_pin23_pin24_2026-12-23.md`(#23·#24), `etsy_promo_pin21_pin22_2026-12-22.md`(#21·#22), `etsy_promo_pin19_pin20_2026-12-22.md`(#19·#20), `etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10), `etsy_january_pins_2026-12-16.md`(#8·#9)
- 즉시 등록용 리스팅 세트: `etsy-ready-pack/hwangap-70th-80th/listing.md`(환갑·칠순·팔순 세트), `etsy-ready-pack/doljanchi-set/`, `etsy-ready-pack/parents-appreciation-card/` (핀 #31~#40의 전용 리스팅 세트는 아직 없음)
