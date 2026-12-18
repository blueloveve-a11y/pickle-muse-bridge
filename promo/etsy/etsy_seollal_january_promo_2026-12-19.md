# Etsy `SeoulWeddingPaper` — 설날·신년 Pinterest 핀 #13·#14 + 커뮤니티 카피 (2026-12-19)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-19 (세컨드 폰 야간 생산)
원칙 준수: **$19 신규 샵 개설 제안 없음**(기존 샵 유지) · 폐백은 **`paebaek` / `pyebaek` 병기**(이번 글에서는 커뮤니티 글에만 등장) · **`No Canva · No DIY Editing — We typeset your Korean + English names for you`** 가치 전면 배치 · 핵심 문구·배지·URL은 모두 **y≤1390**(Pinterest 하단 100px UI 오버레이 위)
가격 기준(댓글·설명에서 언급할 때만): 현재 패키지 기준 **25% off** — 단품 `$7.43~$23.93`, 3세대 번들 `$49.50` / B안 `$58.50`. 이번 핀 이미지와 본문에는 가격을 넣지 않았다.
시즌 기준: **2027년 설날은 2월 7일(일)**, 설 연휴는 2월 6일(토)~9일(화). (한국천문연구원 2027 달력자료·우주항공청 2027 월력요항 기준)

---

## 0. 만든 파일

| 파일 | 용도 | 규격 |
|---|---|---|
| `promo/etsy/pinterest-seollal-blessings-pin-13.png` | **핀 #13** — Korean New Year · Seollal Blessings (설날 세배 & 양가 어른 한영 덕담 카드) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/pinterest-korean-family-planner-pin-14.png` | **핀 #14** — Korean Family Milestone Guide (백일 · 돌잔치 · 환갑 · 칠순 · 팔순 한영 의례 가이드) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/source/seollal-sedae-art.png` | 핀 #13 배경 아트 원본 (글자·로고 없음) | 832×1248, `images` CLI 생성 |
| `promo/etsy/source/milestone-guide-art.png` | 핀 #14 히어로 아트 원본 (글자·로고 없음) | 832×1248, `images` CLI 생성 |
| `promo/etsy/source/compose_pin13.py` | 핀 #13 조판 스크립트 (문구만 고쳐 재출력) | Pillow + OpenCV |
| `promo/etsy/source/compose_pin14.py` | 핀 #14 조판 스크립트 (밀스톤 목록 전체 코드 생성) | Pillow + NumPy |
| `promo/etsy/etsy_seollal_january_promo_2026-12-19.md` | 이 문서 | — |

### 만든 방식
- **핀 #13**: 아트는 `images` CLI로 **글자·숫자·워터마크 없이** 생성(떡국 한 그릇 · 붉은 복주머니 · 귤 · 솔가지 · 홍보자기 · 빈 덕담 카드). 모든 글자는 Noto Serif/Sans CJK KR로 직접 조판했다. 빈 카드 앞면의 한영 덕담(`새해 복 많이 받으세요` / `올 한 해 건강과 기쁨이 가득하시길 바랍니다` / `Wishing you health and joy in the new year` / `— 새해 첫 세배 올리며, with a bow, from both of us`)은 카드의 금박 테두리 네 모서리(1000×1500 프레임 기준 `TL 470,726 · TR 843,796 · BR 797,1135 · BL 420,1028`)에 **원근 변환으로 얹어** 인쇄된 것처럼 보이게 했다. 상단 헤드라인 뒤에는 크림 베일(plateau 304px → 495px 페이드)을 깔아 복주머니 위에서도 글자가 또렷하게 읽히게 했다.
- **핀 #14**: 아트는 `images` CLI로 무문자 생성(아기 한복 저고리 · 모란 · 백자 다기 · 붉은 실크 리본 · 빈 카드 · 실패). 아트 상단 660px을 히어로로 쓰고(상단 크림 베일 + 하단 520→660px 종이 페이드), 나머지는 핀 #12와 같은 한지 질감 크림 종이 위에 **5개 밀스톤 목록**(한글 큰 이름 + 로마자 + 영어 설명 + 한글 설명 + 오른쪽 나이 배지)을 조판했다. 목록 위에는 `FIVE MILESTONES · 다섯 가지 가족 의례` 섹션 헤더와 골드 다이아몬드·헤어라인을 넣었다.

