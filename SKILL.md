---
name: landing-page-generator
description: |
  한국어 상세페이지(랜딩페이지) 자동 생성 스킬. 제품/서비스 정보를 입력받아
  13개 섹션의 고전환 상세페이지를 생성합니다. Gemini API로 섹션별 이미지를
  생성하고 최종 PNG/PDF로 출력합니다. 데스크탑(1200px)과 모바일(430px) 동시 지원.

  Use when: 상세페이지, 랜딩페이지, 제품 소개 페이지, 판매 페이지 생성 요청 시
model: sonnet
tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - Grep
  - Task
  - AskUserQuestion
---

# 상세페이지 생성기 (Landing Page Generator)

## 개요
제품/서비스 정보를 기반으로 고전환 상세페이지를 자동 생성하는 스킬입니다.
데스크탑(1200px)과 모바일(430px) 두 버전을 각각 생성합니다.

---

## 실행 흐름

### 데스크탑 파이프라인 (1200px)

```
[입력] 제품/서비스 정보
         ↓
[Step 1] 입력 수집        agents/01-intake.md          → output/structured_brief.json
         ↓
[Step 2] 타겟 리서치      agents/02-research.md         → output/research_output.json
         ↓
[Step 3] 13섹션 카피      agents/03-copy.md             → output/copy_output.json
         ↓
[Step 4] 디자인 방향      agents/04-design-direction.md → output/design_direction.json
         ↓
[Step 5] Gemini 프롬프트  agents/05-prompt-generator.md → output/gemini_prompts.json
         ↓
[Step 6] 이미지 생성      scripts/gemini_api.py          → output/sections/*.png (13장)
         ↓
[Step 7] 이미지 스티칭    scripts/stitch_images.py       → output/final_page.png / .pdf
```

### 모바일 파이프라인 (430px) — Step 4 이후 분기

```
output/design_direction.json + output/copy_output.json
         ↓
[Step 4-M] 모바일 디자인  agents/06-mobile-design.md    → output/mobile_design.json
         ↓
[Step 5-M] 모바일 프롬프트 agents/05-prompt-generator.md (mobile mode)
                                                        → output/gemini_prompts_mobile.json
         ↓
[Step 6-M] 이미지 생성    scripts/gemini_api.py (430px)  → output/mobile/sections/*.png
         ↓
[Step 7-M] 이미지 스티칭  scripts/stitch_images.py       → output/mobile/final_page_mobile.png / .pdf
```

---

## 에이전트 역할 요약

| 순서 | 파일 | 모델 | 역할 |
|------|------|------|------|
| 1 | `agents/01-intake.md` | Haiku | 제품 정보 수집 및 검증 |
| 2 | `agents/02-research.md` | Sonnet | 타겟 심층 분석, 메시지 프레임 설계 |
| 3 | `agents/03-copy.md` | Sonnet | 13섹션 판매 카피 작성 |
| 4 | `agents/04-design-direction.md` | Haiku | 데스크탑 비주얼 톤 & 스타일 결정 |
| 4-M | `agents/06-mobile-design.md` | Haiku | 모바일 430px 레이아웃 결정 |
| 5 | `agents/05-prompt-generator.md` | Sonnet | Gemini 이미지 프롬프트 생성 |
| 6 | `scripts/gemini_api.py` | Gemini 3 Pro | 섹션별 이미지 생성 |
| 7 | `scripts/stitch_images.py` | Python | 이미지 스티칭 → PNG/PDF |

---

## 필수 입력 정보

| 필드 | 설명 | 예시 |
|------|------|------|
| product_name | 제품/서비스명 | "AI 마케팅 자동화 툴" |
| one_liner | 한 줄 정의 | "광고비 50% 절감하는 AI 마케팅" |
| target_audience | 핵심 타겟 | "월 광고비 100만원 이상 쓰는 스마트스토어 셀러" |
| main_problem | 해결하는 핵심 문제 | "광고 최적화에 하루 2시간 소비" |
| key_benefit | 핵심 혜택 | "AI가 24시간 자동 최적화, 광고비 50% 절감" |
| price | 가격 | "월 99,000원 (정가 199,000원)" |
| urgency | 한정 요소 | "선착순 100명 50% 할인" |

## 선택 입력 정보

| 필드 | 설명 |
|------|------|
| testimonials | 고객 후기 (있으면 Section 07에 반영) |
| creator_bio | 제작자 소개 (Section 08) |
| bonus_items | 보너스 구성 (Section 09) |
| guarantee | 환불/보장 정책 (Section 10) |
| faq | FAQ 항목 (Section 10) |
| brand_color | 브랜드 컬러 hex (없으면 스타일 프리셋 기본값 사용) |

