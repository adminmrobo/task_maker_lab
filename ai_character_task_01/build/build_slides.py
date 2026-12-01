# -*- coding: utf-8 -*-
"""과제 안내·실습 강의 슬라이드 25장 (연구실 스타일, 흰 배경) — slides.html 생성.
python3 build/build_slides.py"""
import os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
SITE = "https://adminmrobo.github.io/task_maker_lab/ai_character_task_01/"

NAME = {"doctor": "박사", "haru": "조수 하루", "sia": "인턴 시아", "moa": "인턴 모아", "jupanbot": "주판봇", "fruitfly": "초파리 연구원"}
COL = {"doctor": "#7a3fd6", "haru": "#c42a6e", "sia": "#3d3d52", "moa": "#93651a", "jupanbot": "#0b7a86", "fruitfly": "#c93030"}

def f(k, e="e13", size=88):
    return f'<img class="ch" src="assets/chars/{k}_{e}.webp" alt="{NAME[k]}" width="{size}" height="{size}">'

def say(k, e, t):
    side = " r" if k in ("haru", "sia", "moa") else ""
    return f'<div class="say{side}">{f(k, e, 64)}<div class="bub"><b style="color:{COL[k]}">{NAME[k]}</b>{t}</div></div>'

def cards(items, cols=None):
    c = cols or len(items)
    return f'<div class="cards" style="grid-template-columns:repeat({c},1fr)">' + "".join(
        f'<div class="card"><span class="no">{i+1}</span><h4>{h}</h4><p>{p}</p></div>' for i, (h, p) in enumerate(items)) + "</div>"

def table(head, rows, cls=""):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="tb {cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'

def chip(t):
    return f'<div class="chip">🙋 {t}</div>'

def warn(t):
    return f'<div class="warn">⚠ {t}</div>'

def code(t):
    return f'<pre class="code">{t}</pre>'

def ph(t="결과 예시 자리"):
    return f'<div class="ph">{t}<small>강의자가 실제 생성 결과를 넣는 자리</small></div>'

S = []  # (kicker, title, body, notes)
def add(k, t, b, n): S.append((k, t, b, n))

# 1
add("생성형 AI 활용전략 · 과제 안내 & 실습", "AI 캐릭터 3종 퀘스트<br><span class='sub'>패션 모델 · 마스코트 · 버튜버</span>",
 f"""<p class="lead">학번으로 받은 조건을 구글 AI 스튜디오에서 이미지로 완성합니다.</p>
<div class="stats"><div><b>3</b>미션</div><div><b>1</b>도구 · Google AI Studio</div><div><b>4</b>제출물</div></div>
<div class="castrow">{f('doctor','e08')}{f('jupanbot','e16')}{f('haru','e01')}{f('sia','e10')}{f('moa','e19')}{f('fruitfly','e10')}</div>
<p class="by">강의 · 안상선</p>""",
 "오늘은 듣는 시간보다 직접 만드는 시간이 더 깁니다. 끝날 때 여러분 손에 이미지 세 장과 프롬프트 파일 하나가 남는 것이 목표예요. 연구실 식구들이 미션 하나씩을 맡아 안내합니다. 먼저 오늘의 흐름부터 보겠습니다.")
# 2
add("오늘의 흐름", "다섯 단계로 캐릭터를 만든다",
 '<div class="flow">' + "".join(f'<div><span>{i+1}</span>{t}</div>' for i, t in enumerate(["프로젝트 목표", "속성 정리", "시점·표정 설계", "프롬프트 구성", "결과 검토·개선"])) + "</div>"
 + '<p class="mid">세 미션 모두 이 다섯 단계를 똑같이 밟습니다. 바뀌는 것은 대상뿐입니다. <small>(출처: 7장 학습 로드맵)</small></p>'
 + say("doctor", "e07", "패션 모델이든 마스코트든 버튜버든, 순서는 같아요. 순서를 기억하면 막혀도 어디로 돌아갈지 압니다."),
 "7장에서 배운 다섯 단계를 오늘 과제 순서로 그대로 씁니다. 미션마다 대상만 바뀌고 순서는 같다는 점을 기억해 주세요. 그럼 왜 이렇게 구조를 갖춰야 하는지부터 보겠습니다.")
# 3
add("왜 구조가 필요한가", "캐릭터는 한 장으로 끝나지 않는다",
 '<div class="two"><div><p>같은 캐릭터를 여러 장면에 그릴 때 구조가 없으면<br><b>얼굴 · 옷 디테일 · 조명 · 포즈</b>가 매번 달라집니다.</p>'
 '<div class="flow small">' + "".join(f"<div>{t}</div>" for t in ["시점 변경", "감정 변화", "동작 확장", "브랜드 응용", "문서화"]) + "</div></div>"
 '<div class="quote">프롬프트는 일회성 명령이 아니라,<br><b>언제든 재현 가능한 기획 문서</b>다.<small>— 7장 핵심 명제</small></div></div>'
 + say("fruitfly", "e09", "한 장 예쁘게 나온 건 운일 수도 있어. 다시 뽑아도 같은 캐릭터가 나와야 진짜야."),
 "한 장 예쁘게 뽑는 게 목표가 아닙니다. 다시 뽑아도 같은 캐릭터가 나오게 하는 게 목표예요. 그래서 제출물에 이미지뿐 아니라 프롬프트도 들어갑니다. 지난 5장과는 어떻게 이어지는지 보겠습니다.")
# 4
add("5장과 이어지기", "창업 분석에서 브랜드 자산으로",
 '<div class="flow">' + "".join(f'<div{" class=hl" if i==4 else ""}><span>{i+1}</span>{t}</div>' for i, t in enumerate(["아이디어 검증", "시장 분석", "KPI 설계", "손익 시뮬레이션", "브랜딩 액션"])) + "</div>"
 + table(["5장 사례", "→", "오늘의 미션"], [["CASE 1 패션몰", "→", "<b>MISSION 1</b> 피팅 모델"], ["CASE 2 카페", "→", "<b>MISSION 2</b> 마스코트 (예시 '모미'는 카페 마스코트)"], ["새 미션", "→", "<b>MISSION 3</b> 버튜버 — 브랜드를 직접 방송하는 얼굴"]])
 + '<p class="mid small">브랜딩 자산 5단계: 목표 정의 → 아이디어 정리 → 비주얼·스타일 정리 → 콘텐츠 제작 → 검토·확정 → 피드백 (5장 그림 5-9)</p>',
 "지난 시간 사업 분석의 마지막 단계가 브랜딩 액션, 브랜드 자산 만들기였습니다. 오늘 만드는 세 캐릭터가 바로 그 자산입니다. 패션몰은 모델, 카페는 마스코트, 그리고 방송은 버튜버가 얼굴이 됩니다. 이제 과제를 한눈에 보겠습니다.")
