# Etsy `SeoulWeddingPaper` — Pinterest 핀 #37·#38 + 커뮤니티 홍보글 패키지 (2026-12-26)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-26 (세컨드 폰 20:39 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(이번 두 핀·본문 모두 사용 안 함) · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount·off 문구 없음) · **`축의`·`축의금` 표현 0건** · **`paebaek`/`pyebaek`은 항상 두 표기 병기**(핀 #37·커뮤니티 글) · **`NO CANVA · WE TYPESET IT FOR YOU` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-37-traditional-korean-wedding-rites-guide.png` | **핀 #37** — Traditional Korean Wedding Rites Guide (전통 혼례 네 가지 예 — 전안례·교배례·합근례·폐백) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-38-korean-wedding-guest-book-advice-cards.png` | **핀 #38** — Korean Wedding Guest Book Sign & Advice Cards (방명록 사인 샘플 + 축하 메시지 카드 3장) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/traditional-wedding-rites-art.png` | 핀 #37 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/wedding-guest-book-art.png` | 핀 #38 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin37.py` | 핀 #37 조판 스크립트 (패널·네 가지 예 2열 2행) | Pillow |
| `promo/etsy/source/compose_pin38.py` | 핀 #38 조판 스크립트 (패널·방명록 사인 박스 + 카드 3장) | Pillow |
| `promo/etsy/etsy_promo_pin37_pin38_2026-12-26.md` | 이 문서 | — |

### 만든 방식
- **핀 #37**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 전통 혼례 상(교례상) 위 붉은 비단 방석에 놓인 나무 기러기(목안), 청홍실을 묶은 표주박 잔 두 개, 놋쇠 촛대 두 개와 연분홍 초, 소나무와 대나무 가지를 꽂은 흰 도자기 화병, 청자 접시에 담긴 대추와 밤, 접어 놓은 아이보리 비단 천과 진홍 실크 리본. 1차 생성이 가로 구도(1152×864)로 나와, 세로 3:4 구도를 명시해 **재생성**했다(864×1152, 상단 절반 빈 한지, 아트 첫 물체 y=580 → pin y≈838). 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~712)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **전통 혼례 네 가지 예**(01 전안례 · 02 교배례 · 03 합근례 · 04 폐백 PAEBAEK · PYEBAEK)를 2열 2행으로 넣고, 각 예마다 번호·한글 이름·로마자·한글 설명 두 줄·영문 설명 두 줄을 두었다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1215).
- **핀 #38**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 펼쳐 놓은 빈 방명록(빈 크림색 면) 위에 놓인 금색 만년필, 빈 크림색 카드가 담긴 작은 나무 쟁반, 연분홍 실크 리본, 흰 동백과 연분홍 작약을 꽂은 흰 도자기 화병, 놋쇠 접시에 담긴 대추와 밤. 상단 절반은 빈 한지(아트 첫 물체 y=551 → pin y≈805). 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(y 334~722)에는 **방명록 사인 샘플**(GUEST BOOK · 방명록 — 신랑 신부에게 축하의 한마디를 남겨 주세요 — Leave a wish for the bride and groom — 하린 & 준호 · HARIN & JUNHO · 2027.06.05)과 **축하 메시지 카드 샘플 3장**(FOR THE COUPLE 신랑·신부에게 / ADVICE FOR LIFE 평생의 덕담 / FOR THE FIRST TEN YEARS 첫 10년을 위한 한마디)을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #37 — `pin-37-traditional-korean-wedding-rites-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Traditional Korean` / `Wedding Rites Guide`
- 한글 `전통 혼례 순서 — 전안례 · 교배례 · 합근례 · 폐백`
- 캡션 `JEONANRYE · GYOBAERYE · HAPGEUNRYE · PAEBAEK / PYEBAEK · KOREAN + ENGLISH · PRINTABLE`
- 패널 제목 `전통 혼례 네 가지 예 · FOUR RITES`
  - `01 전안례 JEONANRYE` — `신랑이 목안(나무 기러기)을 신부 집에 올리고` / `절합니다 — 한번 짝하면 변치 않는 기러기처럼` / `The groom sets a wooden goose on the bride's table and bows — the goose keeps one mate for life.`
  - `02 교배례 GYOBAERYE` — `신랑은 동쪽, 신부는 서쪽 — 마주 보고 절하며` / `평생 함께하기로 약속합니다` / `Groom east, bride west — they face each other and bow, promising to share their lives.`
  - `03 합근례 HAPGEUNRYE` — `한 박을 둘로 나눈 표주박에 술을 담아` / `세 번 나누어 마시며 두 사람이 하나가 됩니다` / `Two halves of one gourd share three cups of liquor — the couple become one.`
  - `04 폐백 PAEBAEK · PYEBAEK` — `예식 뒤 어른들께 올리는 첫 절 — 전통적으로는` / `신부가 신랑 댁에서 올렸습니다` / `The first deep bows to the elders after the wedding — traditionally by the bride at the groom's home.`
