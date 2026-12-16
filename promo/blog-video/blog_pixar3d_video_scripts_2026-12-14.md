# 맘카페·블로그용 픽사풍 3D 액티비티 영상 — 제작본 1편 + 추가 대본 3편 (2026-12-14 야간)

- 제작 기준: **2026-12-14 19:02 대표님 최종 승인 영구 표준**
  - 사진 이어붙인 슬라이드쇼 **금지**
  - 실사풍 느린 템포 **금지**
  - **경쾌하고 생동감 있는 픽사풍 3D 애니메이션**
  - 엄마(또는 치료사)가 말로만 유도하지 않고 **실제로 먼저 기구에 올라가거나 움직이며 직접 시범(모델링)** → **아이가 바로 이어서 신나게 따라 함** → **빠르고 활동적인 템포 + 장면 연결성**
- 이 문서는 ① 오늘 실제로 뽑은 완성본 1편의 스펙·검수 결과와 ② 같은 표준으로 바로 뽑을 수 있는 추가 대본 3편을 담습니다.
- 블로그·맘카페 게시는 대표님 최종 확인 후 진행합니다(이번 작업에서는 어떤 채널에도 업로드하지 않았습니다).

---

## 0. 완성본 1편 — `pixar-3d-sensory-climb-modeling.mp4`

| 항목 | 값 |
|---|---|
| 파일 | `promo/blog-video/pixar-3d-sensory-climb-modeling.mp4` |
| 길이 | 10.03초 |
| 해상도·프레임 | 1280×720 (16:9), 24fps, H.264 |
| 오디오 | AAC 48kHz, 스테레오, mean −21.4dB / max −0.8dB (BGM+대사 포함) |
| 용량 | 5.1MB (네이버 블로그·맘카페 첨부 무리 없음) |
| 첫 프레임 소스 | `promo/blog-video/source/first-frame-climb.png` (이미지 모델로 먼저 생성 → 영상 첫 프레임 고정) |

**장면 흐름(프레임 추출 실제 확인)**

| 시점 | 화면에서 실제로 일어나는 일 |
|---|---|
| 0.0s | 무지개 쿠션 계단 앞, 엄마(머스터드 니트)와 아이(민트 멜빵)가 손잡고 서 있음. 엄마가 이미 한 발을 계단에 올림 |
| 1.5s | 엄마가 먼저 **성큼 올라서며** 뒤돌아 아이를 부름. 아이가 손을 잡은 채 따라 올라옴 |
| 3.0s | 엄마가 팔을 벌려 "이리 와" 신호 → 아이가 웃으며 달려감 |
| 4.5s | 아이가 **먼저 올라간 엄마를 따라** 큰 쿠션 위로 올라감 |
| 6.0s | 아이가 쿠션 위에서 **팔 벌려 점프**, 엄마는 박수 |
| 7.5s | **하이파이브** — 손바닥이 실제로 맞닿는 프레임 확인 |
| 9.0~10.0s | 엄마가 아이를 받아안고 둘 다 활짝 웃음(마지막 프레임 눈 감고 웃는 표정 정상) |

→ 표준이 요구한 **"말로만 유도" 금지 → 실제 시범 → 아이가 바로 따라옴 → 경쾌한 마무리"** 4단계가 화면에 그대로 남았습니다. 슬라이드쇼 아님(연속 동작), 느린 실사풍 아님.

**검수 결과**
- 한글·영문 자막·워터마크 **없음**(영상 안에 글자 없이 뽑았습니다 — 블로그 본문 자막/설명과 겹치지 않게).
- 실명·실제 아동 얼굴 **없음**(AI 생성 캐릭터). 특정 센터·병원 로고 없음.
- 캐릭터 연속성: 엄마 머스터드 니트·청바지 / 아이 민트 멜빵·포니테일이 10초 내내 유지됨. **배경 소품은 중반에 일부 바뀜**(벽 장식·볼풀 위치) — 같은 방이라는 인상은 유지되지만 완전히 동일한 세트는 아님. 짧은 릴스/블로그 삽입용으로는 문제 없음.
- 음성: 한국어 대사가 들어가도록 요청했고 오디오 트랙은 정상(-0.8dB 피크). **다만 대사가 실제로 또렷하게 들리는지는 귀로 확인하지 못했습니다.** 게시 전 1회 재생 확인 필요. 대사가 어색하면 아래 §4의 "무대사+자막" 버전으로 다시 뽑는 편이 안전합니다.

**사용한 생성 프롬프트(재현용, 그대로 복붙)**