# 5
add("과제 한눈에", "미션 3개, 제출물 4개",
 '<div class="missions"><div class="m1"><b>MISSION 1</b><h4>패션몰 모델</h4><p>실제 모델 에이전시 프로필 같은 실사 질감</p><span>진행 · 조수 하루</span></div>'
 '<div class="m2"><b>MISSION 2</b><h4>브랜드 마스코트</h4><p>로고·앱 아이콘으로 쓰는 깔끔한 외곽선, 플랫 벡터</p><span>진행 · 인턴 시아</span></div>'
 '<div class="m3"><b>MISSION 3</b><h4>버튜버 캐릭터 시트</h4><p>Live2D 작업에 넘길 정면 기준·표정·파츠 분리</p><span>진행 · 인턴 모아</span></div></div>'
 + table(["#", "제출물"], [["①", "패션몰 모델 이미지"], ["②", "마스코트 이미지"], ["③", "버튜버 캐릭터 시트 이미지"], ["④", "①~③을 만든 프롬프트 (학번_prompts.md)"]]),
 "제출물은 이미지 세 장과 프롬프트 파일 하나입니다. 미션마다 연구실 식구 한 명이 안내를 맡습니다. 도구는 구글 AI 스튜디오 하나만 씁니다. 그럼 각자 조건부터 받아 볼까요.")
# 6
add("퀘스트 받기", "학번을 넣으면 조건이 정해진다",
 '<div class="two"><div><ol class="steps"><li>퀘스트 배정실을 연다<br><small>웹 <code>…/ai_character_task_01/</code> 또는 과제 zip의 <code>과제쿼스트_받기_학번입력.html</code></small></li><li>학번 입력 → <b>퀘스트 부여받기</b></li><li>결과 화면을 캡처하거나 <b>조건 복사</b></li></ol>'
 '<div class="key">같은 학번은 몇 번을 눌러도 <b>같은 조건</b> — 다시 뽑기는 없습니다.</div></div>'
 f'<div class="stage">{f("doctor","e08",72)}{f("jupanbot","e09",72)}{f("fruitfly","e10",72)}<p>박사가 배정하고, 주판봇이 계산하고, 초파리 연구원이 확인합니다.</p><img class="shot" src="assets/img/slide06_quest_result.webp" alt="퀘스트 배정실 결과 화면 예시 — 학번 202612345"></div></div>'
 + chip("지금 해 보기: 각자 학번을 넣고 MISSION 1~3 조건을 캡처하세요 (2분)"),
 "배정실에 학번을 넣으면 주판봇이 계산해서 세 미션의 조건이 나옵니다. 조건은 학번에서 계산되기 때문에 친구 것과 다르고, 다시 눌러도 바뀌지 않습니다. 조건 복사 단추를 눌러 프롬프트 파일 맨 위에 붙여 두세요. 2분 드리겠습니다. 다음은 이 조건을 프롬프트 어디에 쓰는지입니다.")
# 7
add("조건 → 프롬프트 자리", "퀘스트 조건을 JSON 어디에 쓰나",
 table(["미션", "퀘스트 조건", "고칠 JSON 자리"], [
  ["1 패션몰 모델", "나이 · 국적 · 성별", "<code>character</code> (age, nationality, profile)"],
  ["", "패션 스타일 컨셉", "<code>visual_spec</code>, <code>module_4 wardrobe_options</code>"],
  ["2 마스코트", "대상 업종", "<code>character.profile</code>, 대표 일러스트 장면"],
  ["", "캐릭터 유형 · 기반 타입", "<code>character.type</code>, <code>visual_spec</code>"],
  ["", "지역색 스타일", "<code>render_quality</code> (화풍)"],
  ["3 버튜버", "방송 장르 · 세계관 · 성격", "<code>character</code> (stream_genre, worldview, personality)"],
  ["", "캐릭터 기반 · 메인 컬러", "<code>visual_spec</code> (귀·꼬리, color_palette HEX)"]], "zebra")
 + '<p class="mid small">조합 수 — MISSION 1: 5×7×3×6 = <b>630</b> · MISSION 2: <b>480</b> · MISSION 3: <b>4,500</b>가지. 40명 반에서 MISSION 1이 나와 같은 친구가 있을 확률은 약 6%입니다.</p>',
 "조건 하나하나가 JSON의 어느 줄로 들어가는지 짝지으면 고칠 곳이 열 군데 남짓으로 줄어듭니다. 나머지 수백 줄의 예시는 그대로 두어도 됩니다. 참고로 조합 수를 곱해 보면 세 미션이 모두 같은 친구는 사실상 없습니다. 이제 도구를 열어 보겠습니다.")
# 8
add("도구", "구글 AI 스튜디오 시작하기",
 '<div class="two"><ol class="steps"><li><code>aistudio.google.com</code> 접속 (구글 계정)</li><li>새 채팅 열기</li><li>모델 선택 → <b>이미지 생성 모델</b><br>Nano Banana 2 (Gemini 3.1 Flash Image)</li><li>화면 비율 설정이 있으면 <b>16:9</b></li></ol>'
 + ph("AI 스튜디오 화면 캡처 자리") + "</div>"
 + '<div class="key">같은 대화창에서 고친다 — 새 창을 열면 캐릭터가 바뀌기 쉽다.</div>',
 "메뉴 위치는 바뀔 수 있으니 '이미지 생성 모델 선택'과 '16:9 비율' 두 가지만 기억하세요. 그리고 가장 중요한 습관은 같은 대화창에서 고치는 것입니다. 새 창을 열면 앞의 그림을 기준으로 삼지 못합니다. 다음은 가이드 파일 읽는 법입니다.")
# 9
add("가이드 파일", "가이드 파일 3개 읽는 법",
 '<p>md 파일은 <b>마크다운 뷰어</b>(anythingmd.com/ko/tools/markdown-viewer)에 올리면 표와 코드가 정리되어 보입니다.</p>'
 + cards([("MODEL_PROMPT_GUIDE.md", "MISSION 1 · 패션 모델 '세나'"), ("MASCOT_PROMPT_GUIDE.md", "MISSION 2 · 카페 마스코트 '모미'"), ("VTUBER_PROMPT_GUIDE.md", "MISSION 3 · 버튜버 '노바'")])
 + '<p class="mid">파일마다 ① JSON 원본 ② 구조 분석 ③ 도구 사용법 ④ 주의 사항 순서입니다.</p>'
 + say("haru", "e08", "'세나'는 제 무대 예명이에요! 하지만 제출할 땐 꼭 여러분 캐릭터 이름으로 바꿔 주세요."),
 "세 파일은 같은 뼈대를 공유하니 하나를 이해하면 셋 다 읽힙니다. 하루의 무대 예명이 세나라서 패션 모델 예시 이름이 세나입니다. 예시 이름이 그대로 남은 채 제출하는 실수가 가장 많으니 꼭 바꾸세요. 이제 프롬프트의 뼈대를 보겠습니다.")