- 메모 두 줄
  - `전통 혼례는 신부 집에서 열렸습니다 · 순서와 방식은 지역·집안에 따라 다릅니다.`
  - `Traditional weddings were held at the bride's home — order and customs differ by region and family.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Traditional Korean Wedding Rites Guide` / `JEONANRYE · GYOBAERYE · HAPGEUNRYE · PAEBAEK / PYEBAEK · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #38 — `pin-38-korean-wedding-guest-book-advice-cards.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding` / `Guest Book & Advice Cards`
- 한글 `결혼식 방명록 사인 · 축하 메시지 카드 — 한영`
- 캡션 `GUEST BOOK SIGN · ADVICE CARDS · KOREAN + ENGLISH · PRINTABLE`
- 패널 A `방명록 사인 샘플 · GUEST BOOK SIGN`
  - `GUEST BOOK · 방명록`
  - `신랑 신부에게 축하의 한마디를 남겨 주세요`
  - `Leave a wish for the bride and groom`
  - `하린 & 준호 · HARIN & JUNHO · 2027.06.05`
- 패널 B `축하 메시지 카드 샘플 · ADVICE CARDS`
  - `FOR THE COUPLE` / `신랑·신부에게` / `결혼을 진심으로 축하해요!` / `늘 서로의 편이 되어 주세요.` / `Congratulations on your wedding — always be on each other's side.`
  - `ADVICE FOR LIFE` / `평생의 덕담` / `다투어도 그날 안에 꼭 안아 주세요.` / `서로의 말을 먼저 들어 주세요.` / `When you argue, make up the same day — listen to each other first.`
  - `FOR THE FIRST TEN YEARS` / `첫 10년을 위한 한마디` / `웃는 날이 더 많기를 빌어요.` / `작은 것에도 함께 감사해요.` / `May you laugh more than you cry — and stay thankful for the small things.`
