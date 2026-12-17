# 검색엔진 색인 준비 안내 — 네이버 서치어드바이저 · 구글 서치콘솔

정관언어발달센터 · 해오름아동발달센터 · 코엔이비인후과 부설 아동발달센터 · 개금진한방병원 부설 아동발달센터
4개 센터 홈페이지를 네이버·구글 검색과 AI 검색(ChatGPT·Gemini·Perplexity 등)에 노출시키기 위한 준비 상태와, **원장님이 직접 로그인해서 하실 단계**만 정리한 문서입니다.
작성: 2026-12-18

---

## 0. 지금 준비된 것 (비서가 완료)

| 파일 | 주소(라이브) | 역할 |
|---|---|---|
| `sitemap.xml` | `https://blueloveve-a11y.github.io/pickle-muse-bridge/sitemap.xml` | 4개 센터 페이지 목록. 검색엔진에 제출하는 파일 |
| `robots.txt` | `https://blueloveve-a11y.github.io/pickle-muse-bridge/robots.txt` | 수집 허용 범위와 AI 크롤러 허용 표시 |
| `llms.txt` | `https://blueloveve-a11y.github.io/pickle-muse-bridge/llms.txt` | 4개 센터 요약 + 센터별 상세 파일 링크 |
| `koen/llms.txt` 등 4개 | `…/koen/llms.txt`, `…/gaegeum/llms.txt`, `…/jeonggwan/llms.txt`, `…/haeoreum/llms.txt` | 센터별 주소·전화·운영시간·센터장 경력·지원 제도·주의사항 |
| JSON-LD | 각 센터 `index.html`의 `<head>` | `MedicalClinic`+`LocalBusiness` 구조화 데이터, `FAQPage`(보호자 질문·답변) |

센터 페이지 주소

- 정관 `https://blueloveve-a11y.github.io/pickle-muse-bridge/jeonggwan/`
- 해오름 `https://blueloveve-a11y.github.io/pickle-muse-bridge/haeoreum/`
- 코엔 `https://blueloveve-a11y.github.io/pickle-muse-bridge/koen/`
- 개금진 `https://blueloveve-a11y.github.io/pickle-muse-bridge/gaegeum/`

---

## 1. 구글 서치콘솔 (Google Search Console)

**등록할 속성**: `URL 접두어` 방식 → `https://blueloveve-a11y.github.io/pickle-muse-bridge/`
(도메인 속성은 DNS를 직접 관리해야 해서 github.io 주소로는 쓸 수 없습니다.)

### 단계

- [ ] 1. https://search.google.com/search-console 접속 → 원장님 구글 계정으로 로그인
- [ ] 2. 왼쪽 위 `속성 선택` → `속성 추가` → **URL 접두어** 칸에 위 주소를 그대로 붙여넣기 → `계속`
- [ ] 3. 소유권 확인 방법에서 **HTML 파일** 선택 → 파일 다운로드 (예: `google1a2b3c4d5e6f.html`)
- [ ] 4. 다운로드한 파일을 비서에게 전달 → 비서가 저장소 최상위(`hub-clone/`)에 올려 푸시
      (파일은 반드시 `…/pickle-muse-bridge/google1a2b3c4d5e6f.html` 주소로 열려야 합니다)
- [ ] 5. 브라우저에서 그 주소가 열리는지 확인 → 서치콘솔에서 `확인` 클릭
- [ ] 6. 왼쪽 메뉴 `색인 생성 → Sitemaps` → `새 사이트맵 추가`에 `sitemap.xml` 입력 → `제출`
      (전체 주소 `https://blueloveve-a11y.github.io/pickle-muse-bridge/sitemap.xml`)
- [ ] 7. `URL 검사`에 4개 센터 주소를 하나씩 넣고 `색인 생성 요청`
- [ ] 8. 2~7일 뒤 `색인 생성 → 페이지`에서 4개 페이지가 `색인 생성됨`으로 바뀌는지 확인

> HTML 파일 대신 **HTML 태그**를 고르셔도 됩니다. 그 경우 받은 `<meta name="google-site-verification" …>` 한 줄을 비서에게 주시면 `hub-clone/index.html`의 `<head>`에 넣어 드립니다.

---

## 2. 네이버 서치어드바이저 (Naver Search Advisor)

**등록할 사이트**: `https://blueloveve-a11y.github.io/pickle-muse-bridge/`

### 단계

- [ ] 1. https://searchadvisor.naver.com 접속 → 원장님 네이버 계정으로 로그인
- [ ] 2. `웹마스터도구 → 사이트 관리 → 사이트 추가`에서 위 주소 입력 → `추가`
- [ ] 3. `소유확인` 화면에서 **HTML 파일 업로드** 선택 → `naverXXXXXXX.html` 파일 다운로드
- [ ] 4. 그 파일을 비서에게 전달 → 비서가 저장소 최상위(`hub-clone/`)에 올려 푸시
- [ ] 5. 화면에 표시되는 확인 주소 `https://blueloveve-a11y.github.io/pickle-muse-bridge/naverXXXXXXX.html`가 열리는지 확인 → `확인` 클릭
- [ ] 6. `요청 → 사이트맵 제출`에 `https://blueloveve-a11y.github.io/pickle-muse-bridge/sitemap.xml` 입력
- [ ] 7. `요청 → 웹 페이지 수집`에 4개 센터 주소를 하나씩 넣어 수집 요청
- [ ] 8. 3~7일 뒤 `보고서 → 사이트 최적화`·`수집 현황`에서 4개 페이지가 수집됐는지 확인