---

## 13개 섹션 구조

상세 가이드: [references/13-section-guide.md](references/13-section-guide.md)

| # | 섹션명 | 데스크탑 높이 | 모바일 높이 | 핵심 요소 |
|---|--------|:------------:|:-----------:|-----------|
| 01 | Hero | 800px | 700px | 헤드라인, CTA, 긴급성 배지 |
| 02 | Pain | 600px | 900px | 페인포인트 3-4개 |
| 03 | Problem | 500px | 750px | 진짜 원인, 구조적 문제 |
| 04 | Story | 700px | 900px | Before→After 변화 |
| 05 | Solution | 400px | 500px | 제품 한 줄 정의 |
| 06 | How It Works | 600px | 1000px | 단계별 프로세스 |
| 07 | Social Proof | 800px | 1200px | 후기, 수치 |
| 08 | Authority | 500px | 700px | 제작자 소개 |
| 09 | Benefits | 700px | 1000px | 혜택, 보너스 |
| 10 | Risk Removal | 500px | 750px | 환불 정책, FAQ |
| 11 | Comparison | 400px | 600px | Before/After 대비 |
| 12 | Target Filter | 400px | 600px | 추천/비추천 대상 |
| 13 | Final CTA | 600px | 700px | 최종 CTA |
| | **합계** | **~7,000px** | **~10,100px** | |

---

## 사용 방법

### 1. 정보 수집 대화
```
사용자: 상세페이지 만들어줘
→ 01-intake 에이전트가 필수 정보 7가지 순차 질문
```

### 2. 전체 프로세스 자동 실행
정보 수집 완료 후 자동으로 Step 2~7 순차 실행

### 3. 실행 명령어
```bash
# 데스크탑 생성 (1200px)
python3 scripts/generate_page.py

# 모바일 생성 (430px)
python3 scripts/generate_page.py --mobile

# 이미지 생성 없이 스티칭만 (기존 sections/ 재활용)
python3 scripts/generate_page.py --skip
python3 scripts/generate_page.py --mobile --skip

# 출력 디렉토리 지정
python3 scripts/generate_page.py --output my_project
```

### 4. 출력 파일 구조
```
output/
├── structured_brief.json       ← Step 1 출력
├── research_output.json        ← Step 2 출력
├── copy_output.json            ← Step 3 출력
├── design_direction.json       ← Step 4 출력
├── gemini_prompts.json         ← Step 5 출력 (데스크탑)
├── sections/                   ← Step 6 출력 (1200px PNG 13장)
│   ├── 01_hero.png
│   └── ... 13_final_cta.png
├── final_page.png              ← Step 7 최종 결과
├── final_page.pdf
├── preview.png                 ← 2000px 미리보기
│
└── mobile/                     ← 모바일 파이프라인 출력
    ├── mobile_design.json      ← Step 4-M 출력
    ├── gemini_prompts_mobile.json ← Step 5-M 출력
    ├── sections/               ← Step 6-M 출력 (430px PNG 13장)
    │   ├── 01_hero.png
    │   └── ... 13_final_cta.png
    ├── final_page_mobile.png   ← Step 7-M 최종 결과
    └── final_page_mobile.pdf
```

---

## 기술 스펙

| 항목 | 데스크탑 | 모바일 |
|------|----------|--------|
| 이미지 너비 | 1200px (고정) | 430px (고정) |
| 총 높이 | ~7,000px | ~10,100px |
| 레이아웃 | 멀티 컬럼 | 단일 컬럼 |
| API | Gemini 3 Pro | Gemini 3 Pro |
| 스크립트 | Python / Pillow | Python / Pillow |

---

## 참조 문서

| 문서 | 용도 |
|------|------|
| [references/13-section-guide.md](references/13-section-guide.md) | 13섹션 상세 가이드 |
| [references/copy-patterns.md](references/copy-patterns.md) | 카피 작성 패턴 |
| [references/design-specs.md](references/design-specs.md) | 데스크탑 디자인 스펙 |
| [references/mobile-design-specs.md](references/mobile-design-specs.md) | 모바일 UX 스펙 |
| [references/gemini-prompt-patterns.md](references/gemini-prompt-patterns.md) | Gemini 프롬프트 패턴 |
| [references/diagram-style-preset.md](references/diagram-style-preset.md) | 다이어그램 스타일 프리셋 |
