# 톡해부 글로벌 v5 — The “3-Day Meme Ghost” (영문 쇼츠 + 대표 카드 1장)

글로벌 톡해부(`https://talkhaebu-global.pages.dev`, Group Chat Roast Report)용 **35~45초 단일 결 기준**을 적용한 영문 세로 쇼츠 v5와 대표 카드 1장.
글로벌 v4(‘Sounds Good’ Ghost)의 구조·톤·파이프라인(`src_global_v5/`)을 그대로 계승해, **한 가지 결(‘3-Day Meme Ghost’)만 4개 코스로 끝까지 파는 40.4초 단일 결 집중형**이다.

- 콘셉트: 1:1 DM에서 **“are you coming Saturday?”** 한 줄 보내면 2초 만에 읽고 → “Sam is typing…” 하다가 멈추고 → 사흘 내내 읽고 답 없음 → 넷째 날 드디어 온 답장은 **뜬금없는 고양이 밈 한 장** → “so… is that a yes?” 도 또 읽고 사라짐 → 톡까 판결: **Zero answers, 100% memes**
- 타겟: 글로벌 20~42세 (친구·약속·DM에서 겪는 ‘읽씹 후 밈 답장’ 공통 경험). 카톡이 아닌 중립적 **1:1 메신저 목업(`Sam`)**이라 미주·유럽·아시아 모두 같은 맥락으로 읽힘.
- 등장인물·대화: `Sam`·`You` — **전부 가상**. 밈 속 고양이 이미지도 이번 편에서 새로 생성한 가상 이미지(`src_global_v5/assets/meme_cat.png`). 영상·카드 하단에 `all characters and chats are fictional` 명시.

---

## 1. 영상 스펙

| 구분 | 파일 | 길이 | 용량 | 해상도/프레임 | 오디오 |
|---|---|---|---|---|---|
| 본편 | `promo/talkhaebu/talkhaebu-global-38s-v5-ghost-reply.mp4` | 40.40초 | 12.89MB (12,892,690B) | 1080×1920 / 30fps / H.264 High 4.2 | AAC LC 48kHz 스테레오 192k, **-14.6 LUFS**, TP -3.6dB |
| 경량 | `promo/talkhaebu/talkhaebu-global-38s-v5-ghost-reply-mobile.mp4` | 40.40초 | **4.56MB** (4,559,963B — 5MB 이하) | 동일 (1080×1920 유지) | AAC 96k, -14.7 LUFS |

- 프레임 수 1,212. 0.55초 이상 무음 **0건**(silencedetect -38dB 기준).
- 내레이션: 영문 TTS **1.240배속** (Puck = 본문 내레이션 / Charon = 톡까 판결 2인 체제), 120BPM 합성 붐뱁 BGM + VO 구간 사이드체인 덕킹(floor 0.30), 합성 효과음 **38큐**.
- 컷: **19컷 / 1.77~2.43초** (엔드카드 2.16초) — 0.5초대 빠른 컷 **0건**.
- 자막: 화면당 **1~2줄**, 하단 단일 자막존(y≈1425), Anton 대문자 + `{…}` 노란 마커 / `[…]` 코랄 강조.
- 전환: 0.24~0.30초 페이드·슬라이드·줌 (하드컷·플래시·셰이크 남발 없음). 판결 도장 컷(`verdict5`)에만 0.40초 셰이크.
- 좌상단 코스 칩: `COURSE 01 · THE READ` → `COURSE 02 · THE VANISHING` → `COURSE 03 · THE MEME` → `COURSE 04 · THE VERDICT`.

## 2. 대표 카드 1장

| 파일 | 내용 | 쓰는 곳 |
|---|---|---|
| `promo/talkhaebu/en-v5-ghost-reply-card.png` | “READS YOUR TEXT IN 2 SECONDS. REPLIES 3 DAYS LATER.” + **THE “3-DAY MEME” GHOST** + 4코스 한 줄 요약(01 The Read · 02 The Vanish · 03 The Meme · 04 The Verdict “ZERO answers · 100% memes”) + `talkhaebu-global.pages.dev` / `$9.90 once per report` | 스레드 첫 카드, 인스타 피드·캐러셀 1장, 릴스·쇼츠 커버, 광고 1:1 소재 |