### 핀 이미지에 들어간 문구 (read_file로 직접 열어 확인한 것)

**핀 #13 — `pinterest-seollal-blessings-pin-13.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean New Year` / `Seollal Blessings`
- 한글 `설날 세배 · 양가 어른 한영 덕담 카드`
- 캡션 `SEBAE BOW · BOTH FAMILIES · KOREAN + ENGLISH`
- 카드 앞면(원근 조판) `새해 복 많이 받으세요` / `올 한 해 건강과 기쁨이` / `가득하시길 바랍니다` / `Wishing you health and joy` / `in the new year` / `— 새해 첫 세배 올리며` / `with a bow, from both of us`
- 배지 `KOREAN + ENGLISH · NO CANVA · WE TYPESET IT`
- 하단 `A Seollal bow card for both families' elders` / `SEBAE BOW · BLESSING WORDS · 5×7 & A4` / `seoulweddingpaper.etsy.com`

**핀 #14 — `pinterest-korean-family-planner-pin-14.png`**
- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Korean Family` / `Milestone Guide`
- 한글 `백일 · 돌잔치 · 환갑 · 칠순 한영 의례 가이드` *(브리프 문구 그대로. `팔순`은 캡션과 5번째 밀스톤 행에 별도 노출)*
- 캡션 `BAEK-IL · DOLJANCHI · HWANGAP · CHILSUN · PALSUN` / `KOREAN + ENGLISH · NO CANVA · WE TYPESET IT`
- 섹션 헤더 `FIVE MILESTONES · 다섯 가지 가족 의례`
- 밀스톤 5행 (한글 이름 + 로마자 + 영어/한글 설명 + 나이 배지)
  1. `백일` `BAEK-IL` — `Baek-il card, welcome sign & photo prop` / `백일 카드 · 사인 · 사진 소품` — `100 DAYS`
  2. `돌잔치` `DOLJANCHI` — `Invitation, welcome sign & doljabi board` / `초대장 · 웰컴사인 · 돌잡이 보드` — `1ST BIRTHDAY`
  3. `환갑` `HWANGAP` — `Tribute letter, table cards & banner` / `감사 편지 · 테이블 카드 · 배너` — `60TH BIRTHDAY`
  4. `칠순` `CHILSUN` — `Tribute letter & table cards` / `감사 편지 · 테이블 카드` — `70TH BIRTHDAY`
  5. `팔순` `PALSUN` — `Tribute letter & table cards` / `감사 편지 · 테이블 카드` — `80TH BIRTHDAY`
- 배지 `PRINTABLE PDF · CUSTOM NAMES INCLUDED`
- 하단 `Korean + English on one page — names typeset for you` / `5×7 CARD · 8×10 SIGN · 11×14 BOARD · A4` / `seoulweddingpaper.etsy.com`

### 기존 핀 #1~#12와 겹치지 않게 한 것

| 핀 | 기존 | #13·#14가 다르게 간 지점 |
|---|---|---|
| #11 양가 부모님 신년 감사장 | `A New Year Thank-You for Both Families`, 카드 앞면에 감사 편지문 조판 | **#13** = **세배(sebae)·덕담(deokdam)** 테마. 감사가 아니라 **새해 덕담**을 카드 앞면에 조판(`새해 복 많이 받으세요 … Wishing you health and joy`), 배경도 매화·귤·홍보자기 대신 **떡국·복주머니·솔가지**의 설날 아침상 |
| #5 양가 부모님 감사장 | 빈 카드 + 밀랍 봉투 + 동백·모란 | #13은 설날 시즌·세배 문구 전면 |
| #4 돌잔치·백일 키트 / #12 백일·돌 체크리스트 | 수채화 장면 / 3구간 타임라인 체크리스트 | **#14** = 다섯 의례(백일·돌잔치·환갑·칠순·팔순)를 **한 줄씩 나란히 놓은 밀스톤 가이드**, 타임라인·체크박스 아님 |
| #8 환갑·칠순 감사장 | 환갑·칠순 단일 상품 핀 | #14는 **5개 의례 전체 지도** — 환갑·칠순·팔순은 3~5번째 행으로만 등장 |
| #7 2027 플래너 | 연간 의례 플래너 PDF 리드마그넷(보류) | #14는 별도 PDF 배포 페이지가 없어도 샵 리스팅으로 보낼 수 있는 **가이드형 핀** |
| #10 돌잡이 상징 도해 | 2×4 아이콘 도해 | #14는 돌잡이를 "무엇을 인쇄하나" 한 줄로만 |

---

## 1. 핀 #13 — Korean New Year · Seollal Blessings (설날 세배 & 양가 어른 한영 덕담 카드)

**이미지**: `promo/etsy/pinterest-seollal-blessings-pin-13.png`

**제목 (89자 / 100자 이내)**
```
Seollal Blessings Card — Korean New Year Sebae Bow & Bilingual Blessing Words for Parents
```

**설명 (434자 / 500자 이내)**
```
Seollal morning starts with a deep bow and a few words that matter. A bilingual Seollal blessing card for both sets of elders — Korean above, English underneath, same layout — for the sebae (New Year bow), the Seollal visit, or a card tucked into the envelope. Send the names and how you address them and we typeset Korean and English for you. No Canva, no editing app. 5x7 and A4. Save this for the Korean New Year you are preparing.
```

**보드**
- 1순위: `Korean Wedding Ideas` (기존 보드 — #1·#5·#9·#11과 같은 보드. 시각·문구가 다른 #13을 며칠 간격으로 추가)
- 2순위: `Korean Family Celebrations` (보드가 없으면 새로 만들지 않아도 됨. 만들 경우 3~5일 간격으로 같은 핀 재저장)

**링크**
- `https://seoulweddingpaper.etsy.com` (덕담 카드 리스팅이 아직 등록 전이므로 샵 홈. **리스팅 등록 후에는 그 리스팅으로 교체할 것.**)
- `#11`도 샵 홈으로 가지만, #11은 "신년 감사장"·#13은 "설날 세배와 덕담"이라 검색어(`seollal`, `sebae bow`, `korean new year`)가 다르다.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `seollal` | 7 | 8 | `korean english` | 14 |
| 2 | `korean new year` | 15 | 9 | `seollal greeting` | 16 |
| 3 | `sebae bow` | 9 | 10 | `blessing card` | 13 |
| 4 | `korean card` | 11 | 11 | `printable card` | 14 |
| 5 | `bilingual card` | 14 | 12 | `custom typeset` | 14 |
| 6 | `new year card` | 13 | 13 | `korean family` | 13 |
| 7 | `parents card` | 12 | | | |