> - 소유확인이 HTML 파일로 안 되면 **HTML 태그(메타태그)** 방식으로 다시 시도해 주세요. 받은 태그를 비서에게 주시면 첫 페이지(`hub-clone/index.html`)에 넣어 드립니다.
> - 네이버는 같은 내용의 사이트를 여러 주소로 등록하면 중복으로 판단합니다. **위 주소 하나만** 등록해 주세요.
> - 네이버 화면에서 경로가 포함된 주소(`…/pickle-muse-bridge/`) 등록을 거부하면 3번 항목의 한계를 참고해 주세요.

---

## 3. 지금 주소 구조의 한계 (꼭 알아두실 점)

이 홈페이지는 `blueloveve-a11y.github.io` 아래 **`/pickle-muse-bridge/`라는 하위 경로**에 있습니다. 그래서 아래 세 가지는 지금 구조로는 완전히 해결되지 않습니다.

1. **`robots.txt`는 실제로 읽히지 않습니다.** 표준상 robots.txt는 도메인 최상위(`https://blueloveve-a11y.github.io/robots.txt`)에 있어야 하며, 하위 경로의 파일은 검색 로봇이 보지 않습니다. 이 파일은 "수집 허용" 의사 표시용으로만 두었고, 실제 수집 차단·허용은 일어나지 않습니다(현재 차단 설정이 없으므로 문제는 없습니다). **사이트맵은 위 1·2번처럼 직접 제출**해 주시면 됩니다.
2. **`llms.txt`도 자동으로 발견되지 않습니다.** AI 챗봇은 보통 도메인 최상위 `llms.txt`를 찾습니다. 지금 파일은 주소를 직접 알려 주거나 링크로 들어올 때만 쓰입니다.
3. **`github.io` 주소는 검색엔진이 "빌려 쓰는 주소"로 봅니다.** 센터 고유 주소가 아니라서 지역 검색 노출에 불리할 수 있습니다.

### 해결 선택지 (원장님 결정 필요)

| 선택지 | 내용 | 비용 | 비서가 할 수 있는 일 |
|---|---|---|---|
| A. 지금 주소 그대로 | 사이트맵 제출 + 페이지 4개 색인 요청만 | 무료 | 제출·확인 대행, 결과 보고 |
| B. 사용자 페이지 저장소 생성 | `blueloveve-a11y.github.io` 이름의 저장소를 만들어 루트에 `robots.txt`·`llms.txt`·소유확인 파일 배치 | 무료 | 저장소 생성·파일 배치 (공개 저장소가 새로 생기므로 원장님 승인 필요) |
| C. 커스텀 도메인 연결 | 예: `jeonggwan.co.kr` 같은 도메인을 사서 GitHub Pages에 연결 | 도메인 연 1~2만 원대 | 연결 작업·DNS 안내 (도메인 구매는 원장님 결제 필요) |

**권장**: 우선 **A**로 색인을 만들고, 네이버·구글에서 4개 센터 페이지가 잡히는 것을 확인한 뒤 **C**를 검토하시는 순서입니다. 도메인을 쓰면 robots.txt·llms.txt·소유확인·지역 검색이 모두 정상 동작합니다.

---

## 4. 비서에게 넘기실 것 (파일 2개)

1. 구글 서치콘솔에서 받은 `googleXXXXXXXX.html` (또는 메타태그 한 줄)
2. 네이버 서치어드바이저에서 받은 `naverXXXXXXXX.html` (또는 메타태그 한 줄)

두 파일을 주시면 저장소 최상위에 올리고 푸시한 뒤, 라이브 주소가 열리는 것까지 확인해 드립니다. 소유확인 `확인` 버튼은 원장님 계정에서 눌러 주셔야 합니다.

---

## 5. 등록 후 점검 (월 1회 권장)

- [ ] 구글 서치콘솔 `색인 생성 → 페이지`: 4개 페이지 색인 유지 확인
- [ ] 네이버 서치어드바이저 `수집 현황`: 수집 오류 0건 확인
- [ ] 구글 리치 결과 테스트(https://search.google.com/test/rich-results)에 센터 주소를 넣어 `FAQ`·`지역 업체` 항목이 잡히는지 확인
- [ ] 네이버에서 `정관 언어치료`, `기장 감각통합`, `개금동 언어치료` 검색해 노출 순위 확인
- [ ] 센터 주소·전화·운영시간이 바뀌면 이 문서와 각 `llms.txt`, `index.html`의 JSON-LD를 함께 수정

---

## 6. 사실 확인 원칙 (수정 시 지켜 주세요)

- 코엔 주소는 **부산광역시 기장군 정관읍 정관로 395, 금양프라자 5층**입니다. 다른 지역명으로 바꾸지 않습니다.
- 정관언어발달센터(`정관로 391 하나프라자 5층`)와 해오름아동발달센터(`기장읍 읍내로 92 6층`)는 **합쳐 쓰지 않습니다.**
- 확인되지 않은 경력·수상·후기·치료 효과 수치는 넣지 않습니다.
- 운영시간은 센터 페이지에 적힌 값만 씁니다. 확정되지 않은 시간은 "전화 확인"으로 안내합니다.
