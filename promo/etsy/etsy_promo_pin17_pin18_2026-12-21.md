# Etsy `SeoulWeddingPaper` — Pinterest 핀 #17·#18 + 커뮤니티 홍보글 패키지 (2026-12-21)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-21 (세컨드 폰 정기 생산 사이드 트랙)
원칙 준수: **$19 신규 샵 개설 제안 없음**(기존 샵 유지) · **`dol` 단독 표기 없음**(`Doljanchi`·`Doljabi`만 사용) · **폐백·`paebaek`/`pyebaek` 언급 없음**(이번 두 핀은 돌잔치·환갑/칠순 주제) · **`No Canva` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1390**(Pinterest 하단 100px UI 오버레이 위) · 실제 커뮤니티 업로드·외부 계정 로그인·결제 없음(초안·소재만 제작)
가격 표기: 이번 두 핀 이미지·설명문에는 **가격·세일 문구를 넣지 않았다**(상시 25% 세일 전환 전이므로).
리스팅 URL: 돌잔치·백일 세트(`etsy-ready-pack/doljanchi-baekil-set/` 계열)와 환갑·칠순·팔순 세트(`etsy-ready-pack/hwangap-chilsoon-set/` 계열)는 준비돼 있으나 **Etsy 등록 전 → 현재 링크는 샵 홈**. 등록 후 리스팅 URL로 교체한다.

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-17-doljanchi-doljabi-table-guide.png` | **핀 #17** — Doljanchi & Doljabi Guide (돌잔치·돌잡이 한영 테이블 가이드·아이콘 안내) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-18-hwangap-chilsoon-card.png` | **핀 #18** — Hwangap & Chilsoon Tribute Card (환갑·칠순 한영 가족 감사장) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/doljanchi-table-art.png` | 핀 #17 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/hwangap-chilsoon-card-art.png` | 핀 #18 배경 아트 원본 (글자·숫자·워터마크 없음) | 864×1152, `images` CLI 생성 |
| `promo/etsy/source/compose_pin17.py` | 핀 #17 조판 스크립트 (패널·아이콘 벡터·문구) | Pillow |
| `promo/etsy/source/compose_pin18.py` | 핀 #18 조판 스크립트 (카드면 원근 조판) | Pillow + OpenCV |
| `promo/etsy/etsy_promo_pin17_pin18_2026-12-21.md` | 이 문서 | — |

### 만든 방식
- **핀 #17**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 에디토리얼 돌상 정물(백설기 더미, 송편, 대추·밤, 사과·배, 금색 초, 분홍·민트 보자기, 색동 천), 상단 45%는 빈 한지. 아트(864×1152)를 1000×1333으로 확대해 하단에 붙이고 위 167px은 상단 빈 한지를 상하 반전해 이어 붙였다. 상단 크림 베일(plateau 310px → 470px, alpha 214), 하단 크림 페이드(1150→1215px). 중단(y 342~792)에 반투명 크림 가이드 패널(테두리 이중 금선)을 얹고, 아이콘 8종(백설기·송편·대추/밤·과일·연필·실타래·동전·쌀그릇)은 **Pillow로 4배수 직접 작도** 후 다운샘플링했다. 모든 글자는 Noto Serif/Sans CJK KR 조판.
- **핀 #18**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 파스텔 정물: 짙은 나무 쟁반 위 빈 크림 접지 카드(금선 테두리), 동백꽃과 소나무 가지, 찻잔, 오색 경단 접시, 금빛 보자기와 붉은 리본. 아트 상단 빈 한지 300px을 잘라내고 1000×986으로 확대해 y=229~1215에 배치, 위 229px은 아트 상단 한지 조각을 늘려 채우고, y 1215 아래는 크림 바탕(배지·푸터). 상단 크림 베일(plateau 330→480, alpha 205), 하단 페이드(1120→1215). 빈 카드 앞면 금선 네 모서리(아트 기준 `TL 203,624 · TR 478,588 · BR 493,795 · BL 233,851` → 1000×1500 기준 `TL 235,604 · TR 553,562 · BR 571,802 · BL 270,867`)에 **원근 변환**(0.84 인셋)으로 한영 감사장 샘플을 인쇄된 것처럼 얹었다.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #17 — `pin-17-doljanchi-doljabi-table-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Doljanchi &` / `Doljabi Guide`
- 한글 `돌잔치 · 돌잡이 한영 안내 카드`
- 캡션 `KOREAN + ENGLISH · PRINTABLE · TABLE GUIDE`
- 패널 A `돌상 차림 · THE DOLJANCHI TABLE`
  - `01 Baekseolgi` / `백설기 · Steamed rice cake` / `Purity — a clean beginning`
  - `02 Songpyeon` / `송편 · Half-moon rice cake` / `Gratitude — a good harvest`
  - `03 Jujubes & Chestnuts` / `대추 · 밤 · Jujube & chestnut` / `Family — many blessings`
  - `04 Fruit` / `과일 · Apples & pears` / `Abundance — a sweet year`