# 10
add("프롬프트 원리", "프롬프트 6요소",
 cards([("주제", "무엇을 그리나"), ("표현", "화풍·분위기·톤"), ("구도", "카메라 각도·시점"), ("조명", "입체감·색온도"), ("배경", "상황·맥락"), ("제약조건", "피할 것·지킬 규칙")], 3)
 + table(["고친 요소", "생기는 변화"], [["구도", "자세·시선만 바뀐다"], ["배경", "과한 배경을 지우면 캐릭터가 강조된다"], ["제약조건", "원치 않는 로고·글자를 막는다"]])
 + '<div class="key">통째로 갈아엎지 말고, 문제 된 요소만 고친다. <small>(7장 7.1.3 · 표 7-2)</small></div>',
 "여섯 요소는 생성 전에는 설계도, 생성 후에는 진단표입니다. 그림에 이상한 글자가 들어갔다면 주제를 바꿀 게 아니라 제약조건에 no text를 넣으면 됩니다. 이 여섯 요소가 JSON 안에서 어떻게 나뉘는지 보겠습니다.")
# 11
add("프롬프트 원리", "JSON 멀티 모듈 프롬프트의 뼈대",
 '<div class="two"><div class="layers"><div>meta_instruction<small>한 장에 여러 패널 시트를 만들라</small></div><div>character + visual_spec<small>누구이고 어떻게 생겼나</small></div><div>sheet_layout_modules<small>Module 1~6 배치</small></div><div>render_quality_and_environment<small>배경·조명·해상도</small></div></div>'
 + table(["모듈", "내용 (세나 기준)"], [["1", "전신 턴어라운드 5방향"], ["2", "표정·각도 6종"], ["3", "대표 컷(시네마틱 포트레이트)"], ["4", "의상 4종"], ["5", "키 눈금자"], ["6", "이름·프로필 표기"]]) + "</div>",
 "한 장 안에 정면, 측면, 표정, 의상까지 담기 때문에 서로 같은 사람인지 저절로 확인됩니다. 결과가 틀리면 몇 번 모듈이 틀렸는지 말할 수 있다는 것도 큰 장점입니다. 그런데 왜 영어로 쓸까요?")
# 12
add("프롬프트 원리", "왜 영어로? — 한국어 요청을 영어 지시문으로",
 '<div class="two"><div><p>이미지 AI는 영어 자료로 주로 학습해 <b>영어 지시가 더 정확히 전달</b>됩니다. 패션 용어(시스루 뱅, 아노락)는 번역하다 뭉개지기 쉽습니다.</p></div>'
 + code("BEFORE  학생 캐릭터 귀엽게 그려줘. 머리는 로즈 핑크에\n        미드나잇 블루 포인트, 눈동자는 사파이어 블루\n\nAFTER   rose-pink long hair with midnight-blue accent\n        streaks, sapphire-blue eyes, lavender oversized\n        hoodie, subtle smile 10%, seamless #FFFFFF\n        background, no logos, no text") + "</div>"
 + chip("내 MISSION 1 조건을 한국어 세 줄로 적고, AI 스튜디오에 \"이미지 프롬프트용 영어로 바꿔 줘\"라고 요청해 보기"),
 "영어를 잘 못해도 괜찮습니다. 한국어로 정리하고 번역은 AI에 맡기면 됩니다. 다만 AI가 바꾼 영어 문장에 내 조건이 다 들어갔는지는 꼭 대조하세요. 3분 드리겠습니다. 이제 첫 번째 미션입니다.")
# 13
add("MISSION 1 · 조수 하루", "패션몰 모델 — 세나 프롬프트 뜯어보기",
 '<div class="two">' + code('"character": {\n  "name": "<b>Sena</b>",\n  "nationality": "<b>Korean</b>",\n  "age": <b>24</b>,\n  "height_cm": 165,\n  "profile": "<b>A rising multi-talented …</b>"\n},\n"visual_spec": {\n  "hair": "<b>Long silky straight black hair …</b>",\n  "face": "<b>Clear glowing glass skin …</b>"\n}')
 + '<div><h4>바꿀 곳</h4><ul><li>이름 · 나이 · 국적 · 성별</li><li>머리 · 얼굴 · 체형</li><li><b>의상 4종</b>을 내 패션 컨셉 안에서 서로 다르게</li><li>젠더리스 조건 → <code>gender-neutral fashion model</code></li></ul>'
 + f'<div class="mini">{f("haru","e16",72)}<span>더 보기: 연구실 01 · 옷장 편 — 옷을 그림으로 옮기는 순서, 핏·소재에 따른 주름</span></div></div></div>',
 "굵게 표시한 값만 바꾸면 됩니다. 의상 4종이 모두 내 패션 컨셉, 예를 들어 테크웨어나 올드머니 안에서 서로 달라야 쇼핑몰 모델답습니다. 다음은 사진관처럼 각도와 빛을 숫자로 적는 법입니다.")
# 14
add("MISSION 1 · 조수 하루", "시점·앵글·조명은 숫자로",
 cards([("정면 0°", "옷 비율의 기준"), ("3/4", "입체감"), ("측면", "실루엣")])
 + '<div class="two"><div class="cmp"><div><b>하이앵글</b>위에서 내려다봄<br>작고 귀여워 보임 · 다리가 짧아 보임</div><div><b>로우앵글</b>아래에서 올려다봄<br>크고 당당해 보임 · 턱·콧구멍이 커 보임</div></div>'
 + table(["조명", "값 (7장 7.5.3)"], [["색온도", "5500K 중립 흰빛 · 3200K 따뜻한 실내"], ["밝기 비율", "Key 100% : Fill 60% : Back 30%"], ["주광 각도", "Key 45°, 약간 위"]]) + "</div>"
 + '<p class="mid small">조명 비율 = Key ÷ Fill = 100 ÷ 60 ≈ 1.67 → 옷 주름이 보일 만큼의 입체감</p>',
 "예쁘게 찍어 줘 대신 숫자를 쓰면 다시 뽑아도 같은 분위기가 납니다. 쇼핑몰 정면 컷과 턴어라운드는 눈높이 0도, 대표 컷에서만 각도를 바꿉니다. 따뜻한 빛은 흰 셔츠를 노랗게 만들기 때문에 상품 컷은 5500K 근처가 안전합니다. 이제 직접 만들어 봅니다.")