- 1080×1080, Pillow 직접 조판(**Anton** 디스플레이 + **Inter** 본문, 둘 다 Google Fonts OFL).
- 하단 `all characters and chats are fictional` 명시.
- 스레드 순서: 카드 1장 → (본문) 영상 링크. 인스타 캐러셀: 카드 → 영상(릴스는 별도 게시).

## 3. 제목 3안 (택1)

| # | 제목 | 비고 |
|---|---|---|
| A | The friend who reads your text, ghosts for 3 days, then replies with a random meme | **추천** — 0~2.2초 훅과 그대로 이어지고 주제 한 문장 요약 |
| B | “Read at 9:02.” Then 3 days of silence — and a cat meme | 명대사·상황 인용형 후킹 |
| C | Zero answers, 100% memes: the 3-Day Meme Ghost — Talkhaebu verdict | ‘톡까 선언형’·판결 궁금증 자극 |

**추천: A** (첫 컷 “EVERY FRIEND GROUP HAS ONE — THE ‘3-DAY MEME’ GHOST”와 제목이 그대로 연결됨)

## 4. 첫 문장(캡션 첫 줄, 3초 훅)

> You text your friend “are you coming Saturday?” — Read at 9:02 PM. Then 3 days of silence… and he finally replies with a cat meme 🐈

## 5. 본문 캡션 (틱톡·릴스·쇼츠 공통)

```
Every friend group has one: THE “3-DAY MEME” GHOST 👻

① THE READ
   “hey! are you coming Saturday?” “need to know by tonight”
   Delivered. Read at 9:02 PM. He’s alive.

② THE VANISHING
   “Sam is typing…” — and then nothing.
   Wednesday: “hello?? saturday??” — Read. No reply.
   Thursday: “dude just a yes or no” — Read. Still nothing.
   3 days: seen everything, sent nothing.

③ THE MEME
   Saturday, 9:03 AM. Three days later… he’s typing.
   He finally replies: one random cat meme.
   No “yes.” No “no.” Just a meme.
   “so… is that a yes?” — Read. Gone again.

④ THE VERDICT
   Reads in 2 seconds. Replies in 3 days.
   Zero answers. 100% memes.
   Never a yes. Never a no. Replies in memes.

Tag that friend 👇
Full roast report → talkhaebu-global.pages.dev
$9.90 once per report

(all characters and chats are fictional)
```

## 6. 고정댓글 (댓글 유도)

> be honest — who’s the “3-Day Meme Ghost” in your contacts? 👇 ours reads in 2 seconds, disappears for 3 days, then sends a cat meme at 9:03 AM like nothing happened

보조 댓글(반응 붙으면 추가):
> the “Sam is typing…” that stops, then 3 days of silence, then a random meme with ZERO answer to the actual question 😭

## 7. 해시태그

**틱톡**
`#groupchat #roast #relatable #friends #readreceipts #ghosted #memes #fyp #foryou #talkhaebu`

**릴스(5~8개 권장)**
`#groupchat #roast #relatable #friends #ghosted #memes #fyp`

**쇼츠(3~5개)**
`#groupchat #roast #relatable #shorts`

## 8. 타임코드 (실측 · 19컷 · 40.40초)

