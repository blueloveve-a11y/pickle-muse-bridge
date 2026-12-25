# Etsy `SeoulWeddingPaper` — Pinterest 핀 #31·#32 + 커뮤니티 홍보글 패키지 (2026-12-25)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-25 (세컨드 폰 11:38 정기 생산 사이드 트랙 — Etsy 트랙)
원칙 준수: **신규 샵 개설 제안 0건**(기존 샵 유지) · **`dol` 단독 표기 0건**(이번 두 핀·본문 모두 사용 안 함) · **구체 가격·할인·세일 숫자 0건**(`$`·`%`·sale·discount 문구 없음) · **폐백 언급 0건** · **`NO CANVA` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1380**(Pinterest 하단 100px UI 오버레이 위) · 실제 Pinterest·Etsy·커뮤니티 게시 없음(초안·소재만 제작)
리스팅 URL: 두 소재 모두 **아직 전용 리스팅이 등록 전** → **현재 링크는 샵 홈** `https://seoulweddingpaper.etsy.com`. 리스팅 등록 후 각 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-31-korean-wedding-bojagi-gift-wrapping.png` | **핀 #31** — Korean Wedding Bojagi & Gift Wrapping Guide (보자기 포장 4단계 + 예단·함·답례품 세 가지 결혼 선물 한영 안내 카드) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-32-chilsoon-palsoon-birthday-set.png` | **핀 #32** — Chilsoon & Palsoon 70th & 80th Birthday Set (칠순·팔순 잔치 세트 3종 구성 + 팔순 초대장 샘플) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/wedding-bojagi-gift-wrapping-art.png` | 핀 #31 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/chilsoon-palsoon-banquet-art.png` | 핀 #32 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin31.py` | 핀 #31 조판 스크립트 (패널·포장 4단계 2×2 + 결혼 선물 3행) | Pillow |
| `promo/etsy/source/compose_pin32.py` | 핀 #32 조판 스크립트 (패널·세트 3칸 + 팔순 초대장 샘플 카드) | Pillow |
| `promo/etsy/etsy_promo_pin31_pin32_2026-12-25.md` | 이 문서 | — |

### 만든 방식
- **핀 #31**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 붉은·연분홍·세이지·인디고 실크 보자기 네 벌(그중 한 벌은 조각보 무늬), 금테 장식의 짙은 나무 함 상자에 붉은 실크 리본과 노리개 술, 빈 크림 선물 태그, 금선 두른 빈 크림 접지 카드, 흰 동백과 솔가지, 놋접시의 대추·밤. 상단 약 50%(아트 y=588까지)는 빈 한지. 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214)을 얹고, 중단(y 334~760)에 반투명 크림 가이드 패널(이중 금선)을 놓았다. 패널에는 **보자기 포장 4단계**(2×2: Lay the Cloth · Place the Gift · Tie the Knot · Add a Tag — 각 단계 한글 이름과 한 줄 설명)와 **세 가지 결혼 선물**(예단 · 함 · 답례품 — 한글·영문 한 줄씩)을 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판. 하단 크림 페이드(1150→1215).
- **핀 #32**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 수채화 정물: 금 경첩의 빈 크림 병풍 모서리, 황동 고임 접시에 높이 쌓은 흰·분홍 떡(고임떡), 백자 화병의 붉은 동백과 솔가지, 나무 쟁반의 흰 찻주전자와 청자 잔 두 개, 감 접시, 금 리본을 묶은 자주색 실크 보자기, 나무 받침에 세운 빈 크림 초대장 카드, 황동 접시 위 빈 크림 접지 식순지. 상단 약 40%(아트 y=462까지)는 빈 한지. 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(y 334~692)에는 **세트 구성 3칸**(01 초대장 · 02 식순지 · 03 감사장 — 각 칸에 이름·한글 설명·영문 설명)과 **팔순 초대장 샘플 카드**(PALSOON · 80TH BIRTHDAY · 팔순 / 어머니의 팔순 잔치에 초대합니다 / You are invited to our mother's 80th birthday / 2027.10.16 SAT · 12:00 PM / 서울 한식당 · HANSIK RESTAURANT, SEOUL / 김지훈 · 김서연 · 자녀 일동 · WITH LOVE, THE CHILDREN)를 넣었다. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #31 — `pin-31-korean-wedding-bojagi-gift-wrapping.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Wedding Bojagi` / `& Gift Wrapping Guide`
- 한글 `혼례 보자기 · 예단 · 함 · 답례품 한영 포장 안내 카드`
- 캡션 `BOJAGI · YEDAN · HAM CHEST · DAPRYEPUM · KOREAN + ENGLISH · PRINTABLE`
- 패널 A `보자기 포장 4단계 · HOW TO WRAP` (2×2)
  - `01 Lay the Cloth` / `보자기 펴기` / `Lay the square cloth flat, inside facing up.`
  - `02 Place the Gift` / `선물 놓기` / `Set the gift in the centre, then fold the corners over.`
  - `03 Tie the Knot` / `매듭 묶기` / `Gather the corners and tie a silk ribbon knot.`
  - `04 Add a Tag` / `선물 태그` / `Tie on a bilingual tag with your names and date.`