- 패널 B `돌잡이 선물 · THE DOLJABI TABLE` — `연필 · Pencil` / `실타래 · Thread` / `동전 · Coins` / `쌀그릇 · Rice bowl`
- 패널 하단 메모 `8 classic picks on one board — each icon labeled in Korean + English`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Doljanchi & Doljabi Bilingual Guide Card` / `5×7 TABLE CARD · 11×14 DOLJABI BOARD · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #18 — `pin-18-hwangap-chilsoon-card.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Hwangap & Chilsoon` / `Tribute Card`
- 한글 `환갑 · 칠순 한영 감사장`
- 캡션 `KOREAN + ENGLISH ON ONE CARD`
- 카드 앞면(원근 조판) `HWANGAP · CHILSOON` / `감사장 · Tribute` / `어머니 · 아버지께` / `예순 · 일흔을 축하드립니다` / `Thank you for a lifetime of love` / `자녀 · 손주 일동` / `with love, from your children`
- 배지 `WE SET THE NAMES — NO EDITING`
- 하단 `Hwangap & Chilsoon Family Tribute Card` / `KOREAN + ENGLISH · 5×7 & A4 · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 기존 핀 #1~#16과 겹치지 않게 한 것

| 기존 핀 | 기존 | #17·#18이 다르게 간 지점 |
|---|---|---|
| #10 돌잡이 8종 도해 | 8개 돌잡이 상징의 의미를 2×4 아이콘 그리드로 | **#17**은 돌잡이를 4개 칩 한 줄로만 줄이고, 중심은 **돌상 차림(백설기·송편·대추·밤·과일)** 4종 한영 의미 + **실사풍 돌상 정물 아트**. 검색어도 `table guide`·`doljanchi table` |
| #12 백일·돌잔치 체크리스트 | 할 일 체크리스트 | #17은 체크리스트가 아니라 **상 차림·돌잡이 아이콘 안내 카드** |
| #14 가족 의례 밀스톤 가이드 | 5개 의례 목록 | #17은 돌잔치·돌잡이 단일 주제의 상·아이콘 가이드 |
| #8 환갑 60th 핀 | 모란·백자 항아리 정물, 빈 카드, `Korean 60th & 70th Birthday` | **#18**은 **동백·소나무·쟁반·오색 경단·보자기** 정물, 카드 앞면에 **한영 감사장 샘플 인쇄**(`감사장 · Tribute`, `어머니 · 아버지께`, `예순 · 일흔을 축하드립니다`), 배지 `WE SET THE NAMES — NO EDITING` |
| #15 설날 부모님 감사장 | 설날 시즌·감나무·2027 | #18은 시즌 무관 **환갑·칠순** 전용, `hwangap`·`chilsoon` 검색어 |

---

## 1. 핀 #17 — Doljanchi & Doljabi Guide

**이미지**: `promo/etsy/pin-17-doljanchi-doljabi-table-guide.png`

**제목 (80자 / 100자 이내)**
```
Doljanchi & Doljabi Table Guide: Korean & English First Birthday Card, Printable
```

**설명 (486자 / 500자 이내)**
```
Setting the doljanchi table? This bilingual guide card lays out the first-birthday table in Korean and English — baekseolgi rice cake, songpyeon, jujubes and chestnuts, fruit — then the doljabi picks: pencil, thread, coins and rice bowl. Same layout in both languages so grandparents and guests can read together. Send the baby's name and the date; we typeset both languages for you. No Canva, no editing app. 5x7 card and 11x14 board. Save this for the first birthday you are planning.
```

**보드**
- 1순위: `Korean First Birthday & Doljanchi` (기존 보드 — #10·#12가 간 보드. #12와 최소 7일 간격)
- 2순위: `Korean Family Celebrations` (이름의 보드를 만들었다면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (돌잔치·백일 세트·돌잡이 보드는 준비돼 있으나 아직 등록 전 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `doljanchi` | 9 | 8 | `korean english` | 14 |
| 2 | `doljabi` | 7 | 9 | `table guide` | 11 |
| 3 | `first birthday` | 14 | 10 | `printable pdf` | 13 |
| 4 | `korean birthday` | 15 | 11 | `korean party` | 12 |
| 5 | `korean 1st bday` | 16 | 12 | `doljabi board` | 13 |
| 6 | `돌잔치` | 3 | 13 | `no canva` | 8 |
| 7 | `bilingual printable` | 19 | | | |

**해시태그 (핀 설명 끝에 붙일 때, 138자)**
```
#doljanchi #doljabi #koreanfirstbirthday #돌잔치 #bilingualprintable #koreanenglish #tableguide #printablepdf #koreanparty #seoulweddingpaper
```

**ALT 텍스트**
```
Doljanchi and Doljabi guide pin: watercolor pastel still life of a Korean first birthday table on warm hanji — stacked white baekseolgi rice cakes, half-moon songpyeon, a bowl of jujubes and chestnuts, apples and a pear, a pink and mint silk bojagi and a saekdong cloth — under a cream guide panel with four illustrated table items and four doljabi picks, headline Doljanchi & Doljabi Guide, 돌잔치 · 돌잡이 한영 안내 카드, red badge NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 첫 돌 시즌은 연중 꾸준하지만 봄·가을 주말 잔치가 많아 **2월 초 발행**(#16 폐백 가이드 2/2 다음 칸, **2/7 전후**) 뒤 4월 초에 한 번 더 재저장해 조회를 노린다.
- 돌상 4종의 의미(백설기=정결한 시작, 송편=감사와 풍요, 대추·밤=가족과 복, 과일=풍요)는 일반적 해석이다. 가족마다 상 차림이 다르므로 "이름·날짜와 원하는 문구를 받아 두 언어로 다시 조판한다"로 답한다.
- 돌잡이 칩 4개는 8종 보드(#10) 중 대표 4종만 시각화한 것. `8 classic picks on one board` 문구 그대로 안내한다.
- 같은 돌상 정물 아트는 1000×1000 크롭으로 Etsy 돌잔치·백일 세트 리스팅 2번 컷에 재활용할 수 있다.

---

## 2. 핀 #18 — Hwangap & Chilsoon Tribute Card

**이미지**: `promo/etsy/pin-18-hwangap-chilsoon-card.png`

**제목 (75자 / 100자 이내)**
```
Hwangap & Chilsoon Tribute Card: Korean & English 60th 70th Birthday Letter
```

**설명 (394자 / 500자 이내)**
```
For a parent's 60th (hwangap) or 70th (chilsoon) birthday, a bilingual family tribute card — Korean above, English below, same layout. Children and grandchildren sign together and the elders can read every line. Send the names and how you address them; we set the names and typeset both languages for you — no editing app, no Canva. 5x7 and A4, printable. Save it for the next family milestone.
```

**보드**
- 1순위: `Korean Family Celebrations` (이름의 보드가 있으면 그쪽. 없으면 `Korean Wedding Ideas`에 올리고 #8과 최소 10일 간격)
- 2순위: `Korean 60th & 70th Birthday` (만든 보드가 있으면 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (환갑·칠순·팔순 세트는 `etsy-ready-pack/`에 준비돼 있으나 아직 등록 전 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `hwangap` | 7 | 8 | `bilingual card` | 14 |
| 2 | `chilsoon` | 8 | 9 | `korean english` | 14 |
| 3 | `60th birthday` | 13 | 10 | `printable card` | 14 |
| 4 | `70th birthday` | 13 | 11 | `korean parents` | 14 |
| 5 | `korean birthday` | 15 | 12 | `family letter` | 13 |
| 6 | `tribute card` | 12 | 13 | `no canva` | 8 |
| 7 | `감사장` | 3 | | | |

**해시태그 (138자)**
```
#hwangap #chilsoon #koreantribute #60thbirthday #70thbirthday #환갑 #칠순 #감사장 #bilingualcard #koreanenglish #printablecard #seoulweddingpaper
```

**ALT 텍스트**
```
Hwangap and Chilsoon tribute card pin: watercolor pastel still life on warm hanji — a folded cream card with a gold border standing on a dark wood tray, printed in Korean and English with HWANGAP · CHILSOON, 감사장 · Tribute, 어머니 · 아버지께, 예순 · 일흔을 축하드립니다, Thank you for a lifetime of love, 자녀 · 손주 일동 — beside pink camellias, pine sprigs, a white tea cup, a plate of round rice cakes and a gold silk bojagi with a red ribbon, headline Hwangap & Chilsoon Tribute Card, 환갑 · 칠순 한영 감사장, red badge WE SET THE NAMES — NO EDITING, seoulweddingpaper.etsy.com
```

**발행 메모**
- 환갑·칠순 잔치는 어버이날(5월 8일) 전후와 추석·설에 몰린다. **2월 중순(#17 2/7 다음 칸, 2/12 전후) 발행**하고 4월 말~5월 초(어버이날 3주 전)에 재저장한다.
- 카드 앞면 문구는 샘플이다. "이름과 호칭(어머니/아버지, 할머니/할아버지 등)을 받아 두 언어로 다시 조판한다"로 안내한다. `WE SET THE NAMES — NO EDITING` 문구 그대로.
- 카드 앞면 크롭(`source/_cardcrop18.png`)을 Etsy 환갑·칠순 세트 리스팅 2번 컷으로 재활용할 수 있다.

---

## 3. 발행 순서 (핀 #15~#18)

| 날짜 | 핀 | 링크 | 이유 |
|---|---|---|---|
| 1/27 | #15 설날 부모님 감사장 | 샵 홈 | 설날 2/7 전 11일 — 기존 계획 |
| 2/2 | #16 폐백(paebaek / pyebaek) 가이드 & 3세대 번들 | 샵 홈 | 봄 웨딩 준비 — 기존 계획 |
| **2/7** | **#17 돌잔치·돌잡이 한영 테이블 가이드** | 샵 홈 | #16과 5일 간격. 봄 첫 돌 잔치 준비 구간 |
| **2/12** | **#18 환갑·칠순 한영 감사장** | 샵 홈 | #17과 5일 간격. 어버이날 시즌 전 미리 노출 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #17은 4월 초, #18은 4월 말~5월 초에 재저장 1회.

---

## 4. 커뮤니티 홍보글 초안 2종 (Reddit 1 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · `Doljanchi`·`Doljabi`만 사용(`dol` 단독 표기 금지) · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/Korean` (대안: `r/korea`)

**이미지**: 없음(텍스트 글).
**제목**
```
Doljanchi vocabulary: what's actually on the first-birthday table (돌상) and what the doljabi picks mean
```
**본문**
```
A while back someone asked about Korean first-birthday words, so here is the table itself, since half the vocabulary shows up right there.

The table is called 돌상 (dolsang). Usually on it:
- 백설기 (baekseolgi) — white steamed rice cake, stacked in blocks. White stands for a clean, pure beginning.
- 송편 (songpyeon) — half-moon rice cakes, often colored with mugwort or natural dyes. Gratitude and a good harvest.
- 대추 and 밤 (jujube and chestnut) — red jujubes and chestnuts in a bowl. Family and many blessings.
- 과일 (fruit) — apples and pears, sometimes stacked; abundance and a sweet year.

Then the baby is offered the 돌잡이 (doljabi) objects — often laid out on a small board in front of the table:
- 연필 (yeonpil) pencil — scholar, study
- 실타래 (siltarae) spool of thread — long life
- 동전 (dongjeon) coins — wealth
- 쌀그릇 (ssalgeureut) bowl of rice — abundance, a full table

A few phrases that come up in the same conversation:
- 첫돌 (cheotdol) — the first birthday itself
- 돌잔치 (doljanchi) — the first-birthday party
- 돌잡이 (doljabi) — the picking of objects by the baby

Families vary a lot on what goes on the table and how many picks are offered — modern tables often add a stethoscope, microphone, ball or book, and lots of families skip the traditional stack sizes entirely. So if a native speaker lists something different, they are probably not wrong, just a different family's table.

Disclosure: I typeset bilingual Korean/English ceremony paper for a living — a doljanchi and doljabi table card with these items labeled in Korean and English is one of mine, at SeoulWeddingPaper. No link and no pitch in this post. Happy to answer vocabulary questions in the comments.

Native speakers: what was on your 돌상, and what did you pick at your 돌잡이? (My favorite answers are always the ones where the baby grabbed something completely off-script.)
```
**게시 메모·규정 준수**
- `r/Korean`은 한국어 학습 질문 중심이라 상점 홍보·링크 글에 엄격하다. **게시 전 서브레딧 규칙을 확인**하고, 홍보 성격이 문제가 되면 Disclosure 문단을 빼고 순수 어휘 정보 글로 압축해 올린다. 샵 언급은 "어디서 구하냐"는 댓글이 왔을 때만.
- `r/korea`에 올릴 경우 제목을 `What's actually on a Korean first-birthday table (돌상) — and what the doljabi picks mean`으로 바꿔 같은 본문을 쓴다. 서브레딧 간 크로스포스트는 3~5일 간격, 각 규칙을 따로 확인.
- 본문에 링크·가격·세일 문구를 넣지 않았다. `dol` 단독 표기 없음 — `doljanchi`·`doljabi`·`dolsang`만 사용(영어 표기 `dolsang`은 한국어 표기 병기).
- 의미 해석(백설기=정결한 시작 등)은 일반적으로 알려진 상징이고, 가족마다 다르다는 점을 본문에 명시해 단정하지 않았다.

### 글 2 — Facebook 한인·다문화 가족 커뮤니티 (예: `Korean American Parents` · `Half Korean` · 다문화 가족 그룹)

**이미지**: `promo/etsy/pin-17-doljanchi-doljabi-table-guide.png` 세로 2:3 핀 그대로 첨부 가능(또는 1000×1000 중앙 크롭). 다만 그룹 규칙이 이미지의 판매 태그·배지를 금하면 **핀 이미지는 쓰지 않는다** — 본문만 정보 글로 올린다.

**본문**
```
Planning a first birthday or a parent's 60th / 70th in a mixed family? Here is a short bilingual cheat sheet we keep being asked for — the Korean terms that come up on the card or the table, with the English that actually matches.

First birthday (돌잔치, doljanchi)
• 돌상 (dolsang) — the first-birthday table: 백설기 white steamed rice cake, 송편 half-moon rice cakes, 대추·밤 jujubes and chestnuts, 과일 apples and pears.
• 돌잡이 (doljabi) — the objects the baby picks: 연필 pencil (scholar), 실타래 thread (long life), 동전 coins (wealth), 쌀그릇 rice bowl (abundance).
• Families vary a lot — lots of modern tables add a stethoscope, microphone or book, and every family explains the meanings a little differently.

Parents' 60th and 70th (환갑·칠순, hwangap and chilsoon)
• 환갑 — the 60th birthday, the full cycle of the traditional calendar.
• 칠순 — the 70th birthday; 팔순 is the 80th.
• A tribute letter (감사장) from the children and grandchildren is the part that makes non-Korean relatives cry in a good way — when it is printed in both languages, the elders can read it and their in-laws can follow.

What works in mixed families:
• Put Korean first and English underneath on the SAME card, not two separate sheets.
• Ask your parents how they want to be addressed (어머니 / 아버지, 할머니 / 할아버지 etc.) before anything is printed.
• For the baby's first birthday, a small bilingual table card means guests and grandparents are looking at the same words.

If your family does it differently — no chestnut tossing, a small home table, a restaurant, only a few of the picks — please say how it goes. Families really do vary, and the comments are where the good ideas come from.

(Full disclosure: I typeset bilingual Korean and English ceremony paper for a living — doljanchi / doljabi table cards and hwangap / chilsoon tribute cards are mine, at SeoulWeddingPaper. No link in this post; happy to answer wording and etiquette questions in the comments.)
```
**게시 메모·규정 준수**
- 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- 아이 사진이 올라온 댓글에는 우리 이미지를 다시 붙이지 않는다.
- 회원 개인의 실명·사례를 만들지 않았고, 일반적인 상징 설명만 인용했다.
- Reddit 글과 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-21)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.**
- **#17**: `Doljanchi &` 395px / `Doljabi Guide` 458px(한도 900), 한글 줄 441px, 캡션 357px, 패널 A 제목 424px, 항목 4종 영문 68~273px·한글 234~297px·의미 173~188px(한도 350), 패널 B 제목 406px, 칩 라벨 94~146px(한도 190), 메모 433px(한도 800), 배지 `NO CANVA · WE TYPESET IT FOR YOU` 523px(한도 800), 최하단 URL y=1360 → 끝 y≈1374(**≤1390**). 패널(342~792)은 아트의 빈 한지 구간만 덮고, 돌상 정물은 y 792~1150에서 온전히 보인다. 패널 크롭(`source/_panelcrop17.png`)으로 아이콘 8종과 글자 겹침 재확인. 한 항목(과일)의 한글 줄이 내부 금선에 닿던 것을 `과일 · Apples & pears`로 줄여 재확인했다.
- **#18**: `Hwangap & Chilsoon` 670px / `Tribute Card` 407px(한도 900), 한글 335px, 캡션 251px, 배지 `WE SET THE NAMES — NO EDITING` 486px(한도 800), 최하단 URL y=1360 → 끝 y≈1374(**≤1390**). 카드 앞면 7줄 폭 162~352px(한도 540), 카드 크롭(`source/_cardcrop18.png`)으로 원근 조판·줄간격 재확인(줄 겹침 없음). 상단 한지 패치·베일 경계 픽셀 연속성 확인(y 100~500 RGB 245~251 사이로 급점 없음).
- **236×354 축소 가독성**: #17 헤드라인·한글 줄·항목 4종 영문 제목·`NO CANVA · WE TYPESET IT FOR YOU`·하단 첫 줄 모두 읽힘. #18 헤드라인·한글 줄·`WE SET THE NAMES — NO EDITING`·하단 첫 줄 모두 읽힘, 카드 앞면은 `감사장 · Tribute`가 읽힘.
- 폭 검산: 모든 문장을 스크립트 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인).
- 금지·필수 표기 자체 점검: `$19`·신규 샵 언급 없음 / `paebaek`·`pyebaek`·폐백 언급 없음 / `dol` 단독 표기 없음(`Doljanchi`·`Doljabi`·`dolsang`만; 스크립트로 영단어 토큰 검사) / `No Canva` 가치: #17 배지·설명, #18 설명, 커뮤니티 글 / 가격·세일 문구 없음(설명문 포함).
- 아트 원본 두 장 모두 글자·숫자·워터마크 없음(생성 직후 `read_file`로 확인).

---

## 6. 뮤즈(`똑똑이·뚠빵이`) 협업 요청

`hub-clone/handoff.json`에 `etsy_seoulweddingpaper_mockup_muse_request_20261221`(`status: requested`)를 추가했다. 돌잔치·돌잡이 테이블 안내 카드와 환갑·칠순 한영 감사장의 **실사 한지 테이블 목업 이미지 2종(1600×1200 PNG, 글자·워터마크 없음 또는 카드 영역 클린 공간)**을 `muse_ttokttoki`, `muse_ttunppangi`에게 요청했다. 뮤즈 결과물은 `promo/etsy/muse/`로 받아 기존 핀·Etsy 리스팅 컷과 비교할 예정이다.

---

## 7. 핵심 파일 경로

- `promo/etsy/pin-17-doljanchi-doljabi-table-guide.png` (핀 #17, 1000×1500)
- `promo/etsy/pin-18-hwangap-chilsoon-card.png` (핀 #18, 1000×1500)
- `promo/etsy/source/compose_pin17.py` · `promo/etsy/source/compose_pin18.py` (재출력용)
- `promo/etsy/source/doljanchi-table-art.png` · `promo/etsy/source/hwangap-chilsoon-card-art.png` (아트 원본)
- `promo/etsy/etsy_promo_pin17_pin18_2026-12-21.md` (이 문서)
- `hub-clone/handoff.json` → `etsy_seoulweddingpaper_mockup_muse_request_20261221`
- 앞선 문서: `promo/etsy/etsy_community_promo_and_pins_15_16_2026-12-20.md`(#15·#16), `etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10)
