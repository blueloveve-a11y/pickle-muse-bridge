# Etsy `SeoulWeddingPaper` — 1월 시즌 Pinterest 핀 #11·#12 + 커뮤니티 카피 (2026-12-18)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-18 (세컨드 폰 야간 생산)
원칙 준수: **$19 신규 샵 개설 제안 없음**(기존 샵 유지) · 폐백은 **`paebaek` / `pyebaek` 병기** · **`dol` 단독 표기 금지**(`doljanchi` / `Korean 1st birthday` 병기) · **`No Canva` 가치 전면 배치** · 핵심 문구·배지·URL은 모두 **y≤1390**(Pinterest 하단 UI 오버레이 위)

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pinterest-parents-thankyou-2027-pin.png` | **핀 #11** — 양가 부모님 신년 한영 감사장·축사 카드 | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pinterest-baekil-doljanchi-checklist-pin.png` | **핀 #12** — 백일 & 돌잔치 한영 준비 체크리스트 인포그래픽 | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/newyear-parents-art.png` | 핀 #11 배경 아트 원본 (글자 없음) | 832×1248, `images` CLI 생성 |
| `promo/etsy/source/compose_pin11.py` | 핀 #11 조판 스크립트 (문구만 고쳐 재출력) | Pillow + OpenCV |
| `promo/etsy/source/compose_pin12.py` | 핀 #12 조판 스크립트 (체크리스트 전체 코드 생성) | Pillow only |
| `promo/etsy/etsy_january_pins11_12_and_community_2026-12-18.md` | 이 문서 | — |

### 만든 방식
- **핀 #11**: 배경 사진만 `images`로 생성하고(프롬프트에 "no text"), **모든 글자는 Noto Serif/Sans CJK KR로 직접 조판**했다. 카드 앞면에 찍힌 한영 편지문(`어머니 · 아버지께 / 새해 복 많이 받으세요 …` + `Thank you for raising us, / and for welcoming us in.`)은 카드의 실제 원근 사각형(코너 `TL 208,738 · TR 507,685 · BR 592,1164 · BL 292,1216`)에 **원근 변환으로 얹어** 인쇄된 것처럼 보이게 했다. 즉 "Korean & English on One Card"를 말이 아니라 그림으로 보여준다.
- **핀 #12**: 생성 아트 없이 **전부 Pillow로 그렸다** — 한지 질감 배경(그라데이션 + 섬유 노이즈), 금박 이중 프레임, 체크박스, 3구간 타임라인. 한글 깨짐 위험이 구조적으로 0이고, 체크박스가 축소해도 살아 있다. (`images` 크레딧을 쓰지 않았다.)

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #11 — `pinterest-parents-thankyou-2027-pin.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `A New Year Thank-You` / `for Both Families`
- 한글 `양가 부모님 신년 감사장 · 축사 카드`
- 카드 앞면(원근 조판) `어머니 · 아버지께` / `새해 복 많이 받으세요` / `저희를 키워 주시고` / `서로의 가족이 되어 주셔서` / `감사합니다.` / `Thank you for raising us,` / `and for welcoming us in.` / `— from both of us, with love`
- 배지 `NO CANVA — CUSTOM TYPESET FOR YOU`
- 하단 `Korean & English on One Card` / `WEDDING & RECEPTION · TWO DESIGNS · 5×7 & A4` / `seoulweddingpaper.etsy.com`

**핀 #12 — `pinterest-baekil-doljanchi-checklist-pin.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Baek-il &` / `Doljanchi Checklist`
- 한글 `백일 · 돌잔치 한영 준비 체크리스트`
- 캡션 `100 DAYS · KOREAN 1ST BIRTHDAY · KOREAN + ENGLISH`
- 체크리스트 3구간 8항목 (영어 + 한글, 체크 3개는 붉은 체크 표시)
  1. `8–10 WEEKS BEFORE · 두 달 전부터` — `Set the date, the venue, and who is coming.` / `날짜 · 장소 · 초대할 사람 정하기` ✓ · `Book the baek-il sang or the doljanchi table.` / `백일상 · 돌상 예약하기` ✓ · `Order hanbok for the baby and the grandparents.` / `아기 · 조부모 한복 준비하기`
  2. `3–4 WEEKS BEFORE · 한 달 전부터` — `Pick the doljabi items for the tray.` / `돌잡이 물건 정하기` ✓ · `Print the invitation and welcome sign in two languages.` / `초대장 · 웰컴사인 한영으로 인쇄하기` · `Choose return gifts and thank-you cards.` / `답례품 · 감사 카드 정하기`
  3. `WEEK OF · 당일 주간` — `Write the photo order — doljabi first, then family.` / `사진 순서 정하기 — 돌잡이 먼저` · `Put both languages on one card, not two printouts.` / `한영을 한 장에 — 따로 인쇄하지 않기`
