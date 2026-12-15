# 톡해부 글로벌 확장 팩 — 런칭 디렉토리·레딧·틱톡 (2026-12-15)

작성: 세컨드 폰 피클 · 확인 시각 2026-12-15 10:05~10:45 KST
원칙: **외부 등록·로그인·결제·업로드는 하지 않았다.** 이 문서는 붙여넣기용 자산과 판정 근거만 담는다.

---

## 0. 한눈에 보는 결론

| 항목 | 결과 |
|---|---|
| Product Hunt | **무료 런칭 가능** (개인 계정+이메일 인증 필수, 법인/브랜드 계정 불가). 단 우리 서비스는 '사람이 써 주는 리포트'라 피처드(홈 리더보드)는 어려울 수 있음 |
| BetaList | **유료** (초안 확인 후 결제, 결제 전엔 게시 안 됨). 게다가 **무료 서브도메인(pages.dev) URL은 규정상 거절** → 커스텀 도메인 없으면 제출 불가 |
| Indie Hackers | **무료** (계정 필요, `indiehackers.com/products/new`). 사이트 링크는 nofollow |
| There's An AI For That | **유료 $49**(기본) / $437(최대 노출). 무료는 매월 X 스레드 추첨 1개뿐 |
| Toolify | **유료 $99** (48시간 내 등록, dofollow 6개) |
| Futurepedia | **제출 창구 없음** — `/submit-tool` 등 전부 404 (2026-12-14 확인). 무료 제출은 이미 종료 |
| FutureTools | **무료** (Matt 수동 검수, 통과율 낮음) |
| Twelve Tools | **무료 $0** (단, 우리 사이트에 twelve.tools 백링크 필수 / 72시간 검수, dofollow) |
| Uneed | **무료 가능** (계정 필요, 로봇이 페이지를 먼저 읽음) |
| r/InternetIsBeautiful | **게시 불가** — 유료·이메일 요구·AI 산출물 금지 조항에 전부 저촉 |
| r/SideProject | **게시 가능** — 공개 규칙 없음(직접 확인), 자기 프로젝트 공유가 목적. 제목 형식 `[이름] - 설명` |
| r/texts | **게시 불가** — 이미지 직접 링크만 허용, 링크·홍보는 스팸 |
| 틱톡 바이오 링크 | **팔로워 1,000명 이상 또는 비즈니스 인증 계정**만 클릭 링크 가능 → CTA 'LINK IN BIO'의 전제 조건 |

무료로 실제 노출을 만들 수 있는 순서: **Product Hunt → r/SideProject → Indie Hackers → Uneed → FutureTools → Twelve Tools**. 돈을 쓰지 않고 갈 수 있는 경로만으로도 6곳이다.

---

## 1. `talkhaebu-global.pages.dev` 직접 확인 결과 (2026-12-15 10:07 KST, `web_fetch` 읽기 전용)

**지원 형식 (페이지 'How to send your chat' 원문 기준)**

| 앱 | 내보내기 방법 | 받는 파일 |
|---|---|---|
| WhatsApp | iPhone: 채팅 → 상단 그룹명 → Export Chat → Without Media / Android: ⋮ → More → Export chat → Without media | `.txt` / `.zip` |
| LINE | 채팅 → ≡ → Settings → Export chat history (데스크톱: ⋮ → Save chat) | `.txt` |
| iMessage | 내장 내보내기 없음 → Mac에서 오픈소스 `imessage-exporter`로 `.txt` 추출 | `.txt` |

- 그룹 채팅·1:1 채팅 모두 가능. **사진·영상 불필요(텍스트만).** 앱 설치·계정 없음.
- 오래된 WhatsApp 대화는 최근 메시지로 잘릴 수 있다고 페이지에 명시.
- 전달 경로: 내보낸 파일을 **blueloveve@gmail.com** 으로 메일 발송 → 24시간 내 미리보기 → 만족 시 결제.
- 가격 표기: **"Free preview first. $9.90 only if it makes you laugh."** 계열 문구 + `$9.90 once per report`, 구독 없음. (전체 결제 후 6~12시간, 보통 24시간 내)
- 개인정보 문구: 원본 파일 **24시간 내 영구 삭제**, 연락처·주소·아동 이름 마스킹, **아동·환자·상담기록은 접수 거부**, 괴롭힘·스토킹·법적 증거 목적 거부, 본인이 참여한 대화만.
- 리포트 구성: The cast / The numbers / The laws of your chat / Awards night / Old receipts / The ending — 6개 챕터.
- 공유: 링크 공유형(링크를 받은 사람은 누구나 열람 가능).

