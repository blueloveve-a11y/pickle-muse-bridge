# Etsy `SeoulWeddingPaper` — Pinterest 핀 #51·#52 + 커뮤니티 홍보글 패키지 (2026-12-30)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-30 (세컨드 폰 17:35 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건** · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·free·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **폐백 언급 없음**(PAEBAEK · PYEBAEK 병기 규칙 해당 없음) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위, 최하단 URL 글자 끝 y=1376) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-51-korean-wedding-invitation-envelope-guide.png` | **핀 #51** — Korean Wedding Invitation Envelopes (청첩장 겉봉 쓰는 법·전하는 법 — 한영 봉투 안내) | 1000×1500 (2:3), RGB PNG, 1,162,915 bytes |
| `promo/etsy/pin-52-korean-wedding-six-rites-guide.png` | **핀 #52** — Korean Wedding Six Traditional Rites (전통 혼례 육례 六禮 — 첫 청혼 편지에서 본식까지) | 1000×1500 (2:3), RGB PNG, 1,016,915 bytes |
| `promo/etsy/source/korean-invitation-envelope-art.png` | 핀 #51 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/korean-six-rites-art.png` | 핀 #52 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin51.py` | 핀 #51 조판 스크립트 (패널·봉투 8칸 원형 번호 배지 2열 4행) | Pillow |
| `promo/etsy/source/compose_pin52.py` | 핀 #52 조판 스크립트 (패널·육례 6칸 원형 번호 배지 2열 3행) | Pillow |
| `promo/etsy/etsy_promo_pin51_pin52_2026-12-30.md` | 이 문서 | — |

> git에는 **완성 핀 PNG 2장 + 이 문서 1개 = 신규 3개 파일만** 스테이징한다. 아트 원본·조판 스크립트·검수용 크롭(`_thumb51.png`·`_panelcrop51.png`·`_boundary51.png`·`_bottom51.png`·`_zoom51.png`, `_thumb52.png`·`_panelcrop52.png`·`_boundary52.png`·`_bottom52.png`·`_zoom52.png`)은 로컬(`promo/etsy/source/`)에만 두고 커밋하지 않는다.

### 만든 방식
- **핀 #51**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: 금선 두른 **빈 크림 봉투 더미**, 한 장은 열려 **빈 크림 초대 카드**가 반쯤 나와 있고, **나무 밀랍 인장 스탬프**, **금 만년필**, 흰 동백과 솔가지, **진홍 실크 리본**이 밝은 나무 탁자 위에 놓인 모습. 세로 3:4 구도로 요청해 864×1152을 받았다(정물 띠 art y≈508~923). 아트를 1000×1333으로 확대해 **22px 위로 이동**(shift=−22, 상단 145px은 상단 빈 한지를 상하 반전해 이어 붙임)해 패널 아래 간격을 맞췄다(첫 정물 pin y=725, 패널 하단 718 → 간격 7px). 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~718)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **청첩장 봉투 8가지**를 **2열 4행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06 / 4행 07·08. 각 칸은 **원형 금선 번호 배지 + 한글 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).
- **핀 #52**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물 띠: **청홍실로 묶은 빈 크림 접지 편지**, **진홍 리본으로 묶은 빈 두루마리**, **꼭지 매듭을 얹은 진홍 보자기 선물 상자**, **벼루와 붓**, **흰 도자기 화병의 연분홍 매화 가지**가 밝은 나무 탁자 위에 놓인 모습. 864×1152(정물 띠 art y≈437~896) 아트를 1000×1333으로 확대해 **66px 아래로 이동**(shift=66, 상단 233px은 상단 빈 한지 반전으로 채움)해 매화 가지 끝(pin y=727)과 패널 하단(710) 사이 간격 17px을 만들었다. 상단 크림 베일(300→450, alpha 214). 패널(y 334~710)에는 **전통 혼례 육례 6가지**를 **2열 3행, 행 우선(왼쪽→오른쪽) 번호순**으로 넣었다: 1행 01(왼쪽)·02(오른쪽) / 2행 03·04 / 3행 05·06. 각 칸은 **원형 금선 번호 배지 + 한글·한자 제목 + 영문 라벨 + 한글 설명 + 영문 설명** 형식. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1210).

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것 — 최종 확정본)

**핀 #51 — `pin-51-korean-wedding-invitation-envelope-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Invitation Envelopes`
- 한글 `청첩장 겉봉 쓰는 법 · 전하는 법 — 한영 봉투 안내`
- 캡션 `ENVELOPE TITLES · MAILING · HAND DELIVERY · PRINTABLE`
- 패널 제목 `청첩장 봉투 8가지 · ADDRESSING THE ENVELOPE`
- 항목 (2열 4행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 — 왼쪽 열 위→아래 = 01·03·05·07, 오른쪽 열 위→아래 = 02·04·06·08)
  - `01 앞면 이름 RECIPIENT'S NAME` — `앞면 가운데에 받는 분 이름과 호칭을 크게` / `Write the recipient's name and title in the center of the front.`
  - `02 직함 WITH A TITLE` — `부장님·교수님처럼 직함으로 — 홍길동 부장님` / `If there is one, use the title — 홍길동 부장님, 박준호 선생님.`
  - `03 높임말 ONE HONORIFIC` — `'김민준 님'과 '귀하'는 한쪽만 씁니다` / `Use 님 or 귀하, never both — 님 for people you know, 귀하 for formal.`
  - `04 귀중 FOR A GROUP` — `부서·모임에는 '귀중' — ○○기획 인사팀 귀중` / `For a team or group, not a person — ○○기획 인사팀 귀중.`
  - `05 부부·가족 COUPLE & FAMILY` — `부부는 이름 나란히, 가족은 '댁' — 최영수 님 댁` / `Couples: two names side by side. Families: add 댁 — 최영수 님 댁.`
  - `06 보내는 사람 SENDER` — `뒷면 왼쪽 아래에 — 신랑 ○○○ · 신부 ○○○ 드림` / `On the back, lower left: 신랑 ○○○ · 신부 ○○○ 드림.`
  - `07 우편 발송 BY MAIL` — `보내는 주소는 왼쪽 위, 받는 분은 아래쪽에` / `Return address top left, recipient below, stamp top right, postal code last.`
  - `08 직접 전달 BY HAND` — `두 손으로, 이름이 받는 분 쪽으로 향하게` / `Offer with both hands, name facing the reader, and a short greeting.`