- 배지 `NO CANVA — WE TYPESET YOUR NAMES`
- 하단 `5×7 INVITATION · 8×10 SIGN · 11×14 BOARD` / `KOREAN ABOVE · ENGLISH BELOW · SAME LAYOUT` / `seoulweddingpaper.etsy.com`

### 기존 핀 #1~#10과 겹치지 않게 한 것

| 핀 | 기존 | #11·#12가 다르게 간 지점 |
|---|---|---|
| #5 양가 부모님 감사장 | 빈 카드 + 밀랍 봉투 + 동백·모란, 헤드라인 `A Letter for the Parents`, 결혼 일반 | **#11** = 신년(새해 인사·매화·귤·붉은 보자기) 장면 + **카드 앞면에 실제 한영 편지문을 원근 조판**해 "한 장에 두 언어"를 그림으로 증명. 헤드라인도 `A New Year Thank-You`로 시즌을 앞세움 |
| #8 환갑·칠순 | 환갑 감사장·테이블 카드 | #11은 **부모님(양가) 감사장**, 대상 의례가 다름(결혼식·피로연) |
| #4 돌잔치·백일 키트 | 수채화 장면 + 본문 2줄 | **#12** = 사진·일러스트 없는 **클린 타이포 인포그래픽**, 시간축 체크리스트(8–10주/3–4주/당일 주간) |
| #6·#10 돌잡이 상징 | #6 수채화 2×3, #10 벡터 아이콘 2×4 | #12는 돌잡이를 **"물건 고르기" 한 줄**로만 쓰고, 주제는 **준비 순서** |
| #7 2027 플래너 | 연간 의례 플래너 PDF 리드마그넷 | #12는 플래너가 아니라 **백일·돌 단일 행사 체크리스트** |
| #9 폐백 가이드 | 폐백 4단계 | 주제 겹침 없음(폐백은 #12 커뮤니티 글에서 병기 표기로만 등장) |

---

## 1. 핀 #11 — 양가 부모님 신년 한영 감사장·축사 카드

**이미지**: `promo/etsy/pinterest-parents-thankyou-2027-pin.png`

**제목 (81자 / 100자 이내)**
```
New Year Thank-You Card for Parents — Korean & English on One Card, We Typeset It
```

**설명 (495자 / 500자 이내)**
```
January is when the new year gets said properly. A bilingual thank-you card for both sets of parents — Korean above, English underneath, same layout — for the wedding, the reception, or the first bow of the year. Two designs, one for the bride's parents and one for the groom's, so neither family gets a photocopy with a changed name. Send the names and how you address them and we typeset both languages for you. No Canva, no editing app. 5x7 and A4. Save this for the parents who made the day.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #1·#5·#9와 같은 보드)
- 2순위: `Korean Family Celebrations` (보드가 없으면 새로 만들지 않아도 됨. 만들 경우 3~5일 간격으로 같은 핀 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (감사장 리스팅이 아직 등록 전이므로 샵 홈. **리스팅 등록 후에는 그 리스팅으로 교체할 것.**)
- 같은 이유로 핀 #5와 링크가 겹치지만, #5는 결혼 일반·카드 봉투 중심, #11은 신년 시즌·카드 앞면 한영 예시 중심이라 검색어가 다르다.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean thank you` | 16 | 8 | `korean wedding` | 14 |
| 2 | `new year card` | 13 | 9 | `seollal greeting` | 16 |
| 3 | `parents card` | 12 | 10 | `printable card` | 14 |
| 4 | `bilingual card` | 14 | 11 | `custom typeset` | 14 |
| 5 | `korean english` | 14 | 12 | `thank you letter` | 16 |
| 6 | `korean parents` | 14 | 13 | `seoul wedding` | 13 |
| 7 | `appreciation card` | 17 | | | |

