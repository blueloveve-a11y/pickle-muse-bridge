# Etsy `SeoulWeddingPaper` — Pinterest 핀 #21·#22 + 커뮤니티 홍보글 패키지 (2026-12-22)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-22 (세컨드 폰 20:33 정기 생산 2트랙 — Etsy 사이드 트랙)
원칙 준수: **$19 신규 샵 개설 제안 없음**(기존 샵 유지) · **`dol` 단독 표기 없음**(이번 두 핀·본문 어디에도 쓰지 않음) · **구체 가격·세일 숫자 0건**(`$`·`%`·sale·discount 없음) · **폐백 언급 시 `paebaek` / `pyebaek` 병기** · **`NO CANVA` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1390**(Pinterest 하단 100px UI 오버레이 위) · 실제 외부 게시·Etsy 수정·계정 로그인 없음(초안·소재만 제작)
리스팅 URL: 환갑·칠순 세트(`etsy-ready-pack/hwangap-chilsoon-set/` 계열)와 폐백(`paebaek` / `pyebaek`) 가이드·3세대 번들(`etsy-ready-pack/3gen-bundle/` 계열)은 준비돼 있으나 새 핀 전용 리스팅은 아직 등록 전 → **현재 링크는 샵 홈**. 등록 후 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-21-hwangap-chilsoon-table-toast.png` | **핀 #21** — Hwangap & Chilsoon Birthday Table & Toast (환갑·칠순 생신상 차림 + 가족 토스트 한영 안내 카드) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-22-paebaek-pyebaek-pocket-guide.png` | **핀 #22** — Paebaek / Pyebaek Pocket Guide (폐백 절 순서 + 부모님 덕담 한글·로마자·영어 포켓 가이드) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/hwangap-birthday-table-art.png` | 핀 #21 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/paebaek-pocket-guide-art.png` | 핀 #22 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin21.py` | 핀 #21 조판 스크립트 (패널·아이콘 4종 + 토스트 3줄) | Pillow |
| `promo/etsy/source/compose_pin22.py` | 핀 #22 조판 스크립트 (패널·절 순서 3단계 + 덕담 3줄) | Pillow |
| `promo/etsy/etsy_promo_pin21_pin22_2026-12-22.md` | 이 문서 | — |

### 만든 방식
- **핀 #21**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 에디토리얼 정물: 낮은 어두운 호두나무 생신상(미역국 그릇, 흰·분홍 떡 접시, 전 접시, 사과·배·귤, 흰 찻주전자와 작은 잔 두 개, 분홍 모란 꽃병, 붉은 리본으로 묶은 황금빛 보자기, 나무 받침에 세운 빈 크림 카드), 상단 45%는 빈 한지. 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 300px → 450px, alpha 214), 하단 크림 페이드(1150→1215px). 중단(y 338~738)에 반투명 크림 가이드 패널(이중 금선)을 얹고, 아이콘 4종(미역국 그릇·떡 더미·과일·전 접시)은 **Pillow로 4배수 직접 작도** 후 다운샘플링했다. 모든 글자는 Noto Serif/Sans CJK KR 조판.
- **핀 #22**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 정물: 청실홍실(파랑·빨강 노리개끈)로 묶은 빈 크림 접지 포켓 카드, 흰 접시의 대추·밤, 네이비·빨강 복주머니 두 개, 접힌 인디고 천, 솔가지와 분홍 꽃잎, 연 베이지 천 위. 아트를 1000×1333으로 확대해 하단에 붙이고 위 167px은 빈 한지 반전으로 채웠다. 상단 크림 베일(300→450, alpha 214), 하단 페이드(1150→1215). 패널(338~738)은 **절 순서 3단계**(합장 손·대추밤 접시·합장 손 아이콘 + 화살표)와 **부모님 덕담 3문장**(한글 · 로마자 · 영어)으로 구성. 모든 글자는 Noto Serif/Sans CJK KR 조판.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #21 — `pin-21-hwangap-chilsoon-table-toast.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Hwangap & Chilsoon` / `Birthday Table & Toast`
- 한글 `환갑 · 칠순 생신상 · 가족 토스트 한영 안내 카드`
- 캡션 `60TH & 70TH BIRTHDAY · KOREAN + ENGLISH · PRINTABLE`
- 패널 A `생신상 차림 · THE BIRTHDAY TABLE`
  1. `01 Seaweed Soup` / `미역국 · birthday soup` / `A bowl of soup for a long, healthy life.`
  2. `02 Rice Cakes` / `떡 · white and pink rice cakes` / `Stacked high — a wish for many good days.`
  3. `03 Fruit` / `과일 · apples, pears, tangerines` / `A sweet table for a sweet year.`
  4. `04 Jeon` / `전 · golden savory pancakes` / `One more plate — the table is never short.`