```
videos 'A Pixar-style 3D animated scene comes alive in one continuous, lively shot. The warm smiling mother pushes up the rainbow foam stairs first, arms swinging, turns her head back toward the little girl with a big encouraging smile and says in Korean, "자, 엄마처럼 올라가 보자!" Then the 4-year-old girl bursts out laughing, lets go of the hand, and hops up the cushion steps right behind her, ponytail bouncing, as the camera glides forward to follow them. At the top they slap a joyful high five and bounce on their toes, giggling. Bright cheerful colors, fast playful tempo, big expressive cartoon eyes, warm late-afternoon sunlight, soft depth of field, subtle handheld follow camera, upbeat light playful music, no text, no captions.' --image promo/blog-video/source/first-frame-climb.png --duration 10 --aspect-ratio 16:9 --out promo/blog-video/pixar-3d-sensory-climb-modeling.mp4
```

> 9:16 릴스용이 필요하면 같은 첫 프레임을 `--aspect-ratio 9:16`으로 다시 뽑습니다(비용이 다시 발생하므로 대표님 지시 시에만).

**첫 프레임 이미지 프롬프트(재현용)**

```
images 'Pixar-style 3D animated film still, cheerful kids sensory-integration playroom, warm afternoon sunlight, a warm smiling Korean mother in her late 30s wearing a soft mustard knit sweater and jeans, caught mid-step climbing up onto a wide rainbow-striped soft foam stair and a low balance-beam course of colorful cushions, her body leaning forward energetically, one hand reaching back toward a happy 4-year-old girl with a ponytail in mint overalls who is laughing and already stepping up right behind her, soft play mats, a foam tunnel and a small trampoline visible in the warm background, playful vivid colors, big expressive cartoon eyes, cinematic 3D render with soft global illumination, shallow depth of field, wide shot, 16:9, no text, no watermark' --out promo/blog-video/source/first-frame-climb.png
```

---

## 1. 공통 제작 규칙 (3편 모두 동일)

| 항목 | 규칙 |
|---|---|
| 스타일 | 픽사풍 3D 애니메이션. 실사풍·느린 템포·사진 슬라이드쇼 금지 |
| 길이 | **10초**(루프 재생 시 끊김 없이 이어지도록 마지막 컷은 첫 컷과 같은 방향의 웃는 얼굴) |
| 비율 | 블로그 삽입 = 16:9(1280×720). 릴스 겸용 = 9:16 |
| 인물 | 엄마(30대 후반, 머스터드 니트·청바지) / 아이(4세, 민트 멜빵·포니테일) — **3편 내내 동일 인물 설정** |
| 순서 | ① 엄마가 먼저 기구에 오르거나 움직여 시범 ② 아이가 바로 따라 함 ③ 손 맞닿기·점프 같은 성공 신호 ④ 웃으며 마무리 |
| 화면 글자 | **넣지 않음**. 자막·설명은 블로그 본문/릴스 자막으로 얹습니다(영상 안 글자는 깨질 위험만 큼) |
| 금지 | 실명, 실제 아동 얼굴, 센터·병원 로고, 치료 장면으로 읽히는 연출, '무료' 수치 |
| 표현 주의 | 병원·치료 현장이 아니라 **"집이나 놀이실에서 엄마와 해보는 놀이"**로 씁니다. 진단·치료 효능 표현 금지 |

> **모든 숫자·대사는 예시**입니다. 실제 센터 사례·아동 사례를 쓰지 않습니다.

---

## 2. 추가 대본 3편

### 2-1. 터널 통과 — "엄마가 먼저 기어가면, 아이는 웃으면서 따라옵니다"

- 용도: 블로그 2절("집에서 해볼 수 있는 놀이") 삽입 1순위 / 맘카페 본문 첨부
- 주제: 무서워 보이는 활동도 **엄마가 먼저 통과하는 걸 보면** 아이가 시도한다
- 길이: 10초

| 초 | 화면 | 대사(엄마) | 화면 자막(블로그/릴스) |
|---|---|---|---|
| 0-2 | 무지개 폼터널 입구. 엄마가 몸을 낮추고 터널을 들여다봄. 아이는 한 발짝 뒤에서 망설임 | "엄마가 먼저 가볼게!" | 무서운 게 아니라, 처음이라서 |
| 2-5 | **엄마가 먼저 기어서 터널 속으로 사라짐** → 반대편에서 얼굴이 빼꼼, 손을 흔듦 | "이쪽으로 나와! 엄마 여기 있어!" | 엄마가 먼저 통과하면 |
| 5-8 | 아이가 웃으면서 무릎으로 **쫓아 들어옴**, 터널 안에서 어깨가 흔들리는 속도감 | "잘 왔어! 조금만 더!" | 아이는 그대로 따라옵니다 |
| 8-10 | 반대편에서 나온 아이를 엄마가 받아 하이파이브, 둘 다 웃음 | "한 번 더 갈까?" | 한 번 더, 스스로 |

