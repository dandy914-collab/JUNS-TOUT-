# JUN'S TOUR — Official PWA Homepage & Mobile Brochures

준스투어 공식 모바일 홈페이지(PWA)와 여행 일정 모바일 브로슈어입니다. 별도 앱·프로그램 설치 없이
카카오톡으로 링크를 보내면 고객님 휴대폰에서 바로 열리고, 홈 화면에 추가하면 앱처럼 쓸 수 있습니다.
GitHub Pages로 서비스됩니다.

## 주소

| 페이지 | 주소 |
| --- | --- |
| 공식 홈페이지 (PWA · 일정표 허브) | https://dandy914-collab.github.io/JUNS-TOUT-/ |
| 라오스 비엔티안·방비엥 (2027.01.18–22) | https://dandy914-collab.github.io/JUNS-TOUT-/laos-2027-01/ |
| 호주 시드니 (2027.03.01–07) | https://dandy914-collab.github.io/JUNS-TOUT-/sydney-2027-03/ |
| 호주 ETA 전자비자 가이드 | https://dandy914-collab.github.io/JUNS-TOUT-/sydney-2027-03/eta/ |
| 베트남 사파·하롱베이 — 죽마고우 부부동반 베트남여행 (2027.03.23–28) | https://dandy914-collab.github.io/JUNS-TOUT-/sapa-2027-03/ |
| 중국 태항산 (2027.05.22–26) | https://dandy914-collab.github.io/JUNS-TOUT-/taihangshan-2027-05/ |

사파·하롱베이(죽마고우 부부동반 베트남여행, VIP 9명 단독 행사) 1인 여행경비는 **항공결정 후 기재**(항공 결정 후 최종 금액 안내)이며, 포함 사항에 **인천–포천 구간 셔틀**이 들어 있습니다.

## 구성

```
index.html                     공식 홈페이지(PWA) — 4탭 앱 셸(홈·내 일정·준비물·문의), 스타일·스크립트 포함
manifest.webmanifest           PWA 매니페스트 (standalone, #0F2747)
sw.js                          서비스 워커 — 앱 셸 캐시, 페이지는 네트워크 우선
assets/
  icon-192.png / icon-512.png  앱 아이콘
  apple-touch-icon.png         아이폰 홈 화면 아이콘 (180×180)
  og-junstour.jpg              카카오톡 링크 미리보기 썸네일 (1200×630)
  logo_navy / white / gold.png 준스투어 로고
  img/hero.jpg                 홈 히어로 사진 (시드니 오페라하우스)
  img/trip-*.jpg               여행 카드 사진 4장
laos-2027-01/                  라오스 브로슈어 (index.html + assets/)
sydney-2027-03/                호주 시드니 브로슈어 · eta/ ETA 가이드 · invoice/
sapa-2027-03/                  베트남 사파·하롱베이 브로슈어
taihangshan-2027-05/           중국 태항산 브로슈어
tools/build_assets.py          사진 리사이즈·크롭 스크립트 (워크스페이스 원본에서 생성)
```

## 내용 수정 방법

- **홈페이지 문구·일정·연락처**: `index.html`을 고치고 커밋·푸시하면 1~2분 뒤 링크에 반영됩니다.
  링크 주소는 그대로이므로 이미 보낸 카톡 링크도 자동으로 최신 내용을 보여줍니다.
- **홈페이지 캐시 갱신**: 홈 앱 셸을 크게 바꿨을 때는 `sw.js`의 `VERSION`을 한 단계 올립니다(예: `v1` → `v2`).
  일정표 하위 페이지는 네트워크 우선이라 버전을 올리지 않아도 항상 최신 내용이 보입니다.
- **브로슈어 문구·일정·가격**: 각 행사 폴더의 `index.html`을 고치고 커밋·푸시합니다.
- **사진 교체**: 원본 사진을 `tools/build_assets.py` 기준 경로에 두고 스크립트를 실행해 `assets/img/`를 다시 만듭니다.
- **새 행사 추가**: 기존 행사 폴더를 복사해 이름을 바꾸고 og:url·og:image·canonical을 새 주소로 바꾼 뒤,
  `index.html`의 여행 카드(홈·내 일정 두 곳)에 항목을 하나 더 추가합니다.

## 고객 안내 원칙 (배포 전 확인)

- 시드니 공개 자료에는 1인 경비를 넣지 않습니다.
- 호텔은 이름·성급만 표기하고, 호텔 홈페이지·지도 링크는 넣지 않습니다.
- 고객 이름·여권·APIS, 예약번호(PNR), 원가·마진, 계좌번호는 넣지 않습니다.
- 전화 링크는 `tel:01089860978` (국가번호 `+82` 없이).

## 카카오톡 공유

링크를 붙여넣으면 `og:title` / `og:description` / `og:image` 기준으로 썸네일 카드가 뜹니다.
(카카오는 한 번 읽은 미리보기를 캐시하므로, 문구를 바꾼 뒤에는
[카카오 디벨로퍼스 OG 캐시 삭제](https://developers.kakao.com/tool/clear/og)에서 주소를 넣고 초기화하면 즉시 반영됩니다.)

## 사진 출처

Basile Morin · Christophe95 · Wikimedia Commons (CC BY-SA 4.0)