- 패널 B `가족 토스트 · THREE FAMILY TOASTS`
  1. `01 자녀 대표 · THE HOST` / `어머니, 아버지, 키워 주셔서 감사합니다.` / `Thank you for everything, Mom and Dad.`
  2. `02 손주 · 가족 · FAMILY` / `예순 · 일흔, 오래오래 건강하세요.` / `Stay healthy, and stay with us for many years.`
  3. `03 모두 함께 · EVERYONE` / `어머니, 아버지, 위하여!` / `To Mom and Dad — geonbae!`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Hwangap & Chilsoon Birthday Table & Toast Card Set` / `5×7 CARD · TABLE CARDS · TOAST SCRIPT · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #22 — `pin-22-paebaek-pyebaek-pocket-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Paebaek / Pyebaek` / `Pocket Guide`
- 한글 `폐백(Paebaek / Pyebaek) 절 순서 · 덕담 한영 포켓 가이드`
- 캡션 `PAEBAEK / PYEBAEK · BOW ORDER · BLESSING LINES · KOREAN + ENGLISH`
- 패널 A `절 순서 · BOW ORDER`
  1. `01 To the Groom's Parents` / `신랑 측 부모님께 절` / `Bow here first, both of you together.`
  2. `02 Dates & Chestnuts` / `대추 · 밤 나누기` / `Parents share dates and chestnuts.`
  3. `03 To the Bride's Parents` / `신부 측 부모님께 절` / `Then the second bow — bride's parents.`
- 패널 B `부모님 덕담 · BLESSING LINES TO SAY`
  - `“ 잘 살아라` / `jal sara` / `Live well, the two of you.`
  - `“ 행복하게 살아라` / `haengbokhage sara` / `Be happy together.`
  - `“ 서로 아껴라` / `seoro akkyeora` / `Look after each other.`
  - 메모 `Hold it folded through the bow — Korean, romanized, English on one card.`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Paebaek / Pyebaek Pocket Guide — Bow Order & Blessing Lines` / `FOLDED POCKET CARD · 5×7 & A4 · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 새 소재 선정 — 기존 핀 #1~#20과 겹치지 않게 한 것

브리프 추천 방향(환갑·칠순 생신상/토스트 · 폐백 절 순서·덕담 포켓 가이드)을 그대로 쓰지 않고, 기존 핀과 겹치는 부분을 먼저 대조한 뒤 **각도·산출물·아트·검색어를 갈라** 확정했다.

| 기존 핀 | 기존 | #21·#22가 다르게 간 지점 |
|---|---|---|
| #18 환갑·칠순 한영 감사장 (12/21) | 짙은 나무 쟁반 위 접지 카드 앞면에 **감사장 편지문**(`감사장 · Tribute`, `어머니 · 아버지께`) 원근 조판 | **#21**은 감사장(편지)이 아니라 **생신상 차림 4종 + 가족 토스트 3줄**을 다루는 **잔치 안내 카드**. 카드 앞면 편지문 조판이 없고, 아트도 식탁 전경(미역국·전·떡·과일·모란·보자기)으로 완전히 다르다. 검색어 `birthday table`·`family toast` |
| #8 Korean 60th & 70th Birthday (12/16) | 모란·백자 항아리 정물, 빈 카드, `Korean 60th & 70th Birthday` | #21은 카드 상품 핀이 아니라 **상차림·토스트 진행 가이드**(아이콘 4종 + 토스트 3줄). 헤드라인도 `Birthday Table & Toast` |
| #14 가족 의례 밀스톤 가이드 (12/19) | 백일·돌·환갑·칠순·팔순 5행 목록 | #21은 환갑·칠순 **한 잔치**의 상과 토스트만 다룸 |
| #16 봄 웨딩 폐백(`paebaek` / `pyebaek`) 가이드 (12/20) | 벚꽃 정물 + 카드 앞면에 **4단계**(양가 부모께 절 → 대추·밤 → 덕담 → 첫 포옹) + 3세대 번들 | **#22**는 접지 **포켓 카드** 제품. 4단계가 아니라 **절 순서 3단계**(신랑 측 먼저 → 대추·밤 → 신부 측) + 실제로 읽는 **덕담 문구 3줄(한글·로마자·영어)**. 번들 언급 없음, 아트도 청실홍실 포켓 카드·복주머니·인디고 천 |
| #9 폐백(`paebaek` / `pyebaek`) 세리머니 가이드 (12/16) | 청사초롱·대추·밤·소나무 정물 + 하단 4단계 텍스트 나열 | #22는 아이콘·화살표 순서도 + **로마자 발음·영어 뜻이 붙은 덕담 문장**이 중심. 아트·팔레트(인디고·크림·골드)가 다름 |
| #1 폐백(`paebaek` / `pyebaek`) 인포그래픽 (초기 게시) | 초기 인포그래픽 | #22는 2027 시즌용 **포켓 가이드 카드 제품 핀**, `pocket guide`·`bow order`·`blessing lines` 검색어 |
| #13·#15·#19 설날 카드 | 설날 시즌 감사장·세배·봉투 | 두 핀 모두 설날 시즌과 무관(생신·결혼식) |
| #17 돌잔치·돌잡이, #20 백일 | 돌·백일 | 두 핀 모두 돌·백일과 무관 |