- 메모 두 줄
  - `국립국어원도 정해진 예법은 없다고 안내합니다 — 평소 불리는 이름과 호칭이 가장 무난합니다.`
  - `No official rule fixes envelope titles (National Institute of Korean Language) — the name they go by is the safest.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Invitation Envelope Guide` / `ENVELOPE TITLES · MAILING · HAND DELIVERY · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #52 — `pin-52-korean-wedding-six-rites-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Six Traditional Rites`
- 한글 `전통 혼례 육례 六禮 — 첫 청혼 편지에서 본식까지`
- 캡션 `SIX RITES · THEN AND NOW · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `전통 혼례 육례 6가지 · SIX RITES, THEN AND NOW`
- 항목 (2열 3행 · **행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06 — 왼쪽 열 위→아래 = 01·03·05, 오른쪽 열 위→아래 = 02·04·06)
  - `01 납채 納采 NAPCHAE · PROPOSAL` — `신랑 집에서 청혼서와 사주를 신부 집에 보냅니다` / `The groom's family sends a proposal letter and his birth date to the bride.`
  - `02 문명 問名 MUNMYEONG · THE NAME` — `신부의 이름과 생년월일을 묻는 절차입니다` / `The groom's family asks for the bride's name and birth date.`
  - `03 납길 納吉 NAPGIL · THE OMENS` — `혼인의 길흉을 점쳐 길하면 신부 집에 알립니다` / `The family reads the omens, and sends a good result to the bride's side.`
  - `04 납폐 納幣 NAPPYE · BETROTHAL` — `혼서지와 채단을 보내 혼인을 확정합니다` / `A betrothal letter and silk gifts seal the match — the forerunner of today's 함 box.`
  - `05 청기 請期 CHEONGGI · THE DATE` — `신랑 집에서 혼인 날을 청해 날짜를 정합니다` / `The groom's family asks for the wedding date — today's choice of a lucky day.`
  - `06 친영 親迎 CHINYEONG · FETCHING THE BRIDE` — `신랑이 신부 집에 가서 신부를 맞이합니다 — 오늘날 본식` / `The groom goes to the bride's house to welcome her — today's ceremony.`
- 메모 두 줄
  - `육례는 『의례』에 뿌리를 둔 절차로, 조선 시대에는 의혼·납채·납폐·친영으로 간추려 행했습니다. 넷째 절차는 납징(納徵)으로 적기도 합니다.`
  - `From the classic Book of Rites; by the Joseon period often kept in four steps — the fourth rite also appears as 납징 (納徵).`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Six Rites Guide` / `SIX RITES · THEN AND NOW · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#50과 겹치지 않게 한 것

2026-12-30 `git pull origin main` 뒤 `promo/etsy/`의 기존 핀 #1~#50(파일명 39장 + 초기 `pinterest-*.png` 7장)과 메타 문서 22종의 헤드라인·패널 제목·설명을 전수 대조했다. #1~#50은 폐백(PAEBAEK · PYEBAEK), 환갑·칠순·팔순, 백일·돌잔치·돌잡이, 설날 세배, 감사장, 3세대 번들, 상견례, 식순지·좌석·청첩장 문구·RSVP·메뉴·방명록·복식·용어·보자기·함·예단·혼주 인사말·사회자 멘트·화촉·반지·가족사진·당일 시간표·예식장 질문·시댁·처가 호칭·이름 표기·전통 혼례 상징·전통 혼례 네 가지 예까지 다뤘고, **청첩장을 봉투에 넣어 이름을 쓰고 우편·인편으로 전하는 법(봉투 호칭·보내는 사람·주소 배치·전달 예절)**과 **전통 혼례의 혼인 전 여섯 절차(육례: 납채·문명·납길·납폐·청기·친영)**를 다룬 핀은 0건이었다.

- **확정 #51 청첩장 봉투 안내 (Korean Wedding Invitation Envelopes)** — #39는 **초대 문구·RSVP 회신 카드**(초대장 안쪽 글), #49는 **사람 이름의 영문 표기 규칙**(성 먼저·붙임표·여권 표기·영문 어순·'님')이며, 봉투의 **겉면 호칭(님·귀하·직함·귀중·댁), 보내는 사람(드림), 우편 주소 배치(보내는 주소 왼쪽 위·받는 분 아래쪽·우표 오른쪽 위·우편번호 다섯 자리), 두 손 직접 전달**은 어느 핀에도 없다. #27 식순지·테이블 사인, #29 좌석 배치표·에스코트 카드는 봉투가 아니다. 앞선 회차에서 제외된 "하객 축하 봉투 예절"은 **하객이 내는 축하금 봉투**라 이번 #51(신랑·신부가 청첩장을 넣어 보내는 **초대장 봉투**)와 대상·내용이 다르다.
- **확정 #52 전통 혼례 육례 (Korean Wedding Six Traditional Rites)** — #37은 **결혼식 당일의 네 가지 예**(전안례·교배례·합근례·폐백 PAEBAEK · PYEBAEK)이고, #52는 **혼인 전 의혼·약혼 단계의 여섯 절차**(납채·문명·납길·납폐·청기·친영)로 절차 집합이 다르다(겹치는 이름 0). #41 함·예단 체크리스트는 **오늘날 보내는 방향·품목·시기**, #31 보자기·포장 가이드는 **포장법**이라, #52가 다루는 **육례의 유래와 순서, 오늘날 함·택일·본식으로 이어지는 지점**은 어느 핀에도 없다. #50 전통 혼례 상징은 **물건 8가지의 뜻**이고 절차·순서가 아니다. #36 용어 8개에 `혼례` 계열 낱말은 있으나 육례 절차는 없다.
- 검토 후 제외한 후보: ① 결혼식 하객 예절·드레스코드 — #40 복식·한복 가이드와 인접하고 #41·#42·#45 회차에 이미 제외된 전례. ② 하객 축하금 봉투 쓰는 법 — 한국어 명칭에 금지어 `축의`가 들어가고 금액이 화제가 되어 제외(#43·#44 회차 전례). ③ 결혼식 예산·스드메 체크리스트 — 숫자 금지 원칙과 충돌·영어권 접근성 낮음(#47·#48 회차 전례). ④ 결혼식 입장곡·플레이리스트·화환 — 종이 상품 연결이 약함. ⑤ 혼인신고 안내 — 법·제도 개정 위험과 상품 연결 약함. ⑥ 택일(결혼 날짜 고르기) 단독 핀 — #52 청기 항목과 겹치고 근거 자료가 분산되어 육례 안에 포함. ⑦ 한지 종이 안내 — 문화 교육은 가능하나 실용 인포그래픽 수요가 약함. ⑧ 신혼 첫 명절·집들이 — 계절·상품 연결 약함. ⑨ 백일·돌 떡 종류 — #17 돌상·#20 백일에 백설기·송편이 이미 들어감. ⑩ 회혼례·촌수·추석 차례 — #45·#48 회차 제외·계절 보류 전례 유지.

