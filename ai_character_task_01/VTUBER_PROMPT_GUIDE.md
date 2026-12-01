# [가이드] 버튜버(VTuber)용 캐릭터 시트 이미지 생성 프롬프트 매뉴얼

이 문서는 패션 모델 '세나(Sena)'와 마스코트 '모미(Momi)'의 멀티 모듈 프로덕션 프롬프트 구조를 그대로 이어받아, **버튜버 방송용 캐릭터 '노바(Nova)'**의 캐릭터 시트를 만드는 영문 프롬프트와 한국어 사용법을 안내합니다.

버튜버 캐릭터 시트는 패션 모델·마스코트 시트와 목적이 다릅니다. 이 그림은 나중에 **Live2D 같은 움직임 작업(리깅)을 맡은 작업자가 보고 따라 만드는 설계도**입니다. 그래서 "예쁜 한 장"보다 **정면 기준 그림, 눈·입 모양 변화, 부품(파츠) 분리**가 더 중요합니다.

---

## 1. 버튜버 캐릭터 '노바(Nova)' 통합 프롬프트 (JSON 데이터)

```json
{
  "meta_instruction": "Create a comprehensive, hyper-detailed multi-module VTuber character reference sheet layout in a single image frame, designed for Live2D rigging and streaming production pipelines.",
  "character": {
    "name": "Nova",
    "type": "Star-fox girl (human with fox ears and a fluffy tail)",
    "age_setting": "Appears early 20s",
    "height_cm": 158,
    "stream_genre": "Late-night chatting and cozy game streams",
    "worldview": "A night-shift radio DJ living on a small space station that orbits the moon.",
    "personality": "Calm, warm and witty; speaks softly, laughs easily, and comforts viewers after a long day."
  },
  "visual_spec": {
    "hair": "Shoulder-length silver-lavender hair with soft layered ends, two thin side locks, and a small star-shaped hair clip on the left.",
    "ears_and_tail": "Large fluffy fox ears with pale lavender inner fur, one big fluffy tail with a gradient from lavender to white tip.",
    "eyes": "Big round deep-indigo eyes with a star-shaped highlight in each iris.",
    "outfit_default": "Oversized navy hoodie with a moon-and-headphone logo, pleated light-gray skirt, black thigh-high socks, and white-lavender sneakers. Wireless cat-style headphones resting around the neck.",
    "color_palette": ["#B8A9E6 lavender", "#1F2A4A deep navy", "#F5F3FF star white", "#FFC85C moon gold"]
  },
  "sheet_layout_modules": {
    "overall_layout": "A structured multi-panel VTuber reference sheet on a single horizontal canvas, with clearly separated sections, thin divider lines, and small English labels on each section, like a professional Live2D commission sheet.",
    "module_1_rigging_master": {
      "title": "FRONT RIGGING MASTER & TURNAROUND",
      "layout": "A large perfectly front-facing full-body figure on the left, followed by a smaller horizontal turnaround lineup.",
      "views": [
        "Perfectly symmetrical front view in a relaxed A-pose, eyes open, mouth closed, neutral expression (main rigging base)",
        "3/4 front view",
        "Direct side view",
        "Back view showing hair shape and full tail"
      ],
      "pose": "Arms slightly away from the body so the torso, arms and sleeves do not overlap; hair and tail not covering the face or hands."
    },
    "module_2_expression_and_parameters": {
      "title": "EXPRESSION & PARAMETER SHEET",
      "layout": "A clean grid of bust-up headshots, all facing exactly front at the same size and position.",
      "eye_states": ["Eyes fully open", "Eyes half-closed", "Eyes closed (smiling arc)"],
      "mouth_shapes": ["Mouth shape A", "Mouth shape I", "Mouth shape U", "Mouth shape E", "Mouth shape O"],
      "emotions": [
        "Gentle smile",
        "Big happy laugh",
        "Pouting angry face with puffed cheeks",
        "Teary sad face",
        "Surprised face with ears perked up",
        "Embarrassed blushing face with ears folded down"
      ]
    },
    "module_3_parts_breakdown": {
      "title": "PARTS BREAKDOWN / LAYER SEPARATION",
      "layout": "An exploded-view panel where each body part floats separately with a small label, like layers pulled apart from a PSD file.",
      "parts": [
        "Front bangs, side locks and back hair as separate pieces",
        "Eye whites, irises with star highlights, upper and lower eyelashes, eyebrows",
        "Mouth interior with teeth and tongue",
        "Left and right fox ears, tail",
        "Hoodie body, hood, left and right sleeves, skirt",
        "Headphones and star hair clip as separate accessories"
      ]
    },
    "module_4_outfit_variations": {
      "title": "OUTFIT VARIATIONS FOR STREAMS",
      "layout": "A bottom-row display of full-body thumbnails in the same front pose.",
      "outfit_options": [
        { "style": "01_Default Stream Look", "description": "Navy hoodie, pleated gray skirt, headphones around the neck." },
        { "style": "02_Pajama Late-Night Look", "description": "Fluffy lavender pajama set with star prints and a sleeping cap." },
        { "style": "03_Anniversary Concert Look", "description": "White and gold idol stage dress with a moon-shaped tiara and small star sparkles." },
        { "style": "04_Winter Season Look", "description": "Cream knit coat, gold scarf and earmuffs worn over the fox ears." }
      ]
    },
    "module_5_chibi_and_emotes": {
      "title": "CHIBI & CHAT EMOTES",
      "layout": "A small panel with one 2-head-tall chibi full body and a row of 6 square emote icons.",
      "emotes": ["Waving hello", "Thumbs up", "Sleepy 'zzz'", "Heart hands", "Shocked", "Crying with laughter"],
      "style_note": "Thick clean outlines and simple flat colors so the emotes stay readable at very small sizes."
    },
    "module_6_annotations_and_palette": {
      "title": "PROFILE, PALETTE & NOTES",
      "elements": [
        "Large title text 'NOVA 노바' with subtitle 'MOON STATION NIGHT DJ • VTUBER'",
        "Profile block: Height 158cm, Genre, Personality, Signature item (star hair clip and cat headphones)",
        "Color palette swatches with hex codes shown at the bottom",
        "Small notes such as 'FRONT VIEW = RIGGING BASE', 'KEEP EYES AND MOUTH ON SEPARATE LAYERS'"
      ]
    }
  },
  "render_quality_and_environment": {
    "art_style": "High-quality Japanese anime-style illustration, clean crisp line art, cel shading with only one or two soft shadow tones.",
    "background": "Plain light gray or white background with no scenery, so every part is easy to cut out.",
    "lighting": "Flat, even front lighting; no strong cast shadows or dramatic rim light on the face.",
    "resolution_and_fidelity": "Ultra high resolution, 16:9 horizontal sheet, consistent character proportions across every module, no watermark."
  }
}
```