---

## 1. 핀 #21 — Hwangap & Chilsoon Birthday Table & Toast

**이미지**: `promo/etsy/pin-21-hwangap-chilsoon-table-toast.png`

**제목 (84자 / 100자 이내)**
```
Hwangap & Chilsoon Birthday Table & Toast: Korean & English 60th 70th Birthday Guide
```

**설명 (499자 / 500자 이내)**
```
Planning a parent's 60th (hwangap) or 70th (chilsoon) birthday dinner? This bilingual guide card sets the table in Korean and English — seaweed soup, rice cakes, fruit and jeon — then three family toasts with sample lines for the host, the grandchildren and everyone together. Same layout in both languages, so every relative can follow. Send the names and how you address them; we typeset both languages for you — no Canva, no editing app. 5x7 cards, printable PDF. Save it for the birthday dinner.
```

**보드**
- 1순위: `Korean Family Celebrations` (이름의 보드를 만들었다면 그쪽. 없으면 기존 보드 `Korean Wedding Ideas` — 직전 #16(2/2)·#19(1/16)와 3일 이상 간격을 지켜 2/17에 올림)
- 2순위: `Korean 60th & 70th Birthday` (이름의 보드가 있으면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (환갑·칠순·팔순 세트는 `etsy-ready-pack/`에 준비돼 있으나 아직 등록 전 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `hwangap` | 7 | 8 | `family toast` | 12 |
| 2 | `chilsoon` | 8 | 9 | `korean english` | 14 |
| 3 | `chilsun` | 7 | 10 | `bilingual card` | 14 |
| 4 | `60th birthday` | 13 | 11 | `printable card` | 14 |
| 5 | `70th birthday` | 13 | 12 | `환갑` | 2 |
| 6 | `korean birthday` | 15 | 13 | `no canva` | 8 |
| 7 | `birthday table` | 14 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 147자)**
```
#hwangap #chilsoon #60thbirthday #70thbirthday #koreanbirthday #birthdaytable #familytoast #환갑 #칠순 #bilingualcard #koreanenglish #seoulweddingpaper
```

**ALT 텍스트**
```
Hwangap and Chilsoon birthday table and toast pin: watercolor pastel still life on warm hanji — a low dark walnut Korean birthday table with a white bowl of seaweed soup, a plate of white and pink rice cakes, a plate of golden jeon pancakes, a bowl of apples, pears and tangerines, a white teapot and two small cups, a vase of blush peonies, an ochre silk bojagi tied with a deep red ribbon and a blank ivory card on a wooden stand — under a cream guide panel titled 생신상 차림 · THE BIRTHDAY TABLE with four round icons labeled Seaweed Soup, Rice Cakes, Fruit and Jeon, and 가족 토스트 · THREE FAMILY TOASTS with three sample toasts: 어머니, 아버지, 키워 주셔서 감사합니다. / Thank you for everything, Mom and Dad.; 예순 · 일흔, 오래오래 건강하세요. / Stay healthy, and stay with us for many years.; 어머니, 아버지, 위하여! / To Mom and Dad — geonbae! — headline Hwangap & Chilsoon Birthday Table & Toast, 환갑 · 칠순 생신상 · 가족 토스트 한영 안내 카드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 환갑·칠순 잔치는 어버이날(5월 8일) 전후와 추석·설에 몰린다. **2월 17일(수)** 발행을 권한다(아래 3번 발행 순서 — #18 2/12와 5일 간격). 4월 말~5월 초(어버이날 3주 전)에 다른 보드로 한 번 더 재저장해 조회를 노린다.
- 생신상 음식(미역국·떡·과일·전)은 일반적으로 알려진 차림이고, 가족마다 상이 다르다. "이름·호칭·원하는 토스트 문구를 받아 두 언어로 다시 조판한다"로 답한다.
- 토스트 3줄 문구는 샘플이다. `자녀 대표`·`손주·가족`·`모두 함께` 세 역할로 나눠 어느 가족이든 그대로 쓸 수 있게 했다.
- 같은 생신상 정물 아트를 1000×1000 크롭으로 Etsy 환갑·칠순 세트 리스팅 2번 컷에 재활용할 수 있다.
- `chilsoon`과 `chilsun` 두 로마자 표기를 태그에 함께 넣어 검색을 둘 다 잡았다(헤드라인은 기존 #18과 맞춰 `Chilsoon`).

---

## 2. 핀 #22 — Paebaek / Pyebaek Pocket Guide

**이미지**: `promo/etsy/pin-22-paebaek-pyebaek-pocket-guide.png`

**제목 (86자 / 100자 이내)**
```
Paebaek / Pyebaek Pocket Guide: Korean & English Bow Order & Blessing Lines, Printable
```

**설명 (493자 / 500자 이내)**
```
Paebaek (also spelled pyebaek) is the bow that closes a Korean wedding. This folded pocket guide lays the order out in Korean and English — bow to the groom's parents first, share dates and chestnuts, then bow to the bride's parents — and gives three sample blessing lines in Hangul, romanization and English, so the couple and guests can follow. Send your family's own wording; we typeset both languages for you — no Canva, no editing app. 5x7 and A4, printable. Save it for the wedding week.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #1·#5·#9·#11·#13·#15·#16·#19가 간 보드. #16(2/2)·#19(1/16)와 3일 이상 간격을 지켜 2/22에 올림)
- 2순위: `Paebaek / Pyebaek · Hanbok · Korean Ceremony` (이름의 보드를 만들었다면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (폐백(`paebaek` / `pyebaek`) 가이드·3세대 번들 계열은 `etsy-ready-pack/3gen-bundle/`으로 준비돼 있으나 새 포켓 가이드 리스팅은 아직 등록 전 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `paebaek pyebaek` | 15 | 8 | `pocket guide` | 12 |
| 2 | `paebaek` | 7 | 9 | `korean english` | 14 |
| 3 | `pyebaek` | 7 | 10 | `bilingual printable` | 19 |
| 4 | `korean wedding` | 14 | 11 | `printable pdf` | 13 |
| 5 | `bow order` | 9 | 12 | `폐백` | 2 |
| 6 | `blessing lines` | 14 | 13 | `no canva` | 8 |
| 7 | `korean bride` | 12 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 129자)**
```
#paebaek #pyebaek #koreanwedding #paebaekpyebaek #bilingualprintable #koreanenglish #pocketguide #폐백 #boworder #seoulweddingpaper
```

**ALT 텍스트**
```
Paebaek / Pyebaek pocket guide pin: watercolor pastel still life on warm hanji — a blank folded ivory pocket card with a thin gold border tied with a blue and red silk cord, a white porcelain dish of red jujubes and chestnuts, navy and deep red silk drawstring pouches, a folded indigo cloth, pine needles and pale pink blossoms on a linen table — under a cream guide panel titled 절 순서 · BOW ORDER with three numbered round icons and chevrons: To the Groom's Parents (신랑 측 부모님께 절, Bow here first, both of you together), Dates & Chestnuts (대추 · 밤 나누기, Parents share dates and chestnuts), To the Bride's Parents (신부 측 부모님께 절, Then the second bow — bride's parents), then 부모님 덕담 · BLESSING LINES TO SAY with three lines: 잘 살아라 / jal sara / Live well, the two of you.; 행복하게 살아라 / haengbokhage sara / Be happy together.; 서로 아껴라 / seoro akkyeora / Look after each other., headline Paebaek / Pyebaek Pocket Guide, 폐백(Paebaek / Pyebaek) 절 순서 · 덕담 한영 포켓 가이드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌(3~5월) 준비 구간. **2월 22일(월)** 발행을 권한다(#21 2/17과 5일 간격). 3월 첫째 주에 다른 보드로 1회 재저장.
- 절 순서는 널리 쓰이는 방식(신랑 측 부모님 → 대추·밤 → 신부 측 부모님)을 따랐다. 지역·가족·주례자에 따라 순서가 다르고, 친정에도 절하는 맞폐백을 하는 가족도 있다. "가족마다 다르니 원하는 순서·문구를 받아 다시 조판한다"로 답한다.
- 덕담 3줄은 샘플이다. 실제 주문은 가족이 쓰는 말을 한글·로마자·영어로 조판한다.
- `paebaek`과 `pyebaek`을 제목·설명·ALT·태그·해시태그·이미지 어디서나 **항상 병기**했다.
- 같은 포켓 카드 아트를 1000×1000 크롭으로 폐백(`paebaek` / `pyebaek`) 리스팅 2번 컷에 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#22)

| 날짜 | 핀 | 링크 | 이유 |
|---|---|---|---|
| **1/16(토)** | #19 설날 세배 예절·세뱃돈/감사 봉투 | 샵 홈 | 설날 2/7 전 3주 — 기존 계획 |
| **1/21(목)** | #20 백일 100일 체크리스트·테이블 카드 | 샵 홈 | 겨울 백일 시즌 — 기존 계획 |
| 1/27(수) | #15 설날 부모님 감사장 | 샵 홈 | 설날 2/7 전 11일 — 기존 계획 |
| 2/2(화) | #16 봄 웨딩 폐백(paebaek / pyebaek) 가이드 | 샵 홈 | 기존 계획 |
| 2/7(일) | #17 돌잔치·돌잡이 한영 테이블 가이드 | 샵 홈 | 기존 계획 |
| 2/12(금) | #18 환갑·칠순 한영 감사장 | 샵 홈 | 기존 계획 |
| **2/17(수)** | **#21 환갑·칠순 생신상·가족 토스트 가이드** | 샵 홈 | #18과 5일 간격. 어버이날 시즌 전 미리 노출 |
| **2/22(월)** | **#22 Paebaek / Pyebaek 포켓 가이드** | 샵 홈 | #21과 5일 간격. 봄 웨딩 성수기 준비 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #21은 4월 말~5월 초, #22는 3월 첫째 주에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `dol` 단독 표기 없음 · `paebaek` / `pyebaek` 병기 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/KoreanFood` (대안: `r/Korean` · `r/korea`)

**이미지**: 없음(텍스트 글).
**게시 시점**: 2/17 #21 발행과 같은 주.
**제목**
```
What goes on a Korean 60th/70th birthday table (생신상) — and what's said in the family toast
```
**본문**
```
My parents' 60th is coming up and relatives keep asking what goes on the table, so here is the short version we put together for our family. Every family does it differently.

The birthday table (생신상, saengsinsang) for a 60th (환갑, hwangap) or 70th (칠순, chilsoon) usually has:
- 미역국 (miyeok-guk) — seaweed soup. The birthday soup; a bowl for the birthday person.
- 떡 (tteok) — rice cakes, often white and pink, stacked for a long, good life.
- 전 (jeon) — golden savory pancakes, a plate or three.
- 과일 (gwail) — apples, pears and tangerines; a sweet table for a sweet year.
Families add their own: 갈비찜, 잡채, 생선, and these days a cake too.

The toast part (가족 토스트): usually a child speaks first — thank you for raising us — then a grandchild or a sibling adds a line, and everyone raises the glass together: 어머니, 아버지, 건강하세요 ("stay healthy, Mom and Dad") or just 위하여! (wihayeo — cheers).

Words that come up:
- 예순 (yesun) sixty, 일흔 (ilheun) seventy — native Korean numbers used for ages
- 환갑 (hwangap) the 60th, the full zodiac cycle; 칠순 (chilsoon) the 70th
- 덕담 (deokdam) — a blessing said aloud

Different families do it differently: a big restaurant dinner, a home table, or no speech at all. What's on your family's table, and what does the toast sound like?

(Disclosure: I typeset bilingual Korean/English ceremony paper for a living — a hwangap & chilsoon birthday table & toast card set is one of mine, at SeoulWeddingPaper. No link in this post and no pitch. Happy to answer wording questions in the comments.)
```
**게시 메모·규정 준수**
- `r/KoreanFood`는 음식 사진·질문 중심 커뮤니티라 상점 홍보에 엄격하다. **게시 전 서브레딧 규칙을 확인**하고, 홍보 성격이 문제가 되면 Disclosure 문단을 빼고 순수 상차림·어휘 정보 글로 압축해 올린다. 샵 언급은 "어디서 구하냐"는 댓글이 왔을 때만.
- `r/Korean`에 올릴 경우 제목을 `Korean 60th/70th birthday table (생신상) vocabulary — and what's said in the family toast`로 바꿔 같은 본문을 쓴다. 서브레딧 간 크로스포스트는 3~5일 간격, 각 규칙을 따로 확인.
- `r/AsianParentStories`는 지원·공감 중심 커뮤니티라 상점 언급이 큰 반감을 산다 — **여기에는 홍보성 글을 올리지 않는다.**
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음 — 돌 관련 단어 자체를 쓰지 않았다.
- 생신상 음식·토스트 순서는 일반적으로 알려진 관습이고, 가족마다 다르다는 점을 본문에 명시해 단정하지 않았다.

### 글 2 — Facebook 한인·다문화 웨딩 커뮤니티 (예: `Korean Wedding` · `국제커플 웨딩` · `Asian & Korean Weddings` 그룹)

**이미지**: `promo/etsy/pin-22-paebaek-pyebaek-pocket-guide.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.
**게시 시점**: 2/22 #22 발행과 같은 주. Reddit 글과 3~5일 간격.

**본문**
```
폐백 (paebaek / pyebaek) — the bow that closes a Korean wedding — asks a lot of the couple: who bows first, what the parents say back, what to answer. Here is the short version we keep handing to couples in mixed families.

Order (every family and officiant does it a little differently — confirm with your 양가):
1. 신랑 측 부모님께 절 — the couple bows to the groom's parents first.
2. 대추·밤 — the parents share dates and chestnuts, a wish for children (traditionally tossed into the bride's skirt).
3. 신부 측 부모님께 절 — then the second bow, to the bride's parents. Some families do this as a matching bow (맞폐백); some do not. Ask first.

Blessing lines you will hear (부모님 덕담):
• 잘 살아라 — jal sara — "Live well, the two of you."
• 행복하게 살아라 — haengbokhage sara — "Be happy together."
• 서로 아껴라 — seoro akkyeora — "Look after each other."

What helps in a mixed family:
• Put Hangul, a romanization and English on one folded card — the couple can hold it through the bow and guests can follow.
• Ask both mothers how they want to be addressed before anything is printed.
• Decide whether to do 폐백 (paebaek / pyebaek) at all — many couples skip it, and that is fine too.

How did your family do the bow — together, bride only, or skipped it? What did your parents say?

(Full disclosure: I typeset bilingual Korean and English ceremony paper for a living — a Paebaek / Pyebaek pocket guide is one of mine, at SeoulWeddingPaper. No link in this post; happy to answer wording questions in the comments.)
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- 회원 개인의 실명·사례를 만들지 않았고, 일반적인 폐백(`paebaek` / `pyebaek`) 풍습 설명만 인용했다. 순서·맞폐백 여부는 가족마다 다르다는 점을 본문에 명시했다.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-22)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 패널 크롭(`_panelcrop21.png`·`_panelcrop22.png`)으로 아이콘·글자 겹침을 재확인했다.
- **#21**: `Hwangap & Chilsoon` 669.5px / `Birthday Table & Toast` 722.5px(한도 900), 한글 줄 623.4px(한도 900), 캡션 433.0px, 패널 A 제목 410.0px, 항목 4종 영문 48.6~151.2px·한글 163.6~237.8px·설명 166.0~243.0px(한도 350/360), 패널 B 제목 426.0px, 토스트 라벨 123.0~133.0px·한글 192.6~330.4px·영문 166.8~255.0px(한도 700), 배지 `NO CANVA · WE TYPESET IT FOR YOU` 522.8px(한도 800), 하단 문구 663.6px / 438.0px / 242.0px(한도 860), 최하단 URL y=1360 → 끝 y=1376(**≤1390**). 패널(338~738)은 빈 한지 구간만 덮고, 모란·과일·미역국·전·떡·보자기·찻주전자가 있는 생신상 정물은 y 745~1150에서 온전히 보인다(경계 크롭 `_boundary21.png`로 확인 — 모란 꽃잎이 패널 아래에서 잘리지 않음).
- **#22**: `Paebaek / Pyebaek` 586.0px / `Pocket Guide` 419.5px(한도 900), 한글 줄 788.0px(한도 900), 캡션 557.2px, 패널 A 제목 244.0px, 단계 3종 영문 173.2~223.2px·한글 102.8~126.0px·설명 192.6~220.4px(한도 270), 패널 B 제목 438.0px, 덕담 한글 91.2~155.1px·로마자 42.5~117.0px·영어 148.4~194.0px(한도 180/170/360), 메모 444.4px(한도 800), 배지 522.8px(한도 800), 하단 문구 777.2px / 377.0px / 242.0px(한도 860), 최하단 URL y=1360 → 끝 y=1376(**≤1390**). 패널(338~738)은 빈 한지 구간만 덮고, 포켓 카드·대추밤 접시·복주머니·인디고 천·솔가지가 있는 정물은 y 754~1150에서 보인다. 하단 크림 페이드는 #19·#20과 같은 방식(1150→1215)으로, 포켓 카드 아랫부분과 청실홍실 술이 배지 앞에서 자연스럽게 페이드된다(경계 크롭 `_boundary22.png`).
- **236×354 축소 가독성**: #21 헤드라인·한글 줄·패널 두 제목·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄이 읽힘, 항목 4종 영문 제목과 토스트 한글 줄이 읽힘. #22 헤드라인·한글 줄·`절 순서 · BOW ORDER`·단계 3종 제목·`잘 살아라`·배지·하단 첫 줄이 읽힘.
- 폭 검산: 모든 문장을 두 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인).
- 금지·필수 표기 자체 점검(문서·스크립트 문자열·이미지 문구 전체): `$19` 신규 샵 개설 제안 없음(금지 규칙을 적은 머리말·검수 줄에만 등장) / 새 핀 두 장 이미지·제목·설명·ALT·커뮤니티 글에 **가격·세일·할인 숫자 0건**(문서 안 비교표·여백 같은 기하 수치 제외) / `paebaek`·`pyebaek`·폐백은 #22 계열(이미지·제목·설명·ALT·태그·해시태그·글 2)에서만 등장하고 **모든 등장 위치에서 두 표기를 함께** 씀(#21 계열·글 1에는 폐백 관련 단어 0건) / `dol` 단독 영단어 토큰은 금지 규칙을 적은 머리말·검수 줄과 스크립트 docstring에만 등장(새 핀 이미지·설명·ALT·커뮤니티 글에는 0건) / `No Canva` 가치: 두 핀 배지·캡션·설명, 커뮤니티 글 디스클로저 / 두 아트 원본 모두 글자·숫자·워터마크 없음(생성 직후 `read_file`로 확인).
- 치수·모드: 두 PNG 모두 1000×1500, RGB. (스크립트로 확인)
- 임시 크롭(`_thumb21.png`·`_thumb22.png`·`_panelcrop21.png`·`_panelcrop22.png`·`_boundary21.png`·`_boundary22.png`·`_artbottom21.png`·`_artbottom22.png`)은 확인용으로만 쓰고 커밋하지 않는다(썸네일·패널 크롭은 스크립트가 재출력).

---

## 6. 핵심 파일 경로

- `promo/etsy/pin-21-hwangap-chilsoon-table-toast.png` (핀 #21, 1000×1500)
- `promo/etsy/pin-22-paebaek-pyebaek-pocket-guide.png` (핀 #22, 1000×1500)
- `promo/etsy/source/compose_pin21.py` · `promo/etsy/source/compose_pin22.py` (재출력용)
- `promo/etsy/source/hwangap-birthday-table-art.png` · `promo/etsy/source/paebaek-pocket-guide-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin21_pin22_2026-12-22.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_promo_pin19_pin20_2026-12-22.md`(#19·#20), `etsy_promo_pin17_pin18_2026-12-21.md`(#17·#18), `etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10), `etsy_january_pins_2026-12-16.md`(#8·#9)