| 기존 핀 | 기존 | #51·#52가 다르게 간 지점 |
|---|---|---|
| #39 청첩장 문구·RSVP | 초대장 **안쪽 문구**와 회신 카드 | **#51**은 문구가 아니라 **겉봉 호칭·보내는 사람·주소 배치·전달 예절**. **#52**는 청첩장과 무관 |
| #49 이름 표기 가이드 | 사람 **이름의 영문 철자·순서** 규칙 | **#51**은 영문 철자가 아니라 **봉투 앞면·뒷면의 한국어 호칭과 배치**(님·귀하·직함·귀중·댁) |
| #27 식순지·테이블 사인 / #29 좌석·에스코트 | 식장 안 종이·좌석 | **#51**은 식장 밖 **봉투와 발송** |
| #37 전통 혼례 네 가지 예 | 당일 **전안례·교배례·합근례·폐백(PAEBAEK · PYEBAEK)** | **#52**는 **당일 이전**의 육례(납채·문명·납길·납폐·청기·친영) — 절차 이름이 하나도 겹치지 않음 |
| #41 함·예단 체크리스트 / #31 보자기·포장 | 오늘날 함·예단 **품목·방향·포장** | **#52**는 **육례라는 역사적 절차** 안에서 납폐가 오늘날의 함으로 이어지는 지점만 짚음 |
| #50 전통 혼례 상징 8가지 | 물건 8가지의 **뜻** | **#52**는 물건이 아니라 **여섯 의례 절차의 순서와 뜻** |
| (기존 없음) 청첩장 봉투 / 육례 | — | **새 테마 2종**: `wedding envelope`·`invitation envelope`·`envelope etiquette`와 `six rites`·`yukrye`·`betrothal`이 처음으로 헤드라인에 등장 |

---

## 1. 핀 #51 — Korean Wedding Invitation Envelopes (청첩장 봉투 한영 가이드)

**이미지**: `promo/etsy/pin-51-korean-wedding-invitation-envelope-guide.png`

**제목 (83자 / 100자 이내)**
```
Korean Wedding Invitation Envelope Guide, Bilingual Korean English Addressing Chart
```

**설명 — 영문 (453자 / 500자 이내)**
```
Addressing a Korean wedding invitation envelope? This bilingual guide walks through eight details: the recipient's name centered on the front, titles like 부장님 and 선생님, 님 or 귀하 (never both), 귀중 for a team, couples and families, the sender on the back, the postal layout with a 5-digit code, and handing it over with both hands. Send your guest list; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글**
```
청첩장 겉봉에 이름을 어떻게 쓸지 정리한 한영 안내입니다. 앞면 가운데에 받는 분 이름과 호칭, 부장님·선생님 같은 직함, 님과 귀하 중 하나만, 부서·모임에는 귀중, 부부는 두 이름·가족은 '댁', 뒷면 왼쪽 아래 보내는 사람, 보내는 주소 왼쪽 위·우편번호 다섯 자리, 두 손으로 직접 전하기까지 8가지. 명단을 보내 주시면 한글·영문 봉투 제목을 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #50이 7/12에 간 보드. 7/17 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-07-17 (토)** — #50(7/12 월)과 5일 간격. 여름 신혼·가을 웨딩 시즌(9~10월) 청첩장 제작·발송 시즌. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding` | 14 | 8 | `korean english` | 14 |
| 2 | `wedding envelope` | 16 | 9 | `korean stationery` | 17 |
| 3 | `invitation envelope` | 19 | 10 | `wedding stationery` | 18 |
| 4 | `envelope etiquette` | 18 | 11 | `korean american` | 15 |
| 5 | `korean etiquette` | 16 | 12 | `international couple` | 20 |
| 6 | `bilingual wedding` | 17 | 13 | `no canva` | 8 |
| 7 | `wedding printable` | 17 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 144자)**
```
#koreanwedding #weddingenvelope #koreanetiquette #bilingualwedding #koreanenglish #koreanamerican #weddingstationery #청첩장 #봉투 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(453자)에 해시태그(144자)를 그대로 붙이면 598자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(385자) 아래 짧은 해시태그 세트(71자)를 붙이면 457자로 500자 안에 든다 — `#koreanwedding #weddingenvelope #koreanetiquette #bilingualwedding #청첩장`

