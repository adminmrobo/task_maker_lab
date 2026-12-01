# -*- coding: utf-8 -*-
"""과제 실습 연구실 · AI 캐릭터 3종 퀘스트 — 안내·실습 페이지 빌드.
python3 build/build_guide.py 로 guide.html 과 assets/guide.js 를 다시 만든다.
틀(lab.css·js_base.js·js_tail.js)은 구조 먼저 그리기 연구실 06(drawing_lab_06)에서 가져왔다."""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
VER = "v1.0"
DATE = "2026-12-01"
SITE = "https://adminmrobo.github.io/task_maker_lab/ai_character_task_01/"
REPO = "https://github.com/adminmrobo/task_maker_lab"
AUTHOR_URL = "https://adminmrobo.github.io/who_am_i/who_am_i.html"
CHARREPO = "https://github.com/adminmrobo/fruitfly-lab-expressions"
SERIES = "과제 실습 연구실 · AI 캐릭터 3종 퀘스트"

CH = {
 "doctor": ("박사", "퀘스트 배정관 · 해설과 판정"),
 "haru": ("조수 하루", "MISSION 1 진행 · 무대 예명 '세나'. 수식 상자에서 대신 묻는다"),
 "sia": ("인턴 시아", "MISSION 2 진행 · 브랜드 마스코트"),
 "moa": ("인턴 모아", "MISSION 3 진행 · 버튜버 캐릭터 시트"),
 "jupanbot": ("주판봇", "학번 계산 담당. 길고 큰 프롬프트를 좋아해 통째로 다시 쓰려 한다"),
 "fruitfly": ("초파리 연구원", "점검 담당. 하나씩 의심하고 \"이걸 눌러 봐\"라고 한다"),
}
COLOR = {"doctor": "doc", "haru": "asst", "fruitfly": "fly", "jupanbot": "robo", "sia": "sia", "moa": "moa"}

ABBR = [
 ("퀘스트", "학번을 넣으면 정해지는 과제 조건 묶음. 같은 학번은 언제나 같은 조건"),
 ("프롬프트", "그림 생성 AI에게 주는 글 지시문"),
 ("JSON", "{ } 괄호 안에 \"이름\": \"값\"을 짝지어 적는 글 형식. 이름표가 붙은 목록이라고 보면 된다"),
 ("모듈(Module)", "캐릭터 시트 한 장 안의 구역 하나. 턴어라운드·표정·의상처럼 나눈 영역"),
 ("턴어라운드", "같은 캐릭터를 정면·3/4·측면·뒷면으로 돌려 세운 그림"),
 ("부분 수정", "같은 대화창에서 '나머지는 그대로, 이 모듈만 바꿔'라고 요청하는 것"),
 ("R-T-S-C", "마스코트 설계 네 항목 — Role 역할, Target 타깃, Style 스타일, Constraint 제약"),
 ("플랫 벡터", "그라데이션·질감 없이 단색 면과 깔끔한 외곽선으로 그린 그림"),
 ("Live2D·리깅", "그림을 부품으로 나눠 움직이게 만드는 작업. 버튜버 방송 모델을 만드는 방법"),
 ("색온도(K)", "빛의 색을 숫자로 적는 단위. 3200K는 따뜻한 실내빛, 5500K는 중립 흰빛"),
 ("Key·Fill·Back", "주광(가장 밝은 빛)·보조광(그림자를 채우는 빛)·역광(뒤에서 윤곽을 살리는 빛)"),
 ("HEX 코드", "#B8A9E6처럼 색을 여섯 자리 글자로 적는 방법"),
]

def face(k, e="e13", cls=""):
    n = CH[k][0]
    c = f' class="{cls}"' if cls else ""
    return f'<img src="assets/chars/{k}_{e}.webp" alt="{E(n)}" width="96" height="96" loading="lazy"{c}>'