| # | 시간 | 길이 | id | 코스 | 화면 자막 / VO |
|---|---|---|---|---|---|
| 01 | 0.00~2.18 | 2.18 | hook1 | 01 The Read | **EVERY FRIEND GROUP HAS ONE / THE {3-DAY MEME} GHOST** — “Every group has one: the three-day meme ghost.” |
| 02 | 2.23~4.07 | 1.84 | first1 | ” | **YOU TEXT YOUR FRIEND / “ARE YOU COMING {SATURDAY?}”** — 채팅: `TUESDAY · 9:02 PM` / You “hey! are you coming Saturday?” “need to know by tonight” |
| 03 | 4.12~6.55 | 2.43 | first2 | ” | **DELIVERED. {READ} AT 9:02. / SO HE’S DEFINITELY ALIVE.** — `DELIVERED` → `READ · 9:02 PM` |
| 04 | 6.60~8.45 | 1.85 | first3 | ” | **HE STARTS TYPING… / AND THEN… {NOTHING}** — `Sam is typing` 점점점 → `TYPING STOPPED` + `READ · 9:02 PM · NO REPLY` |
| 05 | 8.50~10.50 | 2.00 | vanish1 | 02 The Vanishing | **WEDNESDAY · YOU ASK AGAIN / READ. {NO REPLY.}** — You “hello?? saturday??” → `READ · 9:14 AM` → `NO REPLY` |
| 06 | 10.55~12.88 | 2.34 | vanish2 | ” | **THURSDAY · ONE YES OR NO / READ. {STILL NOTHING.}** — You “dude just a yes or no” → `READ · 8:40 PM` → `STILL NO REPLY` |
| 07 | 12.93~15.32 | 2.38 | vanish3 | ” | **THREE DAYS OF THAT / {SEEN EVERYTHING} · SENT NOTHING** — `STATUS UPDATE` + 거대한 **3 DAYS** + `SEEN: EVERYTHING` `SENT: NOTHING` |
| 08 | 15.37~17.34 | 1.98 | vanish4 | ” | **IS HE OKAY? IS HE MAD? / DID YOU DO {SOMETHING?}** — `DAY ONE, YOUR BRAIN:` 3연속 질문 |
| 09 | 17.39~19.43 | 2.04 | blow1 | 03 The Meme | **SATURDAY · 9:03 AM / 3 DAYS LATER… {TYPING…}** — 채팅: `3 DAYS LATER` + Sam 입력 중 |
| 10 | 19.48~21.61 | 2.13 | blow2 | ” | **HE FINALLY REPLIES / IT’S A {MEME}** — `NEW MESSAGE` + Sam의 밈 카드(고양이 + “reading ‘are you coming saturday?’ / anyway, here’s a cat.”) + `ONE MEME · ZERO ANSWERS` |
| 11 | 21.66~23.70 | 2.03 | blow3 | ” | **NO “YES.” NO “NO.” / JUST A {RANDOM MEME}** — `NO ANSWER ATTACHED` |
| 12 | 23.75~25.91 | 2.17 | blow4 | ” | **YOU: “SO… IS THAT A {YES?}” / HE’S {GONE AGAIN}** — 채팅: You “so… is that a yes?” → `READ · 9:04 AM` → `NO REPLY` |
| 13 | 25.96~28.31 | 2.35 | blow5 | ” | **3 DAYS OF SILENCE / {1 MEME} · 0 ANSWERS** — `THE FINAL TALLY` 3 DAYS · 1 MEME · 0 ANSWERS |
| 14 | 28.36~30.13 | 1.77 | verdict1 | 04 The Verdict | **THAT’S THE / {3-DAY MEME} GHOST** — `TALKHAEBU VERDICT` |
| 15 | 30.18~32.30 | 2.12 | verdict2 | ” | **READS IN {2 SECONDS} / REPLIES IN [3 DAYS]** — “Two-second read. Three-day reply.” |
| 16 | 32.35~34.19 | 1.84 | verdict3 | ” | **ZERO {ANSWERS}** — “NEVER A YES. NEVER A NO.” |
| 17 | 34.24~36.08 | 1.84 | verdict4 | ” | **100% [{MEMES}]** — “READS EVERYTHING · REPLIES IN MEMES” |
| 18 | 36.13~38.20 | 2.06 | verdict5 | ” | **TALKHAEBU VERDICT / THE {3-DAY MEME} GHOST** — 도장 쾅 + `3 DAYS LATE · ZERO ANSWERS · ONE MEME` |
| 19 | 38.25~40.41 | 2.16 | end | End | TALKHAEBU · `talkhaebu-global.pages.dev` · Group chat roast report · `$9.90 once per report` · `TAG THAT FRIEND` · `all characters and chats are fictional` |

