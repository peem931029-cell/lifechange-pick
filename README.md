# 생활 꿀템 Pick · GitHub Pages 허브

유튜브 쇼핑 쇼츠 **이거사면인생바뀜**(https://www.youtube.com/@lifechange_pick)과
티스토리 **인싸정보통** 계산기 콘텐츠를 한곳에 모은 GitHub Pages 사이트입니다.

- 허브(쇼핑 모음): https://peem931029-cell.github.io/lifechange-pick/
- 계산기 허브: https://peem931029-cell.github.io/lifechange-pick/calc/
- 영문 웹툴 허브: https://peem931029-cell.github.io/lifechange-pick/en/
- 구성: `index.html` (단일 파일, CSS·JS 포함) + `assets/` (상품 썸네일 240×240 webp, 공유 카드) + `calc/` (2026 필수 계산기 12선 허브) + `en/` (영문 마이크로 웹툴) + `sitemap.xml` + `tools/`

## 공통 UI

두 페이지는 같은 상단 바와 푸터를 씁니다. 상단 바 항목은 아래 4개로 고정입니다.

| 항목 | 링크 |
| --- | --- |
| 🛍️ 꿀템 모음 | `./` (허브) |
| 🧮 계산기 12선 | `calc/` |
| 📝 블로그 | https://tmttt.tistory.com |
| 📺 유튜브 | https://www.youtube.com/@lifechange_pick |

- 상단 바는 `position:sticky`(높이 `--navh:52px`)이고, 쇼핑 모음의 검색 바는 그 아래(`top:var(--navh)`)에 붙습니다.
- 현재 페이지 항목에 `aria-current="page"`를 달면 검은 알약으로 표시됩니다.
- 색·간격·타이포는 두 페이지의 `:root` 토큰이 동일합니다(브랜드 `--brand:#ff5a1f`).
- `#epNN` 딥링크로 들어오면 카드가 상단 바·검색 바 아래에 오도록 `scroll-margin-top`을 잡아 두었습니다.

## 최신 번호별 픽 (2026-12-21~)

- 히어로 바로 아래 「🔥 번호별 바로가기 픽」 섹션의 `article.pick-card`가 최신 픽 최상단 카드입니다.
  (이 섹션은 히어로 바로 밑, 계산기 경로 카드보다 위에 있습니다.)
- 각 픽의 쿠팡 버튼에 `data-coupang="01"`을 달고, 스크립트의 `COUPANG` 객체에 채널별 단축 링크
  (`yt`·`ig`·`th`, 기본값 `yt`=lifechangeyt)를 등록합니다.
- URL 쿼리 `?ch=yt`(lifechangeyt · 기본) / `?ch=ig`(piem92ig) / `?ch=th`(piem92th)에 따라 버튼 `href`가 자동 분기됩니다.
- EP.01~EP.27 53개 상품은 접이식 `#archive`(기본 접힘) 안에 그대로 보존합니다.
  검색·테마 필터는 아카이브를 펼친 상태에서 동작하고, `#epNN` 딥링크로 들어오면 자동으로 펼쳐집니다.
- 제휴 고지는 최신 픽 버튼 바로 아래(`.pick-notice`)와 푸터에 고정합니다.

## 갱신

새 화차가 올라오면 `index.html`의 `#list` 맨 앞에 새 카드를 추가하고
`assets/epNN-1..3.webp` 썸네일을 넣은 뒤 히어로의 편수·상품 수와 푸터의 업데이트 날짜를 갱신합니다.
카드에는 `id="epNN"`을 달아 두면 영상 설명란에서 `#ep19` 같은 링크로 바로 보낼 수 있습니다.
번호별 픽이 늘어나면 「번호별 바로가기 픽」 섹션에 `article.pick-card`를 추가하고 `COUPANG` 객체에 링크를 등록합니다.

`index.html`은 `tools/build_index.py`로도 다시 만들 수 있습니다(기존 `#list` 블록은 그대로 보존하고 헤더·스타일·푸터만 교체).

계산기 허브(`calc/index.html`)는 1호(연말정산, tmttt.tistory.com/117)만 라이브 링크이고,
나머지 11종은 `12월 8일부터 매일 한 편` 문구와 함께 '공개 예정' 카드로 둡니다.
계산기가 발행되면 해당 카드의 `state soon` 배지를 지우고 `a` 태그로 감싸 티스토리 URL을 겁니다.
공유 카드 이미지(`assets/og-calc.jpg`)는 `python3 tools/make_og.py`로 다시 만듭니다.

## 영문 웹툴 (`en/`)

미국 롱테일 검색을 겨냥한 영문 계산기입니다. 국문 사이트와 시장이 분리되어 있어 상단 바·디자인·브랜드(`Pay & Tax Tools`)를 따로 씁니다.

| 경로 | 내용 |
| --- | --- |
| `en/index.html` | 영문 허브 (두 툴 소개·원칙·준비 중 3종) |
| `en/no-tax-on-overtime-calculator.html` | No Tax on Overtime Calculator 2026 — OBBBA §225 절세액 |
| `en/hourly-to-salary-calculator.html` | Hourly to Salary Calculator 2026 |

- 각 파일은 CSS·JS를 포함한 **단일 HTML**이고 외부 CDN·폰트·이미지·스크립트가 없습니다. `en/` 안에서 상대 링크(`index.html`, `no-tax-...html`)로만 서로 연결됩니다.
- canonical·og:url은 `https://peem931029-cell.github.io/lifechange-pick/en/...` 기준으로 고정되어 있습니다. 다른 경로로 옮길 때는 두 태그를 먼저 바꿉니다.
- 원본·검증 스크립트는 저장소 밖 `work/global_tools/`에 있습니다(테스트 189건·구조/DOM 검증 174건). 배포본을 고칠 때는 원본을 고친 뒤 다시 복사합니다.

## 고지

- 이 페이지의 링크는 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.
- 표시된 가격과 상품평 수는 각 영상 게시일 기준입니다.