**홍보 카피에 쓸 수 있는 사실 / 쓰면 안 되는 것**

- 쓸 수 있음: "$9.90 once", "preview first, pay only if you laugh", "WhatsApp · LINE · iMessage .txt", "24시간 내 원본 삭제", "6 chapters", "no app, no account".
- 쓰면 안 됨(톡해부 기존 규칙): **'무료' 수치 표기**. 그래서 모든 영문 카피에서 "free"라는 단어를 쓰지 않고 사이트의 실제 문장인 *"$9.90 — only if it makes you laugh"* 로 대체했다.
- 실명·아동·환자·상담 사례·실제 단톡방 원본 금지. 영상·카드의 이름은 전부 가상(Chris·Emma·Dan·Jess)이며 화면에도 "Sample report · names and numbers are examples" 를 넣었다.

---

## 2. 글로벌 디렉토리 등록 실사 (무료 여부·제출 URL·조건)

### 2-1. 무료로 등록 가능 (지금 바로 제출 가능한 후보)

| # | 서비스 | 무료 여부 | 제출 URL | 조건·검수 | 링크 | 근거 |
|---|---|---|---|---|---|---|
| 1 | **Product Hunt** | **무료** ("Launching costs nothing") | https://www.producthunt.com/posts/new (로그인 후) | 개인 계정 + **이메일 인증**, 브랜드/법인 계정 제출 불가. 태평양시간 00:01 게시. 피처드는 편집 결정 | dofollow(프로필 링크) | help.producthunt.com "1. How Product Hunt works" (2026-11-02) |
| 2 | **Indie Hackers** | **무료** | https://www.indiehackers.com/products/new | 무료 계정 필요(구글/이메일). 스트라이프 연동은 선택 | **nofollow** | IH 제품 디렉토리 81,319개 확인, 제3자 실사(2026-10~11) |
| 3 | **Uneed** | 무료 가능 | https://www.uneed.best/submit-a-tool | 계정 필요(페이지 먼저 읽고 가입 유도). 유료 스킵 더 라인 옵션 존재 | 확인 필요 | uneed.best/submit-a-tool (2026-12-15) |
| 4 | **FutureTools** | **무료** | https://futuretools.io/submit-a-tool | 이름·툴명·URL 입력, Matt 수동 검수. 통과율 낮다는 보도(>75% 반려) | — | futuretools.io (2026-12-15) |
| 5 | **Twelve Tools** | **무료 $0 forever** | https://twelve.tools/submit-your-tool | **우리 사이트 홈/푸터에 twelve.tools 백링크 필수**, 72시간 검수, dofollow 1개. 백링크 싫으면 Pro $36 | dofollow | twelve.tools/pricing (2026-12-15) |

### 2-2. 유료 (예산 승인 필요 — 지금 하지 않음)

| 서비스 | 가격 | 내용 | 비고 |
|---|---|---|---|
| There's An AI For That | **$49 1회** (기본, 영구 등록) / **$437** (뉴스레터+보장 클릭) | 수동 검수 1~2일, 편집 거절 시 전액 환불 | 무료 경로는 **매월 X 스레드에서 1개 추첨**뿐 |
| Toolify | **$99 1회** | 48시간 내 등록, dofollow 6개, 영구 | 무료 티어 없음(페이지상 단일 가격) |
| BetaList | 초안 확인 후 결제(금액은 claim 단계에서 표시) | 7만 구독 뉴스레터, 하루 약 20개 소개 | **무료 서브도메인 URL 거절**, 12개월 내 중복 URL 거절 |

### 2-3. 현재 불가

| 서비스 | 상태 | 확인 |
|---|---|---|
| **Futurepedia** | `/submit-tool`, `/submit`, `/pricing`, `/advertise` **전부 404**. 무료 제출 종료(마지막 유료 $247/$497도 종료) | 2026-12-15 직접 `web_fetch` 404 + 복수 실사(2026-11~12) 일치 |

### 2-4. 실행 전에 필요한 결정 (대표님 몫)