**코스 구성**: ① The Read(0~8.5초) → ② The Vanishing(8.5~17.3초) → ③ The Meme(17.3~28.3초) → ④ The Verdict(28.3~40.4초).
**핵심 비주얼**: `READ · 9:02 PM`(4.1초) · `Sam is typing` → `TYPING STOPPED`(6.6초) · `READ · NO REPLY` 채팅(8.5초) · 거대한 **3 DAYS** `SEEN: EVERYTHING` `SENT: NOTHING`(12.9초) · `IS HE OKAY? IS HE MAD?`(15.4초) · `3 DAYS LATER… TYPING…`(17.4초) · **고양이 밈 카드** `NEW MESSAGE`(19.5초) · `NO “YES.” NO “NO.” JUST A RANDOM MEME`(21.7초) · `THE FINAL TALLY 3 DAYS · 1 MEME · 0 ANSWERS`(26.0초) · `READS IN 2 SECONDS · REPLIES IN 3 DAYS`(30.2초) · `ZERO ANSWERS.`(32.4초) · `100% MEMES`(34.2초) · TALKHAEBU VERDICT 도장(36.1초).

## 9. 업로드 설정 권장

- 비율 9:16 / 30fps, 자동 자막 **OFF**(영상 자체 자막 사용), 워터마크 OFF.
- 첫 프레임(0.0초)이 “EVERY FRIEND GROUP HAS ONE”이라 자동 썸네일 그대로 사용 가능. 대표 프레임 후보: 1.0초(타이틀) · 3.2초(첫 DM) · 5.5초(READ 9:02) · 7.8초(TYPING STOPPED) · 9.4초(hello?? saturday??) · 14.2초(3 DAYS) · 16.6초(IS HE OKAY?) · 18.4초(SATURDAY 9:03 TYPING) · 20.7초(고양이 밈 카드) · 22.6초(RANDOM MEME) · 24.6초(so is that a yes?) · 27.2초(FINAL TALLY) · 29.4초(THAT’S THE 3-DAY MEME GHOST) · 31.5초(READS IN 2 SECONDS) · 33.2초(ZERO ANSWERS) · 35.5초(100% MEMES) · 37.6초(도장) · 39.5초(엔드카드).
- 세이프존(상 250px·하 340px·우측 아이콘 열) 침범 없음 — 자막은 980px 폭 안, 하단 자막 중심 y≈1425.
- 게시 시간 권장: 릴스 19:00~21:00 / 쇼츠 목·금 20:30 / 틱톡 21:00~23:00.
- 고정댓글에 `talkhaebu-global.pages.dev` 노출. 경량본은 메신저·카톡 전달용(4.56MB).

## 10. 규칙 체크 (대표님 영구 표준 + v4~ 단일 결 기준)

| 규칙 | 결과 |
|---|---|
| 길이 35~45초 | **40.40초** ✓ |
| 컷 18~22컷 / 1.7~2.5초 | **19컷 / 1.77~2.43초** (엔드카드 2.16초), 0.5초대 빠른 컷 **0건** ✓ |
| 자막 1~2줄·폭탄 금지 | 화면당 1~2줄, 하단 단일 자막존, 겹침·잘림 0건 ✓ |
| 영문 TTS 1.18~1.24배속·생동감 | **1.240배속**, Puck/Charon 2인 ✓ |
| BGM·믹싱 -14~-15 LUFS | 120BPM 합성 BGM + 덕킹, **-14.6 LUFS** / TP -3.6dB / 0.55초↑ 무음 0건 ✓ |
| ‘무료’ 표기 금지 | **0건** (영상·카드·본 문서 전체) ✓ |
| 가격 언급 | `$9.90 once per report` 1회만(엔드카드·카드 하단) ✓ |
| 퍼센트·메시지량 통계 나열 | **0건** — 유일한 수치는 판결 카피 `100% MEMES`(v4 `100% VETO POWER` 계열 문구)뿐, 통계 나열 없음 ✓ |
| 설명식 서비스 소개 | **0건** — 엔드카드 URL 한 줄뿐 ✓ |
| 가상 인물·가상 대화만 | `Sam` · `You` 전부 가상, 대화·고양이 밈 이미지 전부 합성/생성, 하단 `all characters and chats are fictional` ✓ |
| 실명·아동/상담·경쟁사 비방 | 없음 ✓ |
| 프레임 검수 | 최종 MP4에서 프레임 19장 추출(`src_global_v5/qc/frames/`) + 접견 시트(`qc/frames_contact_sheet.png`) 직접 확인 + `en-v5-ghost-reply-card.png` 직접 확인 ✓ |
| 외부 업로드·광고 집행·결제 | **하지 않음** (파일 제작·허브 푸시까지만) ✓ |