- 패널 B `세 가지 결혼 선물 · THREE WEDDING GIFTS` (3행)
  - `01 예단 · YEDAN` — `신부 측이 신랑 측에 보내는 예물` / `Gifts from the bride's family to the groom's family, wrapped in bojagi.`
  - `02 함 · HAM` — `신랑 측이 신부 댁에 보내는 함 상자` / `The wedding chest sent to the bride's home before the wedding.`
  - `03 답례품 · DAPRYEPUM` — `하객에게 드리는 감사 선물` / `Thank-you gifts for guests, tied with a bilingual tag.`
- 메모 `Send your names, date and message — we typeset Korean and English gift tags and cards.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Korean Wedding Bojagi & Gift Wrapping Guide` / `BOJAGI · YEDAN · HAM CHEST · DAPRYEPUM · GIFT TAGS · 5×7 CARD · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #32 — `pin-32-chilsoon-palsoon-birthday-set.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Chilsoon & Palsoon` / `70th & 80th Birthday Set`
- 한글 `칠순 · 팔순 한영 초대장 · 식순지 · 감사장`
- 캡션 `CHILSOON 70TH · PALSOON 80TH · KOREAN + ENGLISH · PRINTABLE`
- 패널 A `칠순 · 팔순 잔치 세트 · THREE PIECES IN THE SET` (3칸)
  - `01 · INVITATION` / `초대장` / `날짜 · 장소 · 자녀 이름` / `Date, venue and names — Korean + English`
  - `02 · PROGRAM CARD` / `식순지` / `인사 · 감사장 · 건배 · 식사` / `The order of the day on one card`
  - `03 · TRIBUTE CARD` / `감사장` / `부모님께 드리는 한영 편지` / `A bilingual letter to your parents`
- 패널 B `초대장 샘플 · SAMPLE INVITATION`
  - `PALSOON · 80TH BIRTHDAY · 팔순`
  - `어머니의 팔순 잔치에 초대합니다`
  - `You are invited to our mother's 80th birthday`
  - `2027.10.16 SAT · 12:00 PM`
  - `서울 한식당 · HANSIK RESTAURANT, SEOUL`
  - `김지훈 · 김서연 · 자녀 일동 · WITH LOVE, THE CHILDREN`
