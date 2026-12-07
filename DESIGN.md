---
version: alpha
name: promotion-ad-studio
description: 프로모션 광고 스튜디오는 마케터가 매일 여는 업무 도구다. 광고 대행사의 작업 지시서(job ticket)처럼, 하나의 액션 ID가 기획 → 제작 → 검수 → 행사 → 라이브러리를 따라 이동한다. 흰 바탕과 진한 잉크 위에 프로모션을 뜻하는 시그널 레드({colors.signal})가 "지금 중요한 것"을 표시하고, 실행 버튼은 블루({colors.action}) 하나로 통일한다. 화면의 주인공은 주문서 옆에 크게 쌓이는 생성 소재(proof rail)다. 서체는 IBM Plex Sans KR 하나로 한글 가독성을 우선한다. 라이트·다크 두 테마를 같은 토큰 이름으로 지원한다.

colors:
  # 라이트 / 다크 값은 CSS light-dark()로 한 토큰에 함께 정의한다
  canvas: "#ffffff"            # dark: "#111213"
  surface: "#f6f5f2"           # dark: "#1a1b1d"  — 패널 안 보조 박스, 썸네일 바탕
  card: "#ffffff"              # dark: "#1d1e21"
  ink: "#16171a"               # dark: "#f1f0ec"
  mute: "#686a70"              # dark: "#a2a4aa"  — 라벨, 보조 설명
  hairline: "#e3e2de"          # dark: "#34363a"
  signal: "#e8412c"            # dark: "#ff6b57"  — 브랜드 리드, 활성 탭, 추천안, 액션 ID
  signal-tint: "#fde9e5"       # dark: "#3b1a15"
  action: "#2f5bff"            # dark: "#6f8cff"  — 승인·생성 등 주 실행 버튼, 포커스 링
  on-action: "#ffffff"
  success: "#1f7a4a"           # dark: "#5cc98d"
  success-tint: "#e3f4ea"      # dark: "#173326"
  warning: "#9a6a00"           # dark: "#f0b429"
  warning-tint: "#fdf3d6"      # dark: "#3a2c0b"
  # 매체 색 — 기획안의 예산 배분 막대에만 쓴다
  channel-meta: "#2f5bff"
  channel-naver: "#1fae5b"
  channel-kakao: "#e3b500"
  channel-own-mall: "#e8412c"
  channel-coupang: "#8a4dd6"
  channel-youtube: "#c0362c"

typography:
  font-family: "IBM Plex Sans KR, system-ui, sans-serif"
  title:
    fontSize: clamp(28px, 3.6vw, 40px)
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: -0.02em
  kpi-figure:
    fontSize: clamp(20px, 2.1vw, 26px)
    fontWeight: 700
    lineHeight: 1.15
    fontVariantNumeric: tabular-nums
  section-heading:
    fontSize: 17px
    fontWeight: 700
  tab:
    fontSize: 15px
    fontWeight: 600
  body:
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.55
  input:
    fontSize: 16px              # iOS 확대 방지를 위해 16px 미만 금지
  button:
    fontSize: 15px
    fontWeight: 600
  button-sm:
    fontSize: 13px
    fontWeight: 600
  caption:
    fontSize: 13px              # 라벨·보조 설명. 이보다 작은 글자는 태그(12px)와 썸네일 캡션(11px)만
  tag:
    fontSize: 12px

rounded:
  sm: 6px        # 썸네일 이미지
  md: 8px        # 입력창, 알림
  button: 9px
  lg: 10px       # 보조 박스, 세그먼트, 레퍼런스 카드
  xl: 12px       # 기획안 카드, KPI 타일, 빈 상태
  panel: 14px    # 섹션 패널, 소재 카드
  full: 999px    # 태그, 비율 선택 칩

spacing:
  gutter: max(4vw, 16px, env(safe-area-inset-*))
  container-max: 1320px
  panel-padding: 16px 18px
  panel-gap: 14px
  column-gap: 22px
  field-gap: 12px
  chip-gap: 6px