## 11. 재생산 방법 (대본만 갈아끼우면 됨)

```
promo/talkhaebu/src_global_v5/script_v5.json   ← spoken(읽을 말)·cap(화면 자막)·hold 수정
  ↓
python3 make_tts.py            # 줄별 영문 TTS(speech CLI → tts/*.mp3, Puck/Charon) — timeout_s 180
python3 build_timeline.py      # 무음 제거 + 1.18~1.24배속 + timeline_v5.json 재계산 (목표 39.6초)
python3 build_audio.py         # 120BPM BGM + 컷별 효과음(Shot.cue) + VO → mix_v5.wav / mix_v5_norm.wav
ffmpeg -y -i mix_v5_norm.wav -af "volume=1.3dB,alimiter=limit=0.84:attack=5:release=80:level=disabled" -ar 48000 -ac 1 mix_v5_final.wav
python3 render.py video build/seg/seg0.mp4 0 303      # 4분할 렌더(합계 1,212프레임)
python3 render.py video build/seg/seg1.mp4 303 606
python3 render.py video build/seg/seg2.mp4 606 909
python3 render.py video build/seg/seg3.mp4 909 1212
ffmpeg -y -f concat -safe 0 -i build/seg/list.txt -c copy build/v5_video.mp4
ffmpeg -y -i build/v5_video.mp4 -i mix_v5_final.wav -c:v copy -c:a aac -b:a 192k \
       -ar 48000 -ac 2 -shortest -movflags +faststart ../talkhaebu-global-38s-v5-ghost-reply.mp4
ffmpeg -y -i ../talkhaebu-global-38s-v5-ghost-reply.mp4 -c:v libx264 -preset medium \
       -b:v 840k -maxrate 1150k -bufsize 2000k -pix_fmt yuv420p -profile:v high -level 4.2 \
       -r 30 -c:a aac -b:a 96k -ar 48000 -ac 2 -movflags +faststart \
       ../talkhaebu-global-38s-v5-ghost-reply-mobile.mp4
python3 make_cards.py          # 대표 카드 1장 재조판 → ../en-v5-ghost-reply-card.png
```

- 자막 표기: `{…}` = 노란 마커박스, `[…]` = 코랄 강조. Anton 자동 축소(최대 980px).
- 폰트: `src_global_v5/fonts/Anton-Regular.ttf`(디스플레이/자막) · `Inter.ttf`(가변, 채팅·UI). 둘 다 Google Fonts OFL.
- 밈 이미지: `src_global_v5/assets/meme_cat.png` (이번 편 신규 생성 — `images` CLI). 교체하려면 같은 경로에 덮어쓰면 `sc_blow2`가 정사각 크롭해 사용.
- 목업: `render.py`의 `chat_drawer("Sam", "online", items, at=[…], hl={…})` — `items`는 `("in"|"out"|"sys"|"typing", 이름, 텍스트)`.
- 씬: `sc_hook1` `sc_first1` `sc_first2` `sc_first3` `sc_vanish1` `sc_vanish2` `sc_vanish3` `sc_vanish4` `sc_blow1` `sc_blow2`(밈 카드) `sc_blow3` `sc_blow4` `sc_blow5`(tally) `sc_verdict1` `sc_verdict2` `sc_verdict3` `sc_verdict4` `sc_verdict5` `sc_end`
- 전환: 각 `Shot.trans` = `rise`(기본) · `slide_l` · `slide_r`(코스 전환) · `zoom`(임팩트) · `fade`(엔드카드).
- 중간 파일(`tts/` `build/` `qc/` `mix_v5*.wav`)은 `.gitignore` 처리됨.