**영상 생성 프롬프트(복붙용)**
```
videos 'Pixar-style 3D animation, one continuous energetic shot. A bright kids playroom with a colorful rainbow foam crawl tunnel on soft puzzle mats. A warm smiling mother in a mustard knit sweater kneels, then dives in first and crawls quickly through the tunnel on hands and knees; her face pops out at the far end, laughing, waving her hand toward the camera. A 4-year-old girl with a ponytail in mint overalls waits one beat, then bursts out giggling and crawls after her at speed, shoulders rocking, ponytail bouncing, and pops out the other side into a high five. Fast playful tempo, quick camera dolly alongside the tunnel, vivid colors, big expressive cartoon eyes, warm morning sunlight, no text, no captions, upbeat bouncy light music.' --duration 10 --aspect-ratio 16:9 --out promo/blog-video/pixar-3d-tunnel-modeling.mp4
```

- 캡션(블로그 본문에 붙일 한 줄): `아이가 터널을 무서워할 때는 설명보다 엄마가 먼저 기어 들어가는 게 빠릅니다.`
- 해시태그(맘카페/릴스): `#감각통합놀이 #집에서하는놀이 #터널놀이 #아이자존감 #엄마표놀이 #부산감각통합`

### 2-2. 징검다리 균형 잡기 — "팔은 비행기처럼"

- 용도: 블로그 3절(균형·고유수용감각 설명) 삽입 / 맘카페 댓글 유도용
- 주제: 균형은 **팔을 벌려 몸을 크게 쓰는 법**을 보여주면 금방 따라 한다
- 길이: 10초

| 초 | 화면 | 대사(엄마) | 화면 자막 |
|---|---|---|---|
| 0-2 | 바닥에 색깔 쿠션 4개가 징검다리처럼 놓임. 엄마가 첫 쿠션 앞에 서서 팔을 쫙 폄 | "팔은 비행기처럼!" | 균형은 '버티기'가 아니라 |
| 2-5 | **엄마가 팔 벌린 채 쿠션을 하나씩 건너며** 살짝 흔들리다 중심을 잡음 | "흔들려도 괜찮아, 다시 잡으면 돼!" | 몸을 크게 쓰는 법을 배우는 것 |
| 5-8 | 아이가 같은 자세로 **따라 건너기 시작**, 두 번째 쿠션에서 휘청 → 팔을 더 벌려 회복 | "됐다! 팔 더 크게!" | 아이는 보는 대로 따라 합니다 |
| 8-10 | 마지막 쿠션에서 둘이 마주 보고 손뼉 맞추며 환호 | "성공!" | 한 번 보여주면, 한 번 더 하고 싶어 합니다 |

**영상 생성 프롬프트(복붙용)**
```
videos 'Pixar-style 3D animation, one continuous shot with a lively follow camera. A bright kids playroom, four chunky colorful foam cushions arranged like stepping stones on soft mats. A warm smiling mother in a mustard knit sweater stretches both arms out like airplane wings and crosses the cushions one by one, wobbling slightly and recovering her balance, laughing. A 4-year-old girl with a ponytail in mint overalls copies the pose at once, arms wide, steps onto the first cushion and wobbles, throws her arms wider and recovers, then jumps to the last cushion where they clap palms together in celebration. Quick playful tempo, vivid colors, big expressive cartoon eyes, warm afternoon light, no text, no captions, light playful music.' --duration 10 --aspect-ratio 16:9 --out promo/blog-video/pixar-3d-balance-modeling.mp4
```

- 캡션: `"똑바로 서!"보다 "팔은 비행기처럼!"이 열 배 빠릅니다. 아이는 말이 아니라 몸을 보고 배웁니다.`
- 해시태그: `#균형감각 #고유수용감각 #징검다리놀이 #집콕놀이 #엄마표놀이 #감각통합`

### 2-3. 트램폴린 리듬 점프 — "하나, 둘, 셋"