- 메모 두 줄
  - `이름·날짜·문구를 주시면 한글·영문으로 다시 조판합니다.`
  - `Send your names, date and message — we typeset both cards in Korean and English.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Guest Book Sign & Advice Cards` / `GUEST BOOK SIGN · ADVICE CARDS · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#36과 겹치지 않게 한 것 (추천안 교체 사유 포함)

브리프의 추천 테마 2안을 기존 핀 #1~#36과 먼저 전수 대조했다. **두 추천안 모두 기존 핀과 겹쳐 제외**하고, 브리프가 예시로 든 대체 테마 중 **전통 혼례 식순 가이드(#37)** 와 **신랑·신부 방명록 사인·축하 메시지 카드(#38)** 를 새로 확정했다.

| 추천안 / 확정 | 대조 결과 | 결정 |
|---|---|---|
| **추천 1** 결혼식 답례품 감사 태그·봉투 스티커 (Korean Wedding Favor Tags & Thank You Stickers) | #31 `Korean Wedding Bojagi & Gift Wrapping Guide`가 이미 **결혼 선물용 한영 선물 태그**(예단·함·답례품)와 포장 4단계를 다루고, 그 SEO 태그에 `favor tags`·`wedding gift tag`·`gift tag printable`이 들어 있다. #26은 `Baek-il & Doljanchi Thank-You Favor Tags`(백일·돌잔치 답례품 태그)다. | 기존과 겹쳐 제외 |
| **추천 2** 돌잔치·백일 한영 안내판/포토테이블 사인 (Doljanchi Welcome Sign & Milestones) | 돌잔치·백일 계열 핀이 이미 11장 있다 — #4 키트 · #6·#10 돌잡이 상징 · #12 체크리스트 · **#14 가족 의례 밀스톤 가이드(백일·돌잔치·환갑·칠순·팔순)** · #17 돌상·돌잡이 테이블 가이드 · #20 백일 체크리스트·테이블 카드 · #23 돌잡이 예측 게임 · #26 답례품 태그 · #28 준비 타임라인 · #30 돌잔치·백일 초대장. 여기에 "milestone"은 #14와, "welcome·table sign" 판형은 #27(웰컴 사인·테이블 사인)과 정면으로 겹친다. | 기존과 겹쳐 제외 |
| **대체 확정 #37** 전통 혼례 식순 가이드 — 전안례 · 교배례 · 합근례 · 폐백 (Traditional Korean Wedding Rites Guide) | #1~#36에 **전통 혼례 대례(전안례·교배례·합근례)** 를 다룬 핀이 없다. #27은 **현대식 식순지**(입장·개식·혼인서약·축가·성혼선언)와 테이블/웰컴 사인, #36은 용어집(뜻 한 줄), #34는 상견례, #16·#22·#9·#1은 **폐백**만 따로 다룬다. 전통 혼례의 **예식 자체와 순서·뜻**을 다룬 핀은 0건. | **채택 (#37)** |
| **대체 확정 #38** 결혼식 방명록 사인 · 축하 메시지 카드 (Korean Wedding Guest Book Sign & Advice Cards) | #1~#36에 **방명록(guest book)·조언/덕담 카드(advice cards)** 핀이 없다. #27은 웰컴 사인·테이블 사인, #29는 좌석 배치표·에스코트 카드, #25는 혼인서약서, #35는 인사말·축사 카드, #31은 선물 태그. | **채택 (#38)** |

| 기존 핀 | 기존 | #37·#38이 다르게 간 지점 |
|---|---|---|
| #27 현대식 결혼식 식순지·테이블/웰컴 사인 | 입장→개식→서약→축가→성혼선언의 현대 예식 순서 | **#37**은 현대식 식순이 아니라 **전통 혼례의 예법**(전안례·교배례·합근례·폐백)을 한 단계씩 뜻과 함께 설명 — 겹침 0 |
| #36 한영 전통 혼례 용어 미니 가이드 | 용어 8개를 한 줄씩 정의(예단·함 방향 포함) | #37은 용어 8개 중 3개(폐백·예물 등)를 반복하지 않고 **의식의 순서와 의미**만 다룬다. 폐백은 절차 없이 한 줄 |
| #16·#22·#9·#1 폐백(Paebaek / Pyebaek) 가이드 | 폐백만 깊게(절 순서·덕담·음식) | #37은 폐백을 **네 번째 예**로 한 줄 소개만(PAEBAEK · PYEBAEK 병기) |
| #34 상견례 진행·양가 자리 카드 | 예식 전 양가 첫 만남 | #37은 상견례 없음 — 예식 당일의 예법 |
| #31 보자기·예단·함·답례품 포장 가이드 | 포장 4단계·선물 태그 | #37·#38은 포장·선물 태그와 무관 |
| #25 혼인서약서 · #35 인사말·축사 카드 | 카드 원고(서약·인사·축사) | #38은 **하객이 쓰는 카드**(방명록·축하 메시지) — 카드의 주인이 하객 |
| #29 좌석 배치표·에스코트 카드 | 하객을 자리로 안내 | #38은 하객의 **한마디**를 받는 방명록 사인·카드 — 좌석 안내 없음 |
| #17·#23·#30·#26·#20·#12·#14·#28·#10·#6·#4 백일·돌잔치 핀 | 아기 의례 | 두 핀 모두 아기 의례와 무관 — `dol` 계열 표기 자체가 없음 |
| (기존 없음) 전통 혼례 예법 / 방명록·조언 카드 | — | **새 테마 2종**: `jeonanrye`·`gyobaerye`·`hapgeunrye`와 `guest book sign`·`advice cards`가 처음으로 헤드라인에 등장 |

---

## 1. 핀 #37 — Traditional Korean Wedding Rites Guide

**이미지**: `promo/etsy/pin-37-traditional-korean-wedding-rites-guide.png`

**제목 (91자 / 100자 이내)**
```
Traditional Korean Wedding Rites Guide, Jeonanrye Gyobaerye Hapgeunrye, Bilingual Printable
```

**설명 (440자 / 500자 이내)**
```
Traditional Korean wedding rites in one bilingual guide: jeonanrye, the groom's wooden goose; gyobaerye, the facing bows that promise a life together; hapgeunrye, three cups shared from one gourd; and paebaek / pyebaek, the first bows to the elders. Each step is in Korean and English. Send your names and the rites you want; we typeset the card. No Canva, no editing app. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #36이 5/3에 간 보드. 5/8 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean wedding rites` | 20 | 8 | `bilingual wedding` | 17 |
| 2 | `traditional wedding` | 19 | 9 | `korean english` | 14 |
| 3 | `jeonanrye` | 9 | 10 | `korean tradition` | 16 |
| 4 | `gyobaerye` | 9 | 11 | `wedding rites` | 13 |
| 5 | `hapgeunrye` | 10 | 12 | `printable guide` | 15 |
| 6 | `korean wedding` | 14 | 13 | `no canva` | 8 |
| 7 | `wedding ceremony` | 16 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 159자)**
```
#koreanwedding #koreanweddingrites #jeonanrye #gyobaerye #hapgeunrye #bilingualwedding #koreanenglish #koreantraditions #전통혼례 #전안례 #교배례 #합근례 #seoulweddingpaper
```
- Pinterest 설명은 500자 한도(해시태그 포함)다. 이 설명(440자)에 해시태그(159자)를 그대로 붙이면 599자로 넘으니, 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(372자) 아래 짧은 해시태그 세트(106자)를 붙이면 478자로 500자 안에 든다 — `#koreanwedding #jeonanrye #gyobaerye #hapgeunrye #bilingualwedding #koreanenglish #전통혼례 #seoulweddingpaper`