**대체텍스트 (ALT)**
```
Korean wedding invitation envelope guide pin: watercolor still life on warm hanji — a stack of blank cream envelopes with thin gold borders, one open envelope with a blank invitation card half slipped out, a wooden wax seal stamp, a gold fountain pen, white camellias and pine needles, and a crimson silk ribbon on a light wooden table — under a cream guide panel titled 청첩장 봉투 8가지 · ADDRESSING THE ENVELOPE with eight numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right; row 4: 07 left, 08 right): 01 앞면 이름 RECIPIENT'S NAME — 앞면 가운데에 받는 분 이름과 호칭을 크게 / Write the recipient's name and title in the center of the front.; 02 직함 WITH A TITLE — 부장님·교수님처럼 직함으로 — 홍길동 부장님 / If there is one, use the title — 홍길동 부장님, 박준호 선생님.; 03 높임말 ONE HONORIFIC — '김민준 님'과 '귀하'는 한쪽만 씁니다 / Use 님 or 귀하, never both — 님 for people you know, 귀하 for formal.; 04 귀중 FOR A GROUP — 부서·모임에는 '귀중' — ○○기획 인사팀 귀중 / For a team or group, not a person — ○○기획 인사팀 귀중.; 05 부부·가족 COUPLE & FAMILY — 부부는 이름 나란히, 가족은 '댁' — 최영수 님 댁 / Couples: two names side by side. Families: add 댁 — 최영수 님 댁.; 06 보내는 사람 SENDER — 뒷면 왼쪽 아래에 — 신랑 ○○○ · 신부 ○○○ 드림 / On the back, lower left: 신랑 ○○○ · 신부 ○○○ 드림.; 07 우편 발송 BY MAIL — 보내는 주소는 왼쪽 위, 받는 분은 아래쪽에 / Return address top left, recipient below, stamp top right, postal code last.; 08 직접 전달 BY HAND — 두 손으로, 이름이 받는 분 쪽으로 향하게 / Offer with both hands, name facing the reader, and a short greeting. — a note 국립국어원도 정해진 예법은 없다고 안내합니다 — 평소 불리는 이름과 호칭이 가장 무난합니다. / No official rule fixes envelope titles (National Institute of Korean Language) — the name they go by is the safest., headline Korean Wedding Invitation Envelopes, 청첩장 겉봉 쓰는 법 · 전하는 법 — 한영 봉투 안내, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- 한영 청첩장을 만들 때 문구 다음으로 막히는 지점("봉투 겉면에 누구 이름을, 뭐라고 붙여 쓰지?")을 한 장으로 잡는 실용 문장·호칭 카드.
- #49(이름 영문 표기)의 짝이 되는 **봉투 편**: 영문 철자가 아니라 한국어 봉투의 **앞면 호칭 → 직함 → 높임말 하나만 → 단체 귀중 → 부부·가족 → 보내는 사람 → 우편 배치 → 직접 전달** 순서로 01~08을 읽히게 했다.
- 상단 정물의 **빈 봉투 더미·반쯤 나온 초대 카드·인장 스탬프·만년필·진홍 리본**이 "봉투에 이름을 적어 보내는 종이"를 시각적으로 바로 보여준다.
- 8칸은 **행 우선(왼쪽→오른쪽) 번호순**으로 채워 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- 청첩장을 한영으로 만들어 봉투까지 직접 쓰는 국제커플·한인 2세·웨딩 플래너에게 통하는 실무 카드. **7/17(토)** 발행을 권한다(#50 7/12와 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(청첩장 봉투 안내 1종·한글/영문 병기·8팁·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(봉투 호칭·우편 배치 재확인)**: ① **정해진 규정 없음** — 국립국어원은 "청첩장 예법은 규정으로 정해진 바 없다"고 답한 것으로 여러 안내에서 인용된다(wedfairmap `청첩장 봉투 쓰는 법`·anatole.wedding `청첩장 봉투 쓰는 법` 2026-06-13). 그래서 핀 메모에 "정해진 예법은 없다"는 점을 명시했다. ② **직함** — 국립국어원 안내로 "받을 사람의 이름과 직함을 쓰면 충분히 높인 것"이며 직함 뒤에 `귀하`를 다시 붙이면 지나친 표현이 된다(wedfairmap). 핀 02는 `부장님·교수님처럼 직함으로 — 홍길동 부장님 / 박준호 선생님`을 예로 들고, 03에서 높임말은 하나만 쓰도록 했다. ③ **귀하·님** — `귀하`는 이름 뒤에 붙이는 격식 있는 높임말, `님`은 두루 쓰는 높임말이며 둘을 겹쳐 쓰지 않는다(dearmio `청첩장 봉투 이름 쓰는 법` 2026-09-04, wedfairmap, yozmwedding 2026-11-19). 핀 03은 `'김민준 님'과 '귀하'는 한쪽만 씁니다`로 적었다. ④ **귀중** — 표준국어대사전 "단체나 기관의 이름 아래에 쓰는 높임말"로, 사람이 아닌 부서·모임에 쓴다(dearmio·wedfairmap). 핀 04 예시 `○○기획 인사팀 귀중`. ⑤ **부부·가족** — 부부는 두 이름을 나란히(`김도현·이서연 님`) 쓰거나 한 이름에 `내외분`을 붙이고, 가족은 `○○○ 님 댁`·`가족`으로 쓴다(dearmio, yozmwedding, anatole). 공식 규칙이 아니므로 핀 05는 "복수 표기 관행"으로만 적었다. ⑥ **보내는 사람** — 직접 줄 때는 봉투 뒤 왼쪽 아래에 신랑·신부 이름을 `드림`/`올림`으로 적고, 부모님 지인께 보내는 봉투는 혼주 성함으로 `배상`을 쓰기도 한다(dearmio, yozmwedding, linkmarry 2026-09-26, anatole). 핀 06은 가장 널리 쓰는 `신랑 ○○○ · 신부 ○○○ 드림`만 적었다. ⑦ **우편 배치** — 우정사업본부 안내: 보내는 사람 주소·이름은 앞면 왼쪽 위, 받는 사람 주소·이름은 가운데 아래쪽, 우표·요금 표시는 오른쪽 위, 5자리 우편번호는 주소·이름 아래쪽(wedfairmap). 핀 07은 이 배치만 적었다. ⑧ **직접 전달** — 두 손으로, 받는 분이 읽기 편한 방향으로, 짧은 인사와 함께 건넨다고 안내된다(wedfairmap). 핀 08은 이 내용만 적었다.
- 폐백(PAEBAEK · PYEBAEK)·함·예단·`축의`·`축의금`·`dol`·가격·할인 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #52 — Korean Wedding Six Traditional Rites (전통 혼례 육례 六禮 가이드)

**이미지**: `promo/etsy/pin-52-korean-wedding-six-rites-guide.png`

**제목 (84자 / 100자 이내)**
```
Korean Wedding Six Rites Guide, Bilingual Korean English Traditional Betrothal Chart
```

**설명 — 영문 (489자 / 500자 이내)**
```
What were the six rites of a Korean wedding? This bilingual guide explains each step from the betrothal letters to the wedding day: 납채 (a proposal letter and birth date), 문명 (asking the bride's name and birth date), 납길 (reading the omens), 납폐 (gifts and a betrothal letter, the forerunner of today's 함), 청기 (choosing the date) and 친영 (the groom fetching the bride). Send your wording; we typeset both languages. No Canva. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**설명 — 한글**
```
전통 혼례의 여섯 절차 육례를 한영으로 풀어 쓴 안내입니다. 신랑 집이 청혼서와 사주를 보내는 납채, 신부 이름과 생년을 묻는 문명, 길흉을 점치는 납길, 혼서지와 채단을 보내 혼인을 확정하는 납폐, 혼인 날을 정하는 청기, 신부를 맞이하는 친영까지 — 오늘날의 함·택일·본식과 어떻게 이어지는지 짚었습니다. 원하는 문구를 보내 주시면 한글·영문 카드로 조판해 드립니다. Canva 필요 없음. 5×7 in·A4 인쇄용 PDF, 300 dpi, 수정 2회.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #51이 7/17에 간 보드. 7/22 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크 (연결 URL)**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 검증된 사이트 `https://seoulweddingpaper.netlify.app` 도 병기 가능)