# 15
add("실습 1 · 15분", "내 패션몰 모델 만들기",
 '<div class="two"><ol class="steps big"><li>세나 JSON 복사</li><li>퀘스트 조건으로 <code>character</code> · <code>visual_spec</code> · <code>wardrobe</code> 고치기</li><li>AI 스튜디오에 붙여 넣고 생성</li><li>같은 대화창에서 한 번 부분 수정<br><code>Keep everything the same, but change only Module 4 outfits to …</code></li></ol>' + ph() + "</div>"
 + chip("실습 시작 — 15분 뒤 옆 사람과 결과 화면을 바꿔 보기")
 + warn("실존 연예인·모델 이름을 넣지 말 것 — 가상 인물만"),
 "첫 결과가 마음에 안 들어도 처음부터 다시 쓰지 마세요. 어느 모듈이 문제인지 말하고 그 모듈만 고쳐 달라고 요청합니다. 15분 드리겠습니다. 끝나면 옆 사람과 결과를 바꿔 보며 퀘스트 조건이 다 들어갔는지 서로 확인해 주세요.")
# 16
add("MISSION 2 · 인턴 시아", "브랜드 마스코트 — R-T-S-C",
 cards([("Role 역할", "어떤 성격과 기능을 하나"), ("Target 타깃", "누구와 소통하나"), ("Style 스타일", "어떤 그림체와 분위기"), ("Constraint 제약", "지킬 규칙, 피할 것")], 4)
 + '<div class="quote">마스코트는 예쁜 캐릭터가 아니라<br><b>브랜드를 대신할 시각적 대변인</b>이다. <small>— 7장 7.3.3</small></div>'
 + table(["퀘스트 조건", "R-T-S-C"], [["대상 업종", "Role · Target"], ["캐릭터 유형 · 기반 타입", "Role · Style"], ["지역색 스타일", "Style"]]),
 "핀테크 마스코트와 반려동물 플랫폼 마스코트는 역할부터 달라야 합니다. 업종으로 역할과 타깃을 먼저 정하고, 유형과 지역색으로 스타일을 정하세요. 그런데 여기서 가장 많이 틀리는 곳이 있습니다.")
# 17
add("MISSION 2 · 주의", "화풍 바꾸기 — 점토 피규어에서 플랫 벡터로",
 '<div class="warn big">가이드 예시 \'모미\'는 <b>광택 점토 피규어 · 극사실 렌더링</b>이지만, 퀘스트의 디자인 핵심은 <b>깔끔한 외곽선과 플랫 벡터</b>입니다. 그대로 쓰면 조건을 어깁니다.</div>'
 + table(["모미 예시 (지울 것)", "과제용 (넣을 것)"], [["Smooth glossy resin clay toy finish", "Clean flat 2D vector illustration"], ["ultra-photorealistic rendering, 8k", "simple flat colors, no gradients"], ["soft volume shader, cinematic bokeh", "bold clean outline (about 3px), plain white background"]], "amberhead")
 + '<p class="mid small">참고 — 7장 예제 7-04 \'Latte Fox\': 15년 차 디자이너 역할 · 3포즈 · 3px 선 · 그라데이션 금지 · 투명 PNG · 미소 30% · 시선 15°</p>'
 + say("sia", "e20", "앱 아이콘 크기로 줄여도 알아볼 수 있으면 합격이에요!"),
 "모미 예시를 그대로 고쳐 쓰면 화풍 조건을 어기게 됩니다. 표의 왼쪽 말을 지우고 오른쪽 말을 넣으세요. 과제 실습 연구실 페이지의 화풍 점검기에 프롬프트를 넣으면 지울 말을 찾아 줍니다. 이제 두 번째 실습입니다.")
# 18
add("실습 2 · 15분", "내 마스코트 만들기",
 '<div class="two"><ol class="steps big"><li>R-T-S-C를 한국어로 한 줄씩</li><li>모미 JSON의 <code>character</code> · <code>visual_spec</code> · 대표 장면 · 계절 소품을 내 업종에 맞게</li><li>17번 표대로 화풍 줄 교체</li><li>생성 → <b>아이콘 크기로 줄여</b> 확인</li></ol>' + ph() + "</div>"
 + chip("무생물·추상 캐릭터가 나왔다면: 눈·입을 어디에 둘지 먼저 정하기")
 + '<p class="mid small">더 보기: 구조 먼저 그리기 연구실 · 웃음 편 — 2~3등신이 친근해 보이는 이유</p>',
 "무생물이나 추상 캐릭터가 나온 학생은 얼굴 부품을 어디에 둘지 먼저 정하세요. 커피잔이라면 잔 몸통에 눈을 두는 식입니다. 다 만들었으면 화면을 손톱만 하게 줄여서 무엇인지 알아보는지 확인합니다. 15분 드리겠습니다. 다음은 새로 생긴 세 번째 미션입니다.")
# 19
add("MISSION 3 · 인턴 모아", "버튜버 캐릭터 시트 — 그림이 아니라 설계도",
 '<div class="two"><div><p>버튜버 시트는 Live2D 같은 움직임 작업(리깅)을 맡은 사람이 보고 만드는 <b>설계도</b>입니다. 예쁜 한 장보다 <b>정면 기준 · 눈·입 변화 · 파츠 분리</b>가 중요합니다.</p>'
 '<div class="cmp three"><div><b>세나</b>실사</div><div><b>모미</b>→ 플랫 벡터</div><div><b>노바</b>애니메이션 셀 채색</div></div></div>'
 + table(["모듈", "버튜버 시트"], [["1", "정면 리깅 기준 + 턴어라운드"], ["2", "표정·입 모양 시트"], ["3", "파츠 분해도"], ["4", "방송 의상 4종"], ["5", "SD 캐릭터 + 채팅 이모트 6종"], ["6", "프로필 · 색상표(HEX) · 작업 메모"]]) + "</div>"
 + say("moa", "e19", "그림자는 1~2단계만, 조명은 평평하게! 그래야 얼굴을 움직여도 어색하지 않아요."),
 "AI가 그린 시트가 곧바로 Live2D 파일이 되지는 않습니다. 이 시트를 보고 사람이 레이어를 나눠 다시 그리고 움직임을 붙입니다. 오늘 목표는 그 작업자에게 넘길 수 있는 수준의 기준 시트예요. 표정을 어떻게 적는지 보겠습니다.")
