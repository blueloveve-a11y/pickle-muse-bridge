# Etsy `SeoulWeddingPaper` — Pinterest 핀 #10 (돌잡이 한영 상징 도해) & 1월 SEO 메모 (2026-12-17)

대상: `SeoulWeddingPaper` (https://seoulweddingpaper.etsy.com · https://seoulweddingpaper.netlify.app)
제작일: 2026-12-17 (세컨드 폰 14:00 정기 생산 — Etsy 트랙)
원칙 준수: **$19 신규 샵 개설 제안 없음**(기존 샵 유지) · `dol` 단독 표기 금지(`doljanchi` / `Korean 1st birthday` 병기) · 폐백은 `paebaek` / `pyebaek` 병기 · **`No Canva — We typeset it for you` 가치 전면 배치** · 핵심 문구·배지·URL 모두 **하단 100px(Pinterest UI 가림)** 위(y≤1395) 배치

---

## 0. 만든 파일

| 파일 | 용도 | 크기 / 규격 |
|---|---|---|
| `promo/etsy/pinterest-doljabi-symbols-guide-pin.png` | 핀 #10 — 돌잡이 8가지 상징 한영 도해 (Doljabi Meaning Guide) | 1000×1500 (2:3), RGB PNG |
| `promo/etsy/etsy_doljabi_pin10_and_seo_2026-12-17.md` | 이 문서 (핀 #10 카피 + 1월 SEO 태그·리스팅 개선 + 커뮤니티 카피) | — |

- 제작 방식: OpenAI `images` API 크레딧 소진(429) 상태여서 호출하지 않았다. **Python Pillow + Noto Serif/Sans CJK KR**로 전부 직접 조판하고, 8개 아이콘도 코드로 그린 **벡터 라인 아이콘**(400px 캔버스 4배수 드로잉 → 132px LANCZOS 축소)이다. 생성 이미지·워터마크·외부 아트 없음.
- 검수: PNG를 `read_file`로 직접 열어 한글·영문 전 문장, 아이콘, 잘림·겹침·오타 0건을 눈으로 확인했고 250×375 썸네일에서도 헤드라인이 읽히는 것을 확인했다. 최하단 텍스트(`seoulweddingpaper.netlify.app`) 중심선 y=1343(하단 여백 안), 핵심 내용은 y≤1400 안에 모두 들어간다.

### 핀 #10 이미지에 들어간 문구 (그대로 읽히는지 확인한 것)

- 브랜드 `SEOUL WEDDING PAPER`
- 헤드라인 `Doljabi Meaning Guide`
- 한글 `돌잡이 상징 한영 도해`
- 캡션 `DOLJANCHI · KOREAN 1ST BIRTHDAY · 8 SYMBOLS` / `TRADITIONAL + MODERN · KOREAN + ENGLISH`
- 8개 상징 (영어 · 의미 · 한글)
  1. `Thread` — `Long life` — `실타래 · 장수`
  2. `Pencil` — `Scholar` — `연필 · 학업`
  3. `Coins` — `Wealth` — `엽전 · 재물`
  4. `Rice Bowl` — `Abundance` — `쌀그릇 · 풍요`
  5. `Stethoscope` — `Doctor` — `청진기 · 의술`
  6. `Microphone` — `Singer` — `마이크 · 재능`
  7. `Ball` — `Athlete` — `공 · 운동`
  8. `Book` — `Learning` — `책 · 학문`
- 배지 `NO CANVA · WE TYPESET IT FOR YOU`
- 하단 `Pick a symbol for each wish — Korean and English on one board` / `11×14 BOARD · 5×7 CARD · 8×10 SIGN` / `seoulweddingpaper.netlify.app`

### 기존 핀 #1~#9와의 중복 확인 결과 (중요)

- 기존 핀 목록: #1 폐백 인포그래픽 · #2 환갑 썸네일 · #3 3세대 번들 · #4 돌잔치·백일 키트 · #5 양가 부모님 감사장 · **#6 돌잡이 의미 도해(2026-12-15 게시 완료, `https://kr.pinterest.com/pin/1140325568188256439/`)** · #7 2027 플래너(보류) · #8 환갑·칠순(미업로드) · #9 폐백·3세대 가이드(미업로드).
- **겹침 발견**: 핀 #6이 이미 "What Each Doljabi Item Means"로 6개 아이콘(실타래·붓·엽전·책·청진기·마이크)을 다룬다. 그래서 #10은 같은 주제를 반복하지 않도록 다음과 같이 **다른 핀으로 분리**했다.
  - 형식: #6 = 수채화 일러스트 2×3 그리드 → **#10 = 클린 벡터 라인 아이콘 2×4 그리드**(피드에서 시각적으로 확실히 구분).
  - 구성: 6종 → **8종**. `Rice Bowl · Abundance(쌀그릇 · 풍요)`와 `Ball · Athlete(공 · 운동)`를 새로 넣고, `붓(Brush)`은 `연필(Pencil)`로, `책`은 그대로 두되 8종 중 하나로 재배치.
  - 키워드: #6 `What Each Doljabi Item Means` / 리스팅 링크 → **#10 `Doljabi Meaning Guide` / `Korean 1st Birthday` / `8 SYMBOLS`** 프레이밍, 이미지 URL은 `seoulweddingpaper.netlify.app`.
  - 목적: #6은 초기 게시본, #10은 **2027 시즌(1월) 유입용 리프레시 핀**으로 7일 이상 간격을 두고 같은 보드에 추가 저장한다(이미 12/15 게시 후 2일 경과, 1월 배치부터 게시 가능).
- **추천 게시 링크(중요)**: #10은 이미 등록된 돌잔치 리스팅으로 직결한다 — `https://www.etsy.com/listing/4638327962/korean-doljanchi-baek-il-kit-bilingual` (핀 #4·#6이 연결된 그 리스팅). #8·#9는 아직 샵 홈으로 가는 미등록 상품이라, 1월 배치에서는 **#10을 먼저 올리는 것이 전환에 유리**하다.

---

## 1. Pinterest 핀 #10 — 제목 · 설명 · 보드 · 해시태그 · ALT

**이미지**: `promo/etsy/pinterest-doljabi-symbols-guide-pin.png`

**제목 (69자 / 100자 이내)**
```
Doljabi Meaning Guide — Korean 1st Birthday Symbols, Korean & English
```

**설명 (447자 / 500자 이내)**
```
Planning a doljanchi, the Korean 1st birthday? This doljabi meaning guide shows 8 symbols — thread, pencil, coins, rice bowl, stethoscope, microphone, ball and book — in Korean and English, so every guest knows what each pick means for the baby's future. Clean traditional + modern icons on one cream board. Send the baby's name and date; we typeset both languages for you — no Canva, no editing app. Save this for your 2027 Korean first birthday!
```

**보드 추천**
- 1순위: `Korean First Birthday & Doljanchi` (기존 보드 — 핀 #4·#6과 같은 보드. 시각적으로 다른 #10을 7일 이상 간격으로 추가)
- 2순위(선택): `Korean Baby & 100 Days` 보드가 새로 생기면 그쪽에도 시간차 저장. 아직 없는 보드이므로 먼저 만들지 않아도 된다.

**링크**: `https://www.etsy.com/listing/4638327962/korean-doljanchi-baek-il-kit-bilingual` (등록된 돌잔치·백일 키트 리스팅. 샵 홈이 아니라 이 리스팅으로 직결)

**해시태그**
```
#doljabi #doljanchi #korean1stbirthday #koreanfirstbirthday #doljabimeaning #firstbirthdayideas #bilingualprintable #koreanbaby #koreanparty #seoulweddingpaper
```

**ALT 텍스트**
```
Doljabi meaning guide infographic: cream paper with eight line icons in gold circles — thread, pencil, coins, rice bowl, stethoscope, microphone, ball and book — each labeled in English and Korean, headline Doljabi Meaning Guide, 돌잡이 상징 한영 도해, NO CANVA · WE TYPESET IT FOR YOU, seoulweddingpaper.netlify.app
```

**발행 메모**
- 1월 배치 순서는 **#10(12/20경) → 3일 뒤 #8 → 3일 뒤 #9**. #10만 현재 살아 있는 돌잔치 리스팅으로 바로 연결되므로 먼저 올린다.
- 게시 후 핀 설명 첫 문장과 제목에 `doljanchi` / `Korean 1st birthday`가 함께 있는지, `dol` 단독 표기가 없는지 다시 확인할 것.
- 문구를 고칠 일이 있으면 조판 스크립트 원본은 `work/etsy-pin10/compose_pin10.py`에 있다(아이콘·텍스트 전부 코드 생성).

---

## 2. 돌잔치 리스팅 1월 SEO 개선 (2027 설날·돌잔치 유입)

기존 1월 SEO 팩(`etsy_conversion_pack_2026-12-15.md` §4-3)의 돌잔치 키트 태그를 실제 영어권 검색 형태로 더 다듬은 13개다. Etsy 태그는 **개당 20자 제한**이며 아래 전부 통과했다(공백·하이픈 포함 글자 수 표기).

**13개 태그 (전부 20자 이하)**
| # | 태그 | 글자 수 | 이유 |
|---|---|---|---|
| 1 | `Korean 1st birthday` | 19 | 핵심 검색어. `dol` 단독 금지 원칙에 따라 `Korean 1st birthday` 병기 |
| 2 | `doljanchi` | 9 | 로마자 표준 검색어 |
| 3 | `doljabi` | 7 | 돌잡이 보드의 핵심어 |
| 4 | `doljabi meaning` | 15 | 핀 #10의 검색 문구와 직결 |
| 5 | `doljabi board` | 13 | 실제 구매 상품명(보드) |
| 6 | `first birthday` | 14 | 폭넓은 베이스 검색어 |
| 7 | `birthday printable` | 18 | 디지털 다운로드 구매 의도 |
| 8 | `bilingual printable` | 19 | 한영 병기 상품의 차별점 |
| 9 | `korean baby` | 11 | 한국계 가정·조부모 선물 유입 |
| 10 | `baek-il` | 7 | 백일 키트와 같은 리스팅에서 잡는 검색어(하이픈 병기) |
| 11 | `hanbok baby` | 11 | 설날·한복 사진 수요와 연결 |
| 12 | `2027 first birthday` | 19 | 1~2월 한정 연도 키워드(3월에 `korean tradition`으로 원복) |
| 13 | `seoul wedding` | 13 | 샵 브랜드 태그 |

**1월 한정 교체 메모**
- 1월·2월에는 12번 `2027 first birthday`를 유지하고, 3월에 원래 태그인 `korean tradition`으로 되돌린다.
- `dol`, `dohl`, `doll` 같은 단독·혼동 표기는 쓰지 않는다. `doljanchi`와 `Korean 1st birthday`를 제목·태그·설명에 함께 둔다.
- 폐백 관련 문구를 이 리스팅 설명에 넣을 때는 반드시 `paebaek` / `pyebaek`을 병기한다.
- 새 $19 샵 개설 제안·언급은 하지 않는다(기존 `SeoulWeddingPaper` 샵 유지).

**리스팅 제목(제안, 140자 이내)**
```
Korean First Birthday Kit | Doljanchi Doljabi Meaning Guide Board, Invitation & Signs | Bilingual Korean English | We Typeset It | 2027
```
(기존 제목의 `Doljabi Board`를 `Doljabi Meaning Guide Board`로 바꿔 핀 #10과 검색어를 맞춘다.)

**설명 첫 문단(검색 스니펫용)**
```
A Korean first birthday (doljanchi) set with a doljabi meaning guide board, invitation and signs — Korean above, English below, in the same layout. The board shows what each doljabi symbol means — thread, pencil, coins, rice bowl, stethoscope, microphone, ball and book — so every guest can follow the pick without an explanation. Send the baby's name and the date; we typeset both languages for you, usually within 24 hours. No Canva, no editing app.
```

---

## 3. 커뮤니티 카피 메모 (핀 #10 동반 게시용)

**Pinterest 설명은 위 §1 문구를 그대로 쓰고, 인스타·스레드·Facebook 짧은 캡션(링크 없이)**

```
돌잡이, 아기 앞에 뭘 올려야 할지 헷갈릴 때 보여주는 8가지 상징.
Thread → long life · Pencil → scholar · Coins → wealth · Rice bowl → abundance · Stethoscope → doctor · Microphone → singer · Ball → athlete · Book → learning.
Korean 1st birthday (doljanchi) boards — 한국어와 영어를 한 판에. We typeset it for you, no Canva. Save it for the doljanchi you're planning.
```
- 계정 숨김 없이 "만드는 사람"으로 밝히고, 링크는 본문이 아니라 프로필에만 둔다. 없는 후기·실적·세일은 쓰지 않는다.

---

## 4. 핵심 파일 경로

- `promo/etsy/pinterest-doljabi-symbols-guide-pin.png` — 핀 #10 이미지 (1000×1500)
- `promo/etsy/etsy_doljabi_pin10_and_seo_2026-12-17.md` — 이 문서
- 작업 원본: `work/etsy-pin10/compose_pin10.py` (조판 스크립트), `work/etsy-pin10/pinterest-doljabi-symbols-guide-pin.png`
