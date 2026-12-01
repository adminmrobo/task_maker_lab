/* ===================== 과제 실습 연구실 · 실험 패널 ===================== */
function practice(){}
function escH(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function inp(h,name){return ctl(h).querySelector('[name="'+name+'"]');}

/* ---- 1. 퀘스트 (퀘스트 배정실과 같은 계산) ---- */
function sfc32(a,b,c,d){return function(){a>>>=0;b>>>=0;c>>>=0;d>>>=0;var t=(a+b)|0;a=b^(b>>>9);b=(c+(c<<3))|0;c=(c<<21)|(c>>>11);d=(d+1)|0;t=(t+d)|0;c=(c+t)|0;return (t>>>0)/4294967296;};}
function seeded(s){var h1=1779033703^s.length,h2=3024733165^s.length;for(var i=0;i<s.length;i++){var ch=s.charCodeAt(i);h1=Math.imul(h1^ch,3432918353);h1=(h1<<13)|(h1>>>19);h2=Math.imul(h2^ch,2246822507);h2=(h2<<15)|(h2>>>17);}return sfc32(h1,h2,h1^h2,h1&h2);}
var QOPT=[
 ['M1','나이',['10대 후반','20대 초반','20대 중후반','30대 초반','30대 후반'],'character.age'],
 ['M1','국적',['한국','일본','프랑스','미국','이탈리아','영국','스웨덴'],'character.nationality'],
 ['M1','성별',['여성','남성','젠더리스'],'character.profile'],
 ['M1','패션 컨셉',['테크웨어 (Techwear) & 사이버펑크 고글 스타일','스트리트 웨어 (Streetwear) & 오버사이즈 그런지 스타일','클래식 올드머니 (Old Money) & 캐시미어 니트 룩','프렌치 시크 (French Chic) & 린넨 자켓 스타일','미니멀리즘 (Minimalism) & 뉴트럴 톤 슬랙스 룩','와이투케이 (Y2K) & 레트로 미래지향 아웃핏'],'visual_spec · module_4 wardrobe_options'],
 ['M2','대상 업종',['핀테크 (Fintech)','인공지능 교육 (EdTech)','친환경 리테일','친환경 푸드테크','헬스케어 & 메디컬 AI','반려동물 케어 플랫폼'],'character.profile · module_3 장면'],
 ['M2','캐릭터 유형',['안정적이고 신뢰감을 주는 모던한 스타일','귀엽고 친근감 있으며 소통하기 쉬운 스타일','스마트하고 전문적이며 하이테크 느낌을 주는 스타일','따뜻하고 감성적이며 힐링을 선사하는 스타일'],'visual_spec.expression'],
 ['M2','기반 타입',['동물 캐릭터 (Animal)','무생물 캐릭터 (Object)','사람 캐릭터 (Human)','추상적 그래픽 캐릭터 (Abstract)'],'character.type'],
 ['M2','지역색 스타일',['일본 (Kawaii/Anime) 풍','미국 (Retro Cartoon) 풍','중국 (국풍/Chinoiserie) 풍','유럽 (Modern Minimalist Editorial) 풍','동남아 (Tropical Lively) 풍'],'render_quality (화풍)'],
 ['M3','방송 장르',['게임 실황 (Gaming)','노래·음악 방송 (Singing)','잡담·소통 방송 (Just Chatting)','공부·작업 같이하기 (Study With Me)','그림 그리기 방송 (Art Stream)','교양·지식 해설 방송 (Edu-tainment)'],'character.stream_genre'],
 ['M3','캐릭터 기반',['인간 (Human)','수인 — 동물 귀·꼬리 (Kemonomimi)','판타지 종족 — 엘프·용족·천사 (Fantasy Race)','로봇·안드로이드 (Android)','정령·요괴 (Spirit / Yokai)'],'visual_spec (귀·꼬리·뿔 등)'],
 ['M3','세계관 테마',['사이버펑크 미래 도시','동양 판타지 궁궐','마법 학교','달 궤도 우주 정거장','심해 왕국','레트로 80년대 오락실'],'character.worldview'],
 ['M3','성격 콘셉트',['에너지 넘치는 분위기 메이커','차분하고 다정한 힐링형','새침하지만 속은 따뜻한 츤데레형','똑 부러지는 선생님형','엉뚱하고 호기심 많은 탐험가형'],'character.personality'],
 ['M3','메인 컬러',['파스텔 민트 & 라벤더','네온 핑크 & 사이언','크림 & 버건디','블랙 & 골드','스카이블루 & 화이트'],'visual_spec.color_palette (HEX 4개)']];
var MC={M1:'#028090',M2:'#D9822B',M3:'#7B61C9'};
P.quest=function(h){var o=out(h),box=inp(h,'sid');
  function run(){var id=box.value.trim();if(!id){o.innerHTML='<b>학번을 넣어 주세요.</b>';h.innerHTML='';return;}
    var r=seeded(id),rows='';QOPT.forEach(function(q){var v=q[2][Math.floor(r()*q[2].length)];rows+='<tr><td><span class="mm" style="background:'+MC[q[0]]+'">'+q[0]+'</span></td><td>'+q[1]+'</td><td><b>'+escH(v)+'</b></td><td><code>'+q[3]+'</code></td></tr>';});
    h.innerHTML='<div class="tbl qtab"><table><thead><tr><th>미션</th><th>조건</th><th>학번 '+escH(id)+'의 값</th><th>고칠 JSON 자리</th></tr></thead><tbody>'+rows+'</tbody></table></div>';
    o.innerHTML='조건 <b>13개</b> → 고칠 자리 <b>13곳</b>. 조합 수는 MISSION 1 <b>630</b> · MISSION 2 <b>480</b> · MISSION 3 <b>4,500</b>가지. 같은 학번은 언제나 같은 결과입니다.';}
  ctl(h).querySelector('button').addEventListener('click',run);box.addEventListener('keydown',function(e){if(e.key==='Enter')run();});run();};

/* ---- 2. 6요소 ---- */
var SIX=[['subj','주제','Original character, a 24-year-old fictional fashion model','누가 나오는지 정해지지 않아 매번 다른 사람이 나올 수 있음'],
 ['expr','표현','photorealistic studio photo, clean modern mood','화풍이 실사·만화 사이에서 흔들릴 수 있음'],
 ['comp','구도','full-body front view at eye level, 3/4 and side turnaround','자세·시선이 제멋대로라 옷의 핏을 보기 어려움'],
 ['light','조명','neutral 5500K softbox light, key 100% fill 60%','옷 색이 컷마다 달라지거나 그림자가 너무 진할 수 있음'],
 ['bg','배경','plain warm off-white studio backdrop','배경이 복잡해져 캐릭터보다 눈에 띌 수 있음'],
 ['cons','제약','no logos, no text, no watermark, no real celebrity likeness','로고·글자·워터마크가 끼어들 수 있음']];
P.six=function(h){var o=out(h);
  function draw(){var on={};SIX.forEach(function(s){on[s[0]]=inp(h,s[0]).checked;});
    var s=svgOf(h,640,170,'여섯 요소가 켜진 정도를 보여 주는 캐릭터 시트 구역 그림');
    SIX.forEach(function(x,i){var X=10+i*105,ok=on[x[0]];el('rect',{x:X,y:20,width:95,height:110,rx:10,fill:ok?'#e4f5f2':'#f6f8fa',stroke:ok?C.teal:'#c3cbd3','stroke-dasharray':ok?null:'5 4','stroke-width':2},s);
      ktxt(s,X+47,70,x[1],{anchor:'middle',size:16,weight:700,fill:ok?C.teal:'#9aa5b0'});ktxt(s,X+47,96,ok?'켜짐':'빠짐',{anchor:'middle',size:13,fill:ok?C.green:C.red});});
    ktxt(s,320,158,'캐릭터 시트의 여섯 요소 (켜진 요소만 프롬프트에 들어감)',{anchor:'middle',size:12});
    var parts=SIX.filter(function(x){return on[x[0]];}).map(function(x){return x[2];}),miss=SIX.filter(function(x){return !on[x[0]];});
    o.innerHTML='<div class="mini-pre">'+escH(parts.join(', ')||'(비어 있음)')+'</div>'+(miss.length?miss.map(function(x){return '<div><span class="ngx">'+x[1]+' 빠짐</span> — '+x[3]+'</div>';}).join(''):'<span class="okx">여섯 요소가 모두 들어 있습니다.</span> 결과가 틀리면 어느 요소의 줄이 문제인지 찾아 그 줄만 고치세요.');}
  ctl(h).querySelectorAll('input').forEach(function(i){i.addEventListener('change',draw);});draw();};

/* ---- 3. 각도·조명 ---- */
function kColor(k){var t=(k-3200)/(6500-3200);return mix('#ffb35c','#cfe2ff',clamp(t,0,1));}
P.light=function(h){var o=out(h);
  function draw(){var a=+inp(h,'ang').value,k=+inp(h,'k').value,f=+inp(h,'fill').value,b=+inp(h,'back').value;
    var s=svgOf(h,640,300,'카메라 각도와 조명을 옆에서 본 그림');el('rect',{x:0,y:0,width:640,height:300,fill:'#fff'},s);el('line',{x1:0,y1:262,x2:640,y2:262,stroke:C.grid,'stroke-width':2},s);
    var lc=kColor(k);el('circle',{cx:320,cy:140,r:120,fill:lc,opacity:0.18},s);
    // 사람(옆모습 단순화)
    el('circle',{cx:320,cy:78,r:22,fill:'#f3d9c4',stroke:C.ink,'stroke-width':2},s);el('rect',{x:302,y:102,width:36,height:90,rx:12,fill:lc,stroke:C.ink,'stroke-width':2},s);el('rect',{x:306,y:192,width:12,height:70,fill:'#3a3346'},s);el('rect',{x:322,y:192,width:12,height:70,fill:'#3a3346'},s);
    // 카메라: 각도 -는 아래에서 올려다보기
    var R=210,cx=320-R*Math.cos(rad(a)),cy=120-R*Math.sin(rad(a));
    el('line',{x1:cx,y1:cy,x2:320,y2:120,stroke:C.blue,'stroke-width':2,'stroke-dasharray':'6 5'},s);el('rect',{x:cx-18,y:cy-12,width:36,height:24,rx:4,fill:C.navy},s);el('circle',{cx:cx+18,cy:cy,r:6,fill:C.blue},s);
    ktxt(s,cx,cy-20,'카메라 '+(a>0?'+':'')+a+'°',{anchor:'middle',size:13,fill:C.navy,weight:700});
    // 조명 막대
    var L=[['Key',100,C.orange],['Fill',f,C.teal],['Back',b,C.purple]];L.forEach(function(l,i){var y=40+i*34;ktxt(s,470,y+14,l[0],{size:13,weight:700,fill:l[2]});el('rect',{x:520,y:y,width:100,height:16,rx:8,fill:C.grid},s);el('rect',{x:520,y:y,width:l[1],height:16,rx:8,fill:l[2]},s);ktxt(s,620,y+30,l[1]+'%',{anchor:'end',size:12});});
    ktxt(s,470,170,'색온도 '+k+'K',{size:13,weight:700,fill:C.ink});el('rect',{x:470,y:180,width:150,height:18,rx:9,fill:lc,stroke:'#c3cbd3'},s);
    var view=a<=-10?'아래에서 올려다봄 — 다리가 길고 당당해 보이지만 턱·콧구멍이 커 보일 수 있음':a>=10?'위에서 내려다봄 — 작고 귀여워 보이지만 다리가 짧아 보여 옷 비율이 틀어짐':'눈높이 — 옷 비율을 정확히 보이는 기준 각도';
    var tone=k<4300?'따뜻한 빛: 흰 옷이 노랗게 보임':k>6000?'차가운 빛: 흰 옷이 푸르게 보임':'중립 흰빛: 상품 색이 정확한 편';
    var ratio=100/f;var rt=ratio<1.3?'평평한 빛(그림자 거의 없음)':ratio<=2.2?'적당한 입체감(옷 주름이 보임)':'진한 그림자(극적이지만 상품 컷에는 과함)';
    var angTxt=a===0?'eye-level camera':(a<0?'low angle '+(-a)+'° looking up':'high angle '+a+'° looking down');
    o.innerHTML='<b>'+view+'</b><br>'+tone+' · 조명 비율 Key÷Fill = 100÷'+f+' ≈ <b>'+f2(ratio,2)+'</b> → '+rt+'<div class="mini-pre">'+escH(angTxt+', neutral '+k+'K studio light, key light 100% at 45° slightly above, fill '+f+'%, back light '+b+'%')+'</div>';}
  ctl(h).querySelectorAll('input').forEach(function(i){onIn(i,draw);});draw();};

/* ---- 4. 화풍 점검기 ---- */
var MOMI='Smooth glossy resin clay toy finish, extremely rounded belly, big sparkling black beads-like eyes.\nEmotional warm cinematic close-up, highly detailed glossy clay textures, soft volume shader, cinematic bokeh background blur.\n8k UHD, ultra-photorealistic rendering, high-fidelity toy clay and fabric knit textures.';
var FIXED='Clean flat 2D vector mascot illustration, bold clean outline about 3px, simple flat colors, no gradients.\nSimple friendly pose holding a small brand item, plain white background, no text, no logos.\nReadable at app-icon size, consistent proportions across all views.';
var BAD=[['glossy','광택 질감'],['resin','레진'],['clay','점토'],['photorealistic','극사실'],['8k','초고해상도 사진 말'],['bokeh','배경 흐림(사진 말)'],['volume shader','입체 음영'],['cinematic','영화 조명'],['gradient','그라데이션'],['3d render','3D 렌더']];
var GOOD=[['flat','flat (평면)'],['vector','vector (벡터)'],['outline','outline (외곽선)'],['no gradient','no gradients (그라데이션 금지)'],['background','단순한 배경 지정'],['no text','no text (글자 금지)']];
P.style=function(h){var o=out(h);h.innerHTML='<textarea aria-label="점검할 마스코트 프롬프트">'+escH(MOMI)+'</textarea>';var ta=h.querySelector('textarea');
  function check(){var t=ta.value.toLowerCase(),bad=[],good=[],miss=[];
    BAD.forEach(function(b){var re=new RegExp(b[0].replace(' ','\\s*'),'g');var m=t.replace(/no gradients?/g,'').match(re);if(m)bad.push(b[1]+' <code>'+b[0]+'</code>');});
    GOOD.forEach(function(g){(t.indexOf(g[0])>=0?good:miss).push(g[1]);});
    var ok=!bad.length&&!miss.length;
    o.innerHTML=(bad.length?'<div><span class="ngx">지울 말 '+bad.length+'개</span> — '+bad.join(', ')+'</div>':'<div><span class="okx">지울 말 0개</span></div>')+
      (miss.length?'<div><span class="ngx">빠진 말 '+miss.length+'개</span> — '+miss.join(', ')+'</div>':'<div><span class="okx">넣을 말 모두 있음</span></div>')+
      '<div style="margin-top:6px"><b>'+(ok?'화풍 조건 통과 — 이제 결과 그림을 아이콘 크기로 줄여 확인하세요.':'아직 퀘스트의 플랫 벡터 조건과 맞지 않습니다.')+'</b></div>';}
  ctl(h).querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-v');if(v==='fix')ta.value=FIXED;if(v==='reset')ta.value=MOMI;check();});});check();};

/* ---- 5. 표정 강도 ---- */
P.face=function(h){var o=out(h),st={eye:'open',vow:'-'};
  ctl(h).querySelectorAll('.seg').forEach(function(g){var k=g.getAttribute('data-g');g.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){g.querySelectorAll('button').forEach(function(x){x.classList.remove('on');});b.classList.add('on');st[k]=b.getAttribute('data-v');draw();});});});
  function draw(){var m=+inp(h,'mouth').value,l=+inp(h,'lid').value,br=+inp(h,'brow').value,ch=+inp(h,'cheek').value,ti=+inp(h,'tilt').value;
    var s=svgOf(h,640,300,'부품 강도에 따라 바뀌는 정면 얼굴');el('rect',{x:0,y:0,width:640,height:300,fill:'#fff'},s);
    var g=el('g',{transform:'rotate('+(-ti)+' 320 170)'},s);
    el('path',{d:'M220 120 Q320 30 420 120 L430 200 Q320 120 210 200 Z',fill:'#5d4a7a'},g);
    el('ellipse',{cx:320,cy:170,rx:95,ry:110,fill:'#f6dccb',stroke:C.ink,'stroke-width':3},g);
    el('path',{d:'M222 175 Q214 58 320 54 Q426 58 418 175 Q404 128 372 120 Q350 140 322 122 Q292 142 268 122 Q236 130 222 175 Z',fill:'#6b5590',stroke:C.ink,'stroke-width':2},g);
    var lidK=st.eye==='closed'?1:st.eye==='half'?0.5:0;var open=1-lidK,openL=open*(1-l/20*0.45);
    [[280,1],[360,-1]].forEach(function(e){var x=e[0],by=148-br*0.6,inner=x+e[1]*-0;
      el('path',{d:'M'+(x-22)+' '+(by+(ch>12?4:0))+' Q'+x+' '+(by-8-br*0.3)+' '+(x+22)+' '+(by+(ch>12&&e[1]>0?6:0)),stroke:'#3a3346','stroke-width':5,fill:'none','stroke-linecap':'round'},g);
      if(openL<0.15){el('path',{d:'M'+(x-18)+' 178 Q'+x+' '+(186+m*0.15)+' '+(x+18)+' 178',stroke:'#3a3346','stroke-width':4,fill:'none','stroke-linecap':'round'},g);}
      else{var ry=16*openL;el('ellipse',{cx:x,cy:180,rx:16,ry:ry,fill:'#fff',stroke:'#3a3346','stroke-width':3},g);el('ellipse',{cx:x,cy:180+ (1-openL)*4,rx:10,ry:Math.max(3,ry*0.8),fill:'#3b2f63'},g);el('circle',{cx:x+4,cy:176,r:3,fill:'#fff'},g);
        if(l>0)el('rect',{x:x-18,y:180-16,width:36,height:16*(1-openL)+2,fill:'#f6dccb'},g);}});
    if(ch>0){el('ellipse',{cx:262,cy:212,rx:16,ry:8,fill:'#f28c9b',opacity:0.25+ch/25*0.6},g);el('ellipse',{cx:378,cy:212,rx:16,ry:8,fill:'#f28c9b',opacity:0.25+ch/25*0.6},g);}
    var mw=28+m*0.4,lift=m*0.5,V={'-':[0,0],A:[22,16],I:[6,26],U:[12,6],E:[12,20],O:[20,10]}[st.vow];
    if(st.vow==='-')el('path',{d:'M'+(320-mw)+' '+(232-lift)+' Q320 '+(240+lift*0.6-ch*0.3)+' '+(320+mw)+' '+(232-lift),stroke:'#8a3442','stroke-width':4,fill:'none','stroke-linecap':'round'},g);
    else el('ellipse',{cx:320,cy:236,rx:V[1]+m*0.15,ry:V[0]*0.6+4,fill:'#8a3442',stroke:'#5a2030','stroke-width':2},g);
    ktxt(s,20,30,'고개 '+ti+'° · 눈 '+{open:'뜸',half:'반쯤',closed:'감음'}[st.eye]+' · 입 '+(st.vow==='-'?'닫음':st.vow),{size:13,weight:700,fill:C.ink});
    var pos=function(v,mx){return f2(v/mx,2);};
    var en='mouth corners up '+m+'%, eyelids relaxed '+l+'%, eyebrows raised '+br+'%, cheek tension '+ch+'%, head tilt '+ti+'°, eyes '+{open:'fully open',half:'half-closed',closed:'closed'}[st.eye]+(st.vow==='-'?', mouth closed':', mouth shape "'+st.vow+'"')+', same character, same hair and eye color, front view';
    o.innerHTML='범위 안 위치 — 입꼬리 '+pos(m,40)+' · 눈꺼풀 '+pos(l,20)+' · 눈썹 '+pos(br,30)+' · 뺨 '+pos(ch,25)+' · 고개 '+pos(ti,15)+'<div class="mini-pre">'+escH(en)+'</div>'+(m>=30&&br>=15?'<b>밝고 들뜬 표정</b> — 에너지 넘치는 분위기 메이커형에 어울립니다(예시).':m<=20&&l>=8?'<b>차분하고 부드러운 표정</b> — 힐링형에 어울립니다(예시).':ch>=15&&m<=10?'<b>힘이 들어간 표정</b> — 화남·당황 쪽으로 읽힙니다(예시).':'<b>부드러운 기본 표정</b> — 시트의 기준 얼굴로 쓰기 좋습니다(예시).');}
  ctl(h).querySelectorAll('input').forEach(function(i){onIn(i,draw);});draw();};