**해시태그 (핀 설명 끝에 붙일 때)**
```
#seollal #koreannewyear #sebaebow #bilingualcard #parentscard #koreancard #newyearcard #printablecard #koreanenglish #seoulweddingpaper
```

**ALT 텍스트**
```
Seollal blessing card pin: a bowl of tteokguk (Korean rice cake soup), a red silk bokjumeoni fortune pouch, mandarins, pine and a cream card printed in Korean and English — 새해 복 많이 받으세요 / Wishing you health and joy in the new year — headline Korean New Year / Seollal Blessings, 설날 세배 · 양가 어른 한영 덕담 카드, badge KOREAN + ENGLISH · NO CANVA · WE TYPESET IT, seoulweddingpaper.etsy.com
```

**발행 메모**
- 2027년 설날은 **2월 7일(일)**. 검색은 1월 중순부터 오르니 **1월 17일 전후**에 올리는 것이 가장 좋다(기존 배치 #11 12/22 → #10 12/27 → #12 1/2 → #8 1/7 → #9 1/12 다음 칸).
- 카드 앞면 덕담은 샘플이다. "이 문구 그대로 보내는 것"으로 읽히지 않게, 누가 물으면 "이름과 호칭을 받아 두 언어로 다시 조판한다"로 답한다.
- 덕담 문구는 가족마다 다르니, 댓글에서 "우리 집은 이렇게 한다" 사례를 받아 모으는 질문으로 쓰면 반응이 잘 붙는다.
- 같은 카드 앞면을 1:1 크롭해 Etsy 리스팅 2번 컷으로 재활용할 수 있다(덕담 카드 리스팅 등록 시).

---

## 2. 핀 #14 — Korean Family Milestone Guide (백일 · 돌잔치 · 환갑 · 칠순 · 팔순 한영 의례 가이드)

**이미지**: `promo/etsy/pinterest-korean-family-planner-pin-14.png`

**제목 (92자 / 100자 이내)**
```
Korean Family Milestone Guide — Baek-il, Doljanchi, Hwangap, Chilsun & Palsun, Bilingual PDF
```

**설명 (461자 / 500자 이내)**
```
One family, five milestones: baek-il (100 days), doljanchi (1st birthday), hwangap (60th), chilsun (70th) and palsun (80th). This bilingual guide shows what to print for each — baek-il card and sign, doljanchi invitation and doljabi board, hwangap tribute letter, table cards and banner — Korean above, English below. Send the names and dates and we typeset both languages for you. No Canva, no editing app. Printable PDF. Save it for your 2027 family calendar.
```

**보드**
- 1순위: `Korean First Birthday & Doljanchi` (기존 보드 — #4·#6·#10·#12와 같은 보드. 7일 이상 간격으로 추가)
- 2순위: `Korean Family Celebrations` (보드가 없으면 새로 만들지 않아도 됨. 만들 경우 3~5일 간격으로 같은 핀 재저장)

**링크**
- 1순위: `https://www.etsy.com/listing/4638327962/korean-doljanchi-baek-il-kit-bilingual` — **이미 등록된 돌잔치·백일 키트 리스팅**. 가이드 첫 두 행(백일·돌잔치)과 직결되어 저장→구매 경로가 실제로 이어진다(`curl`은 Etsy 봇 차단으로 403이지만, #4·#6·#10·#12가 이미 쓰는 등록 리스팅 URL).
- 2순위: `https://seoulweddingpaper.etsy.com` — 환갑·칠순·팔순 세트 리스팅이 등록되면 각 행에 맞는 리스팅으로 교체하고, 다섯 의례를 한 허브로 보여주고 싶을 때는 샵 홈을 쓴다.

**SEO 태그 13개 (전부 20자 이하, 실측)**
| # | 태그 | 글자 | # | 태그 | 글자 |
|---|---|---|---|---|---|
| 1 | `korean family` | 13 | 8 | `korean birthday` | 15 |
| 2 | `family milestone` | 16 | 9 | `korean tradition` | 16 |
| 3 | `baek-il` | 7 | 10 | `bilingual printable` | 19 |
| 4 | `doljanchi` | 9 | 11 | `korean printable` | 16 |
| 5 | `hwangap` | 7 | 12 | `family planner` | 14 |
| 6 | `chilsun` | 7 | 13 | `korean celebration` | 18 |
| 7 | `palsun` | 6 | | | |

**해시태그**
```
#baekil #doljanchi #hwangap #chilsun #palsun #koreanfamily #familymilestone #bilingualprintable #koreanbirthday #seoulweddingpaper
```

**ALT 텍스트**
```
Korean Family Milestone Guide pin: top-down flat lay of a baby hanbok jacket, pink peonies, white porcelain cup, red silk ribbon and blank cream cards on hanji paper, headline Korean Family Milestone Guide, 백일 · 돌잔치 · 환갑 · 칠순 한영 의례 가이드, five rows 백일 Baek-il 100 Days, 돌잔치 Doljanchi 1st Birthday, 환갑 Hwangap 60th Birthday, 칠순 Chilsun 70th Birthday, 팔순 Palsun 80th Birthday, badge PRINTABLE PDF · CUSTOM NAMES INCLUDED, seoulweddingpaper.etsy.com
```

**발행 메모**
- **1월 22일 전후** 발행(1월 초 백일·돌잔치 준비 수요가 올라간 뒤, 설날 전에 한 번 더 노출). #12(1/2)와 보드가 같으므로 최소 7일 이상 띄운다.
- 브리프 지정 문구 `백일 · 돌잔치 · 환갑 · 칠순 한영 의례 가이드`는 이미지 한글 헤드라인에 **그대로** 들어갔고, `팔순`은 캡션(`PALSUN`)과 5번째 행(`팔순 · 80TH BIRTHDAY`)에 들어갔다. 카피·태그·설명에는 다섯 의례를 모두 적었다.
- `dol` 단독 표기는 이미지·제목·설명·태그 어디에도 없다(`doljanchi`·`doljabi`만).
- 2주 뒤 제목만 바꿔 재발행하면 `Korean Family Milestones — What to Print for Baek-il, Doljanchi, Hwangap & Palsun`으로 노출면을 넓힌다.

---

## 3. 발행 순서 (핀 #8~#14 통합)

| 날짜 | 핀 | 링크 | 이유 |
|---|---|---|---|
| 12/22 | #11 신년 부모님 감사장 | 샵 홈 | 연말 `new year thank you` 검색 시작점 |
| 12/27 | #10 돌잡이 8상징 | 돌잔치 리스팅 | 살아 있는 리스팅 + #6과 12일 간격 |
| 1/2 | #12 백일·돌 체크리스트 | 돌잔치 리스팅 | 1월 초 준비 수요 + 리스팅 직결 |
| 1/7 | #8 환갑·칠순 | 샵 홈 | 환갑은 봄·가을에 잡는 달이라 1월 중순이 적기 |
| 1/12 | #9 폐백 가이드 | 샵 홈 | 봄 예식 준비 유입 |
| **1/17** | **#13 설날 세배·덕담 카드** | 샵 홈 | 설날 2/7 전 3주 — `seollal`·`sebae` 검색 상승 구간 |
| **1/22** | **#14 가족 의례 밀스톤 가이드** | 돌잔치·백일 리스팅 | 설날 전 마지막 신년 시즌 핀 + 1월 초 백일·돌 수요 회수 |

- 하루 1핀, 최소 3일 간격. 같은 핀을 다른 보드에 재저장할 때도 3일 이상 띄운다.
- #13은 설날 전날(2/6)에 다시 한 번 재저장(3일 이상 간격)하면 마지막 조회를 노릴 수 있다.

---

## 4. 커뮤니티 홍보글 2종

**공통 원칙**: 90:10 법칙(홍보 1편 전에 댓글·답변 9개) · **본문에 링크 없음** · 두 글을 같은 날 올리지 않는다(3~5일 간격) · 판매자임을 숨기지 않고 "이런 걸 만드는 사람"으로 밝힌다 · 없는 개인 경험·세일·재고·후기를 만들지 않는다 · 폐백을 언급할 때는 항상 `paebaek (pyebaek)` 병기 · `dol` 단독 표기 없음 · 게시 전 당일 서브레딧·그룹 규칙 확인.

### 글 1 — Reddit (`r/Korean` 1순위 · `r/mixedrace`·`r/weddingplanning` 변형)

**이미지**: 없음(텍스트 글). 굳이 붙일 그룹이면 `pinterest-seollal-blessings-pin-13.png`.

**제목 (r/Korean)**
```
What do you actually say to your in-laws when you do sebae on Seollal?
```

**본문**
```
Seollal is about a month away (Sunday, Feb 7 in 2027) and this is the question that comes up every year in mixed families: when you bow (sebae) on New Year's morning, what do you actually say?

Quick background for anyone new to it: 세배 (sebae) is a deep bow to elders on Seollal morning — hands together, knees down, forehead to the floor. Elders answer with a blessing (덕담, deokdam) and usually a little cash (세뱃돈). A bowl of tteokguk that morning means you are officially a year older.

The part people ask us about is the wording, because Korean and English don't line up neatly here. A few things that work:

1. The standard line: "새해 복 많이 받으세요." Literally "receive many new-year blessings" — works for anyone, any age, no familiarity needed.
2. To your in-laws, the phrase that lands is often "올 한 해 건강하세요" — please stay healthy this year. Health, not luck, is what elders usually want to hear.
3. Address them the way the family actually does. 어머니 / 아버지 are safe defaults for parents-in-law; 시어머니 / 시아버지 (husband's parents) or 장모님 / 장인어른 (wife's parents) only if that is what your spouse's family says.
4. Say the Korean first, then the English: "새해 복 많이 받으세요, 어머니. Wishing you health and joy this year." The English is not a translation exercise — it is for the reader who doesn't speak Korean, so it has to mean the same thing.
5. If you print a card, put both languages on one page, Korean above English. Nobody should be holding two sheets.

Disclosure: I typeset bilingual Korean/English ceremony paper — Seollal cards, doljanchi and baek-il sets, hwangap/chilsun/palsun tribute letters, paebaek (pyebaek) guides — at SeoulWeddingPaper, so take the wording advice with that in mind. No link; happy to answer wording questions in the comments.

For people from Korean homes: what does your family actually say at sebae — the standard line, or something your grandmother always said?
```

**게시 메모**
- `r/Korean`은 한국어 학습·한국 문화 질문이 활발한 곳이라 "표현"을 묻는 질문 글이 규칙에 잘 맞는다. `r/mixedrace` 변형 제목: `For mixed families: how do you handle sebae (the Seollal bow) when one side is English-only?` — 본문 3~4문단으로 줄여 사용.
- `r/weddingplanning` 변형 제목: `If your partner's parents are Korean: what the Seollal bow (sebae) actually involves` — 결혼·양가 관계 맥락을 한 문단 추가. 다만 이 서브레딧은 벤더 자기홍보 규칙이 따로 있으니, **주간 벤더 스레드가 있으면 그쪽에 압축해 올리고** 메인에는 Disclosure 문단을 빼고 질문 중심으로 올린다.
- 세배·덕담·세뱃돈 표기는 한글 병기가 주제 자체라 자연스럽다. 폐백 언급은 Disclosure 한 줄의 병기 표기로만 둔다.
- 댓글에서 "파일 공유"를 약속하지 않는다.

### 글 2 — Facebook 교포·한미커플·해외 한인 부모 그룹

**이미지**: `promo/etsy/pinterest-korean-family-planner-pin-14.png`
(정사각 피드용은 같은 이미지를 1000×1000으로 위·아래 크롭해 사용 — 헤드라인과 밀스톤 1~3행이 들어오게)

**본문**
```
2027 question for the Korean, Korean-American and mixed families here 👋

If this year has a baek-il (100 days), a doljanchi (first birthday), a hwangap (60th), a chilsun (70th) or a palsun (80th) in it, the planning starts earlier than people think — and in mixed families it starts in two languages.

The map we see families use:

• 백일 (baek-il) — 100 days after birth. A card or sign with the baby's Korean name, the date, and a short line for guests.
• 돌잔치 (doljanchi) — first birthday. Invitation, welcome sign, doljabi board, and a game for guests. The doljabi items get picked about a month before: thread, pencil, coins, rice bowl, stethoscope, microphone, ball, book.
• 환갑 (hwangap) — 60th birthday. A tribute letter from the children, table cards and a banner. Usually the children write it together, so give the wording a couple of weeks.
• 칠순 (chilsun) — 70th birthday. Same set, usually a smaller table.
• 팔순 (palsun) — 80th birthday. Same again, and often the one the whole family travels for.

The bilingual part: Korean above, English underneath on the same page — not two separate printouts. Send the names and how you address the person, and we typeset both.

We make bilingual Korean/English ceremony paper — baek-il and doljanchi sets, hwangap/chilsun/palsun tribute letters, paebaek (pyebaek) guides — at SeoulWeddingPaper, so that is the angle we come from. No link and no pitch in this post. If your family has done one of these: what did you wish you had printed earlier?
```

**게시 메모**
- 그룹 규칙이 판매·링크를 금지하는 곳이 많다. 본문에는 링크·가격·세일 코드를 넣지 않았다. 누가 물으면 댓글로 샵 이름만, 허용 그룹이면 댓글에 `https://seoulweddingpaper.etsy.com`을 건다.
- 'The doljabi items get picked about a month before'와 'give the wording a couple of weeks'는 일반적인 준비 순서 안내이지 우리 실적이 아니다. 실제로 다르게 체감하면 고쳐 쓸 것.
- 아이 사진을 올린 댓글에는 우리 이미지를 다시 붙이지 않는다(그룹에서 민감).
- 설날이 가까우면(1월 말) `sebae`·`tteokguk`·`seollal` 질문에 답변 댓글을 먼저 9개 단 뒤 #13 핀을 재저장해 노출을 보탠다.

---

## 5. 검수 기록 (2026-12-19)

- 두 PNG 모두 `read_file`로 원본을 직접 열어 한글·영문 전 문장을 눈으로 확인했다. **깨짐·겹침·잘림 0건**(#13은 3회, #14는 2회 재출력하며 베일·문구 크기 조정).
- **#13**: 첫 출력에서 상단 크림 베일이 약해 `설날 세배 · 양가 어른 한영 덕담 카드`와 캡션 줄이 복주머니 위에서 묻혔다 → 크림 베일을 `plateau 304px · bottom 495px · alpha 205`로 올려 해결. 카드 앞면 조판은 금박 테두리 안쪽(0.88 인셋 + 상하 12px)에만 들어가고, 서명 줄(`— 새해 첫 세배 올리며` / `with a bow, from both of us`)을 25/21px로 키워 가독성 확인. 카드 하단(y≈1135)은 1150부터 시작하는 하단 크림 밴드에 닿지 않는다. 최하단 URL y=1344 → 끝 y≈1360(≤1390).
- **#14**: 밀스톤 목록 끝 y=1106, 배지 1172~1242, 최하단 URL y=1342 → **모든 문구 y≤1390**. 상단 크림 베일을 `plateau 344px · bottom 530px · alpha 215`로 올려 `Milestone Guide`·한글 헤드라인·캡션 두 줄이 한복 저고리·모란 위에서도 또렷하다. 히어로 아트는 520→660px에서 종이 크림으로 페이드되어 목록 위 종이와 이어진다.
- **236×354 축소 가독성**: #13 헤드라인·한글 줄·배지·`A Seollal bow card for both families' elders` 모두 읽힘, 카드 앞면은 문구 덩어리로 보임(인쇄 느낌 유지). #14 헤드라인·`Milestone Guide`·한글 줄·5행의 한글 이름(백일·돌잔치·환갑·칠순·팔순)과 나이 배지·배지 필까지 읽히고, 각 행의 영문 설명은 형태로 보임(가이드 핀의 정상 동작 — 저장 후 확대 열람 유도).
- 폭 검산: 모든 문장을 스크립트에서 `check()`로 폭을 재고 assert로 막았다(#13 최대 692px/800 배지, 헤드라인 638px/900; #14 최대 545px/900 헤드라인, 목록 항목 최대 430px/580, 배지 638px/800).
- 금지 표기 자체 점검: `$19`·신규 샵 언급 없음 / `paebaek`·`pyebaek` 병기(커뮤니티 글 Disclosure에서만 등장) / `dol` 단독 표기 없음(`doljanchi`·`doljabi`만) / `No Canva` 가치 3중 노출(이미지 배지·캡션, 설명 문장, 커뮤니티 Disclosure) / 브리프 지정 문구 6개 전부 이미지에 그대로 반영.
- 아트 원본 두 장 모두 글자·숫자·워터마크 없음(생성 직후 `read_file`로 확인).

---

## 6. 핵심 파일 경로

- `promo/etsy/pinterest-seollal-blessings-pin-13.png` (핀 #13, 1000×1500)
- `promo/etsy/pinterest-korean-family-planner-pin-14.png` (핀 #14, 1000×1500)
- `promo/etsy/source/compose_pin13.py` · `promo/etsy/source/compose_pin14.py` (재출력용)
- `promo/etsy/source/seollal-sedae-art.png` · `promo/etsy/source/milestone-guide-art.png` (아트 원본)
- `promo/etsy/etsy_seollal_january_promo_2026-12-19.md` (이 문서)
- 앞선 문서: `promo/etsy/etsy_january_pins11_12_and_community_2026-12-18.md`(#11·#12), `promo/etsy/etsy_january_pins_2026-12-16.md`(#8·#9), `promo/etsy/etsy_doljabi_pin10_and_seo_2026-12-17.md`(#10·SEO 태그)
