# [가이드] 브랜드 마스코트 캐릭터 디자인 이미지 생성 프롬프트 매뉴얼

이 문서는 패션 모델 '세나(Sena)'의 멀티 모듈 통합 프로덕션 프롬프트 포맷과 레이아웃(그리드, 턴어라운드, 표정, 포트레이트 등)을 100% 동일하게 계승하여 설계된 **F&B(카페) 브랜드 마스코트 요정 캐릭터 '모미(Momi)'**의 영문 프롬프트와 한국어 사용법을 안내합니다.

---

## 1. 마스코트 캐릭터 '모미(Momi)' 통합 프롬프트 (JSON 데이터)

```json
{
  "meta_instruction": "Create a comprehensive, hyper-detailed multi-module character production setting sheet layout in a single image frame, designed for movie/gaming industry pipelines.",
  "character": {
    "name": "Momi",
    "type": "Fairy",
    "age": 3,
    "profile": "A super cute, chubby coffee bean fairy. Soft round glossy brown clay-like body with a tiny green leaf crown on top of its head. Friendly, cozy, and representing premium warm cafe mood."
  },
  "visual_spec": {
    "body_finish": "Smooth glossy resin clay toy finish, extremely rounded belly, cute stubby limbs, big sparkling black beads-like eyes.",
    "expression": "Extremely adorable gentle smile, peach-pink blush cheeks."
  },
  "sheet_layout_modules": {
    "overall_layout": "A structured multi-panel master production infographic sheet on a single horizontal canvas, containing distinct sections with clear partitions and precise grids as seen in industry character model sheets.",
    "module_1_turnaround_sheet": {
      "title": "FULL BODY STANDING TURNAROUND",
      "layout": "A sequential multi-frame standing lineup arranged horizontally across the center top panel.",
      "views": [
        "Neat front view",
        "3/4 front view",
        "Direct side view",
        "Rear back view with tiny leaf crown detail visible",
        "3/4 back view"
      ],
      "pose": "Standard standing cute posture, maintaining exact proportions and consistent 3D volume across all angles."
    },
    "module_2_head_study": {
      "title": "HEAD STUDY & EXPRESSIONS",
      "layout": "A 2x3 or 1x6 clean grid matrix of close-up headshots demonstrating diverse emotional ranges and toy facial angles.",
      "angles_and_expressions": [
        "Bright smile with closed eyes",
        "Shy wink with rosy cheeks",
        "Crying with big, glossy, sparkling blue tears",
        "Angry puffed-up cheeks with cute tiny steam marks",
        "Surprised shock face with round wide eyes",
        "Sleepy cozy yawn with tiny bubbles"
      ]
    },
    "module_3_cinematic_portrait": {
      "title": "HERO ILLUSTRATION / CLOSE-UP",
      "layout": "A large, high-impact emotional close-up feature box on the side of the sheet.",
      "description": "An emotional, warm cinematic close-up showing Momi hugging a giant steaming warm mint-green ceramic coffee mug. Features highly detailed glossy clay textures, soft volume shader, cinematic bokeh background blur, and a cozy warm cafe atmosphere."
    },
    "module_4_wardrobe_breakdown": {
      "title": "SEASONAL ACCESSORIES & GEAR",
      "layout": "A bottom-row display of distinct full-body miniature costume variations demonstrating seasonal apparel.",
      "wardrobe_options": [
        {
          "style": "01_Barista Front Apron",
          "description": "Cute tiny brown linen barista apron tied neatly around its waist, complete with an embroidered miniature coffee bean logo."
        },
        {
          "style": "02_Winter Red Scarf",
          "description": "Cozy thick red woolen winter scarf wrapped warmly around Momi's neck, with visible delicate knitted loops and thread grain."
        },
        {
          "style": "03_Straw Picnic Hat",
          "description": "Adorable yellow woven straw summer picnic sun hat decorated with a small mint-green ribbon."
        },
        {
          "style": "04_Rainy Yellow Raincoat",
          "description": "Bright glossy yellow waterproof raincoat with a tiny hood covering its head, reflecting light beautifully."
        }
      ]
    },
    "module_5_height_scale": {
      "title": "HEIGHT SCALE / MEASUREMENT",
      "description": "A vertical ruler grid measuring from 0cm to 50cm, with a clean full-body silhouette graphic placed next to it to clearly mark Momi's tiny height at 25cm."
    },
    "module_6_production_annotations": {
      "title": "TEXT ANNOTATIONS & BRANDING",
      "elements": [
        "Large minimalist typography title stating 'MOMI 모미' with subtitles like 'COFFEE BEAN FAIRY • BRAND MASCOT'",
        "Profile blocks detailing Age (3), Class (Fairy), Personality, and Signature Item (Mint Leaf Crown)",
        "Fine print production text headers such as 'CONFIDENTIAL - FOR PRODUCTION USE ONLY', 'VISUAL KEY', and 'PRODUCTION NOTES' along the bottom and side borders"
      ]
    }
  },
  "render_quality_and_environment": {
    "background": "Minimal clean soft warm off-white studio backdrop with gentle, realistic soft shadows on the floor.",
    "lighting": "Evenly diffused commercial studio light, soft day-lighting, toy-like bright warmth, warm balanced color swatches at the footer.",
    "resolution_and_fidelity": "8k UHD, ultra-photorealistic rendering, high-fidelity toy clay and fabric knit textures, crisp definition, no double watermark ghosting."
  }
}
```

