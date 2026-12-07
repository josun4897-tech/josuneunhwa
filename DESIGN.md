---
version: beta
name: promotion-ad-studio
description: 프로모션 광고 스튜디오는 마케터가 매일 여는 업무 도구다. 금융 앱처럼 차분하고 여유 있는 화면을 지향한다. 흰 바탕에 블루({colors.blue}) 하나로 행동과 선택을 표시하고, 입력칸은 회색 채움({colors.fill})으로 테두리 없이 둔다. 한 카드에는 한 가지 질문, 한 화면에는 하나의 파란 행동만 둔다. 서체는 Noto Sans KR. 문장은 마침표마다 줄을 바꿔 읽기 쉽게 한다. PC는 상단 알약형 탭, 모바일은 하단 탭바를 쓴다.

colors:
  # 라이트 / 다크 값은 CSS light-dark()로 한 토큰에 함께 정의한다
  canvas: "#ffffff"            # dark: "#17171c"
  card: "#ffffff"              # dark: "#202027"
  fill: "#f2f4f6"              # dark: "#2c2c35"  — 입력칸, 칩, 보조 버튼 바탕
  fill-soft: "#f9fafb"         # dark: "#24242b"  — 카드 안 보조 박스, KPI 타일, 빈 상태
  ink: "#191f28"               # dark: "#f9fafb"  — 제목, 본문
  ink-2: "#333d4b"             # dark: "#d1d6db"  — 라벨, 보조 버튼 글자
  mute: "#6b7684"              # dark: "#9ea6b1"  — 설명, 메타 정보
  hairline: "#e5e8eb"          # dark: "#34343d"
  blue: "#3182f6"              # dark: "#4c94ff"  — 주 행동, 선택 상태, 포커스, 진단 결과 카드
  blue-pressed: "#1b64da"      # dark: "#3182f6"
  blue-tint: "#e8f3ff"         # dark: "#1f2d44"  — 보조 행동 버튼, 선택된 탭 바탕, 안내 배너
  danger: "#f04452"            # dark: "#ff6b76"  — 차단, 실패, 손실 (행동 색으로 쓰지 않는다)
  danger-tint: "#ffeeee"       # dark: "#3b1f23"
  success: "#03a866"           # dark: "#3dd598"
  success-tint: "#e5f8ef"      # dark: "#163428"
  warning: "#e07b00"           # dark: "#ffb547"
  warning-tint: "#fff3e0"      # dark: "#3a2c14"
  # 매체 색 — 기획안의 예산 배분 막대에만 쓴다
  channel-meta: "#2f5bff"
  channel-naver: "#1fae5b"
  channel-kakao: "#e3b500"
  channel-own-mall: "#e8412c"
  channel-coupang: "#8a4dd6"
  channel-youtube: "#c0362c"

typography:
  font-family: "Noto Sans KR, system-ui, -apple-system, sans-serif"
  rules: "letter-spacing -0.01em (제목 -0.02~-0.03em), word-break keep-all, 마침표·물음표·느낌표 뒤 줄바꿈"
  title:
    fontSize: clamp(24px, 3vw, 32px)
    fontWeight: 700
    lineHeight: 1.25
  verdict:
    fontSize: clamp(21px, 2.6vw, 28px)
    fontWeight: 700
    lineHeight: 1.45
  section-heading:
    fontSize: 20px            # 모바일 18px
    fontWeight: 700
  kpi-figure:
    fontSize: clamp(20px, 2.1vw, 24px)
    fontWeight: 700
    fontVariantNumeric: tabular-nums
  body:
    fontSize: 16px
    lineHeight: 1.65
  body-sm:
    fontSize: 15px            # 카드 안 문장, 표 밖 목록
  label:
    fontSize: 14px
    fontWeight: 500
  caption:
    fontSize: 14px            # 설명 문장 (mute)
  table:
    fontSize: 14px            # 머리 13px
  tag:
    fontSize: 12px
    fontWeight: 600
  bottom-nav:
    fontSize: 11px

