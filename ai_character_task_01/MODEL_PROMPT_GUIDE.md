# [가이드] 패션 쇼핑몰 가상 모델 이미지 생성 프롬프트 매뉴얼

이 문서는 제공된 영문 고해상도 멀티 모듈 통합 프로덕션 프롬프트의 작동 원리, 세부 구조 분석 및 생성형 AI 도구에서의 구체적인 사용 방법을 안내하기 위해 작성되었습니다.

---

## 1. 가상 모델 '세나(Sena)' 원본 프롬프트 (JSON 데이터)

```json
{
  "meta_instruction": "Create a comprehensive, hyper-detailed multi-module character production setting sheet layout in a single image frame, designed for movie/gaming industry pipelines.",
  "character": {
    "name": "Sena",
    "nationality": "Korean",
    "age": 24,
    "height_cm": 165,
    "profile": "A rising multi-talented global entertainer active in music, acting, and variety shows. Known for her bright, kind-hearted, and highly approachable charm that perfectly blends natural youthful innocence with clean, professional star quality."
  },
  "visual_spec": {
    "hair": "Long silky straight natural rich black hair, styled with light airy see-through bangs framing her face beautifully.",
    "face": "Clear, smooth, ultra-glowing glass skin, big warm welcoming puppy-like eyes with deep brown irises, natural light pink glossy lipstick, and subtle matching peach-pink blush.",
    "physique": "Petite, perfectly proportioned, slender yet healthy silhouette, radiating a youthful, cheerful, and highly friendly energy.",
    "expression": "Bright, gentle, friendly smile, warm inviting eyes full of genuine expression and positive emotion."
  },
  "sheet_layout_modules": {
    "overall_layout": "A structured multi-panel master production infographic sheet on a single horizontal canvas, containing distinct sections with clear partitions, text annotation mockups, and precise layout grids as seen in industry character model sheets.",
    "module_1_turnaround_sheet": {
      "title": "FULL BODY STANDING TURNAROUND",
      "layout": "A sequential multi-frame standing lineup arranged horizontally across the center top panel.",
      "views": [
        "Neat crisp front view",
        "3/4 front profile view",
        "Direct side profile view",
        "Straight back view with hair flowing naturally",
        "3/4 back profile view"
      ],
      "pose": "Neutral elegant standing pose, arms relaxed by sides, maintaining consistent proportions across all angles."
    },
    "module_2_head_study": {
      "title": "HEAD STUDY & EXPRESSIONS",
      "layout": "A 2x3 or 1x6 clean grid matrix of close-up headshots demonstrating diverse emotional ranges and technical angles.",
      "angles_and_expressions": [
        "Front view with a standard gentle smile",
        "3/4 view with a warm friendly gaze",
        "Side profile showing facial structure and jawline",
        "Looking down with soft, contemplative expression",
        "Looking up with bright, hopeful eyes",
        "Dynamic angle with a cheerful, expressive laugh"
      ]
    },
    "module_3_cinematic_portrait": {
      "title": "CINEMATIC PORTRAIT / HERO SHOT",
      "layout": "A large, high-impact emotional close-up feature box on the side of the sheet.",
      "description": "An intimate, deep emotional chest-up portrait capturing Sena's true essence. Features an artistic shallow depth-of-field, glowing skin texture, high-fidelity hair strands catching light, and an authentic, captivating gaze directly into the camera."
    },
    "module_4_wardrobe_breakdown": {
      "title": "WARDROBE BREAKDOWN & ROLES",
      "layout": "A bottom-row display of distinct full-body fashion thumbnails demonstrating versatile styling options.",
      "wardrobe_options": [
        {
          "style": "01_Signature Stage Look (Pure Bloom)",
          "description": "Lovely soft pastel lavender cropped knitted cardigan with refined silver buttons, high-waist white pleated tennis skirt, finished with knee-high warm ivory leather boots."
        },
        {
          "style": "02_Casual Campus / Off-Duty",
          "description": "Oversized cozy pastel pink hoodie, relaxed light wash denim shorts, premium white canvas sneakers paired with high white socks."
        },
        {
          "style": "03_Broadcast / Reporter Look",
          "description": "Polished light blue button-up shirt, clean elegant ivory midi pencil skirt, professional look holding a broadcast microphone."
        },
        {
          "style": "04_Cosplay Hobby / Alternative",
          "description": "Feminine, intricate anime-inspired navy blue and white tactical school-idol dress with golden trim and matching lace-up boots."
        }
      ]
    },
    "module_5_height_scale": {
      "title": "HEIGHT SCALE / MEASUREMENT",
      "description": "A vertical ruler grid measuring from 0cm to 180cm, with a clean full-body silhouette graphic placed next to it to clearly mark Sena's precise height at 165cm."
    },
    "module_6_production_annotations": {
      "title": "TEXT ANNOTATIONS & BRANDING",
      "elements": [
        "Large minimalist typography title stating 'SENA 세나' with subtitles like 'KOREAN IDOL • ACTRESS • ENTERTAINER'",
        "Profile blocks detailing Age, Height, Nationality, Personality (ENFP), and Skills",
        "Fine print production text headers such as 'CONFIDENTIAL - FOR PRODUCTION USE ONLY', 'VISUAL KEY', and 'PRODUCTION NOTES' along the bottom and side borders"
      ]
    }
  },
  "render_quality_and_environment": {
    "background": "Minimal clean soft warm off-white studio backdrop with gentle, realistic soft shadows on the floor.",
    "lighting": "Diffused soft natural day-lighting, low contrast studio lighting setup, delicate cinematic focus to enhance realism.",
    "resolution_and_fidelity": "8k UHD, ultra-photorealistic rendering, high-fidelity clothing textures showing delicate cotton knit loops and fabric grain, crisp facial definition, warm color science with balanced color swatches at the footer."
  }
}
```