**ALT 텍스트**
```
Traditional Korean wedding rites guide pin: watercolor still life on warm hanji — a low traditional Korean wedding ritual table with a carved wooden goose resting on a crimson silk cushion, two gourd dipper cups tied with red and blue thread, two brass candlesticks with pale peach candles, a white porcelain vase of pine and bamboo branches, a celadon dish of jujubes and chestnuts, a folded ivory silk cloth and a crimson silk ribbon — under a cream guide panel titled 전통 혼례 네 가지 예 · FOUR RITES listing four rites in two columns: 01 전안례 JEONANRYE — 신랑이 목안(나무 기러기)을 신부 집에 올리고 절합니다 — 한번 짝하면 변치 않는 기러기처럼 / The groom sets a wooden goose on the bride's table and bows — the goose keeps one mate for life.; 02 교배례 GYOBAERYE — 신랑은 동쪽, 신부는 서쪽 — 마주 보고 절하며 평생 함께하기로 약속합니다 / Groom east, bride west — they face each other and bow, promising to share their lives.; 03 합근례 HAPGEUNRYE — 한 박을 둘로 나눈 표주박에 술을 담아 세 번 나누어 마시며 두 사람이 하나가 됩니다 / Two halves of one gourd share three cups of liquor — the couple become one.; 04 폐백 PAEBAEK · PYEBAEK — 예식 뒤 어른들께 올리는 첫 절 — 전통적으로는 신부가 신랑 댁에서 올렸습니다 / The first deep bows to the elders after the wedding — traditionally by the bride at the groom's home. — a note 전통 혼례는 신부 집에서 열렸습니다 · 순서와 방식은 지역·집안에 따라 다릅니다. / Traditional weddings were held at the bride's home — order and customs differ by region and family., headline Traditional Korean Wedding Rites Guide, 전통 혼례 순서 — 전안례 · 교배례 · 합근례 · 폐백, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌(3~5월) 막판·가을 웨딩 시즌 준비에 맞는 전통 예법 소재. **5월 8일(토)** 발행을 권한다(#36 5/3과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(전통 혼례 네 가지 예 안내 카드 1종·한글/영문 병기·로마자·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모(전통 혼례 절차 재확인)**: 전통 혼례에서 신랑이 신부 집에 가서 치르는 **대례(大禮)** 는 **전안례 → 교배례 → 합근례** 순이다. ① **전안례(奠雁禮)** — 신랑이 나무기러기(목안)를 전안상에 놓고 절한다. 살아 있는 기러기 대신 나무 기러기를 쓰며, 기러기가 음양을 따라 오가고 한 번 짝하면 변치 않는다는 뜻에서 신의·정절을 상징한다(『주자가례』). ② **교배례(交拜禮)** — 신랑은 상의 동쪽, 신부는 서쪽에 서서 마주 보고 절한다(신부가 재배하면 신랑이 답일배, 두 번 반복 — 신부 네 번·신랑 두 번). 두 사람의 약속을 뜻한다. ③ **합근례(合巹禮)** — 한 박을 둘로 나눈 표주박(합근)에 술을 담아 신랑·신부가 세 번에 나누어 마신다 — 두 사람이 하나가 된다는 뜻이다. ④ 예식 뒤 **후례(後禮)** 로 신부가 신랑 댁으로 가서(**우귀**) 시부모·친지에게 첫 절을 올리는 **현구고례(폐백, Paebaek / Pyebaek)** 가 있다. 오늘날에는 결혼식 뒤 신랑·신부가 함께 폐백을 올리기도 한다. 전통 혼례는 **신부 집**에서 열렸다(2026-12-26 교차 확인: 한국민족문화대백과사전 `혼례` encykorea.aks.ac.kr/Article/E0063893, 한국민속대백과사전 `대례` folkency.nfm.go.kr/topic/detail/101, 디지털강남문화대전 `혼례`, 디지털충주문화대전 `전통혼례`, 운현궁 영문 안내 `Traditional Wedding Procedure`). 지역·집안에 따라 순서와 방식이 다를 수 있다는 점을 핀 하단 메모에 명시했다.
- 로마자 표기는 국어의 로마자 표기법(Revised Romanization)을 따랐다(전안례 jeonanrye, 교배례 gyobaerye, 합근례 hapgeunrye, 폐백 paebaek / pyebaek).
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #38 — Korean Wedding Guest Book Sign & Advice Cards

**이미지**: `promo/etsy/pin-38-korean-wedding-guest-book-advice-cards.png`

**제목 (89자 / 100자 이내)**
```
Korean Wedding Guest Book Sign & Advice Cards, Bilingual Korean English Wishes, Printable
```

**설명 (384자 / 500자 이내)**
```
Bilingual Korean-English guest book sign and advice cards for a Korean wedding: a sign that asks guests to leave a wish — 신랑 신부에게 축하의 한마디를 남겨 주세요 — plus advice cards with a printed prompt and room for a handwritten note. Send your names, date and message; we typeset both languages for you. No Canva, no editing app. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #37이 5/8에 간 보드. 5/13 발행은 5일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations` → 없으면 기존 `Korean First Birthday & Doljanchi`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `wedding guest book` | 18 | 8 | `guest book printable` | 20 |
| 2 | `guest book sign` | 15 | 9 | `wedding guestbook` | 17 |
| 3 | `wedding advice cards` | 20 | 10 | `advice cards` | 12 |
| 4 | `korean wedding` | 14 | 11 | `korean american` | 15 |
| 5 | `bilingual wedding` | 17 | 12 | `printable wedding` | 17 |
| 6 | `korean english` | 14 | 13 | `no canva` | 8 |
| 7 | `wedding wishes` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 154자)**
```
#koreanwedding #guestbook #weddingadvicecards #weddingguestbook #bilingualwedding #koreanenglish #koreanweddingideas #방명록 #축하메시지 #한영방명록 #seoulweddingpaper
```
- Pinterest 500자 한도(해시태그 포함): 이 설명(384자)에 해시태그(154자)를 그대로 붙이면 538자로 넘는다. 붙일 때는 설명 끝의 ` Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.`(68자)를 덜어내고(316자) 위 해시태그(154자)를 붙이면 470자로 500자 안에 든다. 짧은 세트(109자)를 선호하면 `#koreanwedding #guestbook #weddingadvicecards #bilingualwedding #koreanenglish #방명록 #한영방명록 #seoulweddingpaper` — 덜어낸 뒤 425자.