/* ---- 대결 ---- */
P.duel=function(h){var o=out(h);
  function run(){var R=+inp(h,'rounds').value,d=+inp(h,'drift').value,pd=0.05,T=200,N=10,r=rng(20261201);
    function sim(p){var keep=0;for(var t=0;t<T;t++){for(var a=0;a<N;a++){var alive=1;for(var k=0;k<R;k++){if(r()<p)alive=0;}keep+=alive;}}return keep/(T*N);}
    var robo=sim(d),fly=sim(pd);
    h.innerHTML='<div class="duelbar"><b style="color:var(--c-robo)">주판봇</b><div class="b"><i style="width:'+(robo*100)+'%;background:var(--c-robo)"></i></div><span class="tn">'+f2(robo*100,1)+'%</span></div>'+
      '<div class="duelbar"><b style="color:var(--c-fly)">초파리</b><div class="b"><i style="width:'+(fly*100)+'%;background:var(--c-fly)"></i></div><span class="tn">'+f2(fly*100,1)+'%</span></div>'+
      '<p class="hint">설명용 모형 · 실제 데이터 아님 — 고정값 10가지 × 200번 흉내의 평균. 이론값: 주판봇 (1−'+d+')^'+R+' ≈ '+f2(Math.pow(1-d,R)*100,1)+'%, 초파리 (1−0.05)^'+R+' ≈ '+f2(Math.pow(0.95,R)*100,1)+'%</p>';
    var gap=fly-robo,v;if(Math.abs(gap)<=0.03)v='이번 판은 나눠 갖습니다. 통째로 다시 써도 흔들림이 거의 없다면 두 방법의 차이가 사라집니다.';else if(gap>0)v='초파리 승. 같은 대화창에서 모듈 하나씩 고친 쪽이 같은 캐릭터를 지켰습니다.';else v='주판봇 승. 이 조건에서는 통째로 다시 써도 고정값이 덜 흔들렸습니다.';
    o.innerHTML='<b>조수 하루</b> — 고정값 유지율은 주판봇 쪽 '+f2(robo*100,1)+'%, 초파리 쪽 '+f2(fly*100,1)+'%예요.<br><b>박사 판정</b> — 고치는 방법이 캐릭터를 지킨다. '+v;}
  ctl(h).querySelector('button').addEventListener('click',run);ctl(h).querySelectorAll('input').forEach(function(i){onIn(i,run);});run();};