---

## 2. 마스코트 프롬프트 설계 특징 (Sena 프롬프트와의 비교)

이 마스코트 프롬프트는 앞서 작성한 패션 모델 '세나(Sena)'의 프로덕션 시트의 모든 공학적 설계를 완벽히 이식하여 구조적 정합성을 갖추도록 고안되었습니다.

### 1) 동일한 레이아웃 모듈 상속 (Layout Consistency)
*   **Module 1 (Turnaround)**: 세나의 전신 피팅 5각 뷰와 일치하게 모미 역시 **3D 클레이 완구 감성의 5방향(앞, 3/4앞, 옆, 뒤, 3/4뒤) 턴어라운드**를 수평 배치합니다.
*   **Module 2 (Head Study)**: 패션 모델의 표정 연구 그리드를 동일하게 계승하여 마스코트의 **6가지 귀여운 점토 완구식 표정(윙크, 울음, 화남, 졸림 등)**을 2x3 매트릭스로 규정했습니다.
*   **Module 3 (Cinematic Portrait)**: 세나의 클로즈업 화보 컷을 이식하여 마스코트가 **따뜻한 브랜드 커피 머그컵을 끌어안고 있는 따뜻한 톤의 입체 일러스트**를 연출합니다.
*   **Module 4 (Wardrobe Breakdown)**: 옷 갈아입히기 모델의 4가지 시즌별 패션 썸네일을 계승하여 모미에게 적용 가능한 **시즌별 액세서리 4종(앞치마, 목도리, 밀짚모자, 우비)**의 정밀 명세를 하단에 분할 수록했습니다.

### 2) 클레이/아트토이 특화 질감 제어 (Fidelity Tuning)
실사 인물 묘사 지시어 대신, 마스코트의 특성에 맞는 **점토/아크릴 피규어 재질감(`Smooth glossy resin clay toy finish`)**과 **패브릭 뜨개질 질감(`thick red woolen winter scarf with visible delicate knitted loops`)**을 명세하여 수려한 입체 캐릭터 품질을 보증합니다.

---

## 3. 생성형 AI 도구 활용 가이드

### 1) ChatGPT (DALL-E 3) 입력법
ChatGPT 대화창에 위 JSON 프롬프트를 **포맷 그대로 전체 복사하여 입력**하십시오. DALL-E 3가 JSON 계층 구조를 직관적으로 이해하여 정교한 일체형 마스코트 기획 시트를 생성해 냅니다.

### 2) 미드저니/SD 전환용 단락식 프롬프트
미드저니 또는 스테이블 디퓨전 계열의 엔진을 사용할 때는 텍스트 분석 성능에 맞춰 아래 문장형 프롬프트로 변환하여 입력하는 것이 극적인 품질을 유도하기에 유리합니다.

> **Midjourney / SD Mascot Prompt:**
> A comprehensive multi-module character production setting sheet of Momi, a super cute chubby brown coffee bean fairy mascot with a tiny green leaf crown. Smooth glossy resin clay toy finish, big sparkling black eyes, rosy cheeks, warm friendly smile. Minimal warm off-white studio background. The layout consists of: 1) a horizontal full-body turnaround lineup showing front, 3/4 front, side, and back views; 2) a head study grid showing 6 different adorable facial expressions (wink, cry, yawn, angry); 3) a cozy cinematic hero portrait of Momi hugging a giant mint-green coffee mug with soft warm lighting; 4) a bottom row showing 4 seasonal gear options including a brown barista apron and a cozy red knit scarf. Rendered in 8k UHD, ultra-photorealistic toy scale, diffused studio lighting, warm pastel color science. --ar 16:9 --v 6.0