**발행 예정일**
- **2027-07-22 (목)** — #51(7/17 토)과 5일 간격. 가을 웨딩 시즌 준비·문화 콘텐츠 수요. 가을 웨딩 시즌에 같은 보드로 한 번 더 재저장.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding` | 14 | 8 | `korean english` | 14 |
| 2 | `six rites` | 9 | 9 | `korean history` | 14 |
| 3 | `korean traditions` | 17 | 10 | `korean american` | 15 |
| 4 | `korean culture` | 14 | 11 | `wedding printable` | 17 |
| 5 | `traditional wedding` | 19 | 12 | `korean heritage` | 15 |
| 6 | `bilingual wedding` | 17 | 13 | `no canva` | 8 |
| 7 | `wedding guide` | 13 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 149자)**
```
#koreanwedding #koreantraditions #sixrites #koreanculture #koreanenglish #bilingualwedding #koreanamerican #weddingguide #육례 #전통혼례 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(489자)에 해시태그(149자)를 그대로 붙이면 639자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(421자) 아래 짧은 해시태그 세트(61자)를 붙이면 483자로 500자 안에 든다 — `#koreanwedding #koreantraditions #sixrites #koreanenglish #육례`

**대체텍스트 (ALT)**
```
Korean wedding six traditional rites pin: watercolor still life on warm hanji — a blank folded cream letter tied with red and blue silk cord, a blank rolled scroll tied with crimson ribbon, a crimson silk bojagi-wrapped gift box with a knotted top, a dark wooden inkstone with a calligraphy brush, and a white porcelain vase of pale plum blossoms on a light wooden table — under a cream guide panel titled 전통 혼례 육례 6가지 · SIX RITES, THEN AND NOW with six numbered items in two columns, numbered left to right across each row (row 1: 01 left, 02 right; row 2: 03 left, 04 right; row 3: 05 left, 06 right): 01 납채 納采 NAPCHAE · PROPOSAL — 신랑 집에서 청혼서와 사주를 신부 집에 보냅니다 / The groom's family sends a proposal letter and his birth date to the bride.; 02 문명 問名 MUNMYEONG · THE NAME — 신부의 이름과 생년월일을 묻는 절차입니다 / The groom's family asks for the bride's name and birth date.; 03 납길 納吉 NAPGIL · THE OMENS — 혼인의 길흉을 점쳐 길하면 신부 집에 알립니다 / The family reads the omens, and sends a good result to the bride's side.; 04 납폐 納幣 NAPPYE · BETROTHAL — 혼서지와 채단을 보내 혼인을 확정합니다 / A betrothal letter and silk gifts seal the match — the forerunner of today's 함 box.; 05 청기 請期 CHEONGGI · THE DATE — 신랑 집에서 혼인 날을 청해 날짜를 정합니다 / The groom's family asks for the wedding date — today's choice of a lucky day.; 06 친영 親迎 CHINYEONG · FETCHING THE BRIDE — 신랑이 신부 집에 가서 신부를 맞이합니다 — 오늘날 본식 / The groom goes to the bride's house to welcome her — today's ceremony. — a note 육례는 『의례』에 뿌리를 둔 절차로, 조선 시대에는 의혼·납채·납폐·친영으로 간추려 행했습니다. 넷째 절차는 납징(納徵)으로 적기도 합니다. / From the classic Book of Rites; by the Joseon period often kept in four steps — the fourth rite also appears as 납징 (納徵)., headline Korean Wedding Six Traditional Rites, 전통 혼례 육례 六禮 — 첫 청혼 편지에서 본식까지, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**디자인 의도**
- 전통 혼례의 **당일 의례(#37)**를 읽은 다음 궁금해지는 "그 전에는 어떤 절차를 거쳤나"를 **여섯 단계 번호 카드**로 잡은 문화 가이드.
- 시대순으로 **납채 → 문명 → 납길 → 납폐 → 청기 → 친영**을 한 줄씩 읽히게 하고, 각 항목의 영문 설명에 **오늘날의 함·택일·본식**을 짧게 연결해 "옛날 이야기"로 끝나지 않게 했다.
- 상단 정물의 **청홍실 묶은 편지·두루마리·보자기 선물 상자·벼루와 붓·매화**가 청혼서·사주·예물·혼서지라는 "종이로 오가던 육례"를 시각적으로 보여준다.
- 6칸은 **행 우선(왼쪽→오른쪽) 번호순**으로 채워 01·02가 첫 줄을 이룬다(아래 §5 배치 검증 참조).

**발행 메모**
- "한국 전통 결혼식"을 검색하는 국제커플·한인 2세·교사·웨딩 플래너에게 통하는 문화 카드. **7/22(목)** 발행을 권한다(#51 7/17과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(육례 안내 1종·한글/영문 병기·6절차·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(육례 재확인)**: ① **한국민족문화대백과사전 `육례`** — 전통사회 혼인절차는 납채·문명·납길·납징·청기·친영의 여섯 가지. 납채=신부측에서 신랑측 혼인의사를 받아들임, 문명=신랑측에서 신부 어머니 성명을 물음(신부 외가 가계 확인), 납길=혼인 길흉을 점쳐 길하면 신부측에 알림, 납징=혼인 이루어짐의 표시로 폐물을 줌, 청기=신랑측에서 신부측에 혼인 날짜를 정해 줄 것을 요구, 친영=신랑이 신부집에 가서 신부를 맞이함(오늘날 결혼예식). ② **한국민속대백과사전 `주육례(周六禮)`** — 『의례(儀禮)』 「사혼례」에 뿌리를 둔 납채·문명·납길·납징·청기·친영; 문명에서는 신부 이름을 청하여 물음; 납징은 현훈속백과 녹비 한 쌍을 폐백으로 보냄; 청기는 신랑 집에서 기러기 예물로 혼인 날짜를 물음; 친영은 신랑이 신부 집에서 전안을 한 뒤 신부를 맞아 감. ③ **우리역사넷 `혼례 절차`** — 납채(혼인 청함), 문명(신부의 출생 연월일·시간, 아버지 이름을 신랑 집으로 보냄), 납길, 납폐(신부 집으로 예물), 청기, 친영. ④ **한국민족문화대백과사전 `혼례`** — 조선시대에는 주자 『가례』에 따라 **의혼·납채·납폐·친영**의 네 절차로 간추려 행했고, 실제 관행에서 납폐는 **함 보내기**로 행해졌으며 함에는 혼서지(납폐서)와 예물이 들어갔다. ⑤ 문헌에 따라 넷째 절차를 **납징(納徵)**으로 적기도 하고 『가례』에서는 **납폐(納幣)**로 축약했다(한국민족문화대백과 `육례`·`납길`). 핀은 오늘날 더 널리 쓰이는 `납폐 納幣`를 제목으로 하고, 하단 메모에 "문헌에 따라 납징(納徵)으로 적기도 합니다"를 병기했다. ⑥ 문명의 대상은 자료마다 표현이 달라(신부 어머니 성명 / 신부 이름·생년월일·아버지 이름) 핀에는 모두가 공통으로 말하는 **"신부의 이름과 생년월일을 묻는 절차"**로 담백하게 적었다. ⑦ **#37(전안례·교배례·합근례·폐백 PAEBAEK · PYEBAEK)은 당일 의례**이고, #52의 육례는 **혼인 전 의혼·약혼 절차**다 — 핀에 폐백(PAEBAEK · PYEBAEK)·화촉·반지는 싣지 않았다.
- 폐백(PAEBAEK · PYEBAEK)·`축의`·`축의금`·`dol`·가격·할인 표기는 이 핀 이미지·설명에 등장하지 않는다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#52)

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
| **7/17(토)** | **#51 청첩장 봉투 한영 가이드 (Invitation Envelopes)** | 샵 홈 | #50과 5일 간격. 가을 웨딩 청첩장 제작·발송 시즌 |
| **7/22(목)** | **#52 전통 혼례 육례 六禮 가이드 (Six Traditional Rites)** | 샵 홈 | #51과 5일 간격. 가을 웨딩 준비·한국 전통 혼례 문화 콘텐츠 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38·#39·#40·#41·#42·#43·#44·#45·#46·#47·#48·#49·#50·#51·#52은 가을 웨딩 시즌(9~10월)에, #32는 가을(9~10월)에 재저장 1회. #48·#50은 추석·설 전 가족 모임 시즌에 한 번 더.

---

## 4. 커뮤니티 홍보글 초안 2종 (Facebook 1 · Reddit 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Facebook 국제커플·한인 가족 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-51-korean-wedding-invitation-envelope-guide.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 7/17 #51 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Making bilingual Korean-English wedding invitations? The envelope is usually the part nobody warns you about.

On a Korean invitation envelope the recipient's name sits in the center of the front with one honorific only — 님 for people you know, 귀하 for formal letters, or a title like 부장님 or 선생님 if they have one (not both a title and 귀하). A team or group takes 귀중 instead of a person's name. Couples can take both names side by side, and a family takes 댁 after one name. The sender's name goes on the back, lower left, usually as 신랑 ○○○ · 신부 ○○○ 드림. If you mail it, the return address goes top left, the recipient sits in the lower center, the stamp top right, and the five-digit postal code goes at the bottom. Hand delivery is simple: both hands, the name facing the person you're giving it to, and a short hello.

For those who've made bilingual invitations: did you hand-write your envelopes, have them printed, or skip paper envelopes for a mobile invitation?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — envelope guides like this are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 봉투 호칭과 우편 배치는 국립국어원 안내·우정사업본부 배치 안내·국내 웨딩 안내에서 공통으로 확인되는 내용만 썼다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 표현 없음. 구체 금액·할인율은 본문에 넣지 않았다.
- Reddit 글과 3~5일 간격으로 올린다.

### 글 2 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican` · `r/korea` · `r/Korean-American`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 7/22 #52 발행과 같은 주.

