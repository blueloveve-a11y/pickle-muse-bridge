# Etsy 즉시 등록 패키지 — SeoulWeddingPaper

2026-12-17 제작. 상품 5종 × 리스팅 이미지 7장(2000×2000 JPG) + 제목·태그 13개·설명문·가격.

공통 문구: **No editing. No Canva. We set the type in 12–24h**
원칙: `$19` 신규 샵 개설 없음 · `dol` 단독 표기 금지 · 폐백은 `paebaek` / `pyebaek` 병기

## 상품 목록

| 상품 | 폴더 | 정가 | 25% 세일가 | 제목 길이 | 태그 |
|---|---|---|---|---|---|
| Doljabi Prediction Game (돌잡이 예측 게임 카드 세트) | `doljabi-prediction-game/` | $9.90 | $7.43 | 117자 | 13개 |
| Bilingual Parents Appreciation Card (양가 부모님 한영 감사장) | `parents-appreciation-card/` | $12.00 | $9.00 | 120자 | 13개 |
| 3-Generation Ceremony Bundle (3세대 한영 의례 번들) | `3gen-bundle/` | $66.00 | $49.50 | 125자 | 13개 |
| Hwangap · Chilsun · Palsun Set (환갑·칠순·팔순 한영 의례 세트) | `hwangap-70th-80th/` | $31.90 | $23.93 | 119자 | 13개 |
| Doljanchi · Baek-il Ceremony Set (돌잔치·백일 한영 의례 세트) | `doljanchi-set/` | $20.90 | $15.68 | 123자 | 13개 |

번들 B안: 정가 $78.00 / 세일가 $58.50 (양가 감사장·플래너·사진 카드 포함).

## 쓰는 법

1. `manifest.json`에서 상품별 제목·태그·가격·이미지 URL을 그대로 가져다 Etsy 등록 화면에 붙여넣는다.
2. 이미지는 `01-main.jpg`부터 `07-sizes-faq.jpg` 순서로 올린다(1번이 썸네일).
3. 설명문은 상품 폴더의 `listing.md`에 붙여넣기용으로 들어 있다.
4. 상시 25% 세일과 Etsy Ads(일 $3~5)는 리스팅 등록 후 연결한다.

## 원칙·주의

- **폐백 표기**: `Paebaek`과 `Pyebaek`을 항상 함께 쓴다.
- **`dol` 단독 표기 금지**: `Doljanchi` / `Doljabi` / `Baek-il`만 쓴다.
- **샘플 이름**: 사진 속 이름(김영희, 김영수, 지민·다니엘 등)은 기존 목업 아트에 들어 있던 예시다. 실제 고객 이름으로 바꾸지 않는다.
- **디지털 상품**: 실물 배송 없음이 2·3번 컷과 설명문에 명시돼 있다.
- **가격**: 세일가는 25% 기준. 샵 세일을 20%로 두면 번들 A안($49.50)이 단품 합계($52.80)와 거의 같아져 묶음의 의미가 사라진다.

## 파일

- `manifest.json` — 기계가 읽는 전체 목록(가격·제목·태그·이미지 URL).
- `<상품>/listing.md` — 상품별 붙여넣기용 카피.
- `<상품>/01-main.jpg … 07-sizes-faq.jpg` — 리스팅 이미지 7장.
- 생성 스크립트: `work/etsy-ready-pack/build/`.