**ALT 텍스트**
```
Korean wedding guest book sign and advice cards pin: watercolor still life on warm hanji — an open blank guest book with a gold pen resting across the page, a small wooden tray of blank cream advice cards, a blush silk ribbon, a white porcelain vase of white camellias and pale blush peonies, a brass dish of jujubes and chestnuts — under a cream guide panel titled 방명록 사인 샘플 · GUEST BOOK SIGN with a sample sign: GUEST BOOK · 방명록 — 신랑 신부에게 축하의 한마디를 남겨 주세요 — Leave a wish for the bride and groom — 하린 & 준호 · HARIN & JUNHO · 2027.06.05 — then 축하 메시지 카드 샘플 · ADVICE CARDS with three sample cards: FOR THE COUPLE 신랑·신부에게 — 결혼을 진심으로 축하해요! 늘 서로의 편이 되어 주세요. — Congratulations on your wedding — always be on each other's side.; ADVICE FOR LIFE 평생의 덕담 — 다투어도 그날 안에 꼭 안아 주세요. 서로의 말을 먼저 들어 주세요. — When you argue, make up the same day — listen to each other first.; FOR THE FIRST TEN YEARS 첫 10년을 위한 한마디 — 웃는 날이 더 많기를 빌어요. 작은 것에도 함께 감사해요. — May you laugh more than you cry — and stay thankful for the small things. — a note 이름·날짜·문구를 주시면 한글·영문으로 다시 조판합니다. / Send your names, date and message — we typeset both cards in Korean and English., headline Korean Wedding Guest Book & Advice Cards, 결혼식 방명록 사인 · 축하 메시지 카드 — 한영, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌(3~5월) 마무리·가을 웨딩 시즌 준비에 맞는 방명록 소재. **5월 13일(목)** 발행을 권한다(#37 5/8과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(방명록 사인 1종·축하 메시지 카드 3종·한글/영문 병기·5×7 in·A4·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- **사실성 메모**: 축하 메시지를 받는 방명록은 참석 이름만 남기는 접수 장부와 달리, 사진 테이블 옆이나 식사 장소 입구처럼 하객이 잠깐 멈춰 글을 쓸 수 있는 곳에 두는 것이 일반적이다(2026-12-26 공개 안내 확인: bridesparkapp.com `방명록 안내판` 인쇄 가이드 — "방명록에 축하의 한마디를 남겨 주세요"·"덕담과 조언" 안내 문구 예시). 조언(wishes·advice) 카드에 인쇄된 질문 한 줄과 손글씨 여백을 두는 구성은 흔한 웨딩 프린터블 형태다(orafiles.com `Wedding Advice & Guest Book Cards`, paperandthingsco.com `Wedding Guest Book Sign` 등).
- 샘플 이름 `하린 & 준호`, 날짜 `2027.06.05`(토요일)는 예시이며, 실제 주문은 신랑·신부 이름, 날짜, 안내 문구를 받아 한글·영어로 다시 조판한다고 안내한다. 샘플 카드 3장의 문구도 예시다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#38)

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
| **5/8(토)** | **#37 전통 혼례 식순 가이드 (전안례·교배례·합근례·폐백)** | 샵 홈 | #36과 5일 간격. 봄 웨딩 시즌 — 전통 예법 |
| **5/13(목)** | **#38 결혼식 방명록 사인·축하 메시지 카드** | 샵 홈 | #37과 5일 간격. 봄 웨딩 시즌 — 방명록 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31·#33·#34·#35·#36·#37·#38은 가을 웨딩 시즌(9~10월)에, #32는 가을(9~10월)에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `paebaek`/`pyebaek`은 항상 병기 · `축의` 표현 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/weddingplanning` (대안: `r/AsianAmerican` · `r/korea`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 5/8 #37 발행과 같은 주.
**제목**
```
Traditional Korean ceremony — which rite do guests from outside Korea ask about most?
```
**본문**
```
For anyone choosing a traditional Korean wedding ceremony (honrye) with guests who have never seen one: three rites at the ceremony table usually need one line of explanation each.

- Jeonanrye (전안례) — the groom places a wooden goose on the bride's table and bows. The goose is said to keep one mate for life, so it stands for fidelity.
- Gyobaerye (교배례) — the couple face each other, groom on the east and bride on the west, and bow — a promise to share their lives.
- Hapgeunrye (합근례) — two halves of one gourd hold the liquor; the couple drink from them three times, so the two halves become one.
- After the ceremony comes paebaek / pyebaek (폐백) — the first deep bows to the elders, traditionally by the bride at the groom's home.

A small printed card with one line per rite, in both languages, keeps guests from whispering questions to each other — and it makes a nice keepsake for parents who grew up with these rites.

If you had a traditional ceremony: which rite did guests ask about most — the goose, the bows, or the gourd cups?
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 벤더 자기홍보 규칙이 따로 있으니 **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고**, 메인에는 Disclosure 문단을 빼고 질문 중심으로 올린다. `r/AsianAmerican`에 올릴 경우 제목을 `Traditional Korean wedding rites — what did your non-Korean guests ask about most?`로 바꿔 같은 본문을 쓴다. `r/korea`에 올릴 경우 제목을 `What do non-Korean guests ask about at a traditional Korean wedding?`로 바꾼다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. `paebaek`/`pyebaek`은 항상 병기(`paebaek / pyebaek`).
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding paper for a living — traditional wedding rites cards are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "usually need", "is said to" 같은 일반적 서술만 사용.

### 글 2 — Facebook 국제커플·한인 가족 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-38-korean-wedding-guest-book-advice-cards.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 5/13 #38 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
A small idea for a bilingual Korean wedding: a guest book sign that asks for one wish — in both languages — and a stack of advice cards beside it.

Guests often freeze at a blank page. A printed prompt helps:
• For the couple — 신랑·신부에게: a wish for the wedding day.
• Advice for life — 평생의 덕담: one thing that keeps a marriage steady.
• For the first ten years — 첫 10년을 위한 한마디: what you hope they still have a decade from now.

Write the prompt in Korean and English, so a grandmother and a friend's plus-one both feel invited to write. Later, the cards go into a little box with the guest book — a keepsake the couple actually reads.

What prompt would you add to a wedding guest book?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English celebration paper for a living — wedding guest book signs and advice cards are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 예시 문구는 예시임을 전제로 썼다. `dol` 단독 표기 없음. `paebaek`/`pyebaek` 언급 없음.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-26)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop37.png`·`_panelcrop38.png`), 경계 크롭(`_boundary37.png`·`_boundary38.png`), 236×354 썸네일(`_thumb37.png`·`_thumb38.png`)로 재확인했다.
- 1차 렌더 후 #37을 다듬었다: 네 가지 예의 배치를 열 우선(01·03 위 / 02·04 아래)에서 **행 우선(01·02 위 / 03·04 아래)** 으로 바꾸고, 한글 부제의 `대례 순서`를 `순서`로 고쳐 폐백이 대례가 아니라 후례(예식 뒤)라는 점과 맞췄다. 재렌더 후 겹침 0.
- **#37**: `Traditional Korean` 601.5px / `Wedding Rites Guide` 668.0px(한도 900), 한글 줄 616.0px(한도 900), 캡션 696.2px(한도 880), 패널 제목 354.2px, 번호 20.5·22.5·22.5·23.5px·제목 79.0·79.0·79.0·52.5px·로마자 69.0·66.0·78.0·112.0px(머리 조합 전부 ≤ 392 assert 통과), 한글 설명 263.8/268.8 · 263.0/164.6 · 217.0/259.8 · 272.0/181.0px, 영문 설명 341.0/175.6 · 299.6/156.0 · 279.2/127.2 · 276.4/248.2px(한도 392), 메모 367.8·474.6px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 508.8·688.0·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1380**). 패널(334~712)은 빈 한지 구간만 덮고, 아트 첫 물체(소나무 가지 끝)는 pin y≈838에서 시작해 온전히 보인다(`_boundary37.png`로 확인, 패널-아트 간격 126px).
- **#38**: `Korean Wedding` 533.5px / `Guest Book & Advice Cards` 859.0px(한도 900), 한글 줄 579.2px(한도 900), 캡션 494.0px(한도 880), 패널 제목 395.8·400.8px, 방명록 사인 문구 137.0·493.8·263.0·245.0px, 카드 3장 — 캡션 88.2·86.6·136.8px(한도 242), 제목 97.4·81.0·153.8px(한도 242), 한글 메시지 132.6/140.0 · 176.8/151.2 · 140.0/136.8px(한도 244), 영문 메시지 165.4/143.0 · 192.4/114.2 · 161.4/177.6px(한도 244), 메모 260.0·399.8px(한도 800/830), 배지 522.8px(한도 800), 하단 문구 613.6·519.8·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1376(**≤1380**). 패널(334~722)은 빈 한지 구간만 덮고, 아트 첫 물체(동백·작약 꽃잎 끝)는 pin y≈805에서 시작해 온전히 보인다(`_boundary38.png`로 확인, 패널-아트 간격 83px).
- **236×354 축소 가독성**: #37 헤드라인·한글 줄·`전통 혼례 네 가지 예 · FOUR RITES`·네 예 이름(전안례·교배례·합근례·폐백)·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘. #38 헤드라인·한글 줄·`방명록 사인 샘플 · GUEST BOOK SIGN`·사인 문구·`축하 메시지 카드 샘플 · ADVICE CARDS`·세 카드 제목·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #37 아트는 나무 기러기·비단 방석·표주박 잔 두 개(청홍실)·놋쇠 촛대 두 개·소나무와 대나무 화병·대추와 밤 접시·비단 천·진홍 리본만, #38 아트는 빈 방명록·금색 펜·빈 카드 쟁반·연분홍 리본·동백과 작약 화병·대추와 밤 접시만 그려져 있다. 손·사람 없음(기형 0건). #37 아트는 1차 생성이 가로(1152×864)로 나와 세로 3:4 구도를 명시해 재생성했다.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb37.png`·`_thumb38.png`·`_panelcrop37.png`·`_panelcrop38.png`·`_boundary37.png`·`_boundary38.png`)은 확인용으로만 쓰고 커밋하지 않는다(스크립트가 재출력).