---

## 2. 프롬프트 설계 특징 (세나·모미 프롬프트와의 비교)

| 모듈 | 세나 (패션 모델) | 모미 (마스코트) | **노바 (버튜버)** | 왜 바꿨나 |
|---|---|---|---|---|
| Module 1 | 전신 턴어라운드 5방향 | 전신 턴어라운드 5방향 | **정면 리깅 기준 그림 + 턴어라운드** | Live2D는 정면 한 장을 쪼개서 움직이므로, 좌우 대칭 정면 그림이 가장 중요합니다 |
| Module 2 | 표정·각도 6종 | 귀여운 표정 6종 | **눈 3단계 + 입 모양 5종(아·이·우·에·오) + 감정 6종** | 방송 중 눈 깜빡임과 말할 때 입 모양이 실시간으로 바뀌어야 합니다 |
| Module 3 | 시네마틱 대표 사진 | 머그컵 대표 일러스트 | **파츠 분리(분해도)** | 머리카락·눈·입·귀·꼬리가 따로 움직이려면 부품이 분리되어 있어야 합니다 |
| Module 4 | 코디 4종 | 계절 소품 4종 | **방송용 의상 4종** | 기념 방송·시즌 이벤트용 의상 교체 기획 |
| Module 5 | 키 눈금자 | 키 눈금자 | **SD(치비) + 채팅 이모트 6종** | 버튜버는 채팅 이모트·굿즈용 작은 그림이 꼭 필요합니다 |
| Module 6 | 텍스트 표기 | 텍스트 표기 | **프로필 + 색상표(헥스 코드) + 작업 메모** | 다른 작업자도 같은 색으로 그릴 수 있게 색 번호를 남깁니다 |