**제목**
```
What were the six rites (육례) of a traditional Korean wedding, and do any show up today?
```
**본문**
```
I've been reading about traditional Korean wedding customs and wanted to check my understanding with people who know them.

The six rites are 납채 (the groom's family sends a proposal letter and his birth date to the bride's family), 문명 (asking for the bride's name and birth date), 납길 (reading the omens, and sending a good result to the bride's side), 납폐 (sending gifts and a betrothal letter — the forerunner of today's 함 box), 청기 (asking the bride's family for the wedding date), and 친영 (the groom going to the bride's house to welcome her, which sounds like today's ceremony). I've read that by the Joseon period these were often shortened to four steps, and that the fourth rite is also written 납징 in some texts.

For those who've attended or planned Korean weddings: do any of these still show up in a modern wedding, or do they mostly live in old family records now?
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 벤더 자기홍보 규칙이 따로 있으니 **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고**, 메인에는 질문 중심으로 올린다. `r/AsianAmerican`에 올릴 경우 제목을 `What were the six rites (육례) of a traditional Korean wedding?`로 바꿔 같은 본문을 쓴다. `r/korea`에 올릴 경우 제목을 `For those who know Korean wedding customs: what were the six rites (육례), and do they still appear today?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백(PAEBAEK · PYEBAEK)·`축의` 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — bilingual culture guides like this are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "I've been reading", "For those who've attended or planned" 같은 일반적 서술만 사용하고, 실제 손님 사례를 만들지 않았다.

---

## 5. 검수 기록 (2026-12-30)

### 이미지 문구 최종 확정 — 문서 ↔ 이미지 100% 일치 검수표