1. **커스텀 도메인** — BetaList는 `*.pages.dev`를 받지 않는다. PH·TAAFT·Uneed는 무관하지만, 브랜드 신뢰도·메일 도메인 측면에서 `talkhaebu.com` 류가 있으면 전 채널이 매끄러워진다. (도메인 구매 = 결제 → 승인 필요)
2. **TikTok 계정 등급** — 클릭 가능한 바이오 링크는 **팔로워 1,000명 이상 또는 비즈니스 인증 계정**만. 아직 아니라면 ①비즈니스 인증(무료, 사업자 서류 필요) ②바이오에 주소를 **글자로** 기재 ③영상 내 URL 노출(이미 들어가 있음) 중 선택.
3. **결제할 디렉토리** — TAAFT $49는 "영구 등록+검색 유입"이라 첫 유료 후보로 가장 합리적. Toolify $99는 dofollow 6개가 목적이면 후순위.

---

## 3. 복붙용 영문 자산 (디렉토리 공통)

> 모든 문구는 'free' 미사용, $9.90 실제 표기, 가상 이름만 사용 원칙을 지켰다.

**제품명**: `TalkHaebu`

**한 줄 태그라인 (≤60자)**
1. `Your group chat, turned into a roast report` (43)
2. `Spotify Wrapped, but for your group chat` (42)
3. `We read 3 years of chat and roast everyone` (44)

**짧은 설명 (PH·TAAFT 필드용, 260자 이내)**
> Send us your WhatsApp, LINE or iMessage chat export (.txt). We read the whole thing and turn it into a shareable roast report: who carries the chat, who ghosts, the laws your group has been obeying for years, and an awards night. You see the preview first — $9.90 only if it makes you laugh.

**긴 설명 (BetaList 700자·디렉토리 본문용)**
> TalkHaebu turns a plain chat export into a report your friends will actually read to the end. Export your group chat as a .txt file from WhatsApp or LINE (or iMessage with imessage-exporter), email it to us, and we read every message — three years of inside jokes, 2 a.m. spirals and one-word replies — then write a six-chapter report: the cast, the numbers, the unwritten laws of your group, awards night, old receipts, and an ending that lands. You read the preview first and pay $9.90 only if it makes you laugh. No app, no account, no subscription. Your original file is deleted within 24 hours and contact details are masked. We do not accept chats involving children, patients or counselling records.

**토픽/카테고리 후보**: `Fun`, `Social`, `AI`, `Entertainment`, `Gifts` (BetaList topics는 사이트 목록에서 slug 선택)

**첫 댓글 (PH 'maker comment'용)**
> Hey Product Hunt 👋 I built this because our group chat is 3 years old and nobody remembers who started the food-only era.
>
> How it works: export the chat as .txt (WhatsApp/LINE/iMessage), email it, and you get a six-chapter report — the cast, the numbers, the laws of your chat, awards night, old receipts, the ending. You read the preview first, then decide.
>
> What I'd love from you: is $9.90 the right price for a one-off report you share back into the chat? And which chapter would you screenshot first?

**PH 제출 체크리스트**
- [ ] 개인 계정(이름·사진·소개·웹사이트·SNS) 먼저 채우기 — 브랜드 계정은 제출 자체가 막힌다
- [ ] 이메일 인증 완료
- [ ] 태그라인 60자 이내, 설명은 "엄마에게 한 문장으로 설명" 수준으로 평이하게
- [ ] 갤러리: 1270×760 권장, 첫 장에 리포트 표지(Chapter 02 THE CAST 화면이 가장 반응 좋음)
- [ ] 런칭일 화·수·목(태평양시간) 중 선택, 하루 전 예고 포스트
- [ ] **업보트 구매·지인 동원 금지** (계정 정지 사유, PH가 직접 명시)
- [ ] 피처드되지 않아도 런칭 페이지는 남는다 — 실패로 보지 말 것

---

## 4. Reddit — 서브레딧별 규정 판정과 초안

### 4-1. r/InternetIsBeautiful — **게시 불가 (규정 저촉 3건)**

직접 확인: `reddit.com/mod/InternetIsBeautiful/rules` (2026-12-15). 원문 발췌:

- 규칙 5 *No Stores or Demos*: "We do not allow any sites that are online stores, sites that serve only to sell a specific product, or paid services. Free demos or freemium tiered services where the full version or key functionality requires payment are also not allowed."
- 규칙 6 *No sites that require personal information*: "Websites that require an email address, name, or any other personal information to fully experience the website are not allowed."
- 규칙 10 *AI-Generated Content*: "submissions are not allowed if their primary content is produced by AI, or if AI is used to drive functionality."
- 규칙 11: 90/10 자기홍보 규칙(최근 활동의 90%가 홍보가 아니어야 함)

