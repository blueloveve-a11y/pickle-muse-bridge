# Etsy `SeoulWeddingPaper` — Pinterest 핀 #15·#16 + 커뮤니티 홍보글 패키지 (2026-12-20)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-20 (세컨드 폰 14:32 정기 생산 사이드 트랙)
원칙 준수: **$19 신규 샵 개설 제안 없음**(기존 샵 유지) · 폐백은 **`paebaek` / `pyebaek` 병기** · **`No Canva` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1390**(Pinterest 하단 100px UI 오버레이 위) · 실제 커뮤니티 업로드·외부 계정 로그인·결제 없음(초안·소재만 제작)
가격 기준: 핀 #15 이미지에 **`$12 → $9.00 · 25% OFF`** 명시(브리프 지정). 핀 #16 이미지에는 가격 없음, 설명문에만 3세대 번들 `$49.50 (25% off $66)` 언급. 상시 25% 세일 전환은 본폰에서 진행해야 한다.
시즌 기준: **2027년 설날은 2월 7일(일)**, 설 연휴 2월 6일(토)~9일(화) (한국천문연구원 2027 달력자료·우주항공청 2027 월력요항 기준, 12-19 문서와 동일).

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pin-15-seollal-parents-appreciation-2027.png` | **핀 #15** — Parents Appreciation Card · Seollal 2027 (설날 양가 부모님 한영 감사장·덕담 카드) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pin-16-spring-wedding-paebaek-pyebaek-guide.png` | **핀 #16** — Korean English Paebaek / Pyebaek Guide (폐백 한영 안내 카드 & 3세대 번들) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/seollal-persimmon-2027-art.png` | 핀 #15 배경 아트 원본 (글자·숫자·워터마크 없음) | 832×1248, `images` CLI 생성 |
| `promo/etsy/source/spring-paebaek-guide-art.png` | 핀 #16 배경 아트 원본 (글자·숫자·워터마크 없음) | 832×1248, `images` CLI 생성 |
| `promo/etsy/source/compose_pin15.py` | 핀 #15 조판 스크립트 (문구만 고쳐 재출력) | Pillow + OpenCV |
| `promo/etsy/source/compose_pin16.py` | 핀 #16 조판 스크립트 (4단계 카드면 전체 코드 생성) | Pillow + OpenCV |
| `promo/etsy/etsy_community_promo_and_pins_15_16_2026-12-20.md` | 이 문서 | — |