**해시태그 (핀 설명 끝에 붙일 때)**
```
#koreanthankyou #newyearcard #parentscard #bilingualcard #koreanwedding #koreanparents #appreciationcard #koreanenglish #printablecard #seoulweddingpaper
```

**ALT 텍스트**
```
New year thank-you card for both families: cream card standing on a hanji table with plum blossom, tangerines and a red silk bojagi, the card printed in Korean and English, headline A New Year Thank-You for Both Families, 양가 부모님 신년 감사장 · 축사 카드, NO CANVA — CUSTOM TYPESET FOR YOU, seoulweddingpaper.etsy.com
```

**발행 메모**
- 12월 마지막 주가 `new year thank you` / `새해 인사` 검색의 시작점이다. **12/22 안에 올리는 것이 가장 좋다.**
- 카드 앞면의 편지문은 샘플이다. 설명·댓글에서 "이 문구 그대로 보내는 것"으로 읽히지 않게, 누가 물으면 "이름과 호칭을 받아 두 언어로 다시 조판한다"로 답한다.
- 같은 카드 앞면을 1:1 크롭해 Etsy 리스팅 2번 컷으로 재활용할 수 있다(감사장 리스팅 등록 시).

---

## 2. 핀 #12 — 백일 & 돌잔치 한영 준비 체크리스트

**이미지**: `promo/etsy/pinterest-baekil-doljanchi-checklist-pin.png`

**제목 (85자 / 100자 이내)**
```
Baek-il & Doljanchi Checklist — Korean 1st Birthday & 100 Days Prep, Korean + English
```

**설명 (439자 / 500자 이내)**
```
Planning a baek-il (100 days) or a doljanchi (Korean 1st birthday) from abroad? Here is the order that keeps the family calendar from collapsing: the date and the table, the hanbok, the doljabi tray, the invitation, the return gifts, the photo order. Eight steps, Korean and English side by side, so grandparents and in-laws read the same plan. We typeset it for you — no Canva, no editing app. Save it for your 2027 Korean first birthday.
```