→ 우리 서비스는 **유료($9.90) + 이메일 필수 + AI 산출** 세 가지를 동시에 만족한다. 어떤 문구로도 통과 불가. **게시하지 않는다.** (초안 작성 자체가 무의미)

### 4-2. r/texts — **게시 불가 (링크·홍보 형식 위반)**

직접 확인: `reddit.com/mod/texts/rules` (2026-12-15).

- 규칙 1: 허용 게시물은 **모바일 메신저 대화 스크린샷**뿐(2인 이상), 데스크톱 캡처 불가
- 규칙 2 *Not a direct link*: "Posts must be a direct link to an image or hosted on imgur.com, or reddit uploaded."
- 규칙 3 *Spam*: 스팸 금지

→ 사이트 링크를 붙이는 순간 규칙 2·3 위반. **게시하지 않는다.** (참고: 이 서브레딧은 '가짜 대화 스크린샷'이 본령이라 우리 리포트 캡처를 올리면 오히려 조작 의심을 산다)

### 4-3. r/SideProject — **게시 가능**

직접 확인: `reddit.com/mod/SideProject/rules` → **공개된 규칙 목록이 비어 있음**(2026-12-15). 서브 설명은 "sharing and receiving constructive feedback on side projects". 제3자 실사(2026-11)도 동일: "규칙 미게시, 자기 프로젝트 공유가 목적, 제목 형식 `[Project name] - [Short description]`".

운영상 지켜야 할 것(커뮤니티 관행):
- 제목은 `[TalkHaebu] - 한 줄 설명` 형식
- 광고문이 아니라 **만든 사람의 이야기 + 구체적 피드백 요청**
- 링크만 던지고 댓글에 답하지 않으면 삭제·무시됨
- 같은 프로젝트 반복 게시는 제한

### 4-4. 초안 3편 (영문, 그대로 복붙)

**초안 A — r/SideProject (런칭 스토리)** · 제목: `[TalkHaebu] - I turn a 3-year group chat into a roast report you can share`

```
Our group chat turned 3 last month and nobody could remember when it became "the food chat".
So I built something that reads the whole export and writes the report: who carries the conversation,
who only shows up for food photos, who has been "quiet but consistent" since 2021, plus the unwritten
laws the group has been obeying for years.

How it works: export the chat as .txt (WhatsApp or LINE, or iMessage via imessage-exporter), email it,
get a six-chapter report. You read the preview first — $9.90 once, only if it makes you laugh. No app,
no account, no subscription.

The part I got wrong the first time: I built charts. Charts are free everywhere. What people actually
screenshot and send back into the chat is the roast line and the award for "left on read".

Where I'm stuck: pricing. $9.90 feels right for a one-off you share with four friends, but I keep
wondering if it should be $19 with two reports, or if the whole thing should be a group buy.

Screenshots are from a sample report with made-up names. Happy to answer anything about the parsing
side (WhatsApp/LINE export formats are a mess).
```

**초안 B — r/SideProject (블런트 피드백 요청)** · 제목: `[TalkHaebu] - Is a group-chat roast report a product or a gimmick? 5 blunt opinions wanted`

```
Two weeks ago I shipped a service that turns a chat export into a written report. Six chapters: the
cast, the numbers, the laws of your chat, awards night, old receipts, and an ending that gets quiet.

It works, people laugh at the preview, and that is exactly why I'm nervous: laughing is not the same
as paying $9.90. I'd rather hear that now than after twenty launches.

What I want destroyed specifically:
1) The chapter order — would you read "old receipts" (a forgotten 2023 message) before or after the
   awards? Screenshots of both are attached.
2) Calling the person-level section "the cast" vs "the roast". Which one promises less?
3) Whether the price should be on the page at all, or only after the preview.

Not asking for upvotes. If a format is wrong I want to hear that instead.
```

**초안 C — r/alphaandbetausers (베타 테스터 모집)** · 제목: `[TalkHaebu] - Beta testers for a chat-export → roast report service (WhatsApp/LINE/iMessage .txt)`

> ⚠️ 이 서브레딧은 규칙 목록이 공개되어 있지 않다(2026-12-15 확인). 게시 직전에 서브 상단·모더레이터 공지로 홍보 허용 여부를 **한 번 더 확인**하고 올린다.