# 20
add("MISSION 3 · 인턴 모아", "표정은 낱말보다 부품과 강도로",
 '<div class="two"><div><p>표정 = <b>눈썹 · 눈 · 입 · 기호</b>(땀·홍조) 네 부품의 조합</p>'
 + table(["표정 요소", "강도 범위", "예"], [["입꼬리 올림", "0~40%", "20% = 범위의 절반"], ["눈꺼풀 이완", "0~20%", "5% = 차분한 집중"], ["눈썹 치솟음", "0~30%", "놀라움"], ["뺨 긴장", "0~25%", "당황·분노"], ["고개 기울기", "0~15°", "친근함"]]) + "</div>"
 '<div><h4>버튜버 필수</h4><ul><li>눈 3단계 — 뜸 · 반쯤 · 감음</li><li>입 모양 5종 — 아 · 이 · 우 · 에 · 오</li><li>감정 6종 — 같은 사람, 같은 크기, 정면</li></ul>'
 + code("mouth corners up 20%, eyelids relaxed 5%,\nhead tilt 5°, eyes fully open, mouth shape \"A\",\nsame character, same hair and eye color, front view") + "</div></div>"
 + '<p class="mid small">출처: 7장 7.3.2(강도 범위, 예시값) · 연구실 06 표정 편 「감정 낱말보다 부품 먼저」</p>',
 "웃는 얼굴이라고만 쓰면 여섯 표정이 다 다른 강도로, 때로는 다른 사람처럼 나옵니다. 입꼬리 20퍼센트처럼 범위 안의 위치로 적으면 같은 강도를 다시 부를 수 있어요. 방송 중 깜빡임과 말하기 때문에 눈 3단계와 입 모양 다섯 가지는 꼭 넣어야 합니다.")
# 21
add("MISSION 3 · 인턴 모아", "머리카락 · 디테일 · 파츠 분리",
 cards([("머리카락은 덩어리부터", "앞머리 · 옆머리 · 뒷머리를 따로 적기<br><small>그리기 연구실 02 · 머리카락 편</small>"), ("눈은 육각형에서", "흰자 · 눈동자 · 하이라이트 · 속눈썹 나눠 적기<br><small>연구실 04 · 디테일 편</small>"), ("파츠 분해도", "귀 · 꼬리 · 소매 · 액세서리를 떨어뜨려 이름표<br><small><code>exploded view, like layers pulled apart from a PSD file</code></small>")])
 + warn("머리카락·꼬리가 얼굴과 손을 가리면 움직임 작업이 어려워진다 — 정면은 좌우 대칭, 팔은 몸에서 살짝 떨어지게"),
 "노바 JSON의 module_3 부품 목록을 그대로 따라, 내 캐릭터의 부품으로 바꾸면 됩니다. 정면 그림이 좌우 대칭인지, 머리카락이나 꼬리가 얼굴을 가리지 않는지 꼭 확인하세요. 이제 마지막 실습입니다.")
# 22
add("실습 3 · 20분", "내 버튜버 시트 만들기",
 '<div class="two"><ol class="steps big"><li>장르 · 기반 · 세계관 · 성격 · 메인 컬러를 노바 JSON <code>character</code> · <code>visual_spec</code>에</li><li>색상표는 HEX 코드 4개로</li><li>생성</li><li>모듈이 뭉개지면 <b>Module 1~3 한 장 + Module 4~6 한 장</b>으로 나눠 같은 대화창에서</li></ol>'
 + '<div class="phs">' + ph("결과 예시 자리 ①") + ph("결과 예시 자리 ②") + "</div></div>"
 + chip("첫 장 결과를 기준으로 \"same character\"를 요청하면 둘째 장 얼굴이 유지되기 쉽다")
 + warn("실존 버튜버·소속사·애니메이션 캐릭터 이름을 프롬프트에 넣지 말 것"),
 "한 장에 모듈 여섯 개가 다 들어가면 작게 뭉개질 수 있습니다. 그럴 땐 두 장으로 나눠도 됩니다. 단, 같은 대화창에서 첫 장을 기준으로 같은 캐릭터를 요청하세요. 20분 드리겠습니다.")
# 23
add("검수", "결과 점검과 부분 수정",
 '<div class="two"><div><div class="flow small"><div><span>1</span>보정 — 그림자·색이 자연스러운가</div><div><span>2</span>검수 — 조건을 지켰나</div></div>'
 '<ul class="checks"><li>퀘스트 조건이 다 들어갔나</li><li>모듈끼리 얼굴이 같은가</li><li>글자 오타</li><li>손 · 손가락</li><li>화풍이 미션 조건과 맞나</li><li>금지 요소 (실존 인물 · 로고)</li></ul></div>'
 '<div class="duel"><h4>대결 · 다섯 번 고친 뒤 캐릭터 고정값 유지율</h4><div class="bar"><b style="color:#0b7a86">주판봇<br><small>통째로 다시 쓰기</small></b><i style="width:17%;background:#0b7a86"></i><span>약 17%</span></div><div class="bar"><b style="color:#c93030">초파리<br><small>모듈 하나만 고치기</small></b><i style="width:77%;background:#c93030"></i><span>약 77%</span></div><small>설명용 모형 · 흔들림 확률 0.3 vs 0.05 가정, 0.7⁵ ≈ 0.17 · 0.95⁵ ≈ 0.77</small></div></div>'
 + '<p class="mid small">글자가 계속 틀리면 Module 6을 지우고 <code>No text inside the image</code> · 더 보기: 각 연구실 편의 「실패 8종 진단」</p>',
 "결과가 마음에 안 들수록 새 창에서 처음부터 다시 쓰고 싶어지지만, 그럴수록 캐릭터는 다른 사람이 됩니다. 과제 실습 연구실의 대결 실험에서 직접 숫자를 바꿔 보세요. 문제 모듈만 지목해서 다시 요청하는 습관이 핵심입니다. 실패한 결과도 버리지 말고 무엇을 고쳤는지 프롬프트 파일에 메모하면 좋은 기록이 됩니다. 이제 제출입니다.")
# 24
add("제출", "제출 체크리스트와 파일 이름 규칙",
 '<div class="two"><ul class="checks box"><li>패션몰 모델 이미지</li><li>마스코트 이미지</li><li>버튜버 캐릭터 시트 이미지</li><li>세 이미지를 만든 프롬프트 (최종본 + 부분 수정 요청문)</li></ul>'
 + code("학번_M1_fashion_model.png\n학번_M2_mascot.png\n학번_M3_vtuber_sheet.png   (두 장이면 _a, _b)\n학번_prompts.md\n  └ 미션별: 퀘스트 조건 → 최종 프롬프트\n            → 부분 수정 요청문") + "</div>"
 + '<div class="key">파일명이 곧 문서 체계 — 이름만 보고 누구의 몇 번 미션인지 알 수 있어야 한다. <small>(7장 7.4.4)</small></div>'
 + '<div class="key">제출 전: 과제 실습 연구실(guide.html) 맨 아래 점검기에 프롬프트 파일과 파일 이름을 넣어 보기</div>',
 "퀘스트 캡처나 조건 복사 내용을 프롬프트 파일 맨 위에 붙이면 조건 확인이 쉽습니다. 제출 전에 과제 실습 연구실 페이지 맨 아래 점검기에 넣어 보세요. 예시 이름이 남았는지, 미션을 빠뜨렸는지, 파일 이름이 규칙에 맞는지 알려 줍니다. 마지막 정리입니다.")