### 화풍 제어 (Fidelity Tuning)
세나는 `ultra-photorealistic`(실사), 모미는 `glossy resin clay toy finish`(점토 피규어)였다면, 노바는 **`anime-style, clean line art, cel shading`(애니메이션 셀 채색)**입니다. 그림자를 1~2단계로 줄이고 조명을 평평하게(`flat, even front lighting`) 두는 이유는, 그림자가 강하면 얼굴을 움직일 때 그림자가 따라 움직이지 않아 어색해지기 때문입니다.

---

## 3. 구글 AI 스튜디오 사용 방법

1. https://aistudio.google.com 에 접속해 새 채팅을 엽니다.
2. 모델 선택에서 **이미지 생성 모델(Nano Banana 2 = Gemini 3.1 Flash Image, 또는 Nano Banana Pro)**을 고릅니다. 화면 비율 설정이 있으면 **16:9**로 맞춥니다.
3. 퀘스트로 받은 MISSION 3 조건에 맞게 위 JSON의 `character`, `visual_spec`, `outfit_options`, `emotes`, 색상표를 **본인 캐릭터로 바꿔 쓴 뒤** 전체를 붙여 넣습니다.
4. 결과가 나오면 같은 대화에서 부분 수정을 요청합니다. 예:
   - `Keep everything the same, but redraw only Module 2 so that all heads face exactly front.`
   - `Make the front view in Module 1 perfectly symmetrical and remove the shadow on the face.`
5. 한 장에 모듈이 너무 많아 뭉개지면, **Module 1~3 한 장 + Module 4~6 한 장**으로 나눠서 생성해도 됩니다. 이때 같은 대화창에서 첫 번째 결과 이미지를 기준으로 "same character"를 요청하면 얼굴이 유지되기 쉽습니다.

---

## 4. 실무 적용 시 주의 사항

* **AI 이미지는 '설계도'입니다.** 생성된 시트가 그대로 Live2D 파일이 되지는 않습니다. 실제 방송용 모델은 이 시트를 보고 일러스트레이터가 레이어를 나눠 다시 그리고, 리거가 움직임을 붙입니다. 이번 과제의 목표는 **그 작업자에게 넘길 수 있는 수준의 기준 시트**를 만드는 것입니다.
* **기존 버튜버·애니메이션 캐릭터를 따라 하지 마세요.** 실존 버튜버 이름, 소속사 이름, 유명 캐릭터 이름을 프롬프트에 넣으면 안 됩니다. 퀘스트 조건으로 나만의 캐릭터를 만드세요.
* **텍스트 오타**: 이름·헥스 코드 같은 글자가 틀리게 나올 수 있습니다. 글자가 계속 틀리면 `Module 6`을 지우고 `"No text inside the image"`를 넣은 뒤, 프로필은 제출 파일에 따로 적어도 됩니다.
* **정면 그림 확인**: 제출 전에 Module 1의 정면 그림이 좌우 대칭인지, 머리카락이나 꼬리가 얼굴·손을 가리지 않는지 확인하세요.
