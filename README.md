# 상세페이지 자동 생성기 (Landing Page Generator)

AI가 제품 사진 한 장으로 **13개 섹션의 고전환 상세페이지**를 자동 생성하고, 브라우저에서 바로 편집할 수 있는 WYSIWYG 에디터입니다.

## 주요 기능

| 기능 | 설명 |
|------|------|
| **AI 자동생성** | 제품 사진 업로드 → Gemini Vision 분석 → 13섹션 카피 자동 작성 |
| **WYSIWYG 에디터** | 텍스트 클릭해서 바로 편집, 실시간 컬러/스타일 변경 |
| **섹션 재배열** | 드래그로 순서 변경, 섹션 숨기기/보이기 |
| **이미지 재생성** | 섹션별 제품 사진 업로드 → Gemini로 디자인 재생성 |
| **HTML/PNG 내보내기** | 완성된 페이지를 HTML 파일 또는 PNG로 저장 |
| **데스크탑 + 모바일** | 1200px 데스크탑 / 430px 모바일 두 버전 동시 생성 |

## 스크린샷

```
┌─────────────────────────────────────────────────────┐
│  🚀 AI 자동 생성  │ Minimal  Sales  Premium  Community │
├────────┬──────────────────────────┬─────────────────┤
│ 섹션   │                          │ 🎨 컬러         │
│ 목록   │   편집 가능한             │ Primary [####]  │
│ (드래그│   상세페이지 미리보기      │ Accent  [####]  │
│ 가능)  │                          │                 │
│ 01 Hero│                          │ 📐 선택 섹션    │
│ 02 Pain│                          │ 패딩 / 정렬     │
│ ...    │                          │                 │
└────────┴──────────────────────────┴─────────────────┘
```

## 빠른 시작

```bash
# 1. 의존성 설치
pip install -r requirements.txt

# 2. 환경변수 설정
cp .env.example .env
# .env에 GEMINI_API_KEY 입력

# 3. 웹 에디터 실행
python app.py

# 브라우저에서 http://localhost:5000 접속
```

## 파이프라인

### 웹 에디터 (권장)
```
제품 사진 업로드
    ↓
Gemini Vision → 제품 분석
    ↓
13섹션 카피 자동 생성
    ↓
브라우저에서 WYSIWYG 편집
    ↓
HTML / PNG 내보내기
```

### CLI (배치 생성)
```bash
# 데스크탑 (1200px)
python scripts/generate_page.py

# 모바일 (430px)
python scripts/generate_page.py --mobile

# 이미지 생성 스킵 (스티칭만)
python scripts/generate_page.py --skip
```

## 에이전트 구성

| 에이전트 | 모델 | 역할 |
|----------|------|------|
| `01-intake` | Haiku | 제품 정보 수집 및 검증 |
| `02-research` | Sonnet | 타겟/페인포인트 심층 분석 |
| `03-copy` | Sonnet | 13섹션 판매 카피라이팅 |
| `04-design-direction` | Haiku | 데스크탑 스타일 프리셋 결정 |
| `05-prompt-generator` | Sonnet | 이미지 생성 프롬프트 작성 |
| `06-mobile-design` | Haiku | 모바일 430px 레이아웃 결정 |

## 13개 섹션 구조

| # | 섹션 | 데스크탑 | 모바일 | 목적 |
|---|------|:--------:|:------:|------|
| 01 | Hero | 800px | 700px | 첫인상, CTA |
| 02 | Pain | 600px | 900px | 공감 유발 |
| 03 | Problem | 500px | 750px | 원인 제시 |
| 04 | Story | 700px | 900px | Before→After |
| 05 | Solution | 400px | 500px | 제품 소개 |
| 06 | How It Works | 600px | 1000px | 프로세스 |
| 07 | Social Proof | 800px | 1200px | 후기/증거 |
| 08 | Authority | 500px | 700px | 신뢰 구축 |
| 09 | Benefits | 700px | 1000px | 혜택/보너스 |
| 10 | Risk Removal | 500px | 750px | 환불/FAQ |
| 11 | Comparison | 400px | 600px | 최종 대비 |
| 12 | Target Filter | 400px | 600px | 적합성 체크 |
| 13 | Final CTA | 600px | 700px | 행동 유도 |

## 파일 구조

```
landing-page-generator/
├── app.py                    # Flask 웹 에디터 서버
├── SKILL.md                  # Claude Code 스킬 정의
├── CLAUDE.md                 # 프로젝트 가이드
├── requirements.txt
│
├── agents/                   # AI 에이전트 정의
│   ├── 01-intake.md
│   ├── 02-research.md
│   ├── 03-copy.md
│   ├── 04-design-direction.md
│   ├── 05-prompt-generator.md
│   └── 06-mobile-design.md   # 모바일 전용
│
├── scripts/
│   ├── generate_page.py      # CLI 파이프라인 (--mobile, --skip)
│   ├── gemini_api.py         # 이미지 생성 API
│   └── stitch_images.py      # 섹션 이미지 스티칭
│
├── templates/
│   └── index.html            # WYSIWYG 에디터 UI
│
├── references/               # 디자인/카피 가이드
│   ├── design-specs.md
│   ├── mobile-design-specs.md
│   └── ...
│
└── output/                   # 생성 결과물 (gitignore)
    ├── sections/             # 데스크탑 섹션 PNG
    ├── mobile/               # 모바일 섹션 PNG
    ├── final_page.png
    └── final_page.pdf
```

## 배포

### Synology NAS (권장)
```bash
# Docker 사용
docker compose up -d

# 또는 Python 직접 실행
python app.py  # http://NAS_IP:5000
```

### 환경변수

```env
GEMINI_API_KEY=your_gemini_api_key_here   # aistudio.google.com
OPENAI_API_KEY=your_openai_api_key_here   # platform.openai.com (선택)
```

## 기술 스펙

| 항목 | 데스크탑 | 모바일 |
|------|----------|--------|
| 이미지 너비 | 1200px | 430px |
| 총 높이 | ~7,000px | ~10,100px |
| 이미지 생성 | Gemini / Pollinations | Gemini / Pollinations |
| 웹 프레임워크 | Flask 3.0 | Flask 3.0 |
| 이미지 처리 | Pillow | Pillow |

## 라이선스

MIT License