### 만든 방식
- **핀 #15**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 동양화 수묵 **감나무 가지·소나무 바늘**, 빈 크림 접지 카드, 크라프트 봉투, 붉은 밀랍 봉인, 붉은 실크 보자기. 상단 40%는 헤드라인용 여백. 모든 글자는 Noto Serif/Sans CJK KR로 직접 조판하고, 카드 앞면의 한영 덕담 샘플(`어머니 · 아버지께 / 새해 복 많이 받으세요 / 2027년 설날, 부모님의 건강과 평안을 빕니다 / Wishing you health and peace in the new year / — 감사하는 마음을 담아, 자식 일동 / with love and thanks, from both of us`)은 카드 금박 테두리 네 모서리(1000×1500 기준 `TL 193,873 · TR 579,812 · BR 625,1105 · BL 233,1174`)에 **원근 변환**으로 얹어 인쇄된 것처럼 보이게 했다(0.84 인셋). 상단 크림 베일(plateau 330px → 490px, alpha 205), 하단 크림 페이드(1150→1215px).
- **핀 #16**: 아트는 `images` CLI로 **글자 없이** 생성 — 한지 위 수묵 **복숭아꽃 가지와 흩날리는 꽃잎**, 빈 크림 접지 가이드 카드, 붉은·푸른 매듭 실크 리본, 대추·밤 담긴 백자 접시, 봄꽃 가지, 분홍 실크 천. 모든 글자는 Noto Serif/Sans CJK KR로 조판하고, 카드 앞면의 **4단계 폐백 안내 샘플**(`PAEBAEK / PYEBAEK GUIDE` / `폐백 안내 · Four Steps` / `01 절하기 — Bow to both sets of parents` / `02 대추·밤 나누기 — Share dates & chestnuts` / `03 덕담 받기 — Receive the elders' blessing` / `04 첫 포옹 — First hug, both families` / `Korean + English on one card`)을 카드 금박 테두리(`TL 169,925 · TR 530,864 · BR 585,1123 · BL 221,1212`)에 원근 변환(0.84 인셋)으로 얹었다. 상단 크림 베일(plateau 330px → 490px, alpha 205), 하단 크림 페이드(1165→1225px).

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #15 — `pin-15-seollal-parents-appreciation-2027.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Parents Appreciation` / `Card · Seollal 2027`
- 한글 `2027 설날 · 양가 부모님 한영 감사장 · 덕담 카드`
- 캡션 `SEOLLAL · FEB 7, 2027 · KOREAN + ENGLISH · NO CANVA`
- 카드 앞면(원근 조판) `어머니 · 아버지께` / `새해 복 많이 받으세요` / `2027년 설날, 부모님의 건강과 평안을 빕니다` / `Wishing you health and peace` / `in the new year` / `— 감사하는 마음을 담아, 자식 일동` / `with love and thanks, from both of us`
- 배지 `$12 → $9.00 · 25% OFF`
- 하단 `Bilingual Parents Appreciation Card — Korean + English` / `TWO DESIGNS · 5×7 & A4 · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

**핀 #16 — `pin-16-spring-wedding-paebaek-pyebaek-guide.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean English` / `Paebaek / Pyebaek Guide`
- 한글 `2027 봄 웨딩 · 폐백 한영 안내 카드 · 3세대 번들`
- 캡션 `PAEBAEK / PYEBAEK · KOREAN + ENGLISH · 3-GENERATION BUNDLE`
- 카드 앞면(원근 조판) `PAEBAEK / PYEBAEK GUIDE` / `폐백 안내 · Four Steps` / `01 절하기 — Bow to both sets of parents` / `02 대추·밤 나누기 — Share dates & chestnuts` / `03 덕담 받기 — Receive the elders' blessing` / `04 첫 포옹 — First hug, both families` / `Korean + English on one card`
- 배지 `NO CANVA NEEDED · PRINTABLE & READY`
- 하단 `Paebaek / Pyebaek Guide Card + 3-Generation Bundle` / `SPRING WEDDING 2027 · 5×7 & A4 · PRINTABLE PDF` / `seoulweddingpaper.etsy.com`

### 기존 핀 #1~#14와 겹치지 않게 한 것

| 핀 | 기존 | #15·#16이 다르게 간 지점 |
|---|---|---|
| #11 양가 부모님 신년 감사장 | `A New Year Thank-You for Both Families` — 매화·귤·붉은 보자기, 카드 앞면에 감사 편지문 | **#15** = **2027 설날(Seollal) 시즌·감사장(appreciation card)** 테마. 배경이 매화·귤이 아니라 **수묵 감나무·소나무**이고, 카드 앞면도 '감사 편지'가 아니라 **새해 덕담·평안 기원**(`새해 복 많이 받으세요 … Wishing you health and peace in the new year`) + `자식 일동`. 헤드라인에 `2027`·`Seollal`을 넣고 25% 세일가 배지를 넣었다 |
| #13 설날 세배·덕담 카드 | 떡국·복주머니·홍보자기, 세배(sebae) 테마 | **#15**는 세배 의식이 아니라 **부모님께 드리는 한영 감사장(제품명 Parents Appreciation Card)** + 가격 배지. 배경 소재·문구·검색어(`parents appreciation`, `thank you`)가 겹치지 않는다 |
| #5 양가 부모님 감사장 | 빈 카드+밀랍 봉투+동백·모란, 시즌 없음 | #15는 **설날 시즌·2027**·감나무 동양화·한영 덕담 카드면 조판 |
| #9 폐백 가이드 | `Paebaek / Pyebaek Ceremony Guide` — 청사초롱·대추·밤·소나무, 4단계를 하단 텍스트로 나열 | **#16** = **봄 웨딩(벚꽃·복숭아꽃)·2027 시즌**, 4단계가 **카드 앞면에 실제 인쇄된 가이드 카드 샘플**로 들어가고, 하단에 **3-Generation Bundle**을 명시. 배지도 `NO CANVA NEEDED · PRINTABLE & READY` |
| #14 가족 의례 밀스톤 가이드 | 5개 의례 목록 | #16은 **폐백 단일 의례의 4단계 안내 카드 + 3세대 번들** |