- 용도: 블로그 4절(리듬·전정감각·주의집중) 삽입 / 릴스 재활용 1순위(움직임이 가장 큼)
- 주제: 리듬을 **소리로 먼저 들려주고 몸으로 보여주면** 아이가 같은 박자로 따라 온다
- 길이: 10초

| 초 | 화면 | 대사(엄마) | 화면 자막 |
|---|---|---|---|
| 0-2 | 작은 미니 트램폴린. 엄마가 먼저 올라가 두 손을 무릎에 얹고 아이와 눈 맞춤 | "하나, 둘, 셋!" | 박자는 귀로 먼저 |
| 2-5 | **엄마가 같은 높이로 세 번 점프**, 세 번째에 손뼉 | "점프! 점프! 짝!" | 몸으로 보여주면 |
| 5-8 | 아이가 손을 잡고 **같은 박자로 따라 점프**, 머리카락이 위로 떴다 내려옴 | "잘한다! 이번엔 크게!" | 아이 몸이 먼저 기억합니다 |
| 8-10 | 둘이 동시에 점프해 손뼉 마주치고 웃으며 착지(다음 컷으로 이어지는 여운) | "한 번 더!" | 하루 3분이면 충분합니다 |

**영상 생성 프롬프트(복붙용)**
```
videos 'Pixar-style 3D animation, one continuous lively shot. A bright kids playroom with a small round mini trampoline on soft mats. A warm smiling mother in a mustard knit sweater stands on the trampoline first, counts with a big grin, then jumps three bouncy times in rhythm and claps on the third beat. A 4-year-old girl with a ponytail in mint overalls hops on beside her and jumps in the same rhythm, hair lifting and falling, both laughing; on the last beat they jump together and slap palms in mid-air, then land facing each other giggling. Fast bouncy tempo, springy camera bounce following the jumps, vivid colors, big expressive cartoon eyes, warm late-afternoon light, no text, no captions, cheerful rhythmic music.' --duration 10 --aspect-ratio 16:9 --out promo/blog-video/pixar-3d-trampoline-rhythm.mp4
```

- 캡션: `점프를 가르치는 게 아니라, 박자를 몸에 먼저 넣어주는 겁니다. "하나, 둘, 셋"만 있으면 됩니다.`
- 해시태그: `#트램폴린 #리듬놀이 #전정감각 #집에서하는감각놀이 #엄마표놀이 #아이집중력`

---

## 3. 블로그·맘카페에 붙이는 방법

1. **블로그(통합 `sunbeamforyou`)**: 각 원고의 놀이 설명 문단 **바로 아래**에 영상 1편 삽입. 영상 위에 한 줄 설명, 아래에 "영상 속 놀이는 집에서 그대로 해볼 수 있는 예시입니다" 문장 1줄(오해 방지).
2. **맘카페**: 본문 첫 단락 뒤에 1편만 첨부(여러 편 붙이면 로딩이 느려져 이탈). 나머지는 댓글로 "2편은 블로그에" 유도.
3. **릴스/쇼츠 재활용**: 세로본이 필요하면 9:16으로 재생성. 자막은 영상 안에 넣지 않고 플랫폼 자막으로 얹습니다.
4. **발행 순서 추천**: ① 완성본(계단 오르기) → ② 터널 → ③ 징검다리 → ④ 트램폴린. 움직임 크기가 커지는 순서라 반응이 누적됩니다.

---

## 4. 재생성·수정 가이드 (다음 회차용)

- **대사가 어색할 때**: 프롬프트에서 `says in Korean, "..."`를 빼고 `no dialogue`로 바꿉니다. 자막으로만 처리하면 실패 확률이 크게 떨어집니다.
- **얼굴이 무너질 때**: 인물 묘사를 줄이고(`a mother and a child, seen from behind at first`) 카메라를 뒤에서 따라가는 앵글로. 얼굴 클로즈업을 요구하지 않습니다.
- **배경이 바뀔 때**: 프롬프트 첫 문장에 방 설명을 한 번만 쓰고, 중간에 소품을 추가하지 않습니다. 필요하면 첫 프레임 이미지를 더 구체적으로(터널·트램폴린 위치 고정).
- **비용**: 영상은 길이에 비례해 과금됩니다. 10초 1편이 기본, 테스트는 5초로 먼저 뽑아 구도만 확인하는 편이 쌉니다.
- **검수 필수 3단계**: ① `ffprobe`로 길이·해상도·오디오 확인 ② 프레임 6~8장 추출해 연속 동작 확인(슬라이드쇼 아님 증명) ③ 마지막 프레임 얼굴 확인.