| 항목 | 핀 #51 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Wedding` / `Invitation Envelopes` | 같음 (§0·§1) | ✅ |
| 한글 줄 | `청첩장 겉봉 쓰는 법 · 전하는 법 — 한영 봉투 안내` | 같음 | ✅ |
| 캡션 | `ENVELOPE TITLES · MAILING · HAND DELIVERY · PRINTABLE` | 같음 | ✅ |
| 패널 제목 | `청첩장 봉투 8가지 · ADDRESSING THE ENVELOPE` | 같음 | ✅ |
| 배치 | **2열 4행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06, 4행 07 / 08 | 같음(§0·§1) — 왼쪽 열 위→아래=01·03·05·07, 오른쪽 열 위→아래=02·04·06·08 | ✅ |
| 01 (1행 왼쪽) | `앞면 이름 RECIPIENT'S NAME` / `앞면 가운데에 받는 분 이름과 호칭을 크게` / `Write the recipient's name and title in the center of the front.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `직함 WITH A TITLE` / `부장님·교수님처럼 직함으로 — 홍길동 부장님` / `If there is one, use the title — 홍길동 부장님, 박준호 선생님.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `높임말 ONE HONORIFIC` / `'김민준 님'과 '귀하'는 한쪽만 씁니다` / `Use 님 or 귀하, never both — 님 for people you know, 귀하 for formal.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `귀중 FOR A GROUP` / `부서·모임에는 '귀중' — ○○기획 인사팀 귀중` / `For a team or group, not a person — ○○기획 인사팀 귀중.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `부부·가족 COUPLE & FAMILY` / `부부는 이름 나란히, 가족은 '댁' — 최영수 님 댁` / `Couples: two names side by side. Families: add 댁 — 최영수 님 댁.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `보내는 사람 SENDER` / `뒷면 왼쪽 아래에 — 신랑 ○○○ · 신부 ○○○ 드림` / `On the back, lower left: 신랑 ○○○ · 신부 ○○○ 드림.` | 같음 | ✅ |
| 07 (4행 왼쪽) | `우편 발송 BY MAIL` / `보내는 주소는 왼쪽 위, 받는 분은 아래쪽에` / `Return address top left, recipient below, stamp top right, postal code last.` | 같음 | ✅ |
| 08 (4행 오른쪽) | `직접 전달 BY HAND` / `두 손으로, 이름이 받는 분 쪽으로 향하게` / `Offer with both hands, name facing the reader, and a short greeting.` | 같음 | ✅ |
| 메모 | `국립국어원도 정해진 예법은 없다고 안내합니다 — 평소 불리는 이름과 호칭이 가장 무난합니다.` / `No official rule fixes envelope titles (National Institute of Korean Language) — the name they go by is the safest.` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Wedding Invitation Envelope Guide` / `ENVELOPE TITLES · MAILING · HAND DELIVERY · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

| 항목 | 핀 #52 이미지(확정) | 이 문서 기재 | 일치 |
|---|---|---|---|
| 헤드라인 | `Korean Wedding` / `Six Traditional Rites` | 같음 (§0·§2) | ✅ |
| 한글 줄 | `전통 혼례 육례 六禮 — 첫 청혼 편지에서 본식까지` | 같음 | ✅ |
| 캡션 | `SIX RITES · THEN AND NOW · KOREAN + ENGLISH · PRINTABLE` | 같음 | ✅ |
| 패널 제목 | `전통 혼례 육례 6가지 · SIX RITES, THEN AND NOW` | 같음 | ✅ |
| 배치 | **2열 3행 · 행 우선(왼쪽→오른쪽)**: 1행 01 왼쪽 / 02 오른쪽, 2행 03 / 04, 3행 05 / 06 | 같음(§0·§2) — 왼쪽 열 위→아래=01·03·05, 오른쪽 열 위→아래=02·04·06 | ✅ |
| 01 (1행 왼쪽) | `납채 納采 NAPCHAE · PROPOSAL` / `신랑 집에서 청혼서와 사주를 신부 집에 보냅니다` / `The groom's family sends a proposal letter and his birth date to the bride.` | 같음 | ✅ |
| 02 (1행 오른쪽) | `문명 問名 MUNMYEONG · THE NAME` / `신부의 이름과 생년월일을 묻는 절차입니다` / `The groom's family asks for the bride's name and birth date.` | 같음 | ✅ |
| 03 (2행 왼쪽) | `납길 納吉 NAPGIL · THE OMENS` / `혼인의 길흉을 점쳐 길하면 신부 집에 알립니다` / `The family reads the omens, and sends a good result to the bride's side.` | 같음 | ✅ |
| 04 (2행 오른쪽) | `납폐 納幣 NAPPYE · BETROTHAL` / `혼서지와 채단을 보내 혼인을 확정합니다` / `A betrothal letter and silk gifts seal the match — the forerunner of today's 함 box.` | 같음 | ✅ |
| 05 (3행 왼쪽) | `청기 請期 CHEONGGI · THE DATE` / `신랑 집에서 혼인 날을 청해 날짜를 정합니다` / `The groom's family asks for the wedding date — today's choice of a lucky day.` | 같음 | ✅ |
| 06 (3행 오른쪽) | `친영 親迎 CHINYEONG · FETCHING THE BRIDE` / `신랑이 신부 집에 가서 신부를 맞이합니다 — 오늘날 본식` / `The groom goes to the bride's house to welcome her — today's ceremony.` | 같음 | ✅ |
| 메모 | `육례는 『의례』에 뿌리를 둔 절차로, 조선 시대에는 의혼·납채·납폐·친영으로 간추려 행했습니다. 넷째 절차는 납징(納徵)으로 적기도 합니다.` / `From the classic Book of Rites; by the Joseon period often kept in four steps — the fourth rite also appears as 납징 (納徵).` | 같음 | ✅ |
| 배지 | `NO CANVA · WE TYPESET IT FOR YOU` | 같음 | ✅ |
| 하단 | `Korean Wedding Six Rites Guide` / `SIX RITES · THEN AND NOW · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com` | 같음 | ✅ |

