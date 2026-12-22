# 톡해부 국내판 정적 사이트 소스 (`https://talkhaebu.pages.dev`)

- 배포처: Cloudflare Pages 프로젝트 `talkhaebu` (Direct Upload, Git 연동 없음)
- 구성 파일 7개: `index.html` · `thanks.html` · `llms.txt` · `robots.txt` · `sitemap.xml` · `og.jpg` · `guide/guide.webp`
- 배포: `CLOUDFLARE_PAGES_DEPLOY_TOKEN`(vault named secret, Pages Edit) 환경변수로 `python3 deploy.py main "<커밋 메시지>"` (미리보기는 branch 인자에 다른 이름)
- 2026-12-23: `무료 맛보기 신청하기` 동선 초간소화 — 모든 신청 CTA가 안내 모달(모바일 바텀시트)을 열고, 맨 위 `이메일 주소 복사` 버튼(`blueloveve@gmail.com`) → `✅ 복사되었습니다!` → 카톡 파일 전송 3단계, PC 보조 링크는 `body=` 없는 빈 `mailto:`만 유지. `방 인원·플랫폼·톤·연락처` 입력 요구 삭제.
  - 프로덕션 배포 ID: `af956af3-34cf-41b3-9d37-8326921df598` (2026-12-22T23:54:42Z)
  - 미리보기 배포 ID: `45e8fde9-2abd-44c9-9670-0aee49866f9e`
- `build.py`는 직전 라이브(index.live-orig.html 기준)를 이번 모달 구조로 바꾸는 1회용 스크립트입니다. 이후 수정은 `index.html`을 직접 편집하세요.
