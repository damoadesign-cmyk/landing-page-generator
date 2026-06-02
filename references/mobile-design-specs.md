# 모바일 상세페이지 UX 스펙

## 기본 캔버스

| 항목 | 값 |
|------|-----|
| 너비 | **430px (고정 - iPhone 14 Pro Max 기준)** |
| 총 높이 | ~10,100px (13개 섹션 합산) |
| 포맷 | PNG (섹션별) → PDF/PNG (최종) |
| 배경 기준 | sRGB |

> 430px는 국내 최다 보유 기종(iPhone 14/15 Pro Max) 기준. 작은 기기에서도 축소 표시되어 문제없음.

---

## 섹션별 높이 & 레이아웃 방식

| # | 섹션 | 높이 | 레이아웃 방식 |
|---|------|------|--------------|
| 01 | Hero | 700px | 풀스크린, 헤드라인 중앙 + 하단 풀너비 CTA |
| 02 | Pain | 900px | 카드 세로 스택 (1열) |
| 03 | Problem | 750px | 훅 문구 상단 + 이유 카드 세로 나열 |
| 04 | Story | 900px | Before → After 세로 흐름 (화살표 가운데) |
| 05 | Solution | 500px | 중앙 정렬, 제품명 크게 |
| 06 | How It Works | 1000px | 단계 세로 스택, 번호원 + 세로 연결선 |
| 07 | Social Proof | 1200px | 통계 바 상단 + 후기 카드 세로 스택 |
| 08 | Authority | 700px | 프로필 사진 상단, 이력 하단 |
| 09 | Benefits | 1000px | 혜택 목록 → 보너스 목록 세로 |
| 10 | Risk Removal | 750px | 보증 배지 상단 + FAQ 아코디언 |
| 11 | Comparison | 600px | 2열 압축 (215px × 2) |
| 12 | Target Filter | 600px | 2열 압축 (215px × 2) |
| 13 | Final CTA | 700px | 풀 그라데이션, 가격 크게, 풀너비 버튼 |

---

## 타이포그래피

```
Hero Headline:     36-42px  Bold      행간 1.2
Section Headline:  28-32px  Bold      행간 1.3
Subheadline:       18-22px  SemiBold  행간 1.4
Body Text:         16px     Regular   행간 1.7
Caption / Label:   13-14px  Medium    행간 1.5
CTA Button Text:   18px     Bold
```

> 모바일 최소 가독 폰트: 14px. 본문 16px 이상 필수.

---

## 컴포넌트 스펙

### CTA 버튼
```
기본 버튼:
- 너비: 390px (좌우 20px 패딩 제외 풀너비)
- 높이: 56px
- 폰트: 18px Bold
- Border-radius: 12px
- 그림자: 0 4px 12px rgba(0,0,0,0.2)

스티키 CTA 바 (섹션 이미지 최하단):
- 너비: 430px (풀블리드)
- 높이: 72px (safe area 포함)
- 버튼 높이: 52px
- 배경: 반투명 frosted glass 또는 단색
```

### 카드 (Pain, Social Proof)
```
- 너비: 390px (좌우 20px 패딩)
- 패딩: 20px 내부
- Border-radius: 16px
- Border: 1px solid #E5E7EB
- Shadow: 0 2px 8px rgba(0,0,0,0.06)
- 카드 간격: 16px
```

### 숫자/통계 배지 (Social Proof)
```
- 숫자: 40-48px Bold
- 레이블: 14px Regular
- 3개 가로 배치 (각 143px)
- 배경: primary tint
```

### 비교 테이블 (Comparison, Target Filter)
```
- 전체 너비: 430px
- 각 열: 215px
- 헤더 배경: 좌=연한 빨강, 우=연한 초록
- 항목 폰트: 15px
- 행 높이: 40px
```

---

## 레이아웃 원칙

### 여백 시스템
```
좌우 패딩 (섹션 내부):  20px
섹션 상하 패딩:         52-64px
카드 내부 패딩:         20px
요소 간격:              16px (기본), 24px (섹션 내 그룹 간)
```

### 정렬
```
- 헤드라인: 중앙 정렬 (Hero, CTA) / 좌측 정렬 (본문 섹션)
- CTA 버튼: 항상 중앙 (풀너비)
- 아이콘 + 텍스트: 좌측 정렬
- 통계 숫자: 중앙 정렬
```

### 시각 계층
```
1순위 (가장 크게/진하게): 섹션 헤드라인
2순위: 서브헤드라인, CTA 버튼
3순위: 본문, 리스트 항목
4순위: 캡션, 레이블, 보조 설명
```

---

## 스타일 프리셋별 모바일 조정

### Minimal (모바일)
```
- 여백 넉넉하게
- 아이콘 32px (데스크탑 48px에서 축소)
- 그림자 약하게
- 배경: 흰색/연한 회색 교차
```

### Sales (모바일)
```
- 긴급성 배지: 좌우 꽉 차는 상단 바로 처리
- 강조색 더 진하게 (작은 화면에서 눈에 잘 띄게)
- 숫자 카운트다운: 섹션 최상단 고정 바
```

### Premium (모바일)
```
- 골드 액센트 선명하게 (작은 화면에서 섬세함이 날아가므로)
- 사진 섹션 높이 더 크게 (Authority 750px → 800px)
- 텍스트 넉넉한 여백
```

### Community (모바일)
```
- 둥근 요소(border-radius 20px+) 강조
- 후기 카드에 아바타 사진 크게 (64px)
- 친근한 이모지 배지 허용
```

---

## 이미지 생성 시 Gemini 프롬프트 핵심 제약

```
=== MOBILE CRITICAL REQUIREMENTS ===
1. EXACT WIDTH: 430px — NEVER wider or narrower
2. SINGLE COLUMN: All content in one vertical column, NO side-by-side layout
   (Exception: Comparison/Target sections can use 2 compressed columns)
3. TOUCH TARGETS: All buttons minimum 52px height, 390px width
4. SIDE PADDING: 20px on each side (content area = 390px)
5. FULL BLEED: Section backgrounds fill all 430px edge to edge
6. FONT MINIMUM: No text smaller than 13px
7. PHOTOGRAPHY STYLE: REALISTIC PHOTOGRAPHY, not illustrations
```

---

## 파일 출력 구조

```
output/
├── sections/              ← 데스크탑 1200px
│   ├── 01_hero.png
│   └── ...
├── final_page.png
├── final_page.pdf
│
└── mobile/
    ├── sections/          ← 모바일 430px
    │   ├── 01_hero.png
    │   └── ...
    ├── final_page_mobile.png
    └── final_page_mobile.pdf
```