rounded:
  tag: 6px
  sm-button: 10px
  input: 12px
  button: 14px
  box: 14px          # 카드 안 보조 박스, 알림
  tile: 16px         # KPI, SWOT 칸, 심리 카드
  plan: 18px
  card: 20px         # 섹션 카드, 소재 카드 (모바일 18px)
  hero: 24px         # 진단 결과 카드, 바텀 시트 위 모서리
  pill: 999px        # 탭, 비율 칩, 엔진 상태 칩

spacing:
  gutter: max(5vw, 20px, env(safe-area-inset-*))
  container-max: 1200px
  card-padding: 26px 28px 28px     # 모바일 22px 20px
  card-gap: 20px                   # 모바일 16px
  column-gap: 24px
  field-gap: 20px                  # 입력 묶음 사이
  label-to-input: 8px
  tab-margin: 24px 0 28px

components:
  header:
    content: 앱 이름(title) + 두 줄 설명(caption, 문장마다 줄바꿈) / 오른쪽에 상태 칩 3개 (Snipit, Dreamina, 성과)
  status-chip:
    background: "{colors.fill}"
    radius: "{rounded.pill}"
  notice:
    background: "{colors.blue-tint}"
    text: "{colors.blue-pressed}"
    radius: "{rounded.box}"
  tab-bar-pc:
    item: 알약형, 15px 600, 선택 시 {colors.blue} 글자 + {colors.blue-tint} 바탕
    trailing: 액션 ID (값은 {colors.blue})
  bottom-nav-mobile:
    items: 진단 · 기획 · 제작 · 성과 · 더보기 (아이콘 24px + 11px 라벨)
    selected: "{colors.blue}"
    more: 바텀 시트 (검수, 행사·손익, 라이브러리, 브랜드 설정)
  card:
    background: "{colors.card}"
    border: 1px solid {colors.hairline}
    radius: "{rounded.card}"
    header: section-heading, 아래 줄에 caption 설명
  input:
    background: "{colors.fill}"
    border: 1px solid transparent
    radius: "{rounded.input}"
    minHeight: 50px
    padding: 13px 16px
    focus: border {colors.blue}, background {colors.card}
    label: 입력 위, label 스타일
  button-primary:          # 승인·생성·진단 시작 — 화면당 하나
    background: "{colors.blue}"
    text: "#ffffff"
    minHeight: 52px
    radius: "{rounded.button}"
  button-tint:             # 보조 행동 (검색, 명령 만들기, 저장, 생성 준비)
    background: "{colors.blue-tint}"
    text: "{colors.blue}"
  button-neutral:
    background: "{colors.fill}"
    text: "{colors.ink-2}"
  button-sm:
    minHeight: 38px
    radius: "{rounded.sm-button}"
  segmented-control:       # 엔진 선택 Snipit | Dreamina
    track: "{colors.fill}"
    selected: "{colors.card} + 아주 옅은 그림자"
  chip-select:             # 비율, 매체 선택
    off: "{colors.fill} / {colors.ink-2}"
    on: "{colors.blue} / #ffffff"
  tag:
    neutral: "{colors.fill} / {colors.mute}"
    blue: "{colors.blue-tint} / {colors.blue}"
    ok: "{colors.success-tint} / {colors.success}"
    bad: "{colors.danger-tint} / {colors.danger}"
    warn: "{colors.warning-tint} / {colors.warning}"
  verdict-card:            # 진단 결과 한 문장
    background: "{colors.blue}"
    text: "#ffffff"
    radius: "{rounded.hero}"
    padding: 32px (모바일 24px 22px)
  plan-card:
    radius: "{rounded.plan}"
    recommended: 2px border {colors.blue}
  kpi-tile:
    background: "{colors.fill-soft}"
    figure: 통과 {colors.blue}, 손실·위반 {colors.danger}
  cta-bar:                 # 제작 탭에서만 하단 고정
    background: card 94% + blur(12px)
    mobile: 하단 탭바 바로 위, 버튼이 폭을 채움
---

# 프로모션 광고 스튜디오 디자인 시스템

## Overview

마케터가 출근해서 여는 업무 도구다.
기준은 금융 앱처럼 차분하고 여유 있는 화면이다.
흰 바탕 위에 색은 블루 하나만 행동에 쓴다.