- 메모 `Send the name, date and venue — we typeset the invitation, program card and tribute in Korean and English.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Chilsoon & Palsoon — 70th & 80th Birthday Banquet Set` / `INVITATION · PROGRAM CARD · TRIBUTE LETTER · KOREAN + ENGLISH · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#30과 겹치지 않게 한 것

브리프 추천 방향(보자기·예단·함·답례품 포장 가이드 / 칠순·팔순 가족 연회 초대장·식순지·감사장 구성)을 먼저 기존 핀 #1~#30과 대조한 뒤, 겹치는 각도를 갈라 확정했다.

| 기존 핀 | 기존 | #31·#32가 다르게 간 지점 |
|---|---|---|
| #22 Paebaek / Pyebaek 포켓 가이드 · #16·#9·#1 폐백(Paebaek / Pyebaek) 가이드 | 폐백(Paebaek / Pyebaek) 절 순서·덕담 | 두 핀 모두 폐백(Paebaek / Pyebaek) 언급 0건 — **#31**은 보자기·예단·함·답례품 **선물 포장**, **#32**는 생신 잔치 세트 |
| #26 백일·돌잔치 답례품 감사 태그 | 아기 의례 답례품 태그 | **#31**은 결혼 선물 포장·태그(보자기·예단·함) — 아기 의례와 무관, 검색어 `bojagi`·`yedan`·`wedding gift tag` |
| #27 한영 결혼식 식순지·테이블/웰컴 사인 · #29 좌석 배치표·에스코트 카드 · #25 서약서 | 결혼식 당일 인쇄물 | **#31**은 식전 **선물 포장** — 당일 식순·좌석·서약서와 겹침 0 |
| #19 설날 세배·세뱃돈 봉투 · #13·#15 설날 카드 | 설날 시즌 | **#31**은 시즌 무관 결혼 선물 포장(보자기) |
| #21 환갑·칠순 생신상·가족 토스트 (12/22) | 생신상 차림 4종 + 가족 토스트 3줄 | **#32**는 상차림·토스트가 아니라 **초대장·식순지·감사장 3종 세트 구성**과 초대장 샘플 레이아웃. 환갑(60)을 빼고 칠순(70)·팔순(80)만 다룸 |
| #18 환갑·칠순 한영 감사장 (12/21) · #24 양가 부모님 감사장 | 감사장 단일 상품(편지문 원근 조판) | **#32**는 감사장을 **세트 3종 중 하나로만** 안내 — 조판된 편지문이 없고 초대장 샘플이 중심 |
| #14 가족 의례 밀스톤 가이드 (12/19) | 백일·돌·환갑·칠순·팔순 5행 목록 | **#32**는 칠순·팔순 **한 잔치의 3종 세트** — 70·80 숫자·`Chilsoon`·`Palsoon`을 헤드라인으로 앞세움. `PALSOON`이 처음으로 헤드라인에 등장 |
| #8 Korean 60th & 70th Birthday (12/16) | 모란·백자 항아리 정물, 빈 카드 | #32는 병풍·고임떡·동백·다기 정물에 **세트 구성 3칸 + 팔순 초대장 샘플**, 60은 다루지 않음 |
| #17 돌잔치·돌잡이 · #20 백일 · #23 돌잡이 게임 · #28 타임라인 · #30 돌잔치·백일 초대장 | 아기 의례 | 두 핀 모두 아기 의례와 무관 |
| #1~#8 초기 핀(폐백(Paebaek / Pyebaek) 인포·환갑 썸네일·번들·플래너·감사장) | 단품·번들 안내 | **#31**은 보자기 포장 가이드, **#32**는 칠순·팔순 세트 레이아웃 견본 |

---

## 1. 핀 #31 — Korean Wedding Bojagi & Gift Wrapping Guide

**이미지**: `promo/etsy/pin-31-korean-wedding-bojagi-gift-wrapping.png`

**제목 (88자 / 100자 이내)**
```
Korean Wedding Bojagi & Gift Wrapping Guide, Bilingual Gift Tags for Yedan, Ham & Favors
```

**설명 (485자 / 500자 이내)**
```
Bilingual Korean-English gift tags and a wrapping guide for Korean wedding gifts. The card shows four bojagi wrapping steps, then three gifts named at a Korean wedding — yedan (gifts to the groom's family), ham (the wedding chest) and dapryepum (thank-you favors). Send names in Hangul and English, a short message and your date; we typeset both on gift tags and a folded card. No Canva, no editing app. Print-ready PDF: 3x4 in tags and a 5x7 in card, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #29가 3/29에 간 보드. 4/8 발행은 10일 간격)
- 2순위: `International Couples Wedding` (이름의 보드를 만들었다면 3~5일 뒤 재저장. 없으면 `Korean Family Celebrations`)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `bojagi` | 6 | 8 | `korean tradition` | 16 |
| 2 | `bojagi wrapping` | 15 | 9 | `korean english` | 14 |
| 3 | `korean wedding gift` | 19 | 10 | `bilingual wedding` | 17 |
| 4 | `wedding gift tag` | 16 | 11 | `favor tags` | 10 |
| 5 | `korean gift wrap` | 16 | 12 | `gift tag printable` | 18 |
| 6 | `yedan` | 5 | 13 | `no canva` | 8 |
| 7 | `korean wedding` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때)**
```
#bojagi #koreanwedding #giftwrapping #gifttag #bilingualgift #koreanweddinggift #koreantradition #보자기 #예단 #답례품 #한영선물태그 #seoulweddingpaper
```

