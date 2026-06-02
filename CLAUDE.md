# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**상세페이지 자동 생성기** - 제품/서비스 정보를 입력받아 13개 섹션의 고전환 한국어 상세페이지(랜딩페이지)를 Gemini API로 자동 생성합니다. 데스크탑(1200px)과 모바일(430px) 두 버전을 지원합니다.

---

## Development Commands

```bash
# 의존성 설치
pip install -r requirements.txt

# 데스크탑 상세페이지 생성 (1200px)
python3 scripts/generate_page.py

# 모바일 상세페이지 생성 (430px)
python3 scripts/generate_page.py --mobile

# 이미지 생성 없이 스티칭만 (기존 섹션 이미지 재활용)
python3 scripts/generate_page.py --skip
python3 scripts/generate_page.py --mobile --skip

# 출력 디렉토리 지정
python3 scripts/generate_page.py --output my_project

# API 연결 테스트
python3 scripts/gemini_api.py

# 섹션 이미지 스티칭만 (수동)
python3 scripts/stitch_images.py output/sections output/final_page.png
```

---

## Architecture

### Pipeline Flow

```
[데스크탑]
Product Brief → Research → Copy → Design Direction → Gemini Prompts → 13 Images (1200px) → PNG/PDF

[모바일]
Product Brief → Research → Copy → Design Direction → Mobile Design → Gemini Prompts → 13 Images (430px) → PNG/PDF
```

### Key Files

```
landing-page-generator/
├── SKILL.md                      # 메인 오케스트레이터 (스킬 정의, 실행 흐름)
├── CLAUDE.md                     # 이 파일
│
├── agents/                       # 서브에이전트 (단계별 처리)
│   ├── 01-intake.md             # 입력 수집 & 검증          → output/structured_brief.json
│   ├── 02-research.md           # 타겟/페인포인트 리서치     → output/research_output.json
│   ├── 03-copy.md               # 13섹션 카피라이팅          → output/copy_output.json
│   ├── 04-design-direction.md   # 데스크탑 디자인 방향 설정  → output/design_direction.json
│   ├── 05-prompt-generator.md   # Gemini 이미지 프롬프트 생성 → output/gemini_prompts.json
│   └── 06-mobile-design.md      # 모바일 430px 레이아웃 결정 → output/mobile_design.json
│
├── scripts/
│   ├── generate_page.py         # 전체 파이프라인 실행 (--mobile, --skip, --output 지원)
│   ├── gemini_api.py            # Gemini API 호출
│   └── stitch_images.py         # 이미지 수직 스티칭 → PNG/PDF
│
├── references/                   # 참조 문서
│   ├── 13-section-guide.md      # 13섹션 상세 가이드
│   ├── copy-patterns.md         # 카피 작성 패턴
│   ├── design-specs.md          # 데스크탑 디자인 스펙
│   ├── mobile-design-specs.md   # 모바일 UX 스펙 (430px)
│   ├── gemini-prompt-patterns.md # Gemini 프롬프트 패턴
│   └── diagram-style-preset.md  # 다이어그램 스타일 프리셋
│
└── output/                       # 생성 결과물 (gitignore 권장)
    ├── structured_brief.json
    ├── research_output.json
    ├── copy_output.json
    ├── design_direction.json
    ├── gemini_prompts.json
    ├── sections/                 # 데스크탑 섹션 PNG 13장 (1200px)
    ├── final_page.png            # 데스크탑 최종 결과
    ├── final_page.pdf
    ├── preview.png               # 2000px 미리보기
    └── mobile/                   # 모바일 파이프라인 출력
        ├── mobile_design.json
        ├── gemini_prompts_mobile.json
        ├── sections/             # 모바일 섹션 PNG 13장 (430px)
        ├── final_page_mobile.png # 모바일 최종 결과
        └── final_page_mobile.pdf
```

---

## Technical Specs

| 항목 | 데스크탑 | 모바일 |
|------|----------|--------|
| 이미지 너비 | **1200px (고정)** | **430px (고정)** |
| 총 높이 | ~7,000px | ~10,100px |
| 레이아웃 | 멀티 컬럼 | 단일 컬럼 |
| API | Gemini 3 Pro | Gemini 3 Pro |
| 출력 | PNG, PDF | PNG, PDF |
| API 딜레이 | 섹션 간 3초 | 섹션 간 3초 |

---

## 13 Section Structure

| # | 섹션 | 데스크탑 | 모바일 | 핵심 요소 |
|---|------|:--------:|:------:|-----------|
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

---

## Environment Variables

`.env` 파일에 설정:

```
GEMINI_API_KEY=your_api_key_here
```

---

## Customization

1. **샘플 제품 정보 변경**: `scripts/generate_page.py`의 `create_sample_brief()` 수정
2. **카피 방향 변경**: `agents/03-copy.md` 수정
3. **디자인 스타일 변경**: `agents/04-design-direction.md` 또는 `references/design-specs.md` 수정
4. **모바일 레이아웃 변경**: `agents/06-mobile-design.md` 또는 `references/mobile-design-specs.md` 수정
5. **Gemini 프롬프트 패턴 변경**: `agents/05-prompt-generator.md` 수정

---

## Important Notes

- **한글 텍스트 렌더링**: Gemini가 한글을 잘 렌더링하지만, 복잡한 텍스트는 후보정 필요할 수 있음
- **API 레이트 리밋**: 섹션 간 3초 딜레이 적용 (13섹션 × 3초 = 약 39초 소요)
- **스타일 일관성**: 모든 프롬프트에 동일한 스타일 앵커 포함하여 13장 색상/분위기 통일
- **모바일 높이 자동 조정**: `copy_output.json`의 항목 수(pain_points, steps 등)에 따라 섹션 높이 동적 확장

---

## ⚠️ 필수 준수 사항 (Critical Requirements)

### 1. 이미지 너비 고정 (Dimension Lock)

- **데스크탑: 정확히 1200px (절대 변경 금지)**
- **모바일: 정확히 430px (절대 변경 금지)**
- Gemini API가 정확한 픽셀 크기를 보장하지 않으므로 `stitch_images.py`에서 자동 리사이즈
- 모든 섹션이 동일한 너비여야 스티칭 시 좌우 정렬 일관됨

### 2. 실사 사진 스타일 (Photography Style)

- **일러스트/만화/카툰 스타일 절대 금지**
- 사람 등장 시: 실제 인물 사진 스타일 (리얼리스틱)
- 참조 스타일: 설화수, 이니스프리, 라네즈 광고 품질
- 모든 프롬프트에 `PHOTOGRAPHY STYLE (MANDATORY)` 섹션 포함

### 3. 풀 블리드 (Full Bleed)

- 섹션 배경은 좌우 마진 없이 전체 너비 채움
- 내부 콘텐츠 패딩: 데스크탑 48px / 모바일 20px

### 4. 모바일 단일 컬럼 (Mobile Single Column)

- 모바일(430px)은 **반드시 단일 컬럼** 레이아웃
- 예외: Comparison(11), Target Filter(12) 섹션만 2열 허용 (각 215px)
- 버튼 최소 높이: 52px (터치 타겟 기준)