- **한 카드, 한 질문.** 카드마다 제목과 한 줄 설명을 두고, 그 아래에 입력이나 결과를 둔다.
- **한 화면, 하나의 파란 행동.** 그 화면에서 가장 중요한 버튼만 꽉 찬 블루로 칠한다.
- **여백이 먼저다.** 카드 안쪽 28px, 카드 사이 20px, 입력 묶음 사이 20px을 기본으로 한다.
- **문장은 마침표에서 끊는다.** 한 줄에 한 문장이 오도록 줄을 바꾼다.

## Colors

### Action
| 토큰 | 라이트 | 다크 | 쓰임 |
|---|---|---|---|
| `blue` | #3182f6 | #4c94ff | 주 행동 버튼, 선택된 칩, 포커스, 진단 결과 카드 |
| `blue-tint` | #e8f3ff | #1f2d44 | 보조 행동 버튼, 선택된 탭 바탕, 안내 배너 |

### Surface
`canvas`(흰 바탕) 위에 `card`(흰 카드 + 옅은 테두리)를 놓는다.
카드 안의 보조 정보는 `fill-soft` 박스에 넣는다.
입력칸, 칩, 보조 버튼은 `fill`로 채우고 테두리를 두지 않는다.
그림자는 세그먼트 선택 상태에만 아주 옅게 쓴다.

### Text
`ink`는 제목과 본문, `ink-2`는 라벨, `mute`는 설명과 메타 정보다.

### Semantic
상태는 항상 **글자와 색 태그**를 함께 쓴다.
- `success` 통과, 완료, 진행 가능
- `warning` 수정 권장, 보통
- `danger` 차단, 실패, 저조, 역마진, 판매가 하한 위반

`danger` 레드는 경고에만 쓴다.
행동 버튼에는 쓰지 않는다.

### Channel
매체 색은 기획안의 예산 배분 막대에만 쓴다.

## Typography

Noto Sans KR 하나만 쓴다.
굵기는 700(제목, 수치), 600(버튼, 탭, 태그), 500(라벨), 400(본문).
자간은 살짝 좁히고(-0.01em, 제목은 -0.02~-0.03em), 한글은 단어 단위로 줄바꿈(`word-break: keep-all`)한다.

| 역할 | 크기 | 메모 |
|---|---|---|
| 앱 제목 | clamp(24–32px) | |
| 진단 결과 | clamp(21–28px) | 블루 카드 위 흰 글자 |
| 카드 제목 | 20px | 모바일 18px |
| KPI 수치 | clamp(20–24px) | tabular-nums |
| 본문 | 16px / 1.65 | |
| 카드 안 문장 | 15px | |
| 라벨·설명·표 | 14px | |
| 태그 | 12px | |

### 문단 나누기
- AI가 쓴 긴 글(진단, 기획 의도, 리스크, 검수 이유, 학습 근거)은 `para()`로 렌더링한다. 마침표·물음표·느낌표 뒤 공백을 줄바꿈으로 바꾼다.
- 화면에 처음부터 있는 설명 문장은 시작할 때 `breakStatic()`이 같은 규칙으로 줄을 바꾼다.
- 숫자 안의 마침표(1.65, 4.5)는 뒤에 공백이 없어 바뀌지 않는다.
- 입력칸, 코드, 실행 명령은 바꾸지 않는다.

## Layout

### PC (761px 이상)
- 최대 너비 1200px, 좌우 여백 `max(5vw, 20px)`.
- 머리 → 안내 배너(필요할 때) → 알약형 탭 → 탭 내용.
- 제작·검수·성과 탭은 **입력 1.4fr | 결과 레일 1fr**, 사이 24px. 결과 레일은 sticky.

### 모바일 (760px 이하)
- 상단 탭 대신 **하단 탭바**: 진단 · 기획 · 제작 · 성과 · 더보기.
- 더보기는 바텀 시트로 연다 (검수, 행사·손익, 라이브러리, 브랜드 설정).
- 제작 탭의 실행 버튼은 하단 탭바 바로 위에 붙고, 버튼이 폭을 채운다.
- 진행 중인 액션 ID는 머리 아래 한 줄로 보여 준다.
- 모든 표는 가로 스크롤 상자 안에 둔다. 페이지 자체는 가로로 넘치지 않는다.