components:
  header:
    borderBottom: 3px solid {colors.ink}
    content: 앱 이름(title) + 한 줄 설명(caption) / 오른쪽에 엔진 상태 칩 2개
  engine-chip:
    background: "{colors.card}"
    border: 1px solid {colors.hairline}
    radius: "{rounded.lg}"
    content: "엔진 이름(mute) + 상태(ink, bold) — 예: Snipit 30 / 100 크레딧"
  tab-bar:
    activeIndicator: 3px bottom border {colors.signal}
    activeText: "{colors.ink}"
    inactiveText: "{colors.mute}"
    trailing: 액션 ID (값은 {colors.signal})
  panel:
    background: "{colors.card}"
    border: 1px solid {colors.hairline}
    radius: "{rounded.panel}"
    header: section-heading + 오른쪽 caption 설명, 아래 hairline
  button-primary:          # 승인·생성·실행
    background: "{colors.action}"
    text: "{colors.on-action}"
    minHeight: 44px
    radius: "{rounded.button}"
  button-promo:            # 화면당 하나, 그 탭의 시작 행동 (예: 기획안 3개 받기)
    background: "{colors.signal}"
    text: "#ffffff"
  button-dark:             # 보조 실행 (검색, 명령 만들기, 저장)
    background: "{colors.ink}"
    text: "{colors.card}"
  button-secondary:
    background: "{colors.card}"
    border: 1px solid {colors.ink}
  button-disabled:
    opacity: 0.45
  input:
    border: 1px solid {colors.hairline}
    radius: "{rounded.md}"
    padding: 9px 11px
    focus: 2px outline {colors.action}
  segmented-control:       # 엔진 선택 Snipit | Dreamina
    selected: background {colors.ink}, text {colors.card}
  tag:
    neutral: "{colors.surface} / {colors.mute}"
    ok: "{colors.success-tint} / {colors.success}"
    bad: "{colors.signal-tint} / {colors.signal}"
    warn: "{colors.warning-tint} / {colors.warning}"
  plan-card:
    radius: "{rounded.xl}"
    recommended: border + 1px ring {colors.signal}, 태그 "AI 추천"
    budget-bar: 10px 높이 가로 막대, 매체 색 비율
  proof-card:              # 생성 소재 카드
    radius: "{rounded.panel}"
    preview: 실제 비율(aspect-ratio)로 최대 320px, {colors.surface} 바탕
    meta: 엔진 태그 + 액션 ID + 시간 / 상태 태그
  kpi-tile:
    radius: "{rounded.xl}"
    figure: kpi-figure, 손실은 {colors.signal}, 통과는 {colors.success}
  action-bar:              # 하단 고정
    background: card 92% + blur(8px)
    left: 상태 문장, right: 실행 버튼
---

# 프로모션 광고 스튜디오 디자인 시스템

## Overview

마케터가 출근해서 여는 **업무 도구**다. 기준은 "광고 대행사의 작업 지시서": 하나의 액션 ID가 기획안에서 생성 소재, 검수, 행사 손익, 라이브러리까지 따라간다. 화려함보다 정돈이 먼저이고, 색은 의미가 있을 때만 쓴다.

- **시그널 레드**는 프로모션과 "지금 볼 것"이다: 활성 탭, AI 추천안, 액션 ID, 금지 표현 차단.
- **액션 블루**는 "누르면 실제로 일어나는 것"이다: 승인, 생성, 실행. 크레딧이 쓰이는 버튼은 항상 블루이고 비용을 라벨에 쓴다.
- 화면의 그림은 따로 그리지 않는다. 주문서 옆에 실제 비율로 크게 쌓이는 **생성 소재**가 곧 그림이다.

## Colors

### Brand
| 토큰 | 라이트 | 다크 | 쓰임 |
|---|---|---|---|
| `signal` | #e8412c | #ff6b57 | 활성 탭 밑줄, 추천안 테두리, 액션 ID, 손실·위반 수치 |
| `action` | #2f5bff | #6f8cff | 주 실행 버튼, 포커스 링 |
| `ink` | #16171a | #f1f0ec | 본문, 헤더 3px 선, 다크 버튼 |

### Surface
`canvas` → `card` → `surface` 순서로 겹친다. 패널은 `card` + `hairline` 테두리이고, 패널 안의 보조 정보(제작안 요약, 손익 판정)는 `surface` 박스에 넣는다. 그림자는 쓰지 않는다.

### Semantic
상태는 항상 **글자 + 색 태그** 두 가지로 전달한다. 색만으로 의미를 전하지 않는다.
- `success` 통과, 완료, 진행 가능
- `warning` 수정 권장, 문서 없음
- `signal` 차단, 실패, 역마진, 판매가 하한 위반

### Channel
매체 색은 기획안의 예산 배분 막대에만 쓴다. 버튼이나 태그에는 쓰지 않는다.

## Typography

IBM Plex Sans KR 한 가지만 쓴다. 굵기 700(제목, 수치), 600(버튼, 탭), 400(본문).

| 역할 | 크기 | 메모 |
|---|---|---|
| 앱 제목 | clamp(28–40px) | 행간 1.05, 자간 -0.02em |
| KPI 수치 | clamp(20–26px) | tabular-nums, 줄바꿈 금지 |
| 섹션 제목 | 17px | 패널 머리 |
| 본문 | 15px / 1.55 | |
| 입력 | 16px | 모바일 확대 방지 |
| 라벨·설명 | 13px | `mute` 색 |
| 태그 | 12px | 유일한 13px 미만 텍스트 (썸네일 캡션 11px 제외) |

라벨은 문장형으로 쓴다. 대문자 트래킹 라벨, 모노스페이스 장식, 이모지 아이콘은 쓰지 않는다.

## Layout

### Grid & Container
- 최대 너비 1320px, 좌우 여백 `max(4vw, 16px, safe-area)`.
- 제작·검수 탭: **주문서 1.45fr | 소재 레일 1fr**. 레일은 sticky로 화면에 붙어 있다.
- 행사 탭: 입력 그리드 | 결과 KPI 타일, 1:1.
- 입력 묶음은 `repeat(auto-fit, minmax(11em, 1fr))`로 자동 줄바꿈한다.