```
I need 10 people who will actually send me a real chat export and tell me where the report
disappoints them.

What it is: you export a group chat as .txt (WhatsApp or LINE; iMessage works through
imessage-exporter), email the file, and get a six-chapter report about the people in it —
the cast, the numbers, the laws of your chat, awards night, old receipts, an ending.

What I need from testers:
- one group chat with at least 500 messages (2 people is enough, a 3-year group is ideal)
- a blunt reply within 3 days on: is any chapter boring? is the roast too soft or too mean?

Privacy, concretely: the file is deleted within 24 hours, contact details are masked, and I do not
accept chats with children, patients or counselling records. Only send a chat you are part of.

Reply here or DM and I'll send the export instructions.
```

> 초안 C에서 "무료로 해 드립니다" 문구는 의도적으로 넣지 않았다. 톡해부 '무료 수치 미표기' 규칙과, 대표님 승인 없이 서비스 노동을 약속하지 않기 위해서다. 테스터에게 가격을 어떻게 안내할지는 대표님 결정이 필요하다.

### 4-5. 레딧 공통 주의
- 계정 숙성: 홍보 글만 있는 계정은 자동 필터에 걸린다. 게시 전 1~2주 다른 글에 댓글로 참여.
- 링크는 본문 끝 1회만. 제목에 URL 금지.
- 첫 30분 안에 모든 댓글에 답한다(피드에서 살아남는 조건).

---

## 5. 틱톡·릴스·쇼츠 가이드

### 5-1. 만든 영상 2편

| 파일 | 길이 | 사양 | 오디오 |
|---|---|---|---|
| `promo/talkhaebu/tiktok-global-groupchat-roast-15s.mp4` | **14.8초** | 1080×1920 · 30fps · H.264 High · AAC 48kHz 스테레오 · 1.44MB | **−14.5 LUFS**, 피크 −2.9dBFS, 무음 구간 0 |
| `promo/talkhaebu/tiktok-global-crush-temp-15s.mp4` | **14.9초** | 1080×1920 · 30fps · H.264 High · AAC 48kHz 스테레오 · 1.28MB | **−14.4 LUFS**, 피크 −0.8dBFS, 무음 구간 0 |

**1편 구성** — 0.0 후킹("We put our 3-YEAR GROUP CHAT into this AI" → "AND IT ROASTED EVERYONE") / 2.7 "THE NUMBERS 94,218 messages read + WhatsApp·LINE·iMessage .txt" / 6.6 "THE CAST"—Chris 41% + "he only talks about food??" / 10.3 CTA "Spotify Wrapped, but for your group chat" + URL + `$9.90 — only if it makes you laugh` + LINK IN BIO
**2편 구성** — 0.0 후킹("Finding out who SECRETLY LIKES WHO from chat speed & 2 a.m. texts") / 3.2 REPLY SPEED(3분 vs 47분, 선톡 68%) / 7.0 CHEMISTRY 84°C 게이지 + DANGEROUSLY WARM + "SEEN 1:47 A.M. · LEFT ON READ 6h 12m" / 11.9 CTA "Stop guessing. Read the data."
- 영문 VO(1편 남성 업비트, 2편 여성 워름), 업비트 신스 BGM 2종, 전환 효과음(휘슬·타격·딩)까지 믹싱 완료. **무음 시청에서도 자막만으로 완결**되게 설계.
- 모든 숫자·이름은 예시이며 화면에 "Sample report · names and numbers are examples" 표기.

### 5-2. 캡션 (복붙용)

**1편 틱톡**
```
we put our 3-year group chat into this and it roasted everyone 💀
export .txt → email → 6-chapter report. $9.90, only if it makes you laugh.
#groupchat #spotifywrapped #friendgroup #chatwrapped #roast
```
**1편 릴스**
```
Spotify Wrapped, but for your group chat. 94,218 messages, 4 people, one main character.
#groupchat #friends #spotifywrapped #reels #chatwrapped
```
**1편 쇼츠**
```
We put a 3-year group chat into an AI and it roasted every single person in it 😭 #shorts
```

**2편 틱톡**
```
finding out who secretly likes who from chat speed & 2am texts 📱🌡️
3 min vs 47 min. 84°C. it never lies.
#crushtok #texting #relationship #chatwrapped #situationship
```
**2편 릴스**
```
your reply time is a personality test and this report took it personally.
#texting #crush #dating #reels
```
**2편 쇼츠**
```
Finding out who secretly likes who from chat speed and 2 a.m. texts #shorts #texting
```