## Shapes

모서리는 크기에 비례한다.
태그 6 → 작은 버튼 10 → 입력 12 → 버튼·박스 14 → 타일 16 → 기획안 18 → 카드 20 → 결과 카드·시트 24 → 탭·칩 완전 둥글게.

## Components

### Buttons
| 종류 | 언제 | 예 |
|---|---|---|
| primary (블루) | 화면의 주 행동, 승인 후 실행 | 자동 진단 시작, 승인하고 생성 · 12크레딧 |
| tint (연블루) | 보조 행동 | 레퍼런스 검색 · 1크레딧, 생성 준비, 저장 |
| neutral (회색) | 그 밖의 행동 | 상태 확인, 결과 폴더 열기 |

높이 52px(작은 버튼 38px).
크레딧이 드는 동작은 **준비(0크레딧) → 확인 → 승인** 두 단계로 나누고, 버튼 라벨에 금액을 쓴다.

### Signature: 진단 결과 카드
블루 바탕에 한두 문장의 진단을 크게 쓰고, 그 아래 근거(사이트 본문 읽음 여부, 광고 수, 경쟁사 수)를 작게 쓴다.

### Signature: 기획안 카드
안 번호 또는 "AI 추천" 태그 → 안 이름 → 의도 → 매체 배분 막대 → 매체별 금액·이유, 타겟, 혜택, 카피, 리스크 → "이 안으로 제작" 버튼.
추천안은 2px 블루 테두리.

### Signature: 소재 카드
엔진 태그 + 액션 ID + 생성 시각 / 상태 태그 → 실제 비율 미리보기 → 카피 → 내려받기.

### 빈 상태
`fill-soft` 박스에 "무엇이 여기에 쌓이는지"와 "어떻게 채우는지"를 두 줄로 쓴다.

## Do's and Don'ts

### Do
- 입력은 라벨을 위에, 칸은 회색 채움으로.
- 카드 사이와 카드 안쪽에 충분한 여백을 둔다.
- 문장마다 줄을 바꾼다.
- 크레딧이 드는 버튼에는 금액을 라벨에 쓴다.
- 금지 표현이 있으면 생성 버튼 앞에서 막고, 어떤 단어인지 보여 준다.
- 외부에서 온 값(카피, 브랜드명, 검색 결과)은 항상 이스케이프해서 넣는다.

### Don't
- 한 화면에 꽉 찬 블루 버튼을 두 개 이상 두지 않는다.
- 레드를 행동 버튼에 쓰지 않는다.
- 입력칸에 진한 테두리를 두지 않는다.
- 큰 그림자, 그라데이션, 카드 왼쪽 강조선을 쓰지 않는다.
- 다른 회사의 로고·이름·고유 서체를 가져오지 않는다. 금융 앱의 정돈된 느낌만 참고한다.

## Responsive Behavior

| 너비 | 변화 |
|---|---|
| > 1000px | 입력 | 결과 레일 2열, 레일 sticky |
| ≤ 1000px | 1열로 쌓기, 레일 sticky 해제 |
| ≤ 760px | 하단 탭바와 더보기 시트, 카드 안쪽 여백 축소, SWOT 1열, 실행 버튼 폭 채움 |

터치 영역은 최소 44px(버튼 52px, 하단 탭 약 50px).
하단 고정 요소는 safe-area 여백을 더한다.

## Iteration Guide

1. 새 화면도 카드(`rounded.card`) + 제목 + 설명 + 입력/결과 구조를 따른다.
2. 새 색이 필요하면 의미부터 정한다. 행동이면 `blue`, 상태면 semantic 3종.
3. 새 탭을 만들면 PC 탭, 모바일 하단 탭바 또는 더보기 시트에 함께 넣는다.
4. AI가 쓴 문장은 `para()`로 넣는다.
5. 390px 폭에서 가로 스크롤이 생기지 않는지 확인한다.

## Known Gaps

- 앱 로고와 아이콘 세트가 없다. 하단 탭 아이콘은 선 아이콘 5개만 있다.
- 화면 전환 애니메이션은 색 전환(0.15s)만 있다.
- 고객사 브랜드 색으로 덮어쓰는 테마는 아직 없다.
