# 톡해부 글로벌 v8 — The “Let's Split It Evenly” Robber (영문 쇼츠 + 대표 카드 1장)

글로벌 톡해부(`https://talkhaebu-global.pages.dev`, Group Chat Roast Report)용 **35~45초 단일 결 기준**을 적용한 영문 세로 쇼츠 v8과 대표 카드 1장.
글로벌 v7(`The “OMG I Just Saw This” Ghost`)의 구조·톤·파이프라인(`src_global_v8/`)을 그대로 계승해, **한 가지 결(‘The “Let's Split It Evenly” Robber’)만 4개 코스로 끝까지 파는 42.6초 단일 결 집중형**이다.

- 콘셉트: 금요일 8:12 PM, 당신은 **물 한 잔** → 크리스는 **칵테일 3잔 · 사이드 2개 · 스테이크 1개** → 10:40 PM 영수증 **$214.50** → **38초 뒤** “그냥 똑같이 나누자! 5등분이면 **$42.90씩**!” → “나 물만 마셨는데?” “그래서 똑같이 나누는 거지” → 항목별 영수증: **크리스 $108 vs 당신 $6** → “사이드는 같이 먹는 거였어. 어쨌든 $42.90씩” → “칵테일 3잔 마셨잖아” “축하하는 거였어!” → **그는 $108을 먹고 $42.90만 낸다(갭 $65.10)** → 톡까 판결: **ZERO SHARED BITES · 100% SHARED BILL** + **ROAST CERTIFIED** 도장
- 타겟: 글로벌 20~42세 (단톡방에서 물만 마신 사람까지 ‘똑같이 나누자’며 자기 칵테일·사이드는 입 싹 닦는 영수증 쪼개기 빌런 — 실제 리포트의 한 가지 결을 이름·시간·상황을 바꿔 재구성한 가상 시나리오). 카톡이 아닌 중립적 **그룹채팅 목업(`Dinner Squad`)**이라 미주·유럽·아시아 모두 같은 맥락으로 읽힘.
- 등장인물·방: `Dinner Squad` · `CHRIS` · `MAYA` · `You` — **전부 가상**. 대화 전부 합성. 영상·카드 하단에 `all characters and chats are fictional` 명시.
- v7과의 차이: 읽씹(“OMG I just saw this”) 빌런이 아닌 **영수증 쪼개기(“Let's split it evenly”) 빌런**으로 새 단일 결. 완전히 새 비주얼 카드 — 주문 대조 카드(**THE TABLE · 8:15 PM**) · 영수증 총액 카드(**$214.50**) · 항목별 영수증 카드(**CHRIS $108 / YOU $6**) · “$42.90 FOR A $6 WATER” · “HE OWES $108 / HE OFFERS $42.90 · A $65.10 GAP” · “YOUR WATER. HIS COCKTAILS. ONE SHARED BILL.” · **THE RECEIPT**(SENT FRI 10:41 PM → YOUR SHARE $6) · **ROAST CERTIFIED** 도장.

---

## 1. 영상 스펙

| 구분 | 파일 | 길이 | 용량 | 해상도/프레임 | 오디오 |
|---|---|---|---|---|---|
| 본편 | `promo/talkhaebu/tiktok-global-roast-v8-splitit.mp4` | 42.60초 | 13.30MB (13,298,471B) | 1080×1920 / 30fps / H.264 High 4.2 | AAC LC 48kHz 스테레오 192k, **-14.96 LUFS**, TP -4.03dB |
| 경량 | `promo/talkhaebu/tiktok-global-roast-v8-splitit-mobile.mp4` | 42.60초 | **4.79MB** (4,792,758B — 5MB 이하) | 동일 (1080×1920 유지) | AAC 96k, **-15.02 LUFS**, TP -3.62dB |

- 프레임 수 1,277 (비디오 스트림 42.567초 + 오디오 42.597초). 0.55초 이상 무음 **0건**(silencedetect -38dB 기준).
- 내레이션: 영문 TTS **1.240배속** (Puck = 본문 내레이션 / Charon = Chris 인용·톡까 판결 2인 체제), 120BPM 합성 붐뱁 BGM + VO 구간 사이드체인 덕킹(floor 0.30), 합성 효과음 **38큐**.
- 컷: **19컷 / 1.83~2.47초** (엔드카드 2.24초 포함) — 0.5초대 빠른 컷 **0건**.
- 자막: 화면당 **1~2줄**, 하단 단일 자막존(y≈1425), Anton 대문자 + `{…}` 노란 마커 / `[…]` 코랄 강조.
- 전환: 0.24~0.30초 페이드·슬라이드·줌 (하드컷·플래시·셰이크 남발 없음). 판결 도장 컷(`verdict5`)에만 0.40초 셰이크.
- 좌상단 코스 칩: `COURSE 01 · THE ORDER` → `COURSE 02 · THE RECEIPT` → `COURSE 03 · THE MATH` → `COURSE 04 · THE VERDICT`.

## 2. 대표 카드 1장

| 파일 | 내용 | 쓰는 곳 |
|---|---|---|
| `promo/talkhaebu/global-v8-splitit-card.png` | “WATER $6 → “LET'S SPLIT IT EVENLY!” → 5 WAYS = $42.90 EACH.” + **THE “LET'S SPLIT IT EVENLY” ROBBER** + 4코스 한 줄 요약(01 The Order · 02 The Receipt · 03 The Math · 04 The Verdict “ZERO shared bites · 100% shared bill”) + `talkhaebu-global.pages.dev` / `$9.90 once per report` | 스레드 첫 카드, 인스타 피드·캐러셀 1장, 릴스·쇼츠 커버, 광고 1:1 소재 |

- 1080×1080, Pillow 직접 조판(**Anton** 디스플레이 + **Inter** 본문, 둘 다 Google Fonts OFL). 파일 크기 184,850B.
- 하단 `all characters and chats are fictional` 명시.
- 스레드 순서: 카드 1장 → (본문) 영상 링크. 인스타 캐러셀: 카드 → 영상(릴스는 별도 게시).

## 3. 제목 3안 (택1)

| # | 제목 | 비고 |
|---|---|---|
| A | “Let's split it evenly!” — you had a $6 water, he had three cocktails | **추천** — 0~2.5초 훅과 그대로 이어지고 물 $6 vs 칵테일 3잔의 대비까지 압축 |
| B | He owes $108 and offers $42.90 — the “Let's Split It Evenly” Robber | 금액 대비 후킹(영수증 카드 클릭 유도) |
| C | ZERO shared bites, 100% shared bill: the “Let's Split It Evenly” Robber — Talkhaebu verdict | ‘톡까 선언형’·판결 궁금증 자극 |

**추천: A** (첫 컷 “EVERY GROUP CHAT HAS ONE — THE “LET'S SPLIT IT EVENLY” ROBBER”와 제목이 그대로 연결됨)

## 4. 첫 문장(캡션 첫 줄, 3초 훅)

> Every group chat has one: the guy who orders three cocktails and two sides — then 38 seconds after the receipt says “let's split it evenly!” while your share was a $6 water 💸

## 5. 본문 캡션 (틱톡·릴스·쇼츠 공통)

```
Every group chat has one: THE “LET'S SPLIT IT EVENLY” ROBBER 💸

① THE ORDER — FRI 8:12 PM
   You: “just water for me.”
   Chris: 3 cocktails, 2 sides, one steak.
   Same table. Same night. 10:40 PM: the receipt lands — $214.50.

② THE RECEIPT — 38 SECONDS LATER
   Chris: “let's just split it evenly! 5 ways = $42.90 each”
   You: “I only had water.”
   Chris: “so we split it evenly. it's easier for everyone.”

③ THE MATH — LINE BY LINE
   His side of the receipt: 3 cocktails $45 · 2 sides $24 · 1 steak $39 = $108.
   Your side: 1 water = $6.
   Even split: $42.90 — for a $6 water.
   Chris: “the sides were for the table. anyway. $42.90 each”
   You: “you had 3 cocktails.”
   Chris: “we were celebrating!”
   He owes $108. He offers $42.90. A $65.10 gap.

④ THE VERDICT
   ZERO shared bites. 100% shared bill.
   Sent Friday 10:41 PM → your real share: $6 ($36.90 tip for his cocktails).
   ROAST CERTIFIED.

Tag that robber 👇
Full roast report → talkhaebu-global.pages.dev
$9.90 once per report

(all characters and chats are fictional — a virtual reconstruction of one report archetype)
```

## 6. 고정댓글 (댓글 유도)

> be honest — who's the “let's split it evenly” robber in your group chat? 👇 ours ordered 3 cocktails and 2 sides while I had a $6 water, then said “5 ways = $42.90 each” 38 seconds after the receipt 💀

보조 댓글(반응 붙으면 추가):
> “the sides were for the table” — my brother in Christ, YOU ordered the sides

## 7. 해시태그

**틱톡**
`#groupchat #roast #relatable #friends #billsplit #dinner #excuses #fyp #foryou #talkhaebu`

**릴스(5~8개 권장)**
`#groupchat #roast #relatable #friends #billsplit #fyp`

**쇼츠(3~5개)**
`#groupchat #roast #relatable #shorts`

## 8. 타임코드 (실측 · 19컷 · 42.60초)

| # | 시간 | 길이 | id | 코스 | 화면 자막 / VO |
|---|---|---|---|---|---|
| 01 | 0.00~2.41 | 2.41 | hook1 | 01 The Order | **EVERY GROUP CHAT HAS ONE / THE {“LET'S SPLIT IT EVENLY”} ROBBER** — “Every chat has one: the split-it-evenly robber.” |
| 02 | 2.41~4.73 | 2.32 | open1 | ” | **FRIDAY · 8:12 PM / YOU: {ONE WATER}** — 채팅: You “just water for me” / Chris “3 cocktails. 2 sides. one steak.” / `CHRIS · ORDERED` |
| 03 | 4.73~6.99 | 2.26 | open2 | ” | **AT THE SAME TABLE / CHRIS: {3 COCKTAILS · 2 SIDES}** — 주문 대조 카드 `THE TABLE · 8:15 PM`: YOU 1× WATER $6 · CHRIS 3× COCKTAILS $45 · 2× SIDES $24 · 1× STEAK $39 → HIS SHARE $108 |
| 04 | 6.99~9.39 | 2.40 | open3 | ” | **FRIDAY · 10:40 PM / THE RECEIPT: {$214.50}** — 영수증 카드 `DINNER SQUAD · TABLE 4` · `TOTAL $214.50` · `5 FRIENDS · 1 BILL` |
| 05 | 9.39~11.38 | 1.98 | receipt1 | 02 The Receipt | **38 SECONDS LATER / “LET'S {SPLIT IT EVENLY}”** — 채팅: Chris “let's just split it evenly!” / “5 ways = $42.90 each” / `CHRIS · SPLIT PROPOSED` |
| 06 | 11.38~13.84 | 2.46 | receipt2 | ” | **HIS OPENING LINE: / “LET'S {SPLIT IT EVENLY}”** — 큰 인용 “LET'S SPLIT IT / EVENLY!” + 칩 `5 WAYS = $42.90 EACH` (Charon) |
| 07 | 13.84~16.09 | 2.25 | receipt3 | ” | **YOU: “I ONLY HAD WATER” / CHRIS: “{SO WE SPLIT IT EVENLY}”** — 채팅: You “I only had water” / Chris “so we split it evenly” / “it's easier for everyone” / `CHRIS · STILL TYPING` |
| 08 | 16.09~18.13 | 2.04 | math1 | 03 The Math | **THE ITEMIZED RECEIPT / HIS: {$108} · YOURS: $6** — 항목별 영수증 카드: CHRIS 3× COCKTAILS $45 · 2× SIDES $24 · 1× STEAK $39 → $108 / YOU 1× WATER $6 / `RECEIPT TOTAL · $214.50` |
| 09 | 18.13~20.06 | 1.93 | math2 | ” | **THE EVEN SPLIT / YOUR SHARE: {42.90}** — `THE EVEN SPLIT` · **$42.90** · `FOR A $6 WATER` · `YOUR WATER WAS $6` (Charon) |
| 10 | 20.06~22.53 | 2.47 | math3 | ” | **HIS DEFENSE: / “THE SIDES WERE {FOR THE TABLE}”** — 채팅: You “my water was $6” / Chris “the sides were for the table” / “anyway. $42.90 each” / `CHRIS · PAYMENT REQUEST SENT` (Charon) |
| 11 | 22.53~24.99 | 2.46 | math4 | ” | **YOU: “YOU HAD 3 COCKTAILS” / CHRIS: “{WE WERE CELEBRATING}”** — 채팅: You “you had 3 cocktails” / Chris “we were celebrating!” / Maya “celebrating what” / `CHRIS · READ · 10:43 PM` |
| 12 | 24.99~27.39 | 2.40 | math5 | ” | **HIS SHARE vs HIS OFFER / HE OWES {$108} · HE OFFERS $42.90** — `THE FINAL MATH` · **HE OWES $108** · **HE OFFERS $42.90** · 칩 `A $65.10 GAP` |
| 13 | 27.39~29.83 | 2.44 | math6 | ” | **YOUR WATER · HIS COCKTAILS / {ONE SHARED BILL}** — `THE PATTERN` · **YOUR WATER.** · **HIS COCKTAILS.** · **ONE SHARED BILL.** |
| 14 | 29.83~31.84 | 2.01 | verdict1 | 04 The Verdict | **THAT'S THE / {“LET'S SPLIT IT EVENLY”} ROBBER** — `TALKHAEBU VERDICT` (Charon) |
| 15 | 31.84~34.17 | 2.33 | verdict2 | ” | **ZERO {SHARED BITES}** — sub: `“EVENLY” = YOU PAY FOR HIS COCKTAILS` (Charon) |
| 16 | 34.17~36.00 | 1.83 | verdict3 | ” | **100% [{SHARED BILL}]** — sub: `3 COCKTAILS · 2 SIDES · 1 WATER · 5 WAYS` (Charon) |
| 17 | 36.00~37.98 | 1.98 | verdict4 | ” | **SENT {FRI 10:41 PM} / YOUR SHARE [$6]** — `THE RECEIPT` 카드: `“LET'S SPLIT IT EVENLY”` · `SENT · FRI 10:41 PM` → `YOUR SHARE · $6` · sub `1 WATER · $36.90 TIP FOR HIS COCKTAILS` (Charon) |
| 18 | 37.98~40.36 | 2.38 | verdict5 | ” | **TALKHAEBU VERDICT / THE {“LET'S SPLIT IT EVENLY”} ROBBER** — `ROAST CERTIFIED` 도장 쾅 + `ZERO SHARED BITES · 100% SHARED BILL` (Charon) |
| 19 | 40.36~42.60 | 2.24 | end | End | TALKHAEBU · `talkhaebu-global.pages.dev` · Group chat roast report · `$9.90 once per report` · `TAG THAT ROBBER` · `all characters and chats are fictional` |

**코스 구성**: ① The Order(0~9.4초) → ② The Receipt(9.4~16.1초) → ③ The Math(16.1~29.8초) → ④ The Verdict(29.8~42.6초).
**핵심 비주얼**: 8:12 채팅 `YOU: ONE WATER`(2.4초) · 주문 대조 카드 `THE TABLE · 8:15 PM`(4.7초) · 영수증 `$214.50`(7.0초) · 채팅 `let's just split it evenly! 5 ways = $42.90 each`(9.4초) · 큰 인용 `“LET'S SPLIT IT EVENLY!”`(11.4초) · `I only had water` / `so we split it evenly`(13.8초) · 항목별 영수증 `CHRIS $108 / YOU $6`(16.1초) · `$42.90 FOR A $6 WATER`(18.1초) · `the sides were for the table`(20.1초) · `you had 3 cocktails` / `we were celebrating!`(22.5초) · `HE OWES $108 / HE OFFERS $42.90 · A $65.10 GAP`(25.0초) · `YOUR WATER. HIS COCKTAILS. ONE SHARED BILL.`(27.4초) · `THAT'S THE “LET'S SPLIT IT EVENLY” ROBBER`(29.8초) · `ZERO SHARED BITES`(31.8초) · `100% SHARED BILL`(34.2초) · `THE RECEIPT → YOUR SHARE $6`(36.0초) · `ROAST CERTIFIED` 도장(38.0초) · 엔드카드 `TAG THAT ROBBER`(40.4초).

## 9. 업로드 설정 권장

- 비율 9:16 / 30fps, 자동 자막 **OFF**(영상 자체 자막 사용), 워터마크 OFF.
- 첫 프레임(0.0초)이 “EVERY GROUP CHAT HAS ONE”이라 자동 썸네일 그대로 사용 가능. 대표 프레임 후보: 1.5초(타이틀) · 3.8초(채팅 `YOU: ONE WATER`) · 6.1초(주문 대조 카드) · 8.5초(`$214.50`) · 10.6초(`let's just split it evenly!`) · 12.9초(`“LET'S SPLIT IT EVENLY!”`) · 15.2초(`I only had water / so we split it evenly`) · 17.4초(항목별 영수증 `$108 / $6`) · 19.3초(`$42.90 FOR A $6 WATER`) · 21.6초(`the sides were for the table`) · 24.1초(`we were celebrating!`) · 26.5초(`HE OWES $108 · HE OFFERS $42.90`) · 28.9초(`ONE SHARED BILL.`) · 31.1초(판결 타이틀) · 33.3초(`ZERO SHARED BITES`) · 35.3초(`100% SHARED BILL`) · 37.2초(`THE RECEIPT · YOUR SHARE $6`) · 39.5초(`ROAST CERTIFIED` 도장) · 41.8초(엔드카드).
- 세이프존(상 250px·하 340px·우측 아이콘 열) 침범 없음 — 자막은 980px 폭 안, 하단 자막 중심 y≈1425.
- 게시 시간 권장: 릴스 19:00~21:00 / 쇼츠 목·금 20:30 / 틱톡 21:00~23:00.
- 고정댓글에 `talkhaebu-global.pages.dev` 노출. 경량본은 메신저·카톡 전달용(4.79MB).

## 10. 규칙 체크 (대표님 영구 표준 + v4~ 단일 결 기준)

| 규칙 | 결과 |
|---|---|
| 길이 35~45초 | **42.60초** ✓ |
| 컷 1.8~2.5초 · 0.5초대 폭탄 금지 | **19컷 / 1.83~2.47초** (엔드카드 2.24초), 0.5초대 빠른 컷 **0건** ✓ |
| 자막 1~2줄·폭탄 금지 | 화면당 1~2줄, 하단 단일 자막존, 겹침·잘림 0건 ✓ |
| 영문 TTS 1.18~1.24배속·생동감 | **1.240배속**, Puck/Charon 2인 ✓ |
| BGM·믹싱 -14~-15 LUFS | 120BPM 합성 BGM + 덕킹, **-14.96 LUFS** / TP -4.03dB / 0.55초↑ 무음 0건 ✓ |
| ‘무료’ 표기 금지 | **0건** (영상·카드·본 문서 전체, `free`/`무료` 검색 0건) ✓ |
| 가격 언급 | 서비스 가격 `$9.90 once per report` 1회만(엔드카드·카드 하단) ✓ — 영수증 목업의 금액($214.50·$42.90·$108·$6·$45·$24·$39·$65.10·$36.90)은 가상 시나리오의 영수증 수치 |
| 퍼센트·메시지량 통계 나열 | **0건** — 유일한 수치 표현은 판결 카피 `100% SHARED BILL`뿐, 통계 나열 없음 ✓ |
| 4단 단일 결 구조 | ① The Order(물 1잔 vs 칵테일 3잔·사이드 2개) → ② The Receipt(38초 뒤 “5 ways $42.90 each”) → ③ The Math(항목별 $108 vs $6 → “사이드는 같이”, “축하하는 거였어” → 갭 $65.10) → ④ The Verdict ✓ |
| 설명식 서비스 소개 | **0건** — 엔드카드 URL 한 줄뿐 ✓ |
| 가상 인물·가상 단톡방만 | `Dinner Squad` · `CHRIS` · `MAYA` · `You` 전부 가상, 대화 전부 합성, 하단 `all characters and chats are fictional` ✓ |
| 가상 재구성 표기 | 캡션 하단 `a virtual reconstruction of one report archetype` + 본 문서·카드에 명시 ✓ |
| 실명·아동/상담·경쟁사 비방 | 없음 ✓ |
| 프레임 검수 | 최종 MP4에서 프레임 21장 추출(`src_global_v8/qc/frames/`) + 접견 시트(`qc/frames_contact_sheet.png`) + `global-v8-splitit-card.png` 직접 `read_file` 확인 ✓ |
| 외부 업로드·광고 집행·결제 | **하지 않음** (파일 제작·허브 푸시까지만) ✓ |

## 11. 재생산 방법 (대본만 갈아끼우면 됨)

```
promo/talkhaebu/src_global_v8/script_v8.json   ← spoken(읽을 말)·cap(화면 자막)·hold 수정
  ↓
python3 make_tts.py            # 줄별 영문 TTS(speech CLI → tts/*.mp3, Puck/Charon) — timeout_s 240
python3 build_timeline.py      # 무음 제거 + 1.18~1.24배속 + timeline_v8.json 재계산 (목표 39.8초)
python3 build_audio.py         # 120BPM BGM + 컷별 효과음(Shot.cue) + VO → mix_v8.wav / mix_v8_norm.wav
ffmpeg -y -i mix_v8_norm.wav -af "volume=1.3dB,alimiter=limit=0.80:attack=5:release=80:level=disabled" -ar 48000 -ac 1 mix_v8_final.wav
python3 render.py video build/seg/seg0.mp4 0 320      # 4분할 렌더(합계 1,277프레임)
python3 render.py video build/seg/seg1.mp4 320 640
python3 render.py video build/seg/seg2.mp4 640 960
python3 render.py video build/seg/seg3.mp4 960 1278
ffmpeg -y -f concat -safe 0 -i build/seg/list.txt -c copy build/v8_video.mp4
ffmpeg -y -i build/v8_video.mp4 -i mix_v8_final.wav -c:v copy -c:a aac -b:a 192k \
       -ar 48000 -ac 2 -shortest -movflags +faststart ../tiktok-global-roast-v8-splitit.mp4
ffmpeg -y -i ../tiktok-global-roast-v8-splitit.mp4 -c:v libx264 -preset medium \
       -b:v 840k -maxrate 1150k -bufsize 2000k -pix_fmt yuv420p -profile:v high -level 4.2 \
       -r 30 -c:a aac -b:a 96k -ar 48000 -ac 2 -movflags +faststart \
       ../tiktok-global-roast-v8-splitit-mobile.mp4
python3 make_cards.py          # 대표 카드 1장 재조판 → ../global-v8-splitit-card.png
```

- 자막 표기: `{…}` = 노란 마커박스, `[…]` = 코랄 강조. Anton 자동 축소(최대 980px).
- 폰트: `src_global_v8/fonts/Anton-Regular.ttf`(디스플레이/자막) · `Inter.ttf`(가변, 채팅·UI). 둘 다 Google Fonts OFL.
- 목업: `render.py`의 `chat_drawer("Dinner Squad", "5 friends", items, at=[…], hl={…})` — `items`는 `("in"|"out"|"sys"|"typing", 이름, 텍스트)`, `hl`로 강조 인덱스·색 지정. 카드: `_order_card()`(주문 대조) · `_total_card()`(영수증 $214.50) · `_item_card()`(항목별 영수증) · 큰 한 줄 문구 `_big(text, size, color, maxw)` · 보조 문구 `_sub(text, size, color, maxw)` · 도장 `stamp_layer()`.
- 씬: `sc_hook1` `sc_open1` `sc_open2`(THE TABLE) `sc_open3`($214.50) `sc_receipt1` `sc_receipt2`(LET'S SPLIT IT EVENLY!) `sc_receipt3`(I ONLY HAD WATER) `sc_math1`(ITEMIZED) `sc_math2`($42.90 FOR A $6 WATER) `sc_math3`(SIDES WERE FOR THE TABLE) `sc_math4`(WE WERE CELEBRATING) `sc_math5`(HE OWES $108) `sc_math6`(ONE SHARED BILL) `sc_verdict1` `sc_verdict2`(ZERO SHARED BITES) `sc_verdict3`(100% SHARED BILL) `sc_verdict4`(THE RECEIPT) `sc_verdict5`(도장) `sc_end`(TAG THAT ROBBER)
- 전환: 각 `Shot.trans` = `rise`(기본) · `slide_l` · `slide_r`(코스 전환) · `zoom`(임팩트) · `fade`(엔드카드).
- 중간 파일(`tts/` `build/` `qc/` `mix_v8*.wav`)은 `.gitignore` 처리됨.