### 5-3. 해시태그 세트 (3~5개만, 섞어 쓰기)
- **군집 A(포맷 차용)**: `#spotifywrapped` `#wrapped` `#chatwrapped`
- **군집 B(관계·단톡)**: `#groupchat` `#friendgroup` `#grouptext` `#friendship`
- **군집 C(썸·연애)**: `#crushtok` `#situationship` `#texting` `#dating`
- **군집 D(제작자)**: `#buildinpublic` `#indiehacker` `#sideproject`
- 쓰지 말 것: `#fyp` `#foryou` `#viral` (도달 기여 없이 스팸 신호로 읽히는 경우가 많다)

### 5-4. 업로드 체크리스트
- [ ] 파일 그대로 업로드(재인코딩 금지) — 이미 1080×1920·30fps·AAC
- [ ] 커버(썸네일) 지정: 1편은 "THE CAST" 카드, 2편은 "84°C" 게이지 프레임
- [ ] 소리: 자체 생성 BGM이라 저작권 이슈 없음. 비즈니스 계정은 상업용 음악 라이브러리만 쓰이므로 오히려 유리
- [ ] 캡션 첫 줄에 후킹, 두 번째 줄에 $9.90 실제 표기
- [ ] **바이오 링크 조건 확인** — 팔로워 1,000명 미만이면 클릭 링크가 없다. 그 경우 ⓐ 비즈니스 인증(무료, 사업자 서류) ⓑ 바이오에 `talkhaebu-global.pages.dev`를 글자로 기재. 영상 안에 URL이 이미 크게 나오므로 "LINK IN BIO" 문구가 사실과 어긋나지 않게만 맞추면 된다
- [ ] 첫 댓글 고정: `"the report is $9.90 once. talkhaebu-global.pages.dev"` (틱톡은 캡션 링크가 클릭되지 않는다)
- [ ] 업로드 시간(한국 기준): 미국 동부 저녁 7~10시 ≈ **다음날 09~12시 KST**, 서부 겨냥이면 **13~16시 KST**. 같은 영상을 릴스·쇼츠에 재업로드할 때는 24시간 간격

---

## 6. 규칙 준수 자체 점검

| 규칙 | 결과 |
|---|---|
| '무료' 수치 표기 금지 | 문서·영상·캡션 전체에서 "free" 0건. 가격은 `$9.90`만 표기 (사이트 실제 문장 인용) |
| 실명·민감정보 금지 | 등장 인물 Chris·Emma·Dan·Jess 전부 가상. 화면에 '예시' 문구 표기 |
| 아동·환자·상담 사례 금지 | 소재는 친구·썸·단톡방뿐. 사이트 정책상 접수 거부 문구도 그대로 안내 |
| 경쟁사 비방 금지 | "Spotify Wrapped, but for your group chat"은 포맷 차용 표현이며 타사 서비스 평가 없음 |
| 외부 등록·결제·업로드 금지 | **전부 미실시.** 폼 작성·로그인·결제·게시 없음 |

---

## 7. 다음에 필요한 것 (대표님 결정·손길)

1. **틱톡 계정** — 로그인 정보 또는 "대표님이 직접 업로드". 계정이 없다면 새로 만들지 결정 필요.
2. **커스텀 도메인 구매 여부** (BetaList 제출 전제, 결제 발생).
3. **유료 디렉토리 예산** — TAAFT $49 1건만 할지 / Toolify $99까지 볼지 / 0원으로 무료 6곳만 갈지.
4. **Product Hunt 런칭일** — 개인 계정으로 제출. 계정 준비(이름·사진·소개)를 누가 할지.
5. **레딧 계정** — r/SideProject 게시용. 계정 숙성 기간 1~2주 필요.

## 8. 미확인·한계

- BetaList 결제 금액은 claim 단계에서만 표시되어 **금액 미확인**.
- TAAFT의 "매월 X 스레드 무료 추첨"은 약관 페이지 문구이며 **당첨 가능성·일정 미확인**.
- Uneed·FutureTools·Twelve Tools의 실제 승인률·소요일은 **미확인**(사이트 표기 없음).
- Indie Hackers 제품 등록 폼의 세부 필드는 로그인 뒤에 있어 **필드 미확인**.
- r/alphaandbetausers 규칙은 **공개 목록이 비어 있음**(게시 직전 재확인 필요).
- 레딧·틱톡·PH의 계정 상태(팔로워 수, 계정 나이)는 알 수 없어 **게시 가능성 미확인**.
- 영상 오디오는 LUFS·피크·무음 구간으로만 검증했고, **TTS 발음의 정확성은 청취로 확인하지 못했다**(대본과 자막 텍스트는 일치).