---

## 1. 핀 #15 — Parents Appreciation Card · Seollal 2027

**이미지**: `promo/etsy/pin-15-seollal-parents-appreciation-2027.png`

**제목 (89자 / 100자 이내)**
```
2027 Seollal Parents Appreciation Card — Korean & English New Year Card for Both Families
```

**설명 (490자 / 500자 이내)**
```
Seollal morning (February 7, 2027) is the moment to say thank you. A bilingual appreciation card for both sets of parents — Korean above, English below, same layout — with warm wishes for health and peace in the new year. Two designs, one for the bride's parents and one for the groom's, so neither family gets a swapped-name copy. Send the names and how you address them; we typeset both languages for you. No Canva, no editing app. 5x7 and A4. Save this for the Seollal you are preparing.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #1·#5·#9·#11·#13과 같은 보드. 며칠 간격으로 추가)
- 2순위: `Korean Family Celebrations` (보드가 없으면 새로 만들지 않아도 됨. 만들 경우 3~5일 간격으로 같은 핀 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (양가 부모님 감사장 리스팅은 `etsy-ready-pack/parents-appreciation-card/`로 준비돼 있으나 아직 등록 전 → 샵 홈. **리스팅 등록 후에는 그 리스팅 URL로 교체할 것.**)
- 가격 표기는 이미지 배지 `$12 → $9.00 · 25% OFF` — 게시 전날 샵 세일이 실제로 25%인지 확인한다. 세일이 꺼져 있으면 이미지 배지를 빼거나 설명을 고쳐서 올린다.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `seollal card` | 12 | 8 | `lunar new year` | 14 |
| 2 | `korean new year` | 15 | 9 | `korean parents` | 14 |
| 3 | `parents card` | 12 | 10 | `seollal greeting` | 16 |
| 4 | `appreciation card` | 17 | 11 | `printable card` | 14 |
| 5 | `korean thank you` | 16 | 12 | `korean english` | 14 |
| 6 | `bilingual card` | 14 | 13 | `custom typeset` | 14 |
| 7 | `new year card` | 13 | | | |

**해시태그 (핀 설명 끝에 붙일 때)**
```
#seollal2027 #koreannewyear #parentscard #appreciationcard #bilingualcard #koreanthankyou #newyearcard #lunarnewyear #printablecard #seoulweddingpaper
```

**ALT 텍스트**
```
Seollal parents appreciation card pin: ink-wash persimmon branch with pine needles on warm hanji paper, a cream folded card printed in Korean and English — 어머니 · 아버지께 / 새해 복 많이 받으세요 / 2027년 설날, 부모님의 건강과 평안을 빕니다 / Wishing you health and peace in the new year — beside a kraft envelope, red wax seal and red silk bojagi, headline Parents Appreciation Card · Seollal 2027, 2027 설날 · 양가 부모님 한영 감사장 · 덕담 카드, red badge $12 → $9.00 · 25% OFF, seoulweddingpaper.etsy.com
```

**발행 메모**
- 2027년 설날은 **2월 7일(일)**. 설날 선물·카드 검색은 1월 중순부터 오르므로 **1월 27일 전후** 발행(#13 1/17 → #14 1/22 다음 칸, 5일 간격)하고, **2월 2일 전후** 한 번 더 재저장해 마지막 주 조회를 노린다.
- 카드 앞면 덕담은 샘플이다. "이 문구 그대로 보내는 것"으로 읽히지 않게, 누가 물으면 "이름과 호칭을 받아 두 언어로 다시 조판한다"로 답한다.
- 같은 카드 앞면을 1:1 크롭해 Etsy 감사장 리스팅 2번 컷으로 재활용할 수 있다.
- 가격·세일 문구는 게시 시점의 실제 샵 설정을 기준으로 확인한다. 상시 25% 세일 전환은 본폰 작업이다.

---

## 2. 핀 #16 — Korean English Paebaek / Pyebaek Guide

**이미지**: `promo/etsy/pin-16-spring-wedding-paebaek-pyebaek-guide.png`

**제목 (96자 / 100자 이내)**
```
Korean English Paebaek / Pyebaek Guide Card — Spring Wedding Ceremony Steps, 3-Generation Bundle
```

**설명 (499자 / 500자 이내)**
```
Paebaek (also spelled pyebaek) is the bow that closes a Korean wedding: the couple bows to both sets of parents, shares dates and chestnuts, and receives the elders' blessing. This bilingual guide card lays out the four steps in Korean and English so every guest can follow — and pairs with our 3-Generation Bundle. Send the names and date; we typeset both languages for you. No Canva needed — printable and ready. Guide 5x7 and A4; bundle $49.50 (25% off $66). Save it for your 2027 spring wedding.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #1·#5·#9·#11·#13·#15와 같은 보드. #15와 최소 3일, #9와 최소 10일 간격)
- 2순위: `Paebaek / Pyebaek · Hanbok · Korean Ceremony` (이름의 보드를 따로 만들었다면 그쪽에 3~5일 뒤 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (폐백 가이드 카드·3세대 번들 리스팅은 `etsy-ready-pack/3gen-bundle/`으로 준비돼 있으나 아직 등록 전 → 샵 홈. **리스팅 등록 후에는 번들 리스팅 URL로 교체할 것.**)
- 가격은 이미지에 넣지 않았고 설명문에만 `$49.50 (25% off $66)`을 적었다 — 상시 25% 세일 전환 전이면 설명의 괄호 문구를 빼고 올린다.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `paebaek pyebaek` | 15 | 8 | `korean tradition` | 16 |
| 2 | `paebaek` | 7 | 9 | `ceremony guide` | 14 |
| 3 | `pyebaek` | 7 | 10 | `wedding ceremony` | 16 |
| 4 | `korean wedding` | 14 | 11 | `bilingual printable` | 19 |
| 5 | `korean bride` | 12 | 12 | `printable pdf` | 13 |
| 6 | `korean english` | 14 | 13 | `3 generation bundle` | 19 |
| 7 | `spring wedding` | 14 | | | |

**해시태그**
```
#paebaek #pyebaek #koreanwedding #koreanbride #weddingceremony #ceremonyguide #bilingualprintable #3generationbundle #springwedding2027 #seoulweddingpaper
```

**ALT 텍스트**
```
Paebaek / Pyebaek guide card pin: ink-wash peach blossom branch with drifting petals on warm hanji paper, a cream folded guide card printed in Korean and English — PAEBAEK / PYEBAEK GUIDE, 폐백 안내 · Four Steps, 01 절하기 Bow to both sets of parents, 02 대추·밤 나누기 Share dates & chestnuts, 03 덕담 받기 Receive the elders' blessing, 04 첫 포옹 First hug — beside a red and blue silk wedding ribbon, a white porcelain dish of jujubes and chestnuts and spring blossoms, headline Korean English Paebaek / Pyebaek Guide, 2027 봄 웨딩 · 폐백 한영 안내 카드 · 3세대 번들, red badge NO CANVA NEEDED · PRINTABLE & READY, seoulweddingpaper.etsy.com
```

**발행 메모**
- 봄 웨딩 시즌(2~5월) 준비 검색은 1~2월에 오른다. **2월 2일 전후** 발행(#15 1/27 다음 칸). #9(폐백 가이드)와 같은 보드이므로 최소 10일 띄우고, 4월 초 봄 웨딩 직전에 한 번 더 재저장한다.
- `paebaek`과 `pyebaek` 두 표기가 이미지 헤드라인·캡션·카드 앞면·제목·설명·태그·해시태그·ALT에 모두 들어갔다. 임의로 한쪽만 남기지 않는다.
- 카드 앞면 4단계는 샘플이다. 가족마다 순서·문구가 다르므로 "이름과 날짜를 받아 두 언어로 다시 조판한다"로 안내한다.
- 3세대 번들 구성(폐백 가이드 5×7·A4, 돌잔치 초대장, 돌잡이 보드 11×14, 환갑 초대장·배너, 가족 편지·순서 카드, US Letter·A4 300dpi 12파일)은 `etsy-ready-pack/3gen-bundle/listing.md` 기준.

---

## 3. 발행 순서 (핀 #13~#16)

| 날짜 | 핀 | 링크 | 이유 |
|---|---|---|---|
| 1/17 | #13 설날 세배·덕담 카드 | 샵 홈 | 설날 2/7 전 3주 — `seollal`·`sebae` 상승 구간 (기존 계획) |
| 1/22 | #14 가족 의례 밀스톤 가이드 | 돌잔치·백일 리스팅 | 설날 전 마지막 신년 시즌 핀 (기존 계획) |
| **1/27** | **#15 설날 부모님 감사장** | 샵 홈 | 설날 11일 전 — `parents appreciation`·`seollal card`·`thank you` 마지막 구매 구간 |
| **2/2** | **#16 폐백(paebaek / pyebaek) 가이드 & 3세대 번들** | 샵 홈 | 봄 웨딩 준비 시작 + #9와 10일 이상 간격 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #15는 2/2 전후, #16은 4월 초에 재저장 1회. 게시 전날 샵 세일(25%) 상태를 확인한다.

---

## 4. 커뮤니티 홍보글 초안 3종 (Reddit 2 · Facebook 1)

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 같은 날 두 글 올리지 않음(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힘 · 없는 개인 경험·세일·재고·후기를 만들지 않음 · 폐백은 언제나 `paebaek (pyebaek)` 병기 · 게시 전 당일 서브레딧·그룹 규칙과 관리자 공지 확인 · 새 계정이 아니라 댓글로 평판이 쌓인 계정으로 올림.

### 글 1 — Reddit `r/weddingplanning`

**이미지**: 없음(텍스트 글).
**제목**
```
If your partner's family is Korean: what actually happens at a paebaek (pyebaek), step by step
```
**본문**
```
A paebaek (also spelled pyebaek) is the bow a Korean couple gives to both sets of parents — usually right after the ceremony or at the start of the reception, before dinner. In mixed families the questions are always the same: who bows first, what goes on the table, who speaks, and how long it takes. Here is the short version.

The paebaek (pyebaek) table: dates, chestnuts, rice cakes and fruit, sometimes a small stack of other sweets. Ask the venue whether they set it or the family brings it. It usually sits on a low table or a cloth on the floor.

The four steps:
1. Bow — the couple bows to the groom's parents, then the bride's parents. Traditionally that order; plenty of families switch it today. Ask both mothers which they expect.
2. Dates and chestnuts — the parents toss them and the couple catches them (often in a cloth or in the bride's skirt). A playful wish for a big, healthy family. Some couples skip the catching and just have the parents hand them over — totally fine.
3. Blessing (덕담, deokdam) — a short line from each set of parents. This is the part non-Korean guests need translated. Two lines, Korean first and English second, keeps it moving.
4. Hug — modern addition, both families. Optional, but it is usually the photo everyone keeps.

Practical things I see couples worry about: check whether the venue allows nuts/petals on the floor; agree with the officiant or emcee on who reads the English; print a small bilingual card with the steps so guests and relatives can follow; keep the whole thing to about ten minutes.

Disclosure: I typeset bilingual Korean/English ceremony paper for a living — the paebaek (pyebaek) guide card and 3-generation bundle are mine, at SeoulWeddingPaper. No link, and no pitch in this post. Happy to answer wording and etiquette questions in the comments.

If you had a paebaek (pyebaek): what did the parents say in the blessing, and did you translate it for the guests?
```
**게시 메모·규정 준수**
- `r/weddingplanning`은 벤더 자기홍보를 메인 글에서 금지하는 규칙이 있다. **게시 전 사이드바·주간 스레드 공지를 확인**하고, 주간 벤더/셀프프로모 스레드가 있으면 **Disclosure 문단을 빼고 질문 중심으로 압축한 글**을 메인에 올리고, 상점 소개는 그 주간 스레드에만 쓴다.
- 본문에 링크·가격·세일 문구를 넣지 않았다. 누가 "어디서 샀냐"고 물으면 댓글로 샵 이름만 답한다(서브레딧 규칙 허용 범위 안에서).
- 'Ask both mothers'·'venue policy on nuts/petals' 같은 조언은 일반적인 예식 진행 안내다. 특정 업체·장소 후기·수치를 만든 것이 아니다.
- 글 2와 다른 날에 올린다(3~5일 간격).

### 글 2 — Reddit `r/korea`

**이미지**: 없음(텍스트 글).
**제목**
```
What do Korean parents actually say at a paebaek (pyebaek)? Getting the blessing wording right for non-Korean in-laws
```
**본문**
```
For mixed families preparing a wedding, the hardest part of a paebaek (pyebaek) is rarely the bow — it is the words. The couple bows, the parents give a blessing (덕담, deokdam), and half the guests do not understand it. Here are the lines that come up most, with the English that actually means the same thing:

- "부모님, 감사합니다. 행복하게 잘 살겠습니다." — "Thank you. We will build a happy life together." What the couple says when they bow.
- "행복하게 잘 살아라." — "Live happily together." The most common blessing from the elders.
- "서로 아껴 가며 살아라." — "Take care of each other."
- "건강하게 잘 살아라." — "Stay healthy and live well."
- "아들딸 많이 낳아라" style jokes about grandchildren — it happens; families vary a lot on whether this is welcome, so let the parents set the tone.

What works in practice: put the Korean line first and the English underneath on the same card, not two separate sheets; give the emcee or a bilingual relative both lines to read; keep each blessing to one or two sentences; and ask your parents in advance what they plan to say, so the translation is ready — improvising a deep Korean sentence into English at the microphone is where it gets awkward.

Disclosure: I typeset bilingual Korean/English ceremony paper for a living — Seollal cards, doljanchi and baek-il sets, hwangap letters, and a paebaek (pyebaek) guide card at SeoulWeddingPaper. No link and no pitch; I am only trying to get the wording right here.

Korean posters: what did your parents or grandparents actually say at your paebaek (pyebaek)? We do not hear enough of the real lines.
```
**게시 메모·규정 준수**
- `r/korea`는 한국 생활·문화·여행 질문 중심의 서브레딧이라 홍보·설문·설문 조사 성격 글에 매우 엄격하다. **게시 전 서브레딧 규칙 확인.**
- 바이럴·홍보 의도가 읽히지 않도록 **Disclosure 문단을 빼고** "mixed families에서 쓰는 실제 덕담 표현" 정보 글로 올리는 버전을 기본으로 하고, 상점 언급은 댓글에서 "어디서 만드나요" 질문이 왔을 때만 한다.
- 한국어 학습·혼혈 가정 비중이 높은 다른 서브레딧(`r/Korean`, `r/mixedrace`)에 올릴 경우 제목만 바꿔 같은 본문을 압축해 사용한다. 서브레딧 간 크로스포스트는 3~5일 간격, 각 규칙을 따로 확인.
- 인용한 한국어 덕담 표현은 일반적으로 쓰이는 표준 문장이다(특정 가족 경험을 지어낸 것 아님). 실제로 다른 표현을 쓰는 가족이 많다는 점은 댓글로 받아 모은다.

### 글 3 — Facebook `Subtle Asian Weddings` (한인·아시안 웨딩 커뮤니티)

**이미지**: `promo/etsy/pin-16-spring-wedding-paebaek-pyebaek-guide.png` (세로 2:3 핀 그대로 첨부 가능. 정사각 피드가 좋으면 같은 이미지를 1000×1000으로 가운데 크롭해 헤드라인·가이드 카드·배지가 들어오게 자른다 — 단, 흰 배경이 있는 곳은 페이스북 카드 프리뷰에서 가장자리가 잘리니 그대로 세로 이미지를 올리는 편이 안전하다.)

**본문**
```
Spring 2027 weddings: if a paebaek (also spelled pyebaek) is on your calendar, here is the short version your other guests will thank you for.

• Ask both mothers the order. Traditionally the couple bows to the groom's parents first, then the bride's parents — but plenty of families change it.
• The paebaek (pyebaek) table: dates, chestnuts, rice cakes and fruit. Check whether the venue sets it or the family brings it.
• Four steps: bow — dates and chestnuts — blessing (덕담) — hug.
• Translate the blessing. Put the Korean line first and the English underneath, same card, and give both to the emcee. Improvising a deep Korean sentence into English at the microphone is where it gets bumpy.
• Wording for the couple's bow: "부모님, 감사합니다. 행복하게 잘 살겠습니다." — "Thank you. We will build a happy life together."

If your family does it differently — same room as the reception, home ceremony, no chestnut tossing — say how it goes. Families really do vary.

(Full disclosure: I typeset bilingual Korean and English ceremony paper for a living — the paebaek (pyebaek) guide card and a 3-generation bundle are mine, at SeoulWeddingPaper. No link in this post; happy to answer questions about wording in the comments.)
```
**게시 메모·규정 준수**
- `Subtle Asian Weddings` 등 페이스북 그룹은 판매·링크·홍보 글을 금지하는 경우가 많다. **게시 전 그룹 규칙·최근 관리자 공지를 확인**하고, 모르겠으면 관리자에게 먼저 DM으로 문의한다.
- 본문에 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 링크는 그룹 규칙이 허용할 때만 단다.
- 아이 사진이 올라온 댓글에는 우리 이미지를 다시 붙이지 않는다.
- 회원 개인의 실명·사례를 만들지 않고, '건강하게 잘 살아라'·'부모님, 감사합니다' 같은 일반 표현만 인용했다.
- Reddit 두 글과도 3~5일 간격으로 올린다.

---

## 5. 검수 기록 (2026-12-20)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건.** 카드 앞면 조판도 2배 확대 크롭(`source/_cardcrop15.png`·`_cardcrop16.png`)으로 다시 확인했다.
- **#15**: 상단 헤드라인 `Parents Appreciation` 735px / `Card · Seollal 2027` 635px (한도 900), 한글 줄 694px, 캡션 437px, 배지 `$12 → $9.00 · 25% OFF` 329px(한도 800), 최하단 URL y=1356 → 끝 y≈1370 (**≤1390**). 카드 앞면 7줄 폭 193~540px(한도 700). 상단 크림 베일 plateau 330px → 490px로 감나무·소나무가지 위에서도 헤드라인·한글·캡션이 또렷함. 하단 크림 페이드 1150→1215px가 봉투·보자기를 정리해 배지 뒤 배경이 깨끗함.
- **#16**: `Korean English` 499px / `Paebaek / Pyebaek Guide` 813px(한도 900), 한글 691px, 캡션 503px, 배지 `NO CANVA NEEDED · PRINTABLE & READY` 593px(한도 800), 최하단 URL y=1360 → 끝 y≈1374 (**≤1390**). 카드 앞면 7줄 폭 284~559px(한도 700). 하단 크림 페이드 1165→1225px.
- **236×354 축소 가독성**: #15 헤드라인·한글 줄·`$12 → $9.00 · 25% OFF`·하단 첫 줄 모두 읽힘, 카드 앞면은 인쇄 샘플 덩어리로 보임. #16 헤드라인·`Paebaek / Pyebaek Guide`·한글 줄·`NO CANVA NEEDED · PRINTABLE & READY`·하단 첫 줄 모두 읽힘, 카드 앞면은 `폐백 안내 · Four Steps`가 읽힘.
- 폭 검산: 모든 문장을 스크립트에서 `check()`로 폭을 재고 assert로 막았다(출력 로그 확인).
- 금지·필수 표기 자체 점검: `$19`·신규 샵 언급 없음 / `paebaek`·`pyebaek` 병기는 #16 이미지의 헤드라인·캡션·카드 앞면에, 문서의 설명·제목·태그·해시태그·ALT·커뮤니티 글 전부에 등장 / `dol` 단독 표기 없음(`doljanchi`·`doljabi`만) / `No Canva` 가치: #15 이미지 캡션·설명·커뮤니티 글, #16 이미지 배지(`NO CANVA NEEDED · PRINTABLE & READY`)·설명.
- 아트 원본 두 장 모두 글자·숫자·워터마크 없음(생성 직후 `read_file`로 확인).

---

## 6. 핵심 파일 경로

- `promo/etsy/pin-15-seollal-parents-appreciation-2027.png` (핀 #15, 1000×1500)
- `promo/etsy/pin-16-spring-wedding-paebaek-pyebaek-guide.png` (핀 #16, 1000×1500)
- `promo/etsy/source/compose_pin15.py` · `promo/etsy/source/compose_pin16.py` (재출력용)
- `promo/etsy/source/seollal-persimmon-2027-art.png` · `promo/etsy/source/spring-paebaek-guide-art.png` (아트 원본)
- `promo/etsy/etsy_community_promo_and_pins_15_16_2026-12-20.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_seollal_january_promo_2026-12-19.md`(#13·#14), `promo/etsy/etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `promo/etsy/etsy_january_pins_2026-12-16.md`(#8·#9), `promo/etsy/etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10·SEO 태그)