def talk(lines):
    out = []
    for k, e, t in lines:
        side = " r" if k in ("moa", "sia", "haru") else ""
        out.append(f'<div class="line{side}">{face(k, e)}<div class="bub"><b style="color:var(--c-{COLOR[k]})">{E(CH[k][0])}</b>{t}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def quiz(q, opts, ans, ok, no):
    b = "".join(f'<button type="button">{E(o)}</button>' for o in opts)
    return f'<div class="quiz" data-ans="{ans}"><div class="qq">확인 퀴즈 — {E(q)}</div><div class="opts">{b}</div><div class="fb" aria-live="polite"></div><span class="qok" hidden>{E(ok)}</span><span class="qno" hidden>{E(no)}</span></div>'

def panel(no, p):
    return (f'<div class="panel"><div class="ph"><b>실험 {no}</b><small>{E(p["note"])}</small></div>'
            f'<div id="pp-{p["key"]}" data-panel="{p["key"]}"></div><div class="ctrl">{p["ctrl"]}</div><div class="readout" aria-live="polite"></div></div>')

def mathbox(m):
    tries = "".join(f"<div>{E(t)}</div>" for t in m["tries"])
    pcs = "".join(f"<tr><td class='m'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in m["pieces"])
    return f"""<div class="box mathbox"><h4>수학 수식을 어려워하는 조수가 대신 물어봅니다</h4>
<div class="q">{face('haru','e04')}<div><b>조수</b> {E(m['ask'])}</div></div>
<div class="easy"><b>말로 하면</b> — {E(m['words'])}</div>
<p><b>학교 수학으로 보면</b> — {E(m['school'])}</p>
<div class="fx">{E(m['formula'])}</div>
<table><thead><tr><th>식 조각</th><th>뜻</th></tr></thead><tbody>{pcs}</tbody></table>
<div class="try"><b>숫자로 한 번 해 보기</b>{tries}</div>
<div class="q">{face('haru','e16')}<div><b>조수</b> {E(m['comment'])}</div></div></div>"""

FLOW = [(1, "퀘스트 받기", "s1"), (2, "프롬프트 뼈대", "s2"), (3, "MISSION 1 패션 모델", "s3"), (4, "MISSION 2 마스코트", "s4"), (5, "MISSION 3 버튜버", "s5"), (6, "점검·제출", "submit")]
def flow_strip(cur=None):
    cells = []
    for n, t, a in FLOW:
        mark = ' style="border-color:var(--orange);background:var(--orange-soft)"' if n == cur else ""
        cells.append(f'<a href="#{a}"{mark}><b>{n}단계</b>{E(t)}</a>')
    return '<div class="flowgrid" style="grid-template-columns:repeat(auto-fit,minmax(130px,1fr));margin-top:14px">' + "".join(cells) + "</div>"

def step(no, s):
    labels = ["무엇이 문제인가", "그냥 하면 막히는 곳", "이렇게 푼다"]
    why = "".join(f"<li><b>{labels[k]}</b> — {E(x)}</li>" for k, x in enumerate(s["why"]))
    whybox = f'<div class="box why"><h4>왜 이 방법을 쓰나</h4><ol>{why}</ol><div class="easy"><b>쉽게 말하면</b> — {E(s["easy"])}</div></div>'
    if s.get("math"):
        duo = f'<div class="duo">{whybox}{mathbox(s["math"])}</div>' + talk([("doctor", "e08", "여기서 한 번 멈춰도 괜찮아요. 식이 낯설면 건너뛰고 아래 실험부터 눌러 보세요. 숫자는 실험이 대신 계산해 줍니다.")])
    else:
        duo = f'<div style="margin:16px 0">{whybox}</div>'
    solve = "".join(f"<p>{x}</p>" for x in s["solve"])
    qs = "".join(quiz(*q) for q in s["quiz"])
    more = f'<p class="hint">더 깊이 보기: {s["more"]}</p>' if s.get("more") else ""
    return f"""<section class="room" id="{s['id']}"><div class="wrap">
<div class="roomno">{no}단계</div>
<h2>{E(s['title'])}</h2><p class="muted">{E(s['sub'])}</p>
<div class="tags"><span class="tag how">{E(s['how'])}</span><span class="tag day">{E(s['day'])}</span></div>
{flow_strip(no)}
{talk(s['open'])}
{duo}
<div class="pair"><div class="box"><h4>일상으로 치면</h4><p>{E(s['daily'])}</p></div><div class="box ml"><h4>과제·현장에서는</h4><p>{E(s['field'])}</p></div></div>
{talk(s['talk'])}
{panel(f"{no}", s['panel'])}
<div class="solve"><h4>풀이</h4>{solve}</div>
<div class="solve"><h4>AI 결과, 그대로 써도 될까?</h4><p>{E(s['ai'][0])}</p><details class="code"><summary>답 보기</summary><p>{E(s['ai'][1])}</p></details></div>
<div class="limit"><b>이 단계의 한계</b> — {E(s['limit'])}</div>
{more}
{qs}
</div></section>
"""

LAB = "https://adminmrobo.github.io/"
def L(path, text):
    return f'<a href="{LAB}{path}" target="_blank" rel="noopener">{E(text)}</a>'

STEPS = [
 dict(id="s1", title="퀘스트 받기 — 조건을 프롬프트 자리와 짝짓기", sub="학번을 넣으면 세 미션의 조건 13개가 정해집니다. 조건마다 JSON의 어느 줄을 고칠지 먼저 짝지어 둡니다.",
  how="방법: 조건 → JSON 자리 짝짓기", day="일상: 주문서 받기",
  open=[("doctor", "e07", "회사에서 디자이너에게 \"우리 쇼핑몰 모델 하나 만들어 줘\"라고만 하면 어떻게 될까요? 조건이 없으면 결과도 매번 달라집니다. 오늘 여러분은 조건부터 받고 시작합니다.")],
  why=["조건 없이 '예쁜 캐릭터'를 요청하면 사람마다, 시도마다 전혀 다른 그림이 나온다.",
       "조건을 받아도 프롬프트의 어느 줄에 넣을지 모르면 예시 문장을 그대로 내게 된다(예시 이름 '세나'가 남는 식).",
       "학번으로 조건을 고정하고, 조건 하나마다 고칠 JSON 자리를 짝지어 둔다."],
  easy="주문서를 받으면 재료 항목을 채우듯, 퀘스트 조건을 JSON의 이름표 옆에 하나씩 채워 넣는다.",
  math=dict(ask="조건 조합이 몇 가지나 되나요? 친구랑 똑같이 나올 수도 있어요?",
   words="각 조건의 가짓수를 모두 곱하면 조합 수가 나옵니다. 조합이 많을수록 친구와 겹칠 확률이 작아집니다.",
   school="경우의 수 — 곱의 법칙, 그리고 여사건의 확률(1 − 하나도 안 겹칠 확률)",
   formula="조합 수 = a × b × c × …   ·   겹칠 확률 = 1 − (1 − 1/조합 수)^(친구 수)",
   pieces=[("a, b, c …", "조건마다 고를 수 있는 가짓수 (예: 나이 5, 국적 7)"), ("1/조합 수", "친구 한 명이 나와 같은 조합을 받을 확률"), ("^(친구 수)", "친구마다 한 번씩, 모두 안 겹칠 확률을 곱한다")],
   tries=["MISSION 1: 나이 5 × 국적 7 × 성별 3 × 컨셉 6 = 630가지", "MISSION 2: 6 × 4 × 4 × 5 = 480가지 · MISSION 3: 6 × 5 × 6 × 5 × 5 = 4,500가지",
          "40명 반에서 나 말고 39명 중 MISSION 1 조합이 나와 같은 친구가 있을 확률 = 1 − (629/630)^39 ≈ 0.060 (약 6%)",
          "세 미션 13개 조건이 모두 같은 친구가 있을 확률은 약 0.000003%로, 사실상 없습니다"],
   comment="그러니까 미션 하나만 보면 가끔 겹쳐도, 세 미션을 다 합치면 내 퀘스트는 거의 나만의 것이네요!"),
  daily="식당 주문서에 '맵기 2단계, 면 추가'가 적혀 오면 요리사는 레시피의 해당 줄만 바꿉니다. 레시피 전체를 새로 쓰지 않습니다.",
  field="실무에서도 캐릭터 제작 요청서(브리프)를 먼저 받고, 기획서 양식의 정해진 자리에 채워 넣습니다. 5장 창업 분석의 '브랜딩 자산 5단계'의 첫 단계가 바로 목표 정의와 방향 설정입니다.",
  talk=[("jupanbot", "e16", "학번을 주판알로 옮겼다! 조건 13개 계산 끝. 이제 프롬프트를 처음부터 길게 새로 쓰면 되지?"),
        ("fruitfly", "e09", "잠깐. 새로 쓰기 전에, 조건 하나가 JSON 어느 줄로 가는지부터 봐. 이걸 눌러 봐."),
        ("haru", "e10", "학번을 넣으면 조건 옆에 고칠 자리가 같이 나와요. 저는 MISSION 1을 맡을게요!")],
  panel=dict(key="quest", note="학번을 넣으면 세 미션 조건 13개와, 조건마다 고칠 JSON 자리가 나온다. 퀘스트 배정실과 같은 계산이다",
   ctrl='<label>학번 <input type="text" name="sid" value="202612345" maxlength="15" inputmode="numeric" style="font-size:16px;padding:6px 10px;border:1px solid var(--rule);border-radius:8px;width:170px"></label><button type="button" class="on" data-v="go">조건 보기</button>'),
  solve=["학번은 바뀌지 않으므로 조건도 바뀌지 않습니다. 퀘스트 배정실에서 받은 결과와 이 실험의 결과는 같습니다.",
         "조건 13개 중 MISSION 1은 2개(페르소나·패션 컨셉), MISSION 2는 4개, MISSION 3은 5개 자리를 고칩니다. 오른쪽 열의 이름이 가이드 md 파일 JSON에 그대로 있습니다.",
         "<b>해석</b> — 조건을 먼저 짝지어 두면, 고칠 곳이 열 군데 남짓으로 줄어듭니다. 나머지 수백 줄의 예시 프롬프트는 그대로 두어도 됩니다."],
  ai=("AI에게 \"내 조건으로 JSON을 고쳐 줘\"라고 맡겼더니, 결과 JSON의 name이 여전히 'Sena'이고 의상 4종 중 2종이 예시의 라벤더 카디건 그대로였습니다. 그대로 써도 될까요?",
      "안 됩니다. AI는 고치라고 한 줄만 바꾸고 나머지 예시를 남겨 두는 일이 잦습니다. 퀘스트 조건 13개를 한 줄씩 대조하고, 예시 이름(세나·모미·노바)과 예시 의상이 남았는지 직접 찾아보세요. 맨 아래 점검·제출 실험이 이 확인을 도와줍니다."),
  limit="퀘스트는 조건의 '종류'만 정합니다. 같은 '20대 초반 일본 국적의 젠더리스'라도 얼굴과 분위기는 여러분이 정해 적어야 합니다.",
  quiz=[("같은 학번으로 퀘스트를 두 번 받으면?", ["두 번째에 다른 조건이 나온다", "언제나 같은 조건이 나온다", "날짜에 따라 달라진다"], 1, "맞습니다. 학번에서 계산하므로 다시 뽑기는 없습니다.", "학번에서 조건을 계산하므로 몇 번을 넣어도 같은 조건입니다."),
        ("MISSION 1의 조합 수가 630가지인 이유는?", ["5 + 7 + 3 + 6", "5 × 7 × 3 × 6", "5 × 7 × 3"], 1, "맞습니다. 곱의 법칙으로 모든 조건의 가짓수를 곱합니다.", "조건을 동시에 고르므로 더하지 않고 곱합니다(곱의 법칙). 컨셉 6가지까지 곱해야 630입니다.")]),

 dict(id="s2", title="프롬프트 뼈대 — 6요소와 JSON 모듈", sub="좋은 캐릭터 프롬프트는 주제·표현·구도·조명·배경·제약 여섯 요소로 이루어지고, JSON은 그 요소를 모듈별로 나눠 담습니다.",
  how="방법: 6요소 · 멀티 모듈 시트", day="일상: 조립식 가구 설명서",
  open=[("doctor", "e09", "그림이 마음에 안 들 때, 프롬프트 전체를 지우고 다시 쓰나요? 아니면 어디가 문제인지 찾나요? 오늘은 '어디가 문제인지 찾는 눈'을 갖추는 단계입니다.")],
  why=["한 문장으로 길게 쓴 프롬프트는 결과가 틀렸을 때 어느 부분 때문인지 알 수 없다.",
       "요소가 빠지면 AI가 마음대로 채운다. 제약을 빼면 로고·글자가, 배경을 빼면 복잡한 풍경이 끼어든다.",
       "7장의 6요소(주제·표현·구도·조명·배경·제약)로 나눠 적고, 캐릭터 시트는 JSON 모듈(턴어라운드·표정·대표 컷·의상·눈금자·표기)로 구역을 나눈다."],
  easy="조립식 가구 설명서처럼 부품별로 나눠 두면, 흔들리는 다리 하나만 다시 조이면 된다.",
  math=None,
  daily="조립식 책장이 흔들리면 설명서에서 그 다리의 순서만 다시 봅니다. 책장을 전부 분해하지 않습니다.",
  field="7장의 표 7-2처럼, 구도만 고치면 자세·시선만 바뀌고 제약조건을 더하면 원치 않는 로고·글자가 막힙니다. 가이드 md의 JSON은 meta_instruction → character → visual_spec → sheet_layout_modules → render_quality 순서로 같은 뼈대를 씁니다.",
  talk=[("jupanbot", "e07", "요소 같은 건 몰라도 된다! 형용사를 많이 붙이면 AI가 알아서 잘 그린다!"),
        ("fruitfly", "e10", "그럼 하나씩 꺼 봐. 어느 요소를 빼면 무엇이 흔들리는지 이걸 눌러 봐."),
        ("haru", "e09", "제약을 끄니까 '로고·글자가 들어갈 수 있음'이 떠요. 배경을 끄면 캐릭터보다 배경이 커질 수 있대요.")],
  panel=dict(key="six", note="여섯 요소를 켜고 끄면 조립되는 영어 프롬프트와, 빠진 요소 때문에 생길 수 있는 문제가 바뀐다",
   ctrl="".join(f'<label><input type="checkbox" name="{k}" checked> {t}</label>' for k, t in [("subj", "주제"), ("expr", "표현"), ("comp", "구도"), ("light", "조명"), ("bg", "배경"), ("cons", "제약")])),
  solve=["여섯 요소가 모두 켜져 있으면 문장마다 맡은 일이 하나씩 있습니다. 하나를 끄면 그 일이 비고, AI는 빈 곳을 학습한 흔한 그림으로 채웁니다.",
         "가이드 JSON에서는 주제·표현이 character·visual_spec, 구도가 sheet_layout_modules의 views·pose, 조명·배경이 render_quality_and_environment, 제약이 'no text', 'no watermark' 같은 줄에 들어 있습니다.",
         "<b>해석</b> — 결과가 틀리면 '여섯 요소 중 무엇이 비었나, 무엇이 틀렸나'를 먼저 묻고 그 요소의 줄만 고치면 됩니다."],
  ai=("AI가 \"요청하신 캐릭터 시트입니다\"라며 낸 그림 오른쪽 아래에 알 수 없는 영어 글자와 로고 같은 무늬가 있습니다. 어느 요소를 고쳐야 할까요?",
      "제약조건입니다. 'no logos, no text, no watermark'를 넣거나, 이름 표기(Module 6)가 꼭 필요 없다면 그 모듈을 지우고 'No text inside the image'를 적습니다. 주제나 화풍을 바꿀 일이 아닙니다."),
  limit="여섯 요소는 진단의 출발점일 뿐, 요소를 다 채워도 한 번에 완벽한 그림이 나오지는 않습니다. 같은 프롬프트도 매번 조금씩 다르게 나옵니다.",
  more=L("adminmrobo-structure_first_drawing_lab/", "구조 먼저 보는 캐릭터 그리기 연구실") + " — 구조 → 빛 → 주름 순서",
  quiz=[("결과 그림에 원치 않는 글자가 들어갔다. 먼저 고칠 요소는?", ["주제", "제약조건", "조명"], 1, "맞습니다. 금지할 것은 제약조건에 적습니다.", "글자·로고처럼 막고 싶은 것은 제약조건(no text, no logos)에 적습니다."),
        ("JSON 프롬프트에서 턴어라운드·표정·의상을 나눠 담는 부분은?", ["meta_instruction", "sheet_layout_modules", "character"], 1, "맞습니다. 모듈이 시트의 구역을 나눕니다.", "시트의 구역(Module 1~6)은 sheet_layout_modules에 있습니다.")]),

 dict(id="s3", title="MISSION 1 패션몰 모델 — 시점·앵글·조명은 숫자로", sub="쇼핑몰 모델은 옷이 잘 보여야 합니다. 카메라 높이와 빛을 숫자로 적으면 다시 뽑아도 같은 분위기가 나옵니다.",
  how="방법: 카메라 각도 · 색온도 · 조명 비율", day="일상: 증명사진관",
  open=[("doctor", "e07", "쇼핑몰 상세 페이지에서 같은 옷이 사진마다 색이 다르면 손님은 어떻게 생각할까요? '이 옷 진짜 색이 뭐지?' 하고 떠납니다. 그래서 빛은 숫자로 고정합니다.")],
  why=["'예쁘게', '화사하게' 같은 말은 사람마다, 시도마다 다르게 해석된다.",
       "카메라가 아래에서 올려다보면 다리가 길고 당당해 보이지만 턱·콧구멍이 커지고, 위에서 내려다보면 작고 귀여워 보인다. 모르고 쓰면 옷의 비율이 틀어진다.",
       "7장처럼 각도는 도(°), 빛의 색은 K, 빛의 세기는 Key·Fill·Back 비율로 적는다."],
  easy="증명사진관이 매번 같은 조명과 같은 높이에서 찍기 때문에 사진이 늘 비슷하게 나오는 것과 같다.",
  math=dict(ask="Key 100%, Fill 60%는 무슨 뜻이에요? 왜 Fill을 줄여요?",
   words="가장 밝은 주광을 100으로 놓고, 그림자 쪽을 채우는 보조광을 그보다 약하게 둡니다. 두 빛의 차이가 클수록 얼굴과 옷에 입체감(그림자)이 깊어집니다.",
   school="비와 비율 — 두 양을 a : b로 놓고, 한쪽을 1로 맞춰 비교하기",
   formula="조명 비율 = Key ÷ Fill",
   pieces=[("Key", "주광의 세기(기준 100)"), ("Fill", "보조광의 세기. Key보다 작다"), ("Key ÷ Fill", "1에 가까우면 평평한 빛, 클수록 그림자가 진하다")],
   tries=["Key 100 : Fill 60 → 100 ÷ 60 ≈ 1.67 — 주광이 보조광의 약 1.7배", "Key 100 : Fill 100 → 1.0 — 그림자가 거의 없는 평평한 빛(버튜버 시트에 알맞음)",
          "Key 100 : Fill 30 → 약 3.3 — 그림자가 진한 극적인 빛(쇼핑몰 상세 사진에는 과함)"],
   comment="아, 쇼핑몰은 옷 주름이 보일 만큼만 그림자를 두니까 1.5~2 정도가 무난하군요!"),
  daily="증명사진관은 의자 높이와 조명 위치가 늘 같아서, 오늘 찍어도 내년에 찍어도 비슷한 사진이 나옵니다.",
  field="7장 7.5.3의 조명 예시는 색온도 5500K(중립 흰빛), Key 100% : Fill 60% : Back 30%, Key 45° 약간 위입니다. 퀘스트의 '실제 모델 에이전시 프로필 같은 질감'도 이런 스튜디오 숫자에서 나옵니다.",
  talk=[("jupanbot", "e01", "조명은 무조건 세게! 8k! 시네마틱! 단어가 많을수록 좋다!"),
        ("fruitfly", "e09", "세게만 하면 옷 색이 날아가. 각도와 빛을 숫자로 바꿔 보면서 이걸 눌러 봐."),
        ("haru", "e08", "카메라를 −15°로 내리니까 '당당해 보이지만 턱이 커 보일 수 있음'이 떠요. 쇼핑몰 정면 컷은 0°가 기준이네요.")],
  panel=dict(key="light", note="카메라 높이·색온도·보조광·역광을 바꾸면 그림과 영어 조명 문장이 바뀐다. 숫자는 설명용 예시다",
   ctrl='<label>카메라 각도 <input type="range" name="ang" min="-30" max="30" step="5" value="0"></label><label>색온도 <input type="range" name="k" min="3200" max="6500" step="100" value="5500"></label><label>보조광 Fill <input type="range" name="fill" min="20" max="100" step="5" value="60"></label><label>역광 Back <input type="range" name="back" min="0" max="60" step="5" value="30"></label>'),
  solve=["카메라 각도 0°(눈높이)가 비율의 기준입니다. 쇼핑몰 정면 컷과 턴어라운드는 0°로 두고, 대표 컷(Module 3)에서만 각도를 바꿔 분위기를 냅니다.",
         "색온도는 옷 색을 바꿉니다. 3200K처럼 따뜻한 빛은 흰 셔츠를 노랗게, 6500K처럼 차가운 빛은 파랗게 보이게 합니다. 상품 컷은 5500K 안팎의 중립 흰빛이 안전합니다.",
         "<b>해석</b> — '5500K, Key 100 : Fill 60'이라고 적으면, 내일 다시 생성해도 오늘과 같은 분위기로 옷을 보여 줄 수 있습니다. 패션 컨셉(테크웨어, 올드머니 등)은 의상 4종(Module 4)에서 바꿉니다."],
  ai=("AI가 낸 모델 시트에서 정면 컷의 흰 셔츠가 노랗게 보이고 3/4 컷에서는 하얗습니다. 프롬프트에는 'warm cinematic lighting'만 적었습니다. 무엇을 의심해야 할까요?",
      "조명이 숫자로 고정되지 않은 것입니다. 'warm'은 3200K 쪽 노란빛을 부르고, 컷마다 다르게 해석됩니다. 'neutral 5500K studio light, key 100% fill 60%'처럼 숫자로 바꾸고 '같은 대화창에서 조명만 고쳐 달라'고 부분 수정하세요."),
  limit="그림 생성 AI는 숫자를 사진기처럼 정확히 지키지 않습니다. 숫자는 '방향을 고정하는 장치'이지 측정값이 아닙니다. 실존 모델·연예인 이름은 넣지 않습니다.",
  more=L("structure_first_drawing_lab_01/", "연구실 01 · 옷장 편") + " · " + L("structure_first_drawing_lab_02/", "연구실 02 · 실천편(주름과 그림자)"),
  quiz=[("쇼핑몰 정면 컷의 카메라 각도로 알맞은 것은?", ["눈높이 0°", "아래에서 30° 올려다보기", "위에서 30° 내려다보기"], 0, "맞습니다. 눈높이가 비율의 기준입니다.", "옷의 비율을 정확히 보이려면 눈높이(0°)가 기준입니다. 각도는 대표 컷에서만 바꿉니다."),
        ("Key 100, Fill 50일 때 조명 비율은?", ["0.5", "2", "50"], 1, "맞습니다. 100 ÷ 50 = 2, 주광이 보조광의 2배입니다.", "조명 비율 = Key ÷ Fill = 100 ÷ 50 = 2입니다.")]),

 dict(id="s4", title="MISSION 2 브랜드 마스코트 — R-T-S-C와 화풍 바꾸기", sub="마스코트는 예쁜 그림이 아니라 브랜드를 대신하는 얼굴입니다. 퀘스트의 디자인 핵심은 플랫 벡터이므로, 예시 '모미'의 점토 화풍을 바꿔 써야 합니다.",
  how="방법: R-T-S-C · 화풍 단어 점검", day="일상: 앱 아이콘",
  open=[("doctor", "e09", "휴대폰 화면의 앱 아이콘은 손톱보다 작죠. 그 크기에서도 알아볼 수 있는 캐릭터와, 큰 포스터에서만 예쁜 캐릭터 — 브랜드에는 어느 쪽이 필요할까요?")],
  why=["마스코트를 감으로 그리면 업종과 상관없는 '그냥 귀여운 동물'이 나온다.",
       "가이드 예시 '모미'는 광택 점토 피규어·극사실 렌더링이다. 그대로 고쳐 쓰면 퀘스트의 '깔끔한 외곽선과 플랫 벡터' 조건을 어긴다.",
       "7장의 R-T-S-C(역할·타깃·스타일·제약)로 업종부터 정하고, 화풍 단어를 플랫 벡터용으로 바꾼다."],
  easy="앱 아이콘은 작아져도 알아볼 수 있게 단순한 면과 굵은 선으로 만든다. 마스코트도 같다.",
  math=None,
  daily="앱 아이콘은 그라데이션과 작은 무늬를 빼고 단색 면과 굵은 윤곽으로 만듭니다. 그래야 손톱만 한 크기에서도 무엇인지 보입니다.",
  field="7장 예제 7-04 'Latte Fox'는 '15년 차 캐릭터 디자이너' 역할, 3px 선, 그라데이션 금지, 투명 PNG, 미소 30%·시선 15° 같은 숫자로 마스코트를 설계합니다. 5장의 카페 사례에서 본 브랜드 스타일 가이드처럼, 마스코트는 브랜드 자산입니다.",
  talk=[("jupanbot", "e16", "모미 프롬프트는 8k 초고화질 점토 피규어다! 그대로 쓰면 최고 화질이다!"),
        ("fruitfly", "e10", "화질이 아니라 조건이 문제야. 퀘스트는 플랫 벡터라고 했어. 프롬프트를 넣고 이걸 눌러 봐."),
        ("sia", "e20", "점검해 보니 지울 말이 다섯 개나 나왔어요. 'glossy resin clay', 'ultra-photorealistic'… 이건 마스코트 조건과 반대예요.")],
  panel=dict(key="style", note="프롬프트를 붙여 넣고 점검하면, 플랫 벡터 조건과 어긋나는 말과 빠진 말을 찾아 준다. 처음엔 모미 예시의 화풍 줄이 들어 있다",
   ctrl='<button type="button" class="on" data-v="check">점검하기</button><button type="button" data-v="fix">고쳐 쓴 예시 넣기</button><button type="button" data-v="reset">모미 예시로 되돌리기</button>'),
  solve=["점검기는 '지울 말'(glossy, resin, clay, photorealistic, 8k, bokeh, volume shader, gradient 효과 등)과 '넣을 말'(flat, vector, outline, no gradients, 단순한 배경)을 찾습니다.",
         "R-T-S-C로 보면 업종이 Role·Target을, 캐릭터 유형·기반 타입이 Role·Style을, 지역색 스타일이 Style을 정합니다. Constraint에는 '그라데이션 금지, 3px 안팎의 굵은 외곽선, 투명 또는 흰 배경, 글자 없음'을 적습니다.",
         "<b>해석</b> — 지울 말이 0개, 넣을 말이 모두 들어가면 화풍 조건은 맞춘 것입니다. 그다음 결과 그림을 손톱만 하게 줄여 보고도 무엇인지 알아보면 아이콘으로 쓸 수 있습니다."],
  ai=("AI에게 \"플랫 벡터로 바꿔 줘\"라고 했더니 결과 프롬프트에 'flat vector'와 'ultra-photorealistic 8k glossy'가 함께 들어 있습니다. 괜찮을까요?",
      "안 됩니다. 서로 반대되는 화풍 단어가 함께 있으면 AI는 어중간한 그림을 냅니다. 실험의 점검기로 '지울 말'을 찾아 직접 지우세요. 바꿔 달라는 요청에 AI가 원래 줄을 남겨 두는 일은 흔합니다."),
  limit="점검기는 단어만 봅니다. 단어가 맞아도 그림이 플랫하지 않을 수 있으니 결과 그림을 눈으로 확인해야 합니다. 다른 회사의 실제 마스코트·로고를 닮게 만들지 않습니다.",
  more=L("drawing_lab_fun/", "구조 먼저 그리기 연구실 · 웃음 편") + "(과장과 등신) · " + L("drawing_lab_fun_02/", "웃음 편 2 · 베리에이션"),
  quiz=[("퀘스트 MISSION 2의 디자인 핵심과 맞는 화풍 말은?", ["ultra-photorealistic, glossy clay", "clean flat 2D vector, bold outline, no gradients", "cinematic bokeh, volume shader"], 1, "맞습니다. 로고·앱 아이콘용 플랫 벡터입니다.", "퀘스트는 로고·앱 아이콘으로 쓸 깔끔한 외곽선과 플랫 벡터를 요구합니다."),
        ("R-T-S-C에서 '그라데이션 금지, 글자 없음'이 들어갈 항목은?", ["Role", "Target", "Constraint"], 2, "맞습니다. 지킬 규칙과 피할 것은 Constraint입니다.", "반드시 지킬 규칙과 피할 것은 Constraint(제약)에 적습니다.")]),

 dict(id="s5", title="MISSION 3 버튜버 캐릭터 시트 — 표정은 낱말보다 부품과 강도로", sub="버튜버 시트는 움직임 작업자에게 주는 설계도입니다. 표정을 '웃는 얼굴' 한 낱말이 아니라 입꼬리·눈꺼풀·눈썹·뺨·고개의 강도로 적습니다.",
  how="방법: 표정 강도 % · 눈 3단계 · 입 모양 5종", day="일상: 오디오 믹서",
  open=[("doctor", "e08", "버튜버 방송에서는 말할 때마다 입이 움직이고, 몇 초마다 눈을 깜빡입니다. 그렇다면 캐릭터 시트에는 '예쁜 얼굴 한 장'이면 될까요, '움직일 부품'이 필요할까요?")],
  why=["'smiling'만 적으면 AI는 매번 다른 강도의 미소를 그리고, 표정 6종의 얼굴이 서로 다른 사람처럼 된다.",
       "Live2D는 정면 그림을 부품으로 나눠 움직인다. 눈 뜬·반쯤·감은 상태와 입 모양(아·이·우·에·오)이 없으면 말하고 깜빡이는 모델을 만들 수 없다.",
       "7장 7.3.2처럼 표정 요소마다 강도를 %로 적고, 눈 3단계와 입 모양 5종, 파츠 분리도를 시트에 함께 담는다."],
  easy="오디오 믹서에서 소리 하나하나의 볼륨을 따로 올리고 내리듯, 표정도 부품마다 강도를 따로 정한다.",
  math=dict(ask="입꼬리 20%는 뭐가 20%예요? 그냥 '많이 웃음'이라고 쓰면 안 돼요?",
   words="입꼬리를 올릴 수 있는 범위(0~40%) 안에서 어디쯤인지 정하는 숫자입니다. '많이'는 사람마다 다르지만 '20%'는 범위의 딱 절반이라 매번 같은 강도를 부릅니다.",
   school="백분율과 비율 — 전체 범위 중 얼마인지 %로 나타내기",
   formula="범위 안 위치 = 지금 값 ÷ 범위 최댓값",
   pieces=[("지금 값", "슬라이더로 정한 강도 (예: 입꼬리 20%)"), ("범위 최댓값", "7장 표의 최대 강도 (입꼬리 40%, 눈꺼풀 20%, 눈썹 30%, 뺨 25%, 고개 15°)"), ("결과", "0이면 무표정, 1이면 가장 강한 표정")],
   tries=["입꼬리 20% ÷ 40% = 0.5 — 범위의 절반, 부드럽지만 분명한 미소", "눈꺼풀 이완 5% ÷ 20% = 0.25 — 살짝 풀린 눈, 차분한 집중",
          "고개 기울기 15° ÷ 15° = 1 — 가장 친근하게 기울인 고개"],
   comment="숫자로 적으면 '기쁨' 표정을 다시 그려도 같은 강도로 나오겠네요. 시트의 다른 표정도 같은 사람처럼 보이고요!"),
  daily="오디오 믹서는 보컬·기타·드럼의 볼륨을 따로 정합니다. '크게'라고만 하면 엔지니어마다 다르게 맞추지만, 눈금 숫자를 적어 두면 다음 공연에도 같은 소리가 납니다.",
  field="버튜버 캐릭터 시트는 Live2D 일러스트레이터와 리거에게 넘기는 기준서입니다. 정면은 좌우 대칭, 팔은 몸에서 살짝 떨어지게, 머리카락·귀·꼬리는 얼굴을 가리지 않게 그려야 부품으로 나눌 수 있습니다.",
  talk=[("jupanbot", "e16", "표정은 'super cute happy smile' 하나면 충분하다! 귀여움은 강할수록 좋다!"),
        ("fruitfly", "e09", "그 낱말로는 여섯 표정이 다 같은 웃음이 돼. 부품마다 강도를 정해 봐. 이걸 눌러 봐."),
        ("moa", "e19", "입꼬리 20%, 눈꺼풀 5%로 두니까 차분한 미소가 되고, 입 모양 '아'를 누르니까 말하는 얼굴이 돼요! 방송 모델에 딱이에요.")],
  panel=dict(key="face", note="부품마다 강도를 정하면 얼굴과 영어 표정 문장이 바뀐다. 강도 범위는 7장 7.3.2의 예시값이다",
   ctrl='<label>입꼬리 올림 <input type="range" name="mouth" min="0" max="40" step="1" value="20"></label><label>눈꺼풀 이완 <input type="range" name="lid" min="0" max="20" step="1" value="5"></label><label>눈썹 치솟음 <input type="range" name="brow" min="0" max="30" step="1" value="0"></label><label>뺨 긴장 <input type="range" name="cheek" min="0" max="25" step="1" value="0"></label><label>고개 기울기 <input type="range" name="tilt" min="0" max="15" step="1" value="5"></label>'
        '<span class="seg" data-g="eye">눈: <button type="button" class="on" data-v="open">뜸</button><button type="button" data-v="half">반쯤</button><button type="button" data-v="closed">감음</button></span>'
        '<span class="seg" data-g="vow">입: <button type="button" class="on" data-v="-">닫음</button><button type="button" data-v="A">아</button><button type="button" data-v="I">이</button><button type="button" data-v="U">우</button><button type="button" data-v="E">에</button><button type="button" data-v="O">오</button></span>'),
  solve=["표정은 한 숫자가 아니라 입꼬리·눈매·눈썹·뺨·고개가 합쳐져 만들어집니다. 그래서 '기쁨 30%'보다 '입꼬리 20%, 눈꺼풀 5%, 고개 5°'가 더 정확한 지시입니다.",
         "버튜버 시트에는 눈 3단계(뜸·반쯤·감음)와 입 모양 5종(아·이·우·에·오)이 꼭 있어야 합니다. 방송 중 깜빡임과 말하기가 이 그림들로 움직입니다.",
         "<b>해석</b> — 퀘스트의 '성격 콘셉트'를 강도로 옮기면 됩니다. 차분한 힐링형은 입꼬리 10~20%·눈꺼풀 이완 10% 안팎, 에너지 넘치는 분위기 메이커는 입꼬리 30% 이상·눈썹 10% 같은 식입니다(예시값)."],
  ai=("AI가 낸 버튜버 시트에서 표정 6종 중 '화남' 얼굴만 머리 모양과 눈 색이 다릅니다. 프롬프트에는 'angry face'만 적었습니다. 무엇을 의심해야 할까요?",
      "고정값과 강도가 빠진 것입니다. 표정 줄마다 '같은 캐릭터, 같은 머리·눈 색, 정면, 같은 크기'를 적고, 화남은 '뺨 긴장 20%, 눈썹 안쪽 내림'처럼 부품으로 적으세요. 그다음 '나머지는 그대로, Module 2의 화남 얼굴만 다시'라고 부분 수정합니다."),
  limit="AI 그림은 Live2D 파일이 아닙니다. 이 시트를 보고 사람이 레이어를 나눠 다시 그리고 움직임을 붙입니다. 실존 버튜버·소속사·애니메이션 캐릭터 이름은 넣지 않습니다.",
  more=L("drawing_lab_06/", "연구실 06 · 표정 편(감정 낱말보다 부품 먼저)") + " · " + L("drawing_lab_02/", "그리기 연구실 02 · 머리카락 편") + " · " + L("drawing_lab_04/", "연구실 04 · 디테일 편"),
  quiz=[("입꼬리 올림의 범위가 0~40%일 때, 10%는 범위의 얼마인가?", ["0.1", "0.25", "0.4"], 1, "맞습니다. 10 ÷ 40 = 0.25입니다.", "범위 안 위치 = 10 ÷ 40 = 0.25, 범위의 4분의 1입니다."),
        ("버튜버 시트에 꼭 넣어야 하는 것이 아닌 것은?", ["눈 3단계와 입 모양 5종", "좌우 대칭 정면 기준 그림", "8k 시네마틱 배경 풍경"], 2, "맞습니다. 배경은 단순하게 둬야 부품을 오려 내기 쉽습니다.", "버튜버 시트는 부품을 오려 내야 하므로 배경은 단순한 흰색·연회색이 좋습니다.")]),
]

BONUS = dict(id="bonus", title="부록 · 보너스 — 캐릭터 테마송을 Suno로 만들기", sub="과제가 아닌 보너스입니다. 내가 만든 캐릭터에게 소리를 붙여 봅니다. 배정실의 BONUS 카드(곡 용도·장르·템포·보컬·길이)를 그대로 씁니다.",
  how="방법: 곡 설계표 → Title·Style·Lyrics", day="일상: 광고 징글",
  open=[("doctor", "e09", "편의점 앞을 지날 때 몇 초짜리 광고 노래만 들어도 어느 가게인지 떠오르죠? 그림만큼 소리도 브랜드를 기억하게 합니다. 오늘 만든 캐릭터에게 짧은 테마송을 붙여 봅시다.")],
  why=["'신나는 노래 만들어 줘'처럼 낱말 하나로 요청하면 장르·빠르기·악기가 매번 달라져 캐릭터와 상관없는 곡이 나온다.",
       "길이를 정하지 않고 가사를 길게 쓰면 30초 징글에 가사가 다 들어가지 않거나 발음이 뭉개진다.",
       "그림의 JSON처럼 곡 설계표(용도·장르·BPM·악기·보컬·구성)를 먼저 쓰고, Suno의 Title·Style·Lyrics 세 입력란으로 나눠 옮긴다."],
  easy="광고 징글은 짧은 시간 안에 이름과 분위기를 남겨야 하므로, 빠르기와 길이를 먼저 정하고 가사를 그 안에 맞춘다.",
  math=dict(ask="BPM이 뭐예요? 30초 곡에 가사를 얼마나 넣을 수 있어요?",
   words="BPM은 1분에 박자가 몇 번 오는지입니다. 곡 길이(분) × BPM이 전체 박자 수이고, 대부분의 노래는 4박이 한 마디라서 4로 나누면 마디 수가 나옵니다.",
   school="비례식과 나눗셈 — 1분에 120박이면 0.5분에는 60박",
   formula="마디 수 = BPM × 길이(분) ÷ 4",
   pieces=[("BPM", "1분 동안의 박자 수 (Beats Per Minute)"), ("길이(분)", "30초는 0.5분, 1분은 1, 2분은 2"), ("÷ 4", "4박을 한 마디로 묶는다(4/4박자)")],
   tries=["120 BPM, 30초 → 120 × 0.5 ÷ 4 = 15마디 — 후렴 두 줄과 짧은 시작·끝이면 충분", "104 BPM, 1분 → 104 × 1 ÷ 4 = 26마디 — 절(Verse) 하나와 후렴(Chorus) 하나 정도",
          "가사 한 줄이 대략 2마디라면, 15마디 곡에는 노래하는 줄이 6~7줄을 넘기 어렵다(시작·끝 연주 제외, 예시값)"],
   comment="아, 30초 징글에 가사를 열 줄 넣으면 안 되는 이유가 숫자로 보이네요!"),
  daily="편의점이나 배달 앱의 짧은 광고 노래는 몇 초 만에 이름을 반복하고 끝납니다. 길이가 짧으니 가사도 한두 줄입니다.",
  field="방송 오프닝 테마, 쇼핑몰 런웨이 BGM, 브랜드 징글은 실제 마케팅 자산입니다. Suno(2026년 12월 기준 v6 계열)는 직접 입력 방식에서 Title·Style·Lyrics를 따로 받고, 가사 안의 [Verse] [Chorus] 같은 태그로 곡 구성을 정합니다. 무료 플랜 곡은 개인·비상업적 용도로만 쓸 수 있습니다.",
  talk=[("jupanbot", "e19", "테마송이다! 장르를 다섯 개 섞고 가사는 길수록 좋다! 대작으로 가자!"),
        ("fruitfly", "e09", "30초 곡이면 몇 마디야? 길이부터 정하고 가사를 넣어. 조건을 골라서 이걸 눌러 봐."),
        ("moa", "e19", "104 BPM에 1분이면 26마디래요. 그래서 노바 오프닝은 절 하나, 후렴 하나로 끝내요!")],
  panel=dict(key="song", note="배정실의 BONUS 조건을 고르면 Suno 세 입력란(Title·Style·Lyrics)의 뼈대와 마디 수가 나온다. 결과는 붙여 넣을 출발점이다",
   ctrl=""),
  solve=["Style에는 장르를 맨 앞에 두고 BPM을 숫자로, 그다음 분위기·악기·보컬을 쉼표로 잇습니다. 실존 가수·곡 이름 대신 장르와 악기로 적습니다.",
         "Lyrics는 구조 태그로 뼈대를 먼저 세우고, 마디 수에 맞춰 줄 수를 정합니다. 연주곡이면 가사 대신 [Instrumental] 태그만 둡니다.",
         "<b>해석</b> — 들어 보고 틀린 곳이 있으면 통째로 다시 만들지 말고 BPM 숫자, 분위기 낱말, 가사 한 줄처럼 한 항목씩 고칩니다. 그림의 부분 수정과 같은 원리입니다."],
  ai=("Suno에 Style을 'lo-fi hip hop, 80 bpm, calm'으로 넣었는데, 결과가 빠른 댄스곡이었고 가사도 처음 보는 영어 문장이었습니다. 그대로 제출해도 될까요?",
      "안 됩니다. 먼저 직접 입력(Custom/Advanced) 방식에서 Lyrics 입력란에 내 가사를 넣었는지, 간단 입력 방식으로 만들어 AI가 가사를 지어낸 것은 아닌지 확인하세요. 장르가 다르면 Style 맨 앞의 장르와 BPM을 다시 보고 한 항목씩 고쳐 다시 만듭니다. 제출물에는 최종 Title·Style·Lyrics를 그대로 적습니다."),
  limit="음악 생성 AI도 숫자를 정확히 지키지는 않습니다. BPM과 마디 수는 방향을 정하는 기준입니다. 무료 플랜 곡은 수익 창출에 쓸 수 없고, 실존 가수·곡을 흉내 내거나 다른 노래 가사를 붙여 넣지 않습니다.",
  more='<a href="BONUS_SUNO_GUIDE.md">부록 가이드 BONUS_SUNO_GUIDE.md</a> — 노바 오프닝·세나 런웨이·모미 징글 예시',
  quiz=[("120 BPM으로 30초 곡을 만들면 4/4박자로 몇 마디인가?", ["15마디", "30마디", "60마디"], 0, "맞습니다. 120 × 0.5 ÷ 4 = 15마디입니다.", "120 × 0.5 = 60박, 60 ÷ 4 = 15마디입니다."),
        ("Suno Style 입력란에 쓰지 말아야 할 것은?", ["장르와 BPM", "악기와 분위기", "실존 가수 이름"], 2, "맞습니다. 실존 가수 이름 대신 장르·악기·BPM으로 적습니다.", "Style에는 장르·BPM·분위기·악기·보컬을 적고, 실존 가수·곡 이름은 쓰지 않습니다.")])

DUEL = dict(
 setup=[("doctor", "e07", "오늘의 대결입니다. 결과가 마음에 안 들 때 주판봇은 '프롬프트를 통째로 다시 쓰기', 초파리 연구원은 '고칠 모듈 하나만 같은 대화창에서 부분 수정'을 고릅니다. 다섯 번 고친 뒤 캐릭터의 고정값(얼굴·머리·눈 색·체형 등 10가지)이 몇 %나 남는지 재 봅니다."),
        ("jupanbot", "e16", "새로 쓰면 매번 최신 최고 화질이다! 내가 이긴다!"),
        ("fruitfly", "e10", "화질은 안 재. 같은 캐릭터로 남았는지를 재는 거야.")],
)

SUMMARY = [("퀘스트", "학번으로 조건 13개가 정해지고, 조건마다 고칠 JSON 자리가 있다", "조건 → 자리 짝짓기부터"),
           ("6요소·모듈", "주제·표현·구도·조명·배경·제약을 나눠 적고, 시트는 모듈로 나눈다", "틀리면 요소 하나만 고친다"),
           ("MISSION 1", "각도는 °, 빛은 K와 Key:Fill 비율로 적는다", "정면 0°, 5500K, 1.5~2배가 무난"),
           ("MISSION 2", "R-T-S-C로 업종부터, 화풍은 플랫 벡터로 바꾼다", "점토·극사실 단어를 지운다"),
           ("MISSION 3", "표정은 부품별 강도로, 눈 3단계·입 5종·파츠 분리", "AI 시트는 설계도, Live2D 파일이 아니다"),
           ("고치는 법", "통째로 다시 쓰지 말고 같은 대화창에서 모듈 하나씩", "고정값 유지율이 크게 다르다"),
           ("부록 · 테마송", "곡 설계표를 Title·Style·Lyrics로 옮기고, 마디 수 = BPM × 길이 ÷ 4", "보너스(선택) · 무료 플랜은 비상업적 용도만")]

KG = [
 ("concept/quest", "Concept", "퀘스트(과제 조건)", "Assignment quest", "#s1", "학번에서 계산해 정해지는 세 미션의 조건 13개. 같은 학번은 같은 조건"),
 ("method/condition-mapping", "Method", "조건 → JSON 자리 짝짓기", "Mapping conditions to JSON fields", "#s1", "퀘스트 조건마다 고칠 JSON 이름(character, visual_spec, wardrobe 등)을 먼저 정한다"),
 ("concept/combinations", "Concept", "조합 수와 겹칠 확률", "Combinations and collision chance", "#s1", "조합 수 = 가짓수의 곱, 겹칠 확률 = 1 − (1 − 1/조합 수)^친구 수"),
 ("concept/six-elements", "Concept", "프롬프트 6요소", "Six prompt elements", "#s2", "주제·표현·구도·조명·배경·제약"),
 ("concept/multi-module-sheet", "Concept", "멀티 모듈 캐릭터 시트", "Multi-module character sheet", "#s2", "한 장 안에 턴어라운드·표정·대표 컷·의상·눈금자·표기를 구역으로 나눈 시트"),
 ("method/camera-angle", "Method", "카메라 각도", "Camera angle", "#s3", "눈높이 0°가 기준, 로우앵글은 당당하게, 하이앵글은 작고 귀엽게"),
 ("method/lighting-numbers", "Method", "조명은 숫자로", "Numeric lighting", "#s3", "색온도 K와 Key:Fill:Back 비율로 적는다. 조명 비율 = Key ÷ Fill"),
 ("method/rtsc", "Method", "R-T-S-C 마스코트 설계", "R-T-S-C mascot framework", "#s4", "Role 역할, Target 타깃, Style 스타일, Constraint 제약"),
 ("method/flat-vector-swap", "Method", "화풍 단어 바꾸기", "Swapping style words", "#s4", "점토·극사실 단어를 지우고 flat vector, bold outline, no gradients를 넣는다"),
 ("method/expression-intensity", "Method", "표정 강도 %", "Expression intensity", "#s5", "입꼬리·눈꺼풀·눈썹·뺨·고개를 범위 안 %로 적는다"),
 ("concept/vtuber-sheet", "Concept", "버튜버 캐릭터 시트", "VTuber reference sheet", "#s5", "Live2D 작업자에게 주는 설계도. 정면 기준·눈 3단계·입 5종·파츠 분리"),
 ("method/partial-edit", "Method", "부분 수정", "Partial edit", "#duel", "같은 대화창에서 나머지는 그대로 두고 모듈 하나만 고친다"),
 ("application/submission", "Application", "제출 점검", "Submission check", "#submit", "파일 이름 규칙과 프롬프트 파일의 미션 제목·조건·예시 이름 남음을 점검"),
 ("analogy/order-sheet", "Analogy", "주문서", "Order sheet", "#s1", "주문서의 항목처럼 퀘스트 조건을 정해진 자리에 채운다"),
 ("analogy/flatpack", "Analogy", "조립식 가구 설명서", "Flat-pack instructions", "#s2", "부품별로 나눠 두면 흔들리는 부분만 다시 조인다"),
 ("analogy/id-photo-studio", "Analogy", "증명사진관", "ID photo studio", "#s3", "같은 높이·같은 빛이면 언제 찍어도 비슷한 사진"),
 ("analogy/app-icon", "Analogy", "앱 아이콘", "App icon", "#s4", "작아져도 알아보게 단색 면과 굵은 윤곽"),
 ("analogy/audio-mixer", "Analogy", "오디오 믹서", "Audio mixer", "#s5", "소리마다 볼륨을 따로 정하듯 부품마다 강도를 정한다"),
 ("method/song-sheet", "Method", "곡 설계표", "Song design sheet", "#bonus", "용도·장르·BPM·악기·보컬·구성을 먼저 정하고 Suno의 Title·Style·Lyrics로 옮긴다"),
 ("concept/bpm-bars", "Concept", "BPM과 마디 수", "BPM and bar count", "#bonus", "마디 수 = BPM × 길이(분) ÷ 4"),
 ("analogy/jingle", "Analogy", "광고 징글", "Advertising jingle", "#bonus", "몇 초 안에 이름과 분위기를 남기는 짧은 노래"),
 ("open/ai-numbers", "OpenQuestion", "AI는 숫자를 얼마나 지킬까", "How precisely do image models follow numbers?", "#s3", "숫자는 방향을 고정하는 장치일 뿐, 그림 생성 AI가 측정값처럼 지키지는 않는다"),
]
KG_EDGES = [("concept/quest", "motivates", "method/condition-mapping"), ("concept/combinations", "explains", "concept/quest"), ("method/condition-mapping", "motivates", "concept/six-elements"),
 ("concept/six-elements", "partOf", "concept/multi-module-sheet"), ("concept/six-elements", "motivates", "method/camera-angle"), ("method/camera-angle", "motivates", "method/lighting-numbers"),
 ("method/lighting-numbers", "motivates", "method/rtsc"), ("method/rtsc", "motivates", "method/flat-vector-swap"), ("method/flat-vector-swap", "motivates", "method/expression-intensity"),
 ("method/expression-intensity", "partOf", "concept/vtuber-sheet"), ("concept/multi-module-sheet", "motivates", "method/partial-edit"), ("method/partial-edit", "usedIn", "application/submission"),
 ("analogy/order-sheet", "explains", "method/condition-mapping"), ("analogy/flatpack", "explains", "concept/six-elements"), ("analogy/id-photo-studio", "explains", "method/lighting-numbers"),
 ("analogy/app-icon", "explains", "method/flat-vector-swap"), ("analogy/audio-mixer", "explains", "method/expression-intensity"), ("method/lighting-numbers", "explains", "open/ai-numbers"), ("method/partial-edit", "motivates", "method/song-sheet"), ("concept/bpm-bars", "explains", "method/song-sheet"), ("analogy/jingle", "explains", "concept/bpm-bars")]

REFS = [
 dict(id="ch05", title="제5장 프롬프트 엔지니어링 활용 — 창업 업종분석(카페·패션몰)", author="안상선", year=2026, note="생성형 AI 활용전략 강의용 교안. 브랜딩 자산 5단계, RTP-ASK-FC 8요소"),
 dict(id="ch07", title="제7장 캐릭터 디자인을 위한 프롬프트", author="안상선", year=2026, note="생성형 AI 활용전략 학생 배포용 교안. 6요소, 시점·앵글, 감정 강도 %, R-T-S-C, 조명 파라미터, 파일 네이밍"),
 dict(id="guides", title="과제 가이드 — MODEL·MASCOT·VTUBER_PROMPT_GUIDE.md", author="안상선", year=2026, note="세나·모미·노바 멀티 모듈 JSON 프롬프트. 이 폴더에 함께 있음"),
 dict(id="lab_first", title="구조 먼저 보는 캐릭터 그리기 연구실", author="안상선", year=2026, note="https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"),
 dict(id="lab_06", title="구조 먼저 그리기 연구실 06 · 표정 편", author="안상선", year=2026, note="https://adminmrobo.github.io/drawing_lab_06/"),
 dict(id="lab_01", title="구조 먼저 그리기 연구실 01 · 옷장 편", author="안상선", year=2026, note="https://adminmrobo.github.io/structure_first_drawing_lab_01/"),
 dict(id="suno_rights", title="Suno Help — Rights & Ownership", author="Suno", year=2026, note="https://help.suno.com/en/categories/550145 — 무료 플랜 곡은 개인·비상업적 용도, 직접 쓴 가사는 내 것"),
 dict(id="suno_v6", title="Suno v6 — everything you need to know", author="RouteNote", year=2026, note="https://routenote.com/radar/suno-v6-everything-you-need-to-know-about-sunos-new-ai-music-model/ — 2026-09-09 v6 계열 발표"),
 dict(id="nb2", title="Build with Nano Banana 2 (Gemini 3.1 Flash Image)", author="Google", year=2026, note="https://blog.google/innovation-and-ai/technology/developers-tools/build-with-nano-banana-2/ — AI 스튜디오에서 쓰는 이미지 생성 모델"),
]

def cover():
    if os.path.exists(os.path.join(ROOT, "assets", "img", "cover_task01.webp")):
        cap = "과제 실습 연구실 표지 — 흰 연구실에서 박사가 세 미션 보드를 가리키고, 조수 하루·인턴 시아·인턴 모아가 엄지를 들며, 주판봇은 주판을, 초파리 연구원은 점검표를 든 픽셀아트"
        return f'<div class="cover"><div class="frame" data-img="cover_task01"><img class="art" src="assets/img/cover_task01.webp" alt="{E(cap)}" width="1600" height="900" fetchpriority="high" decoding="async"></div></div>\n'
    cells = []
    for x in range(0, 1600, 40):
        for y in range(0, 900, 40):
            if (x // 40 + y // 40) % 2 == 0:
                cells.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#f3f6fa"/>')
    cards = []
    for i, (t, c) in enumerate([("M1", "#028090"), ("M2", "#D9822B"), ("M3", "#7B61C9")]):
        x = 880 + i * 230
        cards.append(f'<rect x="{x}" y="150" width="200" height="280" fill="#fff" stroke="{c}" stroke-width="10"/><rect x="{x}" y="150" width="200" height="70" fill="{c}"/>'
                     f'<rect x="{x+60}" y="260" width="80" height="80" fill="#f3e3d6"/><rect x="{x+50}" y="240" width="100" height="30" fill="#3a3346"/><rect x="{x+75}" y="290" width="12" height="12" fill="#1e2f6e"/><rect x="{x+113}" y="290" width="12" height="12" fill="#1e2f6e"/>'
                     f'<rect x="{x+85}" y="318" width="30" height="8" fill="#8a3442"/><rect x="{x+40}" y="350" width="120" height="60" fill="{c}" opacity=".35"/>')
    cast = "".join(face(k, e) for k, e in [("doctor", "e08"), ("jupanbot", "e16"), ("haru", "e01"), ("sia", "e10"), ("moa", "e19"), ("fruitfly", "e10")])
    return f"""<div class="cover"><div class="frame" data-img="cover_task01"><svg class="grid" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" shape-rendering="crispEdges">{''.join(cells)}{''.join(cards)}</svg>
<span class="cap">AI 캐릭터 3종 퀘스트 — 패션 모델 · 마스코트 · 버튜버</span><span class="badge">표지 그림 준비 중 · cover_task01</span><div class="cast">{cast}</div></div></div>
"""

PXFIX = '<!-- px-fix v1 --><style id="px-fix">img{image-rendering:auto!important}</style><script id="px-fix-js">(function(){var R=window.ResizeObserver;function f(i){var n=i.naturalWidth,w=i.getBoundingClientRect().width;if(!n||!w)return;var s=w*(window.devicePixelRatio||1)/n;i.style.setProperty("image-rendering",s>=1.95?"pixelated":"auto","important")}var ro=R?new R(function(es){es.forEach(function(e){f(e.target)})}):null;function a(i){if(i.__px)return;i.__px=1;i.addEventListener("load",function(){f(i)});if(ro)ro.observe(i);f(i)}function all(r){(r||document).querySelectorAll&&(r||document).querySelectorAll("img").forEach(a)}function go(){all();if(window.MutationObserver)new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes.forEach(function(n){if(n.nodeType!==1)return;if(n.tagName==="IMG")a(n);else all(n)})})}).observe(document.documentElement,{childList:true,subtree:true});window.addEventListener("resize",function(){document.querySelectorAll("img").forEach(f)})}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go()})();</script><!-- /px-fix -->'

def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">
<meta property="og:type" content="article"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}assets/og/guide.jpg"><meta property="og:url" content="{SITE}guide.html"><meta name="twitter:card" content="summary_large_image">
<meta name="author" content="안상선">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/lab.css">
<style>
.panel .seg{{display:inline-flex;gap:4px;align-items:center;flex-wrap:wrap;margin-right:8px}}
.panel textarea{{width:100%;min-height:150px;font:13px/1.6 Consolas,"Fira Code",monospace;border:1px solid var(--rule);border-radius:8px;padding:10px;box-sizing:border-box}}
.qtab td code,.panel code{{background:#f2f5f5;padding:1px 6px;border-radius:5px;font-size:13px}}
.qtab .mm{{display:inline-block;min-width:34px;text-align:center;border-radius:6px;color:#fff;font-weight:700;font-size:12px;padding:1px 6px}}
.mini-pre{{white-space:pre-wrap;background:#f6f8fa;border:1px solid var(--rule);border-radius:8px;padding:10px;font:13px/1.6 Consolas,"Fira Code",monospace;margin:8px 0}}
.okx{{color:var(--green);font-weight:700}} .ngx{{color:var(--red);font-weight:700}}
.duelbar{{display:grid;grid-template-columns:90px 1fr 64px;gap:8px;align-items:center;margin:6px 0}}
.duelbar .b{{height:18px;background:var(--panel2);border-radius:9px;overflow:hidden}} .duelbar .b i{{display:block;height:100%}}
.go-quest{{display:inline-block;background:var(--teal);color:#fff;text-decoration:none;font-weight:700;padding:10px 18px;border-radius:10px;margin:6px 6px 0 0}}
</style>
{PXFIX}
</head>
<body data-root="">
<div id="prog"></div>
"""

def kg_block():
    nodes = [dict(id="lab:" + i, type=t, label=dict(ko=ko, en=en), page="guide.html", anchor=a, definition=dict(ko=d), source="lab:work/task_maker_lab/ai_character_task_01")
             for i, t, ko, en, a, d in KG]
    edges = [dict(s="lab:" + s, p=p, o="lab:" + o) for s, p, o in KG_EDGES]
    raw = dict(version="1.3", page="guide", series=SERIES, nodes=nodes, edges=edges)
    ld = {"@context": {"@vocab": "urn:lab:", "skos": "http://www.w3.org/2004/02/skos/core#", "schema": "https://schema.org/"},
          "@graph": [{"@id": "urn:" + n["id"], "@type": n["type"], "skos:prefLabel": [{"@value": n["label"]["ko"], "@language": "ko"}, {"@value": n["label"]["en"], "@language": "en"}],
                      "skos:definition": n["definition"]["ko"], "schema:url": SITE + n["page"] + n["anchor"]} for n in nodes]}
    meta = dict(title="과제 실습 연구실 — AI 캐릭터 3종 퀘스트", series=SERIES, creator=[dict(name="안상선", role="author", affiliation="(주)M-Robo")], date=DATE, version=VER, license="캐릭터·그림 무단 사용 금지")
    J = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section id="kg"><div class="wrap"><h2>지식 색인 — 이 페이지의 낱말 찾기</h2>
<p class="muted">이 페이지에 나온 개념·방법·비유·쓰임을 모았습니다. 검색하고, "설명 보러 가기"로 본문에 돌아갑니다.</p><div id="kg-mount"></div></div></section>
<section id="export"><div class="wrap"><h2>온톨로지·서지 꾸러미 내려받기</h2>
<p class="muted" style="overflow-wrap:anywhere">이 페이지 인용: 안상선 (2026). 「과제 실습 연구실 — AI 캐릭터 3종 퀘스트」. {SITE}guide.html</p>
<p class="muted">지식 색인을 출처와 함께 파일로 내려받습니다. 서지 관리는 BibTeX·RIS, 온톨로지 편집은 Turtle, 그래프 도구는 CSV, 여러 페이지 합치기는 kg.json입니다.</p><div id="export-mount"></div></div></section>
<script type="application/json" id="kg-raw">{J(raw)}</script>
<script type="application/ld+json" id="kg-ld">{J(ld)}</script>
<script type="application/json" id="refs-csl">{J(REFS)}</script>
<script type="application/json" id="page-meta">{J(meta)}</script>
"""

def footer():
    refs = "".join(f"<tr><td>[{i+1}]</td><td>{E(r['author'])} ({r['year']}). {E(r['title'])}</td><td>{E(r['note'])}</td></tr>" for i, r in enumerate(REFS))
    return f"""<footer><div class="wrap" style="overflow-wrap:anywhere">
<h3>출처·참고</h3>
<div class="tbl"><table><thead><tr><th>#</th><th>자료</th><th>어디에 썼나</th></tr></thead><tbody>{refs}</tbody></table></div>
<h3>예시값·설명용 모형</h3>
<p>조명 비율·색온도·카메라 각도의 그림, 표정 강도의 범위(7장 7.3.2 예시값)와 얼굴 그림, 화풍 점검기의 단어 목록, 대결의 고정값 유지율(속성 10가지, 통째로 다시 쓰기의 흔들림 확률, 부분 수정 0.05), 부록의 마디 수와 가사 줄 수(한 줄 약 2마디)는 모두 원리를 보이기 위한 예시값과 설명용 모형입니다. 실제 그림 생성 AI의 동작을 잰 값이 아닙니다. 조합 수와 겹칠 확률은 조건이 고르게 뽑힌다고 단순하게 본 계산입니다.</p>
<p>등장인물은 모두 성인 연구원입니다. 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="{CHARREPO}">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 (<a href="{AUTHOR_URL}">저자 소개</a> · ahnboat.xyz) · (주)M-Robo 대표 · {DATE} · {VER}</p>
<p><a href="index.html">퀘스트 배정실</a> · <a href="MODEL_PROMPT_GUIDE.md">패션 모델 가이드</a> · <a href="MASCOT_PROMPT_GUIDE.md">마스코트 가이드</a> · <a href="VTUBER_PROMPT_GUIDE.md">버튜버 가이드</a> · <a href="BONUS_SUNO_GUIDE.md">부록 테마송 가이드</a> · <a href="{REPO}">저장소</a></p>
</div></footer>
<script src="assets/guide.js"></script>
</body></html>
"""

def build():
    title = "과제 실습 연구실 — AI 캐릭터 3종 퀘스트 (패션 모델 · 마스코트 · 버튜버)"
    desc = "학번으로 받은 퀘스트 조건을 구글 AI 스튜디오의 JSON 프롬프트로 옮겨 패션몰 모델·브랜드 마스코트·버튜버 캐릭터 시트를 만드는 과제 안내와 실습."
    s = head(title, desc)
    navl = [("#cast", "등장인물"), ("#map", "큰 그림")] + [(f"#{x['id']}", f"{k+1}단계") for k, x in enumerate(STEPS)] + [("#duel", "대결"), ("#submit", "점검·제출"), ("#bonus", "부록 🎵"), ("#sum", "정리"), ("#kg", "색인"), ("index.html", "배정실 →")]
    s += '<nav class="top"><div class="row"><a class="logo" href="index.html">과제 실습 연구실 <i>· AI 캐릭터 3종</i></a><div class="links">' + "".join(f'<a href="{h}">{E(t)}</a>' for h, t in navl) + "</div></div></nav>\n"
    s += cover()
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">생성형 AI 활용전략 · 과제 안내와 실습</span><h1>AI 캐릭터 3종 퀘스트</h1>
<p class="lead">학번으로 받은 조건을 구글 AI 스튜디오에서 패션몰 모델 · 브랜드 마스코트 · 버튜버 캐릭터 시트로 완성합니다. 핵심 질문은 하나입니다 — <b>"다시 뽑아도 같은 캐릭터가 나오게 하려면 프롬프트에 무엇을 적어야 하나?"</b></p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p>
<p><a class="go-quest" href="index.html">🎯 퀘스트 배정실에서 내 조건 받기</a><a class="go-quest" style="background:#fff;color:var(--teal);border:2px solid var(--teal)" href="https://aistudio.google.com/prompts/new_chat" target="_blank" rel="noopener">구글 AI 스튜디오 열기</a></p>
{talk([("doctor", "e01", "어서 오세요, 과제 실습 연구실입니다. 오늘은 듣기보다 만들기가 더 깁니다. 끝날 때 여러분 손에 이미지 세 장과 프롬프트 파일 하나가 남는 것이 목표예요.")])}
</div></header>
"""
    three = f"""<div class="three"><h2>처음 오신 분께 — 이 페이지를 3줄로</h2><ul>
<li><b>무엇을</b>: 학번으로 받은 조건으로 패션몰 모델, 브랜드 마스코트, 버튜버 캐릭터 시트 이미지 3장을 만듭니다.</li>
<li><b>왜 중요한가</b>: 캐릭터는 한 장으로 끝나지 않습니다. 다시 뽑아도 같은 캐릭터가 나와야 브랜드 자산이 됩니다.</li>
<li><b>업무에서는</b>: 쇼핑몰 상세 사진, 앱 마스코트, 방송 캐릭터 제작 요청서를 쓰는 일과 같습니다.</li></ul>
<p>코드·수식·그림 실력을 몰라도 됩니다. 실험을 눌러 보며 따라오세요.</p>
<details class="abbr"><summary>낱말·약어 풀이 (펼치기)</summary><dl>{"".join(f"<dt>{E(x)}</dt><dd>{E(y)}</dd>" for x, y in ABBR)}</dl></details></div>"""
    s += f'<section><div class="wrap">{three}</div></section>\n'
    who = "".join(f'<div class="who">{face(k, "e08" if k=="doctor" else "e13")}<b style="color:var(--c-{COLOR[k]})">{E(v[0])}</b><span>{E(v[1])}</span></div>' for k, v in CH.items())
    s += f"""<section id="cast"><div class="wrap"><h2>등장인물 · 이 페이지 사용법</h2><div class="cast-grid">{who}</div>
<p class="hint">밑줄 대신 위 '낱말·약어 풀이'를 펼치면 낯선 말의 뜻이 나옵니다. 실험은 눌러도 아무것도 저장·전송되지 않습니다.</p></div></section>
<section id="why"><div class="wrap"><h2>왜 이 과제인가</h2><div class="steps cards">
<div class="card"><div class="n">1</div><h3>한 장으로 끝나지 않는다</h3><p>7장의 말대로 같은 캐릭터를 여러 장면에 그릴 때 구조가 없으면 얼굴·옷·조명·포즈가 매번 달라집니다.</p></div>
<div class="card"><div class="n">2</div><h3>캐릭터는 브랜드 자산</h3><p>5장 창업 분석의 마지막 단계가 브랜딩 자산 만들기였습니다. 패션몰은 모델, 카페·서비스는 마스코트, 방송은 버튜버가 그 얼굴입니다.</p></div>
<div class="card"><div class="n">3</div><h3>프롬프트는 설계도</h3><p>프롬프트는 일회성 명령이 아니라 언제든 다시 만들 수 있는 기획 문서입니다. 그래서 제출물에 프롬프트가 들어갑니다.</p></div></div></div></section>
<section id="map"><div class="wrap"><h2>큰 그림 — 여섯 단계</h2>
{talk([("doctor", "e07", "7장의 다섯 단계(목표 → 속성 정리 → 시점·표정 설계 → 프롬프트 구성 → 결과 검토)를 과제 순서로 옮겼습니다. 세 미션 모두 같은 순서를 밟아요.")])}
{flow_strip()}
<div class="tbl" style="margin-top:14px"><table><thead><tr><th>미션</th><th>진행</th><th>디자인 핵심</th><th>예시 가이드</th></tr></thead><tbody>
<tr><td>MISSION 1 패션몰 모델</td><td>조수 하루</td><td>실제 모델 에이전시 프로필 같은 극사실 질감</td><td><a href="MODEL_PROMPT_GUIDE.md">세나</a></td></tr>
<tr><td>MISSION 2 브랜드 마스코트</td><td>인턴 시아</td><td>로고·앱 아이콘용 깔끔한 외곽선과 플랫 벡터</td><td><a href="MASCOT_PROMPT_GUIDE.md">모미</a> (화풍은 바꿔 쓰기)</td></tr>
<tr><td>MISSION 3 버튜버 캐릭터 시트</td><td>인턴 모아</td><td>좌우 대칭 정면 기준·눈·입 변화·파츠 분리</td><td><a href="VTUBER_PROMPT_GUIDE.md">노바</a></td></tr></tbody></table></div>
<p class="hint">가이드 md 파일은 <a href="https://anythingmd.com/ko/tools/markdown-viewer" target="_blank" rel="noopener">마크다운 뷰어</a>에 올리면 표와 코드가 정리되어 보입니다. 사용 도구는 구글 AI 스튜디오의 이미지 생성 모델(Nano Banana 2 = Gemini 3.1 Flash Image)입니다.</p>
</div></section>
"""
    for k, st in enumerate(STEPS):
        s += step(k + 1, st)
    s += f"""<section class="room" id="duel"><div class="wrap"><div class="roomno">대결</div><h2>통째로 다시 쓰기 vs 모듈 하나만 고치기</h2>
{talk(DUEL['setup'])}
<div class="panel"><div class="ph"><b>대결 실험</b><small>캐릭터 고정값 10가지가 수정 다섯 번 뒤 몇 %나 남는지 200번 흉내 내어 평균을 낸다. 설명용 모형이다</small></div>
<div id="pp-duel" data-panel="duel"></div><div class="ctrl"><label>수정 횟수 <input type="range" name="rounds" min="1" max="10" step="1" value="5"></label><label>통째로 다시 쓸 때 고정값 하나가 흔들릴 확률 <input type="range" name="drift" min="0.02" max="0.5" step="0.01" value="0.3"></label><button type="button" class="on" data-v="run">결과 보기</button></div><div class="readout" aria-live="polite"></div></div>
<div class="solve"><h4>풀이</h4><p>통째로 다시 쓰면 매번 모든 고정값이 새로 정해질 기회가 생깁니다. 흔들릴 확률이 0.3이면 한 고정값이 다섯 번 모두 살아남을 확률은 0.7을 다섯 번 곱한 약 0.17입니다. 부분 수정은 고칠 모듈만 바꾸고 나머지는 같은 대화의 기준을 따르므로(여기서는 흔들림 0.05로 가정) 0.95를 다섯 번 곱한 약 0.77이 남습니다.</p>
<p><b>해석</b> — 결과가 마음에 안 들수록 새 창에서 처음부터 다시 쓰고 싶어지지만, 그럴수록 캐릭터는 다른 사람이 됩니다. 같은 대화창에서 모듈 하나씩 고치세요.</p></div>
<div class="limit"><b>비유의 한계</b> — 실제 AI에서 고정값이 흔들리는 정도는 도구·프롬프트·참고 그림마다 다릅니다. 흔들림 확률을 0.05 아래로 내리면 두 방법의 차이가 사라지는 것도 직접 확인해 보세요.</div>
</div></section>
<section class="room" id="submit"><div class="wrap"><div class="roomno">6단계</div><h2>점검·제출 — 프롬프트 파일과 파일 이름 확인</h2>
{flow_strip(6)}
{talk([("doctor", "e09", "제출 직전에 가장 많이 나오는 실수가 무엇일까요? 예시 이름이 남아 있거나, 미션 하나를 빠뜨리거나, 파일 이름이 제각각인 것입니다. 사람 눈보다 점검기가 먼저 찾아 줍니다."),
              ("fruitfly", "e10", "프롬프트 파일 내용과 파일 이름을 붙여 넣고 이걸 눌러 봐. 학번도 넣어야 해.")])}
<div class="panel"><div class="ph"><b>실험 6</b><small>학번_prompts.md 내용과 제출할 파일 이름 목록을 넣으면 빠진 미션·남은 예시 이름·파일 이름 규칙을 점검한다. 아무것도 전송되지 않는다</small></div>
<div id="pp-check" data-panel="check"></div><div class="ctrl"><button type="button" class="on" data-v="check">점검하기</button><button type="button" data-v="sample">예시 넣어 보기</button></div><div class="readout" aria-live="polite"></div></div>
<div class="box"><h4>제출물 4가지</h4><ol>
<li>패션몰 모델 이미지 — <code>학번_M1_fashion_model.png</code></li><li>브랜드 마스코트 이미지 — <code>학번_M2_mascot.png</code></li>
<li>버튜버 캐릭터 시트 이미지 — <code>학번_M3_vtuber_sheet.png</code> (두 장이면 <code>_a</code>, <code>_b</code>)</li>
<li>1~3을 만든 프롬프트 — <code>학번_prompts.md</code>: 미션마다 퀘스트 조건 → 최종 프롬프트 → 부분 수정 요청문 순서</li></ol>
<p class="hint">7장 7.4.4의 말처럼 파일 이름이 곧 문서 체계입니다. 이름만 보고 누구의 몇 번 미션인지 알 수 있어야 합니다.</p></div>
<div class="limit"><b>꼭 지킬 것</b> — 실존 연예인·모델·버튜버·소속사·애니메이션 캐릭터·브랜드 이름을 프롬프트에 넣지 않습니다. 퀘스트 조건으로 나만의 가상 캐릭터를 만듭니다.</div>
</div></section>
"""
    s += step("부록", BONUS).replace('<div class="roomno">부록단계</div>', '<div class="roomno">부록 · 보너스(선택)</div>')
    rows = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in SUMMARY)
    s += f"""<section id="sum"><div class="wrap"><h2>정리</h2><div class="tbl"><table><thead><tr><th>주제</th><th>한 줄</th><th>과제에서는</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="limit"><b>비유의 한계</b> — 주문서·가구 설명서·증명사진관·앱 아이콘·오디오 믹서는 원리를 잡는 비유입니다. 그림 생성 AI는 지시를 사람처럼 정확히 따르지 않으므로, 비유보다 결과 그림을 직접 보고 판단하세요.</div></div></section>
<section id="outro"><div class="wrap"><h2>마치며</h2>
{talk([("doctor", "e16", "대결 결과처럼, 고치는 방법이 캐릭터를 지킵니다. 프롬프트는 명령문이 아니라 설계도예요."),
       ("haru", "e01", "저는 MISSION 1에서 각도와 빛을 숫자로 적는 걸 배웠어요. 세나 이름은 꼭 지우고 제출하세요!"),
       ("sia", "e10", "마스코트는 손톱만 하게 줄여 보고도 알아보면 합격이에요."),
       ("moa", "e19", "버튜버 시트는 눈 3단계, 입 5종, 파츠 분리! 다음엔 이 시트로 움직이는 모델도 만들어 봐요."),
       ("jupanbot", "e14", "통째로 다시 쓰기는… 다섯 번 만에 다른 캐릭터가 됐다. 인정한다."),
       ("fruitfly", "e08", "자, 이제 배정실에서 조건 받고 시작해.")])}
<div class="next"><a href="index.html">🎯 퀘스트 배정실</a><a href="{LAB}drawing_lab_05/" target="_blank" rel="noopener">다음에 해 볼 것 · 연구실 05 콘티 편</a></div></div></section>
"""
    s += kg_block()
    s += footer()
    open(os.path.join(ROOT, "guide.html"), "w").write(s)
    JS = ["js_base.js", "js_guide.js", "js_tail.js"]
    open(os.path.join(ROOT, "assets", "guide.js"), "w").write("".join(open(os.path.join(ROOT, "build", f)).read() for f in JS))

if __name__ == "__main__":
    build()
    print("ok")