# 25
add("마무리", "프롬프트는 설계도다",
 '<div class="two"><div><h4>Takeaway</h4><ol><li>퀘스트 조건 → JSON 자리 짝짓기</li><li>6요소 · R-T-S-C · 표정 강도로 <b>숫자와 구조</b>를 쓴다</li><li>통째로 다시 쓰지 말고 <b>모듈 하나씩</b> 고친다</li></ol></div>'
 '<div class="action"><h4>🎯 Action Plan</h4><ol><li>오늘 세 미션 첫 결과 뽑기</li><li>이번 주 안에 부분 수정 2회 이상</li><li>파일 이름 규칙대로 제출</li></ol></div></div>'
 '<p class="closing">"프롬프트는 명령문이 아니라, 설계도이다." <small>— 7장 요약</small></p>'
 f'<div class="castrow small">{f("doctor","e16",64)}{f("haru","e01",64)}{f("sia","e10",64)}{f("moa","e19",64)}{f("jupanbot","e14",64)}{f("fruitfly","e08",64)}</div>'
 '<p class="by">더 보기: ahnboat.xyz → AI 감각·생성 → 캐릭터 디자인 · 배정실: adminmrobo.github.io/task_maker_lab/ai_character_task_01/</p>',
 "오늘 만든 세 캐릭터는 다음 시간 브랜딩 발표 재료로도 쓸 수 있습니다. 대결 결과처럼, 고치는 방법이 캐릭터를 지킵니다. 배정실과 과제 실습 연구실 주소는 화면 아래에 있습니다. 끝으로 과제가 아닌 보너스, 부록을 소개하겠습니다.")

assert len(S) == 25, len(S)

# ---------------- 부록 (보너스 · 과제 아님)
A = []
A.append(("부록 · 보너스 (과제 아님)", "캐릭터 테마송 — Suno로 소리 붙이기",
 '<div class="two"><div><p>그림만큼 <b>소리도 브랜드 자산</b>입니다. 광고 징글, 방송 오프닝 음악처럼 몇 초만 들어도 캐릭터가 떠오르게 만듭니다.</p>'
 + table(["곡 용도", "어울리는 곡"], [["MISSION 1 패션 모델", "런웨이 BGM (연주곡 위주)"], ["MISSION 2 마스코트", "광고 징글 (짧고 귀에 남게)"], ["MISSION 3 버튜버", "방송 오프닝 · 엔딩 테마"]]) + '</div>'
 + '<div><h4>배정실 BONUS 카드 — 학번으로 정해지는 조건 5개</h4>' + table(["조건", "선택지"], [["곡 용도", "4가지"], ["장르", "8가지 (시티팝 · 로파이 · 신스웨이브 …)"], ["템포", "느리게 · 보통 · 빠르게 (BPM)"], ["보컬", "여성 · 남성 · 듀엣 · 연주곡"], ["길이", "30초 · 1분 · 2분"]])
 + f'<div class="mini">{f("jupanbot","e19",64)}<span>MISSION 1~3을 마친 뒤 도전하는 선택 과제입니다. 조건은 앞 미션 결과를 바꾸지 않습니다.</span></div></div></div>',
 "여기부터는 부록입니다. 과제가 아니라 보너스예요. 오늘 만든 캐릭터에게 소리를 붙여 봅니다. 배정실에서 학번을 넣으면 BONUS 카드가 함께 나오고, 곡 용도와 장르, 템포, 보컬, 길이가 정해집니다. 그림에서 배운 원리를 음악에 그대로 옮겨 보겠습니다."))
A.append(("부록 · 보너스", "곡 설계표 → Title · Style · Lyrics",
 '<div class="two"><div>' + table(["설계표 항목", "Suno 입력란"], [["장르 · BPM · 분위기 · 악기 · 보컬", "<b>Style</b> — 장르를 맨 앞에, BPM은 숫자로"], ["곡 구성 + 가사", "<b>Lyrics</b> — [Intro] [Verse] [Chorus] [Outro] 태그"], ["곡 용도 + 캐릭터 이름", "<b>Title</b>"]])
 + '<div class="quote" style="font-size:19px;margin-top:12px">마디 수 = BPM × 길이(분) ÷ 4<small>120 BPM · 30초 → 120 × 0.5 ÷ 4 = <b>15마디</b> — 후렴 두 줄이면 충분<br>104 BPM · 1분 → <b>26마디</b> — 절 하나 + 후렴 하나</small></div></div>'
 + code("Title   Moonlight Frequency (Nova's Opening)\n\nStyle   city pop, 104 bpm, warm nostalgic night-time\n        mood, electric piano, slap bass, soft synth\n        pads, soft female vocal, radio show opening\n\nLyrics  [Intro]\n        [Verse]   달빛 주파수 맞춰 둔 밤 …\n        [Chorus]  노바 노바, 문라이트 라디오 …\n        [Outro]") + '</div>'
 + '<p class="mid small">Suno는 2026년 12월 기준 v6 계열 · 직접 입력 방식에서 Title·Style·Lyrics를 따로 받는다 (화면 이름은 바뀔 수 있음)</p>',
 "그림의 JSON처럼, 먼저 곡 설계표를 쓰고 Suno의 세 입력란으로 나눠 옮깁니다. Style에는 장르를 맨 앞에 두고 BPM을 숫자로 적어요. 가사 양은 마디 수로 정합니다. 120 BPM으로 30초면 15마디라서 후렴 두 줄이면 충분합니다. 마지막으로 만드는 순서와 제출 방법입니다."))
A.append(("부록 · 보너스 실습 (선택)", "내 캐릭터 테마송 만들기",
 '<div class="two"><ol class="steps big"><li>BONUS 조건으로 곡 설계표 채우기</li><li>suno.com → 직접 입력 방식 → Title · Style · Lyrics</li><li>들어 보고 <b>한 항목씩</b> 고치기 (BPM 숫자 · 분위기 낱말 · 가사 한 줄)</li><li>내려받아 제출(선택)</li></ol>'
 + code("학번_BONUS_theme.mp3\n학번_BONUS_song.md\n  └ BONUS 조건 → 곡 설계표\n    → 최종 Title · Style · Lyrics\n    → 고친 내용 한두 줄") + '</div>'
 + '<div class="key">가이드: <code>BONUS_SUNO_GUIDE.md</code> — 노바 오프닝 · 세나 런웨이 · 모미 징글 예시 · 과제 실습 연구실 「부록」에서 Style·Lyrics 뼈대 만들기</div>'
 + warn("실존 가수·곡 이름과 다른 노래 가사를 넣지 말 것 · 무료 플랜 곡은 개인·비상업적 용도만"),
 "가사는 직접 쓰거나, AI가 쓴 초안을 내 말로 고쳐 쓰세요. 실존 가수 이름 대신 장르와 악기로 적습니다. 무료 플랜으로 만든 곡은 수업과 개인 용도로만 쓸 수 있고 수익을 낼 수 없어요. 이것으로 오늘 강의를 모두 마칩니다. 수고하셨습니다."))