### 화면 순서
헤더(제목 + 엔진 상태) → 탭 바(+ 액션 ID) → 탭 내용 → 하단 고정 액션 바. 액션 바 왼쪽은 지금 상태를 문장으로 말하고, 오른쪽은 다음 행동 버튼이다.

## Shapes

모서리는 크기에 비례한다: 썸네일 6 → 입력 8 → 버튼 9 → 박스 10 → 카드 12 → 패널 14 → 칩 완전 둥글게. 테두리는 1px `hairline`, 강조만 1px 링을 덧댄다.

## Components

### Buttons
| 종류 | 언제 | 예 |
|---|---|---|
| promo (레드) | 탭을 시작하는 행동, 화면당 1개 | 기획안 3개 받기 |
| primary (블루) | 승인 후 실제 실행, 비용 표기 | 승인하고 생성 · 12크레딧 |
| dark | 무료 보조 실행 | 레퍼런스 검색, 명령 만들기, 저장 |
| secondary | 그 밖의 행동 | 상태 확인, 결과 폴더 열기 |

최소 높이 44px(작은 버튼 32px). 크레딧이 드는 동작은 **준비(0크레딧) → 확인 → 승인** 두 단계로 나눈다.

### Signature: 기획안 카드
안 번호 또는 "AI 추천" 태그 + KPI → 안 이름 → 의도 → 매체 배분 막대 → 매체별 금액·이유, 타겟, 혜택, 카피, 리스크 → "이 안으로 제작 →" 버튼(카드 하단 고정).

### Signature: 소재 카드
엔진 태그(Snipit / Dreamina) + 액션 ID + 생성 시각 / 상태 태그 → 실제 비율 미리보기 → 메인 카피 → 보조 카피·차감 크레딧 → 내려받기.

### KPI 타일
작은 라벨 위에 큰 수치 하나. 기준을 어기면 수치를 `signal`, 통과하면 `success` 색으로 바꾼다. 타일 아래 `surface` 박스에 판정을 한 문장으로 쓴다 (예: "판매가 하한 위반 · 할인율을 26% 이하로").

### 빈 상태
점선 테두리 박스에 "무엇이 여기에 쌓이는지 + 어떻게 채우는지"를 두 줄로 쓴다.

## Do's and Don'ts

### Do
- 크레딧·비용이 드는 버튼에는 금액을 라벨에 쓴다.
- 금지 표현이 있으면 생성 버튼 앞에서 막고, 어떤 단어인지 보여 준다.
- 엔진 상태(연결됨, 앱 설치 필요, 크레딧)를 헤더에 항상 보여 준다.
- 외부에서 온 값(카피, 브랜드명, 검색 결과)은 항상 텍스트로 넣는다 (HTML 이스케이프).
- 자동 점검 결과에는 "법률 자문이 아님"을 함께 쓴다.

### Don't
- 레드와 블루를 한 버튼 묶음에서 같은 무게로 나란히 두지 않는다.
- 매체 색을 장식으로 쓰지 않는다.
- 그림자, 그라데이션, 카드 왼쪽 강조선을 쓰지 않는다.
- 레퍼런스 광고의 문구를 그대로 쓰게 하지 않는다. 구도만 참고한다.
- 생성 이미지 위에 제품을 AI가 다시 그리게 두지 않는다. 원본 누끼 유지를 지침에 넣는다.

## Responsive Behavior

### Breakpoints
| 너비 | 변화 |
|---|---|
| > 1000px | 주문서 | 소재 레일 2열, 레일 sticky |
| ≤ 1000px | 1열로 쌓기 (주문서 → 레일), 레일 sticky 해제 |
| ≤ 600px | 라벨이 입력 위로, 탭 바의 액션 ID 숨김, 탭은 가로 스크롤 |

### Touch Targets
버튼 최소 44px, 체크박스 20px. 하단 액션 바는 safe-area 아래 여백을 더한다.

### Image Behavior
소재 미리보기는 생성 비율을 그대로 쓰고(`aspect-ratio`) 최대 너비 320px, `object-fit: cover`. 썸네일은 4:5로 자른다.

## Iteration Guide

1. 새 화면도 패널(`rounded.panel`) + 섹션 제목 + 하단 액션 바 구조를 따른다.
2. 새 색이 필요하면 의미부터 정한다: 실행이면 `action`, 경고·추천이면 `signal`, 상태면 semantic 3종.
3. 새 엔진을 붙이면 헤더의 엔진 칩, 제작 탭의 세그먼트, 소재 카드의 엔진 태그 세 곳을 함께 추가한다.
4. 모든 토큰은 `light-dark()` 한 줄로 라이트·다크를 같이 정의한다.
5. 400px 폭에서 가로 스크롤이 생기지 않는지 확인한다.

## Known Gaps

- 애니메이션·전환 타이밍은 아직 정의하지 않았다. 쓰게 되면 150–200ms ease를 권장한다.
- 앱 로고·아이콘이 없다.
- 브랜드별 테마(고객사 브랜드 색 덮어쓰기)는 아직 지원하지 않는다.
- 모바일 앱(PWA·네이티브) 전용 내비게이션(하단 탭 바)은 출시 단계에서 정한다.