---

## 6. 금지어 grep 0건 확인표 (2026-12-26)

검사 대상: ① 두 조판 스크립트가 이미지에 그리는 모든 문자열(`check()` 출력 로그 전체), ② 이 문서의 핀 #37·#38 제목·설명·ALT·SEO 태그·해시태그·커뮤니티 글 2편 본문.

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
| 필수: `NO CANVA · WE TYPESET IT FOR YOU` | 이미지 배지 | 있음(두 핀 배지) | 있음(두 핀 설명 `No Canva, no editing app.`) | 있음(디스클로저 댓글) |

---

## 7. 핵심 파일 경로

- `promo/etsy/pin-37-traditional-korean-wedding-rites-guide.png` (핀 #37, 1000×1500)
- `promo/etsy/pin-38-korean-wedding-guest-book-advice-cards.png` (핀 #38, 1000×1500)
- `promo/etsy/source/compose_pin37.py` · `promo/etsy/source/compose_pin38.py` (재출력용)
- `promo/etsy/source/traditional-wedding-rites-art.png` · `promo/etsy/source/wedding-guest-book-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin37_pin38_2026-12-26.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin35_pin36_2026-12-26.md`(#35·#36), `etsy_promo_pin33_pin34_2026-12-25.md`(#33·#34), `etsy_promo_pin31_pin32_2026-12-25.md`(#31·#32), `etsy_promo_pin29_pin30_2026-12-24.md`(#29·#30), `etsy_promo_pin27_pin28_2026-12-24.md`(#27·#28), `etsy_promo_pin25_pin26_2026-12-23.md`(#25·#26), `etsy_promo_pin23_pin24_2026-12-23.md`(#23·#24), `etsy_promo_pin21_pin22_2026-12-22.md`(#21·#22), `etsy_promo_pin19_pin20_2026-12-22.md`(#19·#20), `etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10), `etsy_january_pins_2026-12-16.md`(#8·#9)
- 즉시 등록용 리스팅 세트: `etsy-ready-pack/hwangap-70th-80th/listing.md`(환갑·칠순·팔순 세트), `etsy-ready-pack/doljanchi-set/`, `etsy-ready-pack/parents-appreciation-card/` (핀 #31~#38의 전용 리스팅 세트는 아직 없음)