CSS = """
*{box-sizing:border-box}html,body{margin:0;background:#e9edf1;font-family:"Pretendard","Malgun Gothic","Apple SD Gothic Neo","Noto Sans KR",sans-serif;color:#1F2A2E;word-break:keep-all}
.deck{position:fixed;inset:0;display:flex;align-items:center;justify-content:center}
.slide{position:absolute;width:1280px;height:720px;background:#fff;border-radius:6px;box-shadow:0 2px 14px rgba(22,33,43,.12);padding:46px 60px 40px;display:none;transform-origin:center center;overflow:hidden}
.slide.on{display:block}
.slide:before{content:"";position:absolute;left:0;top:0;right:0;height:6px;background:linear-gradient(90deg,#028090 0 33%,#2458d6 33% 66%,#7B61C9 66%)}
.kick{font-size:14px;font-weight:700;color:#028090;letter-spacing:.06em}
h2{font-size:34px;line-height:1.3;margin:6px 0 18px}
h2 .sub{font-size:26px;color:#5b6874;font-weight:500}
.pno{position:absolute;right:28px;bottom:16px;font-size:13px;color:#8a96a3}
.brand{position:absolute;left:60px;bottom:16px;font-size:12px;color:#8a96a3}
p{font-size:20px;line-height:1.65;margin:0 0 12px}
.lead{font-size:24px}
.mid{text-align:left;margin-top:14px}.small,small{font-size:15px;color:#5b6874}
.by{font-size:16px;color:#5b6874}
h4{font-size:20px;margin:0 0 8px}
ul,ol{font-size:20px;line-height:1.6;margin:0;padding-left:26px}
code{font-family:Consolas,"Fira Code",monospace;font-size:.85em;background:#f2f5f7;padding:1px 6px;border-radius:5px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}
.stats{display:flex;gap:16px;margin:18px 0}
.stats div{flex:1;border:1px solid #d5dbe2;border-radius:14px;padding:14px 18px;font-size:17px;color:#5b6874;background:#f6f8fa}
.stats b{display:block;font-size:44px;color:#028090;line-height:1.1}
.castrow{display:flex;gap:14px;margin:10px 0}.castrow img{border:1px solid #d5dbe2;border-radius:14px;background:#fff}
.flow{display:flex;gap:10px;margin:10px 0 14px}
.flow div{flex:1;border:2px solid #d5dbe2;border-radius:14px;padding:14px 12px;font-size:19px;font-weight:700;text-align:center;background:#f6f8fa}
.flow div span{display:block;width:34px;height:34px;margin:0 auto 6px;border-radius:50%;background:#028090;color:#fff;line-height:34px;font-size:17px}
.flow div.hl{border-color:#028090;background:#E8F4F3}
.flow.small div{font-size:16px;padding:10px}
.say{display:flex;gap:12px;align-items:flex-start;margin-top:16px}
.say.r{flex-direction:row-reverse}
.say .bub{border:1px solid #d5dbe2;border-radius:14px;padding:10px 14px;font-size:18px;line-height:1.55;background:#fff;max-width:900px}
.say .bub b{display:block;font-size:14px}
.ch{border-radius:12px}
.quote{border-left:6px solid #028090;background:#e4f5f2;border-radius:10px;padding:18px 22px;font-size:23px;line-height:1.55}
.quote small{display:block;margin-top:6px}
.tb{width:100%;border-collapse:collapse;font-size:18px;margin:6px 0}
.tb th{background:#028090;color:#fff;text-align:left;padding:8px 12px;font-weight:700}
.tb td{padding:8px 12px;border-bottom:1px solid #d5dbe2;vertical-align:top}
.tb.zebra tr:nth-child(even) td{background:#f6f8fa}
.tb.amberhead th:first-child{background:#a35c00}
.cards{display:grid;gap:14px;margin:8px 0 12px}
.card{border:1px solid #d5dbe2;border-radius:14px;padding:14px 16px;background:#f6f8fa;position:relative}
.card .no{position:absolute;right:12px;top:10px;width:26px;height:26px;border-radius:50%;background:#028090;color:#fff;font-size:14px;text-align:center;line-height:26px}
.card h4{font-size:19px;margin:0 0 4px;padding-right:30px}.card p{font-size:17px;margin:0;color:#3d4955}
.missions{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:14px}
.missions div{border-radius:14px;padding:14px 18px;color:#fff}
.missions b{font-size:13px;letter-spacing:.1em}.missions h4{font-size:24px;margin:2px 0 6px}.missions p{font-size:16px;margin:0 0 6px;color:#fff}.missions span{font-size:14px;opacity:.9}
.m1{background:#028090}.m2{background:#2458d6}.m3{background:#7B61C9}
.steps li{margin-bottom:10px}.steps.big li{font-size:21px}
.key{border:2px solid #028090;border-radius:12px;padding:12px 16px;font-size:19px;margin-top:14px;background:#fff}
.stage{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:center;background:#f6f8fa;border:1px solid #d5dbe2;border-radius:14px;padding:16px}
.stage p{font-size:17px;text-align:center;margin:6px 0 0}
.chip{position:absolute;left:60px;right:60px;bottom:44px;background:#e4f5f2;border-radius:12px;padding:10px 16px;font-size:18px;font-weight:700;color:#045E68}
.warn{background:#fdf3e1;border-left:6px solid #a35c00;border-radius:10px;padding:10px 16px;font-size:18px;margin-top:12px}
.warn.big{font-size:20px;margin:0 0 12px}
.chip ~ .warn{position:absolute;left:60px;right:60px;bottom:96px}
.ph{border:2px dashed #b9c3cd;border-radius:14px;min-height:230px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#8a96a3;font-size:20px;font-weight:700;background:#fafbfc}
.ph small{font-weight:400;font-size:14px;margin-top:4px}
.phs{display:grid;grid-template-columns:1fr 1fr;gap:12px}.phs .ph{min-height:200px;font-size:16px}
.code{font-family:Consolas,"Fira Code",monospace;font-size:16px;line-height:1.55;background:#f6f8fa;border:1px solid #d5dbe2;border-radius:12px;padding:14px 18px;margin:0;white-space:pre-wrap}
.code b{color:#028090}
.layers div{border:1px solid #d5dbe2;border-left:6px solid #028090;border-radius:10px;padding:10px 14px;margin-bottom:10px;font-family:Consolas,monospace;font-size:17px;font-weight:700;background:#f6f8fa}
.layers small{display:block;font-family:"IBM Plex Sans KR",sans-serif;font-weight:400}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:10px}.cmp.three{grid-template-columns:repeat(3,1fr)}
.cmp div{border:1px solid #d5dbe2;border-radius:12px;padding:12px 14px;font-size:16px;background:#f6f8fa}.cmp b{display:block;font-size:19px}
.mini{display:flex;gap:10px;align-items:center;margin-top:14px;font-size:16px;color:#5b6874}
.checks{list-style:none;padding:0}.checks li:before{content:"☐ ";color:#028090}
.checks.box{border:1px solid #d5dbe2;border-radius:14px;padding:16px 20px;background:#f6f8fa}
.duel{border:1px solid #d5dbe2;border-radius:14px;padding:16px 18px}
.duel .bar{display:grid;grid-template-columns:130px 1fr 70px;gap:10px;align-items:center;margin:10px 0;font-size:16px}
.duel .bar i{display:block;height:20px;border-radius:10px}
.action{border:2px solid #02C39A;border-radius:14px;padding:16px 20px;background:#effaf6}
.closing{font-size:26px;font-style:italic;text-align:center;margin:22px 0 8px}
.castrow.small{justify-content:center}
.slide.app:before{background:repeating-linear-gradient(90deg,#3d4250 0 18px,#5b6874 18px 36px)}
.slide.app .kick{color:#3d4250}
.slide.dark{background:#062E33;color:#fff}
.slide.dark:before{background:#02C39A}
.slide.dark .kick{color:#02C39A}.slide.dark h2 .sub,.slide.dark .by,.slide.dark small,.slide.dark .brand,.slide.dark .pno{color:#9FD6CE}
.slide.dark h2{font-size:52px;margin-top:14px}
.slide.dark p,.slide.dark li{color:#fff}
.slide.dark .stats div{background:#0C3F45;border-color:#0C3F45;color:#9FD6CE}.slide.dark .stats b{color:#02C39A}
.slide.dark .castrow img{background:#fff;border-color:#0C3F45}
.slide.dark .action{background:#0C3F45;border-color:#02C39A}
.slide.dark .closing{color:#9FD6CE}
.stage img.shot{width:100%;border:1px solid #d5dbe2;border-radius:10px;margin-top:8px}
.ph.sm{min-height:110px;font-size:15px;margin-top:10px;width:100%}

.nav{position:fixed;bottom:12px;left:50%;transform:translateX(-50%);display:flex;gap:8px;align-items:center;background:rgba(255,255,255,.9);border:1px solid #d5dbe2;border-radius:20px;padding:4px 10px;font-size:13px;color:#5b6874;z-index:5}
.nav button{border:0;background:#028090;color:#fff;border-radius:12px;padding:4px 12px;cursor:pointer;font-size:13px}
.notes{position:fixed;left:0;right:0;bottom:0;max-height:32vh;overflow:auto;background:#16212b;color:#fff;font-size:16px;line-height:1.6;padding:14px 22px 48px;display:none;z-index:4}
body.shownotes .notes{display:block}
@media print{
 @page{size:1280px 720px;margin:0}
 html,body{background:#fff}.deck{position:static;display:block}.nav,.notes{display:none!important}
 .slide{position:relative;display:block!important;transform:none!important;box-shadow:none;border-radius:0;page-break-after:always;break-after:page}
}
"""