**ALT 텍스트**
```
Korean wedding bojagi and gift wrapping guide pin: watercolor still life on warm hanji — folded silk bojagi cloths in crimson, blush pink, sage and indigo with a jogakbo patchwork square, a dark lacquered ham chest tied with a crimson silk ribbon and a norigae tassel, a blank cream gift tag, a blank cream folded card, white camellias, pine sprigs and a brass dish of jujubes and chestnuts — under a cream guide panel titled 보자기 포장 4단계 · HOW TO WRAP with four steps: 01 Lay the Cloth 보자기 펴기 — Lay the square cloth flat, inside facing up.; 02 Place the Gift 선물 놓기 — Set the gift in the centre, then fold the corners over.; 03 Tie the Knot 매듭 묶기 — Gather the corners and tie a silk ribbon knot.; 04 Add a Tag 선물 태그 — Tie on a bilingual tag with your names and date. — then 세 가지 결혼 선물 · THREE WEDDING GIFTS: 01 예단 · YEDAN 신부 측이 신랑 측에 보내는 예물 — Gifts from the bride's family to the groom's family, wrapped in bojagi.; 02 함 · HAM 신랑 측이 신부 댁에 보내는 함 상자 — The wedding chest sent to the bride's home before the wedding.; 03 답례품 · DAPRYEPUM 하객에게 드리는 감사 선물 — Thank-you gifts for guests, tied with a bilingual tag. — a note Send your names, date and message — we typeset Korean and English gift tags and cards., headline Korean Wedding Bojagi & Gift Wrapping Guide, 혼례 보자기 · 예단 · 함 · 답례품 한영 포장 안내 카드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌(3~5월) 뒤를 잇는 선물 포장 소재. **4월 8일(목)** 발행을 권한다(#30 4/3과 5일 간격). 가을 웨딩 시즌(9~10월)에 같은 보드로 한 번 더 재저장.
- `etsy-ready-pack/`에 전용 리스팅 세트가 아직 없다. 리스팅을 만들 때 이 핀의 구성(보자기 포장 4단계·예단·함·답례품·선물 태그 3×4 in·접지 카드 5×7 in·한글/영문 병기·300 dpi·2회 수정)과 같은 규격으로 맞출 것을 권한다.
- `예단`·`함`·`답례품`의 뜻은 널리 쓰이는 설명을 따랐고, 가족마다 방식이 다르므로 실제 주문은 이름·날짜·문구를 받아 다시 조판한다고 안내한다.
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 2. 핀 #32 — Chilsoon & Palsoon 70th & 80th Birthday Set

**이미지**: `promo/etsy/pin-32-chilsoon-palsoon-birthday-set.png`

**제목 (94자 / 100자 이내)**
```
Chilsoon & Palsoon Invitation Set, Korean 70th & 80th Birthday Cards, Bilingual Korean English
```

**설명 (481자 / 500자 이내)**
```
Korean-English paper set for a parent's 70th (Chilsoon) or 80th (Palsoon) birthday banquet: an invitation, an order-of-ceremony program card and a tribute letter. The invitation carries the honoree's name, date, time and venue; the program card lists the day's order; the tribute card holds your family's message. Send the name, date and venue in Hangul or English; we typeset all three. No Canva, no editing app. Print-ready PDF at 5x7 in and A4, 300 dpi. Two rounds of revisions.
```

**보드**
- 1순위: `Korean Family Celebrations` (이름의 보드를 만들었다면 그쪽 — 백일~환갑 가족 의례 전용. 없으면 기존 `Korean First Birthday & Doljanchi`)
- 2순위: `Korean 60th & 70th Birthday` (이름의 보드를 만들었다면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (전용 리스팅 미등록 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.** 준비돼 있는 `etsy-ready-pack/hwangap-70th-80th/` 세트가 60·70·80 공통 리스팅이므로, 등록되면 그 리스팅 URL로 연결한다.)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `chilsoon` | 8 | 8 | `korean birthday` | 15 |
| 2 | `palsoon` | 7 | 9 | `korean english` | 14 |
| 3 | `korean 70th birthday` | 20 | 10 | `order of ceremony` | 17 |
| 4 | `korean 80th birthday` | 20 | 11 | `tribute letter` | 14 |
| 5 | `chilsoon invitation` | 19 | 12 | `korean family party` | 19 |
| 6 | `palsoon invitation` | 18 | 13 | `no canva` | 8 |
| 7 | `bilingual invitation` | 20 | | | |

**해시태그 (핀 설명 끝에 붙일 때)**
```
#chilsoon #palsoon #korean70thbirthday #korean80thbirthday #bilingualinvitation #koreanbirthday #koreanenglish #칠순 #팔순 #한영초대장 #seoulweddingpaper
```

**ALT 텍스트**
```
Chilsoon and Palsoon 70th and 80th birthday set pin: watercolor still life on warm hanji — the corner of a blank cream folding screen with gold hinges, a brass stand piled high with white and pink rice cakes, a white porcelain vase of red camellias and pine, a dark wood tray with a white teapot and two celadon cups, a bowl of persimmons, a folded crimson silk bojagi tied with a gold ribbon, a blank cream invitation card on a wooden stand and a blank cream folded program card on a brass dish — under a cream guide panel titled 칠순 · 팔순 잔치 세트 · THREE PIECES IN THE SET with three boxes: 01 · INVITATION 초대장 날짜 · 장소 · 자녀 이름 — Date, venue and names — Korean + English; 02 · PROGRAM CARD 식순지 인사 · 감사장 · 건배 · 식사 — The order of the day on one card; 03 · TRIBUTE CARD 감사장 부모님께 드리는 한영 편지 — A bilingual letter to your parents — then 초대장 샘플 · SAMPLE INVITATION with a sample card: PALSOON · 80TH BIRTHDAY · 팔순, 어머니의 팔순 잔치에 초대합니다, You are invited to our mother's 80th birthday, 2027.10.16 SAT · 12:00 PM, 서울 한식당 · HANSIK RESTAURANT, SEOUL, 김지훈 · 김서연 · 자녀 일동 · WITH LOVE, THE CHILDREN — a note Send the name, date and venue — we typeset the invitation, program card and tribute in Korean and English., headline Chilsoon & Palsoon 70th & 80th Birthday Set, 칠순 · 팔순 한영 초대장 · 식순지 · 감사장, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- **4월 13일(화)** 발행을 권한다(#31 4/8과 5일 간격). 어버이날(5/8)·가정의 달을 앞둔 시기라 칠순·팔순 잔치 수요가 올라온다.
- `etsy-ready-pack/hwangap-70th-80th/`에 환갑·칠순·팔순 세트가 준비돼 있다(초대장·웰컴 사인·배너·가족 편지·식순 카드·답례 태그·8쪽 플래너). 이 핀의 3종(초대장·식순지·감사장)은 그중 초대장·order of ceremony card·letter to the honoree에 해당한다. 리스팅 등록 후 URL을 그 리스팅으로 교체한다.
- 샘플 이름 `김지훈 · 김서연`, 날짜 `2027.10.16`, 장소 `서울 한식당`은 예시이며, 실제 주문은 어머니·아버지 성함, 날짜, 장소, 자녀 이름을 받아 한글·영어로 다시 조판한다고 안내한다.
- `칠순`(70th)·`팔순`(80th)은 같은 레이아웃에서 숫자와 제목만 바꾼다는 점을 설명한다. `Chilsoon` 표기는 이 핀에서는 브리프 표기를 따랐다(#14는 `CHILSUN`·`PALSUN`으로 적었음 — 검색어 `chilsoon`·`palsoon`과 함께 #14 표기도 태그에 넣었다).
- 같은 아트를 1000×1000 크롭으로 리스팅 2~3번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#32)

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
| **4/8(목)** | **#31 보자기·예단·함·답례품 포장 가이드** | 샵 홈 | #30과 5일 간격. 봄 웨딩 시즌 마무리 |
| **4/13(화)** | **#32 칠순·팔순 70·80 잔치 세트** | 샵 홈 | #31과 5일 간격. 가정의 달(5월) 시즌 진입 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #29·#30은 4월 초·5월 초에 재저장 1회, #31은 가을 웨딩 시즌(9~10월)에, #32는 가을(9~10월)에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · 폐백 언급 없음 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/AsianAmerican` (대안: `r/weddingplanning`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 4/8 #31 발행과 같은 주.
**제목**
```
Korean wedding gifts — bojagi, yedan and ham: how did you wrap yours?
```
**본문**
```
We keep seeing Korean wedding gifts come up in mixed families, so a quick breakdown of the names for anyone planning one:

- Bojagi (보자기) — a square wrapping cloth, reused for every gift. Gift in the centre, corners folded over, tied with a silk ribbon or a norigae tassel. The patchwork version is called jogakbo.
- Yedan (예단) — wedding gifts the bride's family sends to the groom's family: silk, jewellery, bedding. Traditionally wrapped in bojagi.
- Ham (함) — the wedding chest that carries the gifts to the bride's home before the wedding.
- Dapryepum (답례품) — thank-you gifts for guests, usually tied with a tag.

What helped in the bilingual setups we see:
- A bilingual tag on every gift — Korean name, English spelling and the date. Older relatives read the Hangul; friends read the English.
- One romanisation per name, kept the same on the tag, the invitation and any sign.
- Deciding early who wraps what: yedan comes from the bride's side and ham from the groom's side, and each family may expect them delivered a certain way.

For those who wrapped or received yedan and ham: did you use a traditional bojagi or a gift box, and what did you write on the tag?
```
**게시 메모·규정 준수**
- `r/AsianAmerican`은 문화·정체성 이야기가 오가는 곳이라 용어 정리 + 질문 글이 잘 맞는다. 홍보 성격이 문제가 되면 Disclosure 없이 순수 정보·질문 글로만 올린다. 샵 언급은 "어디서 구하냐"는 댓글이 왔을 때만.
- `r/weddingplanning`에 올릴 경우 제목을 `Korean wedding gifts — bojagi, yedan and ham: what did you put on the tag?`로 바꿔 같은 본문을 쓴다. 다만 이 서브레딧은 벤더 자기홍보 규칙이 따로 있으니 **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고** 메인에는 Disclosure 문단을 빼고 질문 중심으로 올린다. 서브레딧 간 크로스포스트는 3~5일 간격.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음. 폐백 언급 없음.
- 아래 Disclosure는 이 글에 붙이지 말고, 댓글로 "어디서 만드냐"가 왔을 때 답으로 단다: `(Disclosure: I typeset bilingual Korean and English wedding and family celebration paper for a living — gift tags and bojagi guide cards are some of mine, at SeoulWeddingPaper.)`
- 자기 결혼 경험을 지어내지 않았다 — "We keep seeing", "What helped in the bilingual setups we see" 같은 일반적 서술만 사용.

### 글 2 — Facebook 국제커플·한인 가족 그룹 (예: `Korean-American Families` · `International Couples in Korea` · `한인 가족 모임`)

**이미지**: `promo/etsy/pin-32-chilsoon-palsoon-birthday-set.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 4/13 #32 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
Hosting a Korean 70th (Chilsoon) or 80th (Palsoon) birthday banquet with family in two countries?

A few things to sort out early:
• Which number you are celebrating — Chilsoon is the 70th birthday, Palsoon the 80th. Same layout, only the number and title change.
• One set of papers for both languages: an invitation (name, date, time, venue), a program card for the day (인사 · 감사장 · 건배 · 식사), and a tribute letter from the children and grandchildren.
• Ask the honoree how they want to be named — 어머니 / 아버지, or by name — before anything is printed.
• If relatives are abroad, a digital copy of the invitation to message is easier than posting a card.
• Keep the Korean and English on the same card so grandparents and grandchildren read the same thing.

For families who have done a Chilsoon or Palsoon across two countries: did you make one card in two languages, or separate Korean and English invitations?
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- Disclosure는 댓글 요청이 왔을 때만: `(Disclosure: I typeset bilingual Korean and English celebration paper for a living — Chilsoon and Palsoon invitation sets are some of mine, at SeoulWeddingPaper.)`
- 회원 개인의 실명·사례를 만들지 않았고, 본문의 예시는 샘플이며 실제 주문은 성함·날짜·장소·문구로 조판된다는 점을 흐름에서 분명히 했다.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-25)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop31.png`·`_panelcrop32.png`), 경계 크롭(`_boundary31.png`·`_boundary32.png`), 236×354 썸네일(`_thumb31.png`·`_thumb32.png`)로 재확인했다.
- 1차 렌더에서 #32의 패널 A 제목(`칠순 · 팔순 잔치 세트 · THREE PIECES IN THE SET`, y=342, 글리프 349~372)과 3칸 박스 상단(y=368)이 겹치는 것을 크롭에서 발견해, 박스를 y 378~462로 내리고 아래 섹션(제목 470, 카드 502~660, 메모 666, 패널 692)을 다시 배치해 겹침 0으로 재확인했다. #31은 마지막 메모를 y=731로 3px 내리고 패널 하단을 760으로 맞췄다.
- **#31**: `Korean Wedding Bojagi` 748.0px / `& Gift Wrapping Guide` 730.0px(한도 900), 한글 줄 655.4px(한도 900), 캡션 568.2px(한도 880), 패널 A 제목 385.0px, 4단계 제목 136.4·138.6·127.2·101.6px·한글 75.0·60.8·60.8·60.8px·설명 231.6·283.8·248.0·271.4px(한도 350/360), 패널 B 제목 488.0px, 3행 라벨 79.8·54.2·129.8px·한글 249.4·271.8·204.6px·영문 366.0·337.2·271.6px(한도 700), 메모 477.0px(한도 800), 배지 `NO CANVA · WE TYPESET IT FOR YOU` 522.8px(한도 800), 하단 문구 588.8·613.2·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1377(**≤1380**). 패널(334~760)은 빈 한지 구간만 덮고, 아트 첫 물체(동백 꽃잎)는 pin y≈848에서 시작해 온전히 보인다(`_boundary31.png`로 확인).
- **#32**: `Chilsoon & Palsoon` 614.5px / `70th & 80th Birthday Set` 767.5px(한도 900), 한글 줄 518.0px(한도 900), 캡션 501.8px(한도 880), 패널 A 제목 547.4px, 3칸 라벨 91.4·115.6·109.6px·제목 58.0px×3·한글 121.2·140.1·144.9px·영문 194.9·142.1·148.3px(한도 236), 패널 B 제목 391.0px, 샘플 카드 라벨 208.5px·제목 394.6px·영문 문구 358.6px·날짜 241.2px·장소 261.0px·가족 줄 319.2px(한도 760), 메모 579.0px(한도 800), 배지 522.8px(한도 800), 하단 문구 691.8·608.2·242.0px(한도 860), 최하단 URL y=1360 → 끝 y≈1377(**≤1380**). 패널(334~692)은 빈 한지 구간만 덮고, 아트 첫 물체(병풍 꼭대기)는 pin y≈702에서 시작해 온전히 보인다(`_boundary32.png`로 확인).
- **236×354 축소 가독성**: #31 헤드라인·한글 줄·`보자기 포장 4단계 · HOW TO WRAP`·4단계 제목·`세 가지 결혼 선물`·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘. #32 헤드라인·한글 줄·`칠순 · 팔순 잔치 세트`·3칸 제목(초대장·식순지·감사장)·`어머니의 팔순 잔치에 초대합니다`·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인, overflow 0).
- **아트 원본 검수**: 두 아트 원본 모두 `read_file`로 직접 열어 글자·숫자·워터마크 없음 확인. 864×1152. #31 아트는 보자기·함 상자·빈 태그·빈 카드·동백·대추밤만, #32 아트는 병풍·고임떡·동백 화병·다기·감·보자기·빈 초대장·빈 식순지만 그려져 있다.
- 금지·필수 표기 자체 점검(문서·스크립트 문자열·이미지 문구 전체): **신규 샵 개설 제안 0건** / 새 핀 두 장 이미지·제목·설명·ALT·태그·해시태그·커뮤니티 글에 **금액·세일·할인 숫자 0건**(`$`·`%`·free·sale·discount·off 없음 — 조판 스크립트의 모든 `check()` 출력 문자열로 정규식 검사, 0건) / `dol` 단독 영문어 토큰 0건 / 폐백 언급 0건 / `축의` 표현 0건 / `NO CANVA` 가치: 두 핀 배지·설명, 커뮤니티 글 디스클로저.
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb31.png`·`_thumb32.png`·`_panelcrop31.png`·`_panelcrop32.png`·`_boundary31.png`·`_boundary32.png`)은 확인용으로만 쓰고 커밋하지 않는다(스크립트가 재출력).

---

## 6. 핵심 파일 경로

- `promo/etsy/pin-31-korean-wedding-bojagi-gift-wrapping.png` (핀 #31, 1000×1500)
- `promo/etsy/pin-32-chilsoon-palsoon-birthday-set.png` (핀 #32, 1000×1500)
- `promo/etsy/source/compose_pin31.py` · `promo/etsy/source/compose_pin32.py` (재출력용)
- `promo/etsy/source/wedding-bojagi-gift-wrapping-art.png` · `promo/etsy/source/chilsoon-palsoon-banquet-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin31_pin32_2026-12-25.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin29_pin30_2026-12-24.md`(#29·#30), `etsy_promo_pin27_pin28_2026-12-24.md`(#27·#28), `etsy_promo_pin25_pin26_2026-12-23.md`(#25·#26), `etsy_promo_pin23_pin24_2026-12-23.md`(#23·#24), `etsy_promo_pin21_pin22_2026-12-22.md`(#21·#22), `etsy_promo_pin19_pin20_2026-12-22.md`(#19·#20), `etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10), `etsy_january_pins_2026-12-16.md`(#8·#9)
- 즉시 등록용 리스팅 세트: `etsy-ready-pack/hwangap-70th-80th/listing.md`(환갑·칠순·팔순 세트), `etsy-ready-pack/doljanchi-set/`, `etsy-ready-pack/parents-appreciation-card/` (핀 #31·#32의 전용 리스팅 세트는 아직 없음)