---

## 2. 프롬프트 세부 구조 분석

이 프롬프트는 일반적인 단선형 문장 나열 방식이 아닌, **영화/게임 캐릭터 제작 파이프라인(Character Production Sheet) 스타일**을 차용하여 AI 모델의 구조 왜곡을 방지하도록 고도로 구조화되어 있습니다.

### 1) Meta Instruction & Character (메타 지시어 & 캐릭터 설정)
AI에게 단순 이미지가 아닌 복잡한 인포그래픽 시트를 제작하라고 명령하며, 캐릭터의 나이, 국적, 성격적 배경(Persona)을 지정합니다. 이는 단순 3D 그래픽 느낌을 넘어 고유한 눈빛과 살아있는 인상을 부여하는 토대가 됩니다.

### 2) Visual Spec (시각적 세부 명세)
머리카락의 세세한 텍스처(silky straight), 피부의 상태(glass skin), 립스틱의 컬러 및 질감(glossy lipstick), 성격적 온도가 배어 나오는 표정(friendly smile, warm inviting eyes) 등을 미시적으로 제어합니다.

### 3) Sheet Layout Modules (레이아웃 분할 제어)
하나의 이미지 내에 복수의 정보를 구조화하여 렌더링하는 핵심 영역입니다.
*   **Module 1 (Turnaround)**: 옷의 전체 핏과 재단을 다각도로 볼 수 있도록 수평으로 배치된 5개 정렬 뷰(정면, 3/4 정면, 측면, 후면, 3/4 후면)를 생성합니다.
*   **Module 2 (Head Study)**: 다양한 각도와 감정 변화가 녹아 있는 6개 영역으로 나눈 그리드 클로즈업 컷을 구성합니다.
*   **Module 3 (Cinematic Portrait)**: 아웃포커싱이 극대화된 대형 메인 감성 포트레이트를 측면에 배치합니다.
*   **Module 4 (Wardrobe Breakdown)**: 하단 영역에 4가지 다른 의상 스타일링 썸네일을 시각화하여 패션몰 전용 피팅 가이드를 정밀 완성합니다.
*   **Module 5 & 6 (Scale / Annotation)**: 실제 눈금자와 텍스트 디자인을 배치하여 프로덕션 기획서의 완성도를 더합니다.

### 4) Render Quality (렌더링 품질 제어)
카메라 초점(cinematic focus), 스튜디오 조명 상태(diffused soft natural day-lighting), 해상도(8k UHD), 그리고 옷감의 미세한 직조 표현(cotton knit loops)을 지시하여 실사 수준의 결과물을 확보합니다.

---

## 3. 생성형 AI 도구 사용 방법 가이드

### 1) 사용 가능한 AI 도구 권장 설정
*   **ChatGPT (DALL-E 3)**: 복잡한 텍스트 지시 준수력이 탁월하므로 위 JSON 코드를 **있는 그대로 전체 복사하여 대화창에 바로 입력**하는 것이 가장 좋습니다.
*   **Midjourney / Stable Diffusion**: JSON 포맷의 복잡성으로 인해 아래와 같이 핵심만 모아 압축한 **단락식 결합 텍스트 프롬프트**로 변환하여 사용하기를 권장합니다.

### 2) 미드저니/SD 전환용 단락식 프롬프트
> **MIdjourney / SD Prompt:**
> A comprehensive multi-module character production setting sheet of Sena, a 24yo Korean female fitting model with long silky straight black hair, see-through bangs, glowing glass skin, and a bright friendly smile. Minimal clean off-white studio background. The layout consists of: 1) a horizontal full-body standing turnaround showing front, 3/4 front, side, and back views; 2) a head study grid of 6 different facial expressions; 3) a cinematic emotional close-up portrait on the side; 4) a bottom row showing 4 distinct wardrobe variations including lavender knit cardigan with white pleated skirt and oversized pink hoodie. Rendered in 8k UHD, ultra-photorealistic, soft diffused daylighting, delicate cinematic focus, high clothing textile fidelity showing delicate fabric grain. --ar 16:9 --v 6.0

### 3) 실무 적용 시 주의 사항
*   **텍스트 일치**: 생성 툴의 특성에 따라 'SENA'와 같은 텍스트 브랜딩 영역에서 오타가 발생할 수 있습니다. 텍스트 레이아웃을 완전히 지우고 싶다면 `Module 6` 영역을 삭제하고 `"No text or watermarks inside the image"`를 명시하여 이미지를 정교화할 수 있습니다.
*   **일관성 유지**: 의상 갈아입히기를 수행할 때에는 `Module 4`의 Wardrobe 영역만 원하는 스타일의 명세(소재, 컬러, 핏)로 변경하여 재생성을 시도하십시오.