JS = """
(function(){var sl=[].slice.call(document.querySelectorAll('.slide')),i=0,nt=document.querySelector('.notes'),lab=document.getElementById('pos');
function fit(){var s=Math.min(innerWidth/1300,(innerHeight-40)/740);sl.forEach(function(x){x.style.transform='scale('+s+')';});}
function go(n){i=Math.max(0,Math.min(sl.length-1,n));sl.forEach(function(x,k){x.classList.toggle('on',k===i);});lab.textContent=(i+1)+' / '+sl.length;nt.textContent='발표자 노트 — '+sl[i].getAttribute('data-notes');try{history.replaceState(null,'','#'+(i+1));}catch(e){}}
addEventListener('keydown',function(e){if(['ArrowRight','PageDown',' '].indexOf(e.key)>=0){e.preventDefault();go(i+1);}if(['ArrowLeft','PageUp'].indexOf(e.key)>=0)go(i-1);if(e.key==='Home')go(0);if(e.key==='End')go(sl.length-1);if(e.key==='n'||e.key==='N')document.body.classList.toggle('shownotes');});
document.getElementById('prev').onclick=function(){go(i-1)};document.getElementById('next').onclick=function(){go(i+1)};document.getElementById('nbtn').onclick=function(){document.body.classList.toggle('shownotes')};
var sx=null;addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});addEventListener('touchend',function(e){if(sx==null)return;var d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>50)go(i+(d<0?1:-1));sx=null;});
addEventListener('resize',fit);fit();var h=parseInt(location.hash.slice(1),10);go(isNaN(h)?0:h-1);})();
"""

PXFIX = open(os.path.join(ROOT, "build", "build_guide.py")).read().split("PXFIX = '")[1].split("'\n")[0]

def build():
    out = []
    for n, (k, t, b, notes) in enumerate(S, 1):
        dk = ' dark' if n in (1, len(S)) else ''
        out.append(f'<section class="slide{dk}" data-notes="{E(notes)}" aria-label="슬라이드 {n}"><div class="kick">{E(k)}</div><h2>{t}</h2>{b}<div class="brand">과제 실습 연구실 · AI 캐릭터 3종 퀘스트</div><div class="pno">{n} / {len(S)}</div></section>')
    for n, (k, t, b, notes) in enumerate(A, 1):
        out.append(f'<section class="slide app" data-notes="{E(notes)}" aria-label="부록 슬라이드 A{n}"><div class="kick">{E(k)}</div><h2>{t}</h2>{b}<div class="brand">과제 실습 연구실 · AI 캐릭터 3종 퀘스트 · 부록</div><div class="pno">부록 A{n} / A{len(A)}</div></section>')
    page = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>강의 슬라이드 · AI 캐릭터 3종 퀘스트 — 과제 안내와 실습 (25장 + 부록 3장)</title>
<meta name="description" content="생성형 AI 활용전략 과제 안내·실습 강의 슬라이드 25장 — 패션몰 모델, 브랜드 마스코트, 버튜버 캐릭터 시트">
<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">
<meta property="og:title" content="강의 슬라이드 · AI 캐릭터 3종 퀘스트"><meta property="og:image" content="{SITE}assets/og/guide.jpg">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
{PXFIX}
</head><body>
<div class="deck">{''.join(out)}</div>
<div class="notes" aria-live="polite"></div>
<div class="nav"><button id="prev" aria-label="이전">◀</button><span id="pos"></span><button id="next" aria-label="다음">▶</button><button id="nbtn">노트 (N)</button><span>← → 넘기기 · 인쇄(Ctrl+P)로 PDF</span></div>
<script>{JS}</script>
</body></html>"""
    open(os.path.join(ROOT, "slides.html"), "w").write(page)

if __name__ == "__main__":
    build(); print("ok", len(S), "+ app", len(A))