/* ---- 6. 점검·제출 ---- */
var SAMPLE_MD='# 학번 202612345 · AI 캐릭터 3종 퀘스트\n\n## MISSION 1 패션몰 모델\n- 타겟 페르소나: 20대 초반 일본 국적의 젠더리스\n- 패션 스타일 컨셉: 클래식 올드머니\n최종 프롬프트: { "character": { "name": "Sena", ... } }\n\n## MISSION 2 브랜드 마스코트\n- 대상 업종: 반려동물 케어 플랫폼\n최종 프롬프트: Smooth glossy resin clay toy finish ...\n';
var SAMPLE_FN='202612345_M1_fashion_model.png\n202612345_M2_mascot.png\n202612345_mission3.png\n202612345_prompts.md';
P.check=function(h){var o=out(h);
  h.innerHTML='<label style="display:block;font-weight:700;margin:4px 0">학번 <input type="text" name="sid2" value="202612345" style="font-size:15px;padding:4px 8px;border:1px solid var(--rule);border-radius:8px;width:160px"></label>'+
   '<label style="display:block;font-weight:700;margin:8px 0 4px">학번_prompts.md 내용</label><textarea name="md" aria-label="프롬프트 파일 내용" placeholder="프롬프트 파일 내용을 붙여 넣으세요"></textarea>'+
   '<label style="display:block;font-weight:700;margin:8px 0 4px">제출할 파일 이름 (한 줄에 하나)</label><textarea name="fn" style="min-height:90px" aria-label="파일 이름 목록" placeholder="202612345_M1_fashion_model.png"></textarea>';
  var md=h.querySelector('[name=md]'),fn=h.querySelector('[name=fn]'),sid=h.querySelector('[name=sid2]');
  function check(){var id=sid.value.trim(),t=md.value,L=[],bad=0;
    function item(ok,txt,ng){if(!ok){bad++;if(ng)txt=ng;}L.push('<div>'+(ok?'<span class="okx">✓</span> ':'<span class="ngx">✗</span> ')+txt+'</div>');}
    if(!t.trim()&&!fn.value.trim()){o.innerHTML='프롬프트 파일 내용과 파일 이름을 넣고 <b>점검하기</b>를 누르세요. <b>예시 넣어 보기</b>로 흔한 실수가 담긴 예시를 볼 수 있습니다.';return;}
    item(id&&t.indexOf(id)>=0,'프롬프트 파일에 학번 '+escH(id||'(없음)')+'이 적혀 있음','프롬프트 파일에 학번이 없음 — 맨 위에 학번을 적으세요');
    ['MISSION 1','MISSION 2','MISSION 3'].forEach(function(m){item(t.indexOf(m)>=0,m+' 제목이 있음',m+' 제목이 없음 — 미션을 빠뜨리지 않았는지 보세요');});
    var ex=['Sena','세나','Momi','모미','Nova','노바'].filter(function(w){return t.indexOf(w)>=0;});item(!ex.length,ex.length?'예시 이름이 남아 있음: <b>'+ex.join(', ')+'</b> — 내 캐릭터 이름으로 바꾸세요':'예시 이름(세나·모미·노바)이 남아 있지 않음');
    var cl=/(glossy|resin|clay|photorealistic)/i.test((t.split('MISSION 2')[1]||'').split('MISSION 3')[0]);item(!cl,cl?'MISSION 2에 점토·극사실 화풍 말이 남아 있음 — 4단계 점검기로 고치세요':'MISSION 2에 점토·극사실 화풍 말이 없음');
    var names=fn.value.split(/\n+/).map(function(x){return x.trim();}).filter(Boolean),re=new RegExp('^'+(id||'\\d+').replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'_(M1_fashion_model|M2_mascot|M3_vtuber_sheet(_[ab])?)\\.(png|jpe?g|webp)$');
    names.forEach(function(n){if(n===id+'_prompts.md'){item(true,'<code>'+escH(n)+'</code> 규칙에 맞음');return;}item(re.test(n),'<code>'+escH(n)+'</code> '+(re.test(n)?'규칙에 맞음':'규칙과 다름 — 예: '+escH(id)+'_M3_vtuber_sheet.png'));});
    ['M1','M2','M3'].forEach(function(m){item(names.some(function(n){return n.indexOf('_'+m+'_')>=0&&re.test(n);}),m+' 이미지 파일이 목록에 있음',m+' 이미지 파일이 없거나 이름이 규칙과 다름');});
    item(names.indexOf(id+'_prompts.md')>=0,'<code>'+escH(id)+'_prompts.md</code>가 목록에 있음','<code>'+escH(id)+'_prompts.md</code>가 목록에 없음');
    o.innerHTML=L.join('')+'<div style="margin-top:6px"><b>'+(bad?'고칠 곳 '+bad+'개 — 초파리 연구원: "하나씩 고치고 다시 눌러 봐."':'모두 통과 — 박사: "제출해도 좋습니다!"')+'</b></div>';}
  ctl(h).querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){if(b.getAttribute('data-v')==='sample'){md.value=SAMPLE_MD;fn.value=SAMPLE_FN;}check();});});check();};