**보드**
- 1순위: `Korean First Birthday & Doljanchi` (기존 보드 — #4·#6·#10과 같은 보드. 7일 이상 간격으로 추가)
- 2순위: `Korean Baby & 100 Days` (새로 만들 경우에만. 없어도 됨)

**링크 (중요 — 살아 있는 리스팅으로 직결)**
- `https://www.etsy.com/listing/4638327962/korean-doljanchi-baek-il-kit-bilingual`
- 샵 홈이 아니라 **이미 등록된 돌잔치·백일 키트 리스팅**으로 건다. #8·#9가 샵 홈으로 가는 것과 달리 #12는 저장→구매 경로가 실제로 이어진다. (`curl`은 Etsy 봇 차단으로 403을 돌려주지만, 이 URL은 핀 #4·#6·#10이 이미 쓰는 등록 리스팅이다.)

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `doljanchi` | 9 | 8 | `bilingual printable` | 19 |
| 2 | `baek-il` | 7 | 9 | `baby checklist` | 14 |
| 3 | `korean 1st birthday` | 19 | 10 | `korean tradition` | 16 |
| 4 | `100 days baby` | 13 | 11 | `baby hanbok` | 11 |
| 5 | `doljabi` | 7 | 12 | `2027 first birthday` | 19 |
| 6 | `first birthday` | 14 | 13 | `korean party` | 12 |
| 7 | `korean baby` | 11 | | | |

**해시태그**
```
#baekil #doljanchi #doljabi #korean1stbirthday #koreanfirstbirthday #100days #bilingualprintable #koreanbaby #firstbirthdaychecklist #seoulweddingpaper
```

**ALT 텍스트**
```
Baek-il and Doljanchi preparation checklist infographic on cream hanji paper: eight bilingual steps in three time blocks — 8–10 weeks before, 3–4 weeks before, week of — each with a checkbox, English line and Korean line, headline Baek-il & Doljanchi Checklist, 백일 · 돌잔치 한영 준비 체크리스트, NO CANVA — WE TYPESET YOUR NAMES, seoulweddingpaper.etsy.com
```

**발행 메모**
- 1월 초(1/2~1/5)에 올린다. 100일·돌잔치를 3~4월에 잡는 가정이 1월에 준비를 시작한다.
- 체크박스는 "다 채운 예시"가 아니라 "직접 쓰는 리스트"로 읽히게 3개만 체크해 두었다. 댓글에서 "체크된 건 예시"라고 답할 것.
- `dol` 단독 표기는 이미지·제목·설명·태그 어디에도 없다. `doljabi`(돌잡이)와 `doljanchi`만 쓴다.

---

## 3. 1월 발행 순서 (핀 #8~#12 통합)

| 날짜 | 핀 | 링크 | 이유 |
|---|---|---|---|
| 12/22 | **#11** 신년 부모님 감사장 | 샵 홈 | 연말 `new year thank you` 검색 시작점. 시즌을 놓치면 1월 내내 힘이 빠진다 |
| 12/27 | #10 돌잡이 8상징 | 돌잔치 리스팅 | 살아 있는 리스팅 + 이미 게시된 #6과 12일 간격 |
| 1/2 | **#12** 백일·돌 체크리스트 | 돌잔치 리스팅 | 1월 초 준비 수요 + 리스팅 직결 |
| 1/7 | #8 환갑·칠순 | 샵 홈 | 환갑은 봄·가을 잡는 달이라 1월 중순이 적기 |
| 1/12 | #9 폐백 가이드 | 샵 홈 | 어버이날·봄 예식 준비 유입 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #11·#12 모두 2주 뒤 **제목만 바꿔 재발행**한다(#12 → `Korean 1st Birthday Checklist — What to Print Before the Doljanchi`).

---

## 4. 커뮤니티 홍보글 2종

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 두 글을 같은 날 올리지 않는다(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힌다 · 없는 개인 경험·세일·재고·후기를 만들지 않는다 · 폐백은 항상 `paebaek (pyebaek)` 병기 · `dol` 단독 표기 없음 · 게시 전 당일 서브레딧·그룹 규칙 확인.

### 글 1 — Reddit (`r/weddingplanning` 1순위 · `r/AsianAmerican`·`r/wedding` 변형)

**이미지**: 없음(텍스트 글). 굳이 붙일 그룹이면 `pinterest-parents-thankyou-2027-pin.png`.

**제목**
```
The paper people keep from a Korean wedding is not the invitation — a January note on the parents' letter
```

**본문**
```
January is when the 2027 calendar gets decided, and in a lot of Korean families that same week decides two things: who is coming, and how we are going to say thank you to the parents.

We typeset bilingual Korean/English ceremony paper, so I see the same pattern every January: couples polish the invitation for months, then write the letter to the parents in a group chat at 1 a.m. two days before.

Four things that make that letter easier, if you are planning one:

1. Decide what you call them before you write a word. 어머니 and Mother are not interchangeable with 엄마, and the English line has to mean what the Korean line means. Pick the address the family actually uses and keep it identical on both lines.
2. Write the two letters separately. The bride's parents and the groom's parents should not get the same letter with a name swapped — that shows up in the opening line.
3. Put Korean above English on the same page, not two printouts. Korean readers start at the top, English readers at the bottom, and nobody is holding two sheets.
4. Keep it to one page and one voice. It is a letter, not a program.

Disclosure: I make bilingual ceremony paper — paebaek (pyebaek) guides, hwangap and chilsun sets, doljanchi kits, parents' thank-you cards — at SeoulWeddingPaper, so take the paper advice with that in mind. Not dropping a link; happy to answer wording questions in the comments.

For anyone already married: did your parents keep the letter, or the invitation?
```

**게시 메모**
- `r/weddingplanning`은 벤더 자기홍보 규칙과 벤더 주간 스레드가 따로 있다. **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고**, 메인 서브레딧에는 Disclosure 문단을 빼고 질문 중심으로 올린다.
- `r/AsianAmerican` 변형 제목: `What did your parents actually keep from the wedding — the invitation or the letter?` (본문 3~4문단으로 줄여 사용)
- 댓글에서 "파일 공유"를 약속하지 않는다.

### 글 2 — Facebook 국제커플·한영 커플·해외 한인 부모 그룹

**이미지**: `promo/etsy/pinterest-baekil-doljanchi-checklist-pin.png`
(정사각 피드용은 같은 이미지를 1000×1000으로 위·아래 크롭해 사용 — 체크리스트 1·2구간이 들어오게)

**본문**
```
January question for the international couples with a baby on the way 👋

If 2027 has a baek-il (100 days) or a doljanchi (Korean 1st birthday) in it, the hard part is usually not the cake. It is that one side of the family is planning in Korean and the other in English, and nobody finds out until the week of.

The order we see work, if it helps:

8–10 weeks out — lock the date and the venue, then book the baek-il sang or the doljanchi table. Order hanbok for the baby and the grandparents now rather than later; holiday weekends in Seoul run out first.
3–4 weeks out — pick the doljabi items for the tray (thread, pencil, coins, rice bowl, stethoscope, microphone, ball, book), print the invitation and welcome sign in both languages, choose return gifts and thank-you cards.
Week of — write the photo order so the doljabi happens before the family portraits, and put both languages on one card instead of two printouts.

We make bilingual Korean/English ceremony paper — doljanchi kits, baek-il signs, paebaek (pyebaek) guides — at SeoulWeddingPaper, so that is the angle we come from. No link and no pitch in this post. If you have done one already: what did you wish you had printed earlier?
```

**게시 메모**
- 그룹 규칙이 판매·링크를 금지하는 곳이 많다. 본문에는 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 허용 그룹이면 댓글에 `https://seoulweddingpaper.etsy.com`을 건다.
- `holiday weekends in Seoul run out first`는 업계 상식 수준의 문장이지 우리 실적이 아니다. 실제로 다르게 체감하면 고쳐 쓸 것.
- 아이 사진을 올린 댓글에는 우리 이미지를 다시 붙이지 않는다(그룹에서 민감).

---

## 5. 검수 기록 (2026-12-18)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건**(#12는 2회, #11은 4회 재출력하며 문구 위치 조정).
- #11: 상단 헤드라인이 매화 가지와 겹치던 문제를 잡으려 캡션 줄을 상단에서 빼고 하단 판으로 옮겼다. 텍스트 블록은 y 96~312, 매화 가지 시작은 y≈330이라 겹치지 않는다. 카드 앞면 조판은 카드 금박 테두리 안쪽(코너 인셋 0.86 + 상하 16px)에만 들어간다.
- #12: `checklist ends at y = 1166`, 배지 1190~1270, 최하단 텍스트(URL) y=1362 → **모든 문구가 y≤1390**, Pinterest 하단 100px 오버레이에 가려지지 않는다.
- **236×354 축소 가독성**: #11 헤드라인·한글 줄·배지·`Korean & English on One Card` 모두 읽힘. #12 헤드라인·`Doljanchi Checklist`·배지·체크박스 격자까지 읽히고 항목 본문은 형태로만 보임(인포그래픽 핀의 정상 동작 — 저장 후 확대 열람 유도).
- 폭 검산: 모든 문장을 스크립트에서 `check()`로 폭을 재고 assert로 막았다(#11 최대 852px / 900, #12 최대 678px / 900).
- 금지 표기 자체 점검: `$19`·신규 샵 언급 없음 / `paebaek`·`pyebaek` 병기(문서·커뮤니티 글) / `dol` 단독 표기 없음(`doljanchi`·`doljabi`만) / `No Canva` 가치 3중 노출(이미지 배지·제목 없음·설명 문장). #12 이미지의 `book the baek-il sang or the doljanchi table`은 1차 출력이 `dol sang`이어서 `doljanchi`로 고쳐 재출력했다.

---

## 6. 핵심 파일 경로

- `promo/etsy/pinterest-parents-thankyou-2027-pin.png` (핀 #11, 1000×1500)
- `promo/etsy/pinterest-baekil-doljanchi-checklist-pin.png` (핀 #12, 1000×1500)
- `promo/etsy/source/compose_pin11.py` · `promo/etsy/source/compose_pin12.py` (재출력용)
- `promo/etsy/source/newyear-parents-art.png` (핀 #11 아트 원본)
- `promo/etsy/etsy_january_pins11_12_and_community_2026-12-18.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_january_pins_2026-12-16.md`(#8·#9), `promo/etsy/etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10·SEO 태그)