### 배치(행 우선 vs 열 우선) 검증 — 직전 #48 피드백 반영
- 두 스크립트 모두 `for i, cue in enumerate(cues): col, row = i % 2, i // 2` — 좌표는 #51 `cols_x=[98, 512]`, `rows_y=[380, 452, 524, 596]`(8칸), #52 `cols_x=[98, 512]`, `rows_y=[376, 482, 588]`(6칸).
- 이는 **행 우선(왼쪽→오른쪽)** 채움이다: i=0→(왼쪽,1행)=01, i=1→(오른쪽,1행)=02, i=2→(왼쪽,2행)=03, i=3→(오른쪽,2행)=04, i=4→(왼쪽,3행)=05, i=5→(오른쪽,3행)=06, (#51은 i=6→(왼쪽,4행)=07, i=7→(오른쪽,4행)=08).
- 즉 **위에서 읽으면 #51은 01·02 → 03·04 → 05·06 → 07·08**, **#52는 01·02 → 03·04 → 05·06** 순이고, **왼쪽 열만 세로로 읽으면 #51 01·03·05·07 / #52 01·03·05**, **오른쪽 열만 세로로 읽으면 #51 02·04·06·08 / #52 02·04·06**이다. 이 문서의 §0·§1·§2·§5 표·ALT 문구는 모두 이 **행 우선** 좌표를 그대로 적었다(열 우선 서술 0건).
- `read_file`로 두 PNG 원본을 열어 #51은 1행 왼쪽 01 / 1행 오른쪽 02, 2행 왼쪽 03 / 2행 오른쪽 04, 3행 왼쪽 05 / 3행 오른쪽 06, 4행 왼쪽 07 / 4행 오른쪽 08 배치를, #52는 1행 01|02, 2행 03|04, 3행 05|06 배치를 눈으로 재확인했다.

### 육안 검수
- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림·오탈자 0건.** 패널 크롭(`_panelcrop51.png`·`_panelcrop52.png`), 경계 크롭(`_boundary51.png`·`_boundary52.png`), 확대 경계 크롭(`_zoom51.png`·`_zoom52.png`), 하단 띠 크롭(`_bottom51.png`·`_bottom52.png`), 236×354 썸네일(`_thumb51.png`·`_thumb52.png`)로 재확인했다.
- **단어 중복 검수**: 헤드라인·한글 줄·캡션·패널 제목·메모·하단에서 같은 단어를 이어 쓰지 않았다. #51은 헤드라인 `Invitation Envelopes`를 캡션에서 `ENVELOPE TITLES`, 패널 제목에서 `ADDRESSING THE ENVELOPE`로 바꿔 피했고, '님·귀하' 항목 제목은 `높임말`로 두어 03 설명의 `님`·`귀하`와 겹치지 않게 했다. #52는 헤드라인 `Six Traditional Rites`를 캡션·패널 제목에서 `SIX RITES · THEN AND NOW`로 바꿔 피했고, 04 제목 `납폐`, 영문 라벨 `BETROTHAL`이 01 라벨 `PROPOSAL`과 겹치지 않게 했다.
- 1차 렌더에서 고친 것: ① #52 3행과 패널 하단 메모 사이가 좁아 영문 메모와 3행 영문 설명이 붙었고(첫 렌더 y 668·678), 행 간격을 116→106px로 줄이고 메모를 위로 올려 분리 ② #52 패널 하단(718)에 매화 가지 끝이 1~2px까지 닿아, 패널 하단을 710으로 올리고 아트를 50→66px로 내려 간격 17px 확보 ③ #52 항목 01 영문이 `…and the groom's birth date…`로 400px가 넘어 `…and his birth date…`로 축약(358.4px) ④ #52 항목 04 한글에서 `채단(폐물)`의 `폐물`이 폐백과 혼동될 수 있어 `채단`만 남김, 영문 `the root of today's 함`을 `the forerunner of today's 함 box`로 다듬음 ⑤ #52 06 라벨을 `CHINYEONG · THE BRIDE`에서 `CHINYEONG · FETCHING THE BRIDE`로 명확히.
- **#51**: `Korean Wedding` 533.5px / `Invitation Envelopes` 656.5px(한도 900), 한글 줄 623.8px(한도 900), 캡션 412.4px(한도 880), 패널 제목 528.0px(한도 800), 8칸 한글 제목 91.6·42.4·63.8·42.4·92.6·113.0·91.6·91.6px(한도 190), 영문 라벨 99.5·66.9·83.8·69.0·91.6·42.5·40.4·45.4px(한도 240), 한글 설명 264.2·288.3·226.1·286.5·296.8·328.9·269.3·255.2px, 영문 설명 294.3·263.9·319.2·267.7·305.8·248.3·362.5·332.7px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 435.0·524.8px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 543.6·424.6·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#51 배치**: 패널 y 334~718, 아트 첫 물체(봉투 더미 윗모서리)는 pin y=725 → **간격 7px**(겹침 0, 픽셀 검사 725−718=7). 정물 밑단은 pin y≈1213이고 하단 페이드(1150→1210)로 탁자 앞쪽이 자연스럽게 지워진다(`_bottom51.png` 확인). 배지(y 1218~1282)와 겹침 0, y 1210~1217은 순수 크림(픽셀 최대 차이 0). 세로 구분선 y 372~650, 가로 구분선 2~4행 머리 위.
- **#52**: `Korean Wedding` 533.5px / `Six Traditional Rites` 644.0px(한도 900), 한글 줄 627.4px(한도 900), 캡션 431.8px(한도 880), 패널 제목 538.6px(한도 800), 6칸 한글 제목 93.6·93.6·93.6·93.6·93.6·93.6px(한도 190), 영문 라벨 117.3·134.1·111.3·113.3·117.2·184.1px(한도 240), 한글 설명 306.5·270.1·292.4·256.0·278.3·356.0px, 영문 설명 358.4·291.9·349.1·388.2·374.6·350.9px(한도 392), 머리 조합 전부 ≤392 assert 통과, 메모 647.4·569.8px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 404.6·444.8·242.0px(한도 860). 최하단 URL y=1360 → 글자 끝 y=1376(**≤1380**).
- **#52 배치**: 패널 y 334~710, 아트 첫 물체(매화 가지 끝)는 pin y=727 → **간격 17px**(겹침 0, 픽셀 검사 727−710=17; y711~726은 한지 결의 미세한 차이(최대 diff 50 미만)만 있고 물체 없음). 정물 밑단은 pin y≈1270이고 하단 페이드(1150→1210)로 탁자 앞쪽이 자연스럽게 지워진다(`_bottom52.png` 확인). 배지(y 1218~1282)와 겹침 0, y 1210~1217은 순수 크림(픽셀 최대 차이 0). 세로 구분선 y 368~624, 가로 구분선 2~3행 머리 위.
- **236×354 축소 가독성**: #51 헤드라인·한글 줄·패널 제목·여덟 항목 제목(앞면 이름·직함·높임말·귀중·부부·가족·보내는 사람·우편 발송·직접 전달)·배지·하단 첫 줄이 읽힘. #52 헤드라인·한글 줄·패널 제목·여섯 항목 제목(납채·문명·납길·납폐·청기·친영)·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #51 아트는 빈 봉투 더미·반쯤 나온 빈 초대 카드·나무 인장 스탬프·금 만년필·흰 동백과 솔가지·진홍 리본만, #52 아트는 청홍실 묶은 빈 접지 편지·진홍 리본 두루마리·진홍 보자기 선물 상자·벼루와 붓·매화 화병만 그려져 있다. 손·사람 없음(기형 0건). 편지·카드·두루마리는 글자 없이 비어 있다. 1차 생성본은 가로형(1344×756)이어서 "vertical portrait 3:4 poster … upper 45% and bottom 22% empty" 프롬프트로 다시 생성해 864×1152 세로형을 받았다.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인: #51 1,162,915 bytes · #52 1,016,915 bytes)
- 임시 크롭(`_thumb51.png`·`_panelcrop51.png`·`_boundary51.png`·`_bottom51.png`·`_zoom51.png`·`_thumb52.png`·`_panelcrop52.png`·`_boundary52.png`·`_bottom52.png`·`_zoom52.png` — `promo/etsy/source/`에 출력)은 확인용으로만 쓰고 커밋하지 않는다.

---

## 6. 금지어 grep 0건 확인표 (2026-12-30)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #51·#52 제목·설명(영문/한글)·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문. (아래 표의 '패턴' 열 자체는 검사 대상에서 제외)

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

- `promo/etsy/pin-51-korean-wedding-invitation-envelope-guide.png` (핀 #51, 1000×1500, 1,162,915 bytes)
- `promo/etsy/pin-52-korean-wedding-six-rites-guide.png` (핀 #52, 1000×1500, 1,016,915 bytes)
- `promo/etsy/source/compose_pin51.py` · `promo/etsy/source/compose_pin52.py` (재출력용)
- `promo/etsy/source/korean-invitation-envelope-art.png` · `promo/etsy/source/korean-six-rites-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin51_pin52_2026-12-30.md` (이 문서)
