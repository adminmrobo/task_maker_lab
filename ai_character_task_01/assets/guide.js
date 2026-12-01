/* 구조 먼저 그리기 연구실 06 · 표정 편 — 실험 패널 모음 (외부 라이브러리 없음) */
(function(){
'use strict';
var NS='http://www.w3.org/2000/svg';
var C={teal:'#0f8f84',orange:'#e8731a',navy:'#1e2f6e',blue:'#2458d6',green:'#13733a',red:'#c9302c',purple:'#6b4fb0',grid:'#e3e8ee',muted:'#5b6874',ink:'#16212b'};
var KFONT='"IBM Plex Sans KR","Malgun Gothic","Noto Sans KR",sans-serif';
var RM=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var P={};

/* ---------- 공용 도구 ---------- */
function el(tag,a,parent){var e=document.createElementNS(NS,tag);for(var k in a){if(a[k]!=null)e.setAttribute(k,a[k]);}if(parent)parent.appendChild(e);return e;}
function ktxt(p,x,y,s,a){a=a||{};var t=el('text',{x:x,y:y,'font-size':a.size||13,fill:a.fill||C.muted,'font-family':KFONT,'text-anchor':a.anchor||'start','font-weight':a.weight||'normal'},p);t.textContent=s;return t;}
function svgOf(h,W,H,label){h.innerHTML='';return el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':'실험 그림: '+(label||noteOf(h))},h);}
function noteOf(h){var n=h.parentNode&&h.parentNode.querySelector('.ph small');return n?n.textContent:'';}
function canvasOf(h,W,H,mw){h.innerHTML='';var c=document.createElement('canvas');c.width=W;c.height=H;c.style.width='100%';c.style.maxWidth=(mw||W*1.2)+'px';c.style.margin='0 auto';c.style.height='auto';c.style.display='block';c.style.borderRadius='10px';c.setAttribute('role','img');c.setAttribute('aria-label','실험 그림: '+noteOf(h));h.appendChild(c);return c;}
function out(h){return h.parentNode.querySelector('.readout');}
function ctl(h){return h.parentNode.querySelector('.ctrl');}
function f2(v,d){d=d==null?2:d;if(d===0)return String(Math.round(v));var m=Math.pow(10,d);var s=(Math.round(v*m)/m).toFixed(d);s=s.replace(/\.?0+$/,'');if(s==='-0')s='0';return s;}
function num(v,d){return v<0?'−'+f2(-v,d):f2(v,d);}
function clamp(v,a,b){return Math.max(a,Math.min(b,v));}
function lerp(a,b,t){return a+(b-a)*t;}
function hex(c){c=c.replace('#','');return[parseInt(c.substr(0,2),16),parseInt(c.substr(2,2),16),parseInt(c.substr(4,2),16)];}
function rgb(a){return 'rgb('+a.map(function(v){return Math.round(clamp(v,0,255));}).join(',')+')';}
function mix(c1,c2,t){var a=hex(c1),b=hex(c2);return rgb([lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t)]);}
function shade(c,k){var a=hex(c);return rgb([a[0]*k,a[1]*k,a[2]*k]);}
function rad(d){return d*Math.PI/180;}
function seg(h,sel,cb){var bs=ctl(h).querySelectorAll(sel);bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on');});b.classList.add('on');cb(b);});});}
function rng(seed){var s=seed>>>0||1;return function(){s=(s*1664525+1013904223)>>>0;return s/4294967296;};}
function onIn(inp,f){inp.addEventListener('input',f);}
function svgPt(s,e){var m=s.getScreenCTM().inverse();var q=s.createSVGPoint();q.x=e.clientX;q.y=e.clientY;return q.matrixTransform(m);}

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

/* ---- 부록: 테마송 설계 ---- */
var SUSE=[['MISSION 1 모델의 런웨이 BGM','runway','fashion runway background music'],['MISSION 2 마스코트의 광고 징글','jingle','short catchy brand jingle'],['MISSION 3 버튜버의 방송 오프닝 테마','opening','livestream opening theme'],['MISSION 3 버튜버의 방송 엔딩 테마','ending','livestream ending theme']];
var SGEN=[['시티팝','city pop','electric piano, slap bass, soft synth pads'],['로파이 힙합','lo-fi hip hop','dusty drums, mellow keys, vinyl crackle'],['신스웨이브','synthwave','retro analog synths, gated drums, arpeggio'],['어쿠스틱 포크','acoustic folk','acoustic guitar, light percussion, harmonica'],['일렉트로닉 댄스','EDM','punchy kick, bright synth lead, build-up and drop'],['스윙 재즈','swing jazz','upright bass, brushed drums, muted trumpet, piano'],['시네마틱 오케스트라','cinematic orchestral','strings, brass, timpani, choir pads'],['K-팝 댄스','K-pop dance','tight drums, synth bass, catchy hook']];
var STEMPO=[['느리게 · 70~90 BPM',84],['보통 · 100~120 BPM',110],['빠르게 · 128~150 BPM',136]];
var SVOC=[['여성 보컬','female vocal'],['남성 보컬','male vocal'],['남녀 듀엣','male and female duet vocals'],['보컬 없는 연주곡','no vocals, instrumental']];
var SLEN=[['30초',0.5],['1분',1],['2분',2]];
function selOf(name,label,arr){return '<label>'+label+' <select name="'+name+'">'+arr.map(function(a,i){return '<option value="'+i+'">'+a[0]+'</option>';}).join('')+'</select></label>';}
P.song=function(h){var c=ctl(h),o=out(h);
  c.innerHTML='<label>캐릭터 이름 <input type="text" name="cname" value="Nova" maxlength="20" style="width:110px;padding:4px 8px;border:1px solid var(--rule);border-radius:8px"></label>'+selOf('use','곡 용도',SUSE)+selOf('gen','장르',SGEN)+selOf('tem','템포',STEMPO)+selOf('voc','보컬',SVOC)+selOf('len','길이',SLEN)+'<label>BPM <input type="range" name="bpm" min="60" max="160" step="1" value="104"></label>';
  c.querySelector('[name=use]').value=2;c.querySelector('[name=gen]').value=0;c.querySelector('[name=tem]').value=1;c.querySelector('[name=voc]').value=0;c.querySelector('[name=len]').value=1;
  var bpm=c.querySelector('[name=bpm]');
  c.querySelector('[name=tem]').addEventListener('change',function(){bpm.value=STEMPO[+this.value][1];draw();});
  function draw(){var nm=(c.querySelector('[name=cname]').value.trim()||'My Character'),u=SUSE[+c.querySelector('[name=use]').value],g=SGEN[+c.querySelector('[name=gen]').value],v=SVOC[+c.querySelector('[name=voc]').value],L=SLEN[+c.querySelector('[name=len]').value],b=+bpm.value;
    var bars=b*L[1]/4,inst=v[1].indexOf('instrumental')>=0,lines=Math.max(0,Math.floor((bars-4)/2));
    var title=nm+(u[1]==='runway'?' Runway Walk':u[1]==='jingle'?' Jingle':u[1]==='opening'?"'s Opening":"'s Ending");
    var style=g[1]+', '+b+' bpm, '+u[2]+', '+g[2]+', '+v[1];
    var parts=L[1]<=0.5?['Intro','Chorus','Outro']:L[1]<=1?['Intro','Verse','Chorus','Outro']:['Intro','Verse','Pre-Chorus','Chorus','Verse','Chorus','Bridge','Chorus','Outro'];
    var ly=parts.map(function(p){if(inst||p==='Intro'||p==='Outro')return '['+p+']'+(inst?'\n[Instrumental]':'\n(연주)');return '['+p+']\n(가사 '+(p==='Chorus'?'2':'2~4')+'줄 — '+nm+' 이름이나 핵심 낱말을 반복)';}).join('\n\n');
    var s=svgOf(h,640,90,'곡 길이를 마디로 나눈 막대');var W=600/Math.max(bars,1);
    for(var k=0;k<Math.round(bars);k++){el('rect',{x:20+k*W,y:24,width:Math.max(1,W-2),height:30,rx:3,fill:k<2||k>=Math.round(bars)-2?'#c3cbd3':C.teal},s);}
    ktxt(s,20,16,b+' BPM × '+L[0]+' = '+f2(b*L[1],1)+'박 → '+f2(bars,1)+'마디 (회색: 시작·끝 연주)',{size:13,weight:700,fill:C.ink});
    ktxt(s,20,78,inst?'연주곡 — 가사 대신 [Instrumental] 태그':'노래하는 줄은 대략 '+lines+'줄 안팎 (한 줄 약 2마디, 예시값)',{size:12});
    o.innerHTML='<b>Title</b><div class="mini-pre">'+escH(title)+'</div><b>Style</b><div class="mini-pre">'+escH(style)+'</div><b>Lyrics 뼈대</b><div class="mini-pre">'+escH(ly)+'</div>'+(L[1]<=0.5&&!inst&&lines<6?'<span class="okx">짧은 곡 — 후렴 한두 줄로 이름을 남기세요.</span>':'')+'<div class="hint">가사는 직접 쓰거나, AI 초안을 내 말로 고쳐 쓰세요. 실존 가수·곡 이름은 넣지 않습니다.</div>';}
  c.querySelectorAll('input,select').forEach(function(i){i.addEventListener('input',draw);i.addEventListener('change',draw);});draw();};
/* ===================== 퀴즈·지식 색인·꾸러미 ===================== */
function quiz(q){var ans=+q.getAttribute('data-ans');var fb=q.querySelector('.fb');var OK=q.querySelector('.qok'),NO=q.querySelector('.qno');q.querySelectorAll('.opts button').forEach(function(b,i){b.addEventListener('click',function(){q.querySelectorAll('.opts button').forEach(function(x){x.classList.remove('ok','no');});b.classList.add(i===ans?'ok':'no');fb.innerHTML=i===ans?'⭕ '+OK.innerHTML:'❌ '+NO.innerHTML;});});}
function kg(){var raw=document.getElementById('kg-raw');var mount=document.getElementById('kg-mount');if(!raw||!mount)return;var K=JSON.parse(raw.textContent);
  mount.innerHTML='<input class="kg-search" type="search"><div class="kg-list"></div>';var list=mount.querySelector('.kg-list'),inp=mount.querySelector('input');inp.placeholder='개념 찾기 (예: 눈썹, 홍조, 섞기)';inp.setAttribute('aria-label','지식 색인 검색');
  var TY={Concept:'개념',Method:'방법',Analogy:'비유',Application:'쓰임',OpenQuestion:'열린 질문'};var pre=document.body.getAttribute('data-root')||'';
  function render(){var qv=inp.value.trim().toLowerCase();list.innerHTML=K.nodes.filter(function(n){return !qv||(n.label.ko+' '+n.label.en+' '+n.definition.ko).toLowerCase().indexOf(qv)>=0;}).map(function(n){
    var nb=K.edges.filter(function(e){return e.s===n.id||e.o===n.id;}).map(function(e){var o=e.s===n.id?e.o:e.s;var m=K.nodes.filter(function(x){return x.id===o;})[0];return m?m.label.ko:'';}).filter(Boolean);
    return '<div class="kg-item"><span class="t">'+(TY[n.type]||n.type)+'</span><b>'+n.label.ko+'</b><span class="muted">'+n.label.en+'</span><div>'+n.definition.ko+'</div>'+(nb.length?'<div class="muted" style="font-size:12.5px">이웃: '+nb.join(', ')+'</div>':'')+'<a href="'+pre+n.page+n.anchor+'">설명 보러 가기 →</a></div>';}).join('');}
  inp.addEventListener('input',render);render();var ex=document.getElementById('export-mount');if(!ex)return;
  ex.innerHTML='<div class="exp-btns"><button class="btn" data-x="json">kg.json</button><button class="btn" data-x="ld">JSON-LD</button><button class="btn" data-x="ttl">Turtle (Protégé)</button><button class="btn" data-x="csv">CSV (Neo4j·Gephi)</button><button class="btn" data-x="bib">BibTeX</button><button class="btn" data-x="ris">RIS</button></div>';
  function dl(name,text,type){var b=new Blob([text],{type:type||'text/plain'});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500);}
  var base=K.page;var refs=JSON.parse((document.getElementById('refs-csl')||{textContent:'[]'}).textContent);
  ex.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){var x=b.getAttribute('data-x');
    if(x==='json')dl(base+'.kg.json',JSON.stringify(K,null,2),'application/json');
    if(x==='ld')dl(base+'.jsonld',document.getElementById('kg-ld').textContent,'application/ld+json');
    if(x==='ttl'){var t='@prefix lab: <urn:lab:> .\n@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n@prefix skos: <http://www.w3.org/2004/02/skos/core#> .\n\n';K.nodes.forEach(function(n){t+='<urn:'+n.id+'> a lab:'+n.type+' ;\n  skos:prefLabel "'+n.label.ko+'"@ko , "'+n.label.en+'"@en ;\n  rdfs:comment "'+n.definition.ko.replace(/"/g,'\\"')+'"@ko .\n\n';});K.edges.forEach(function(e){t+='<urn:'+e.s+'> lab:'+e.p+' <urn:'+e.o+'> .\n';});dl(base+'.ttl',t,'text/turtle');}
    if(x==='csv'){var c='id,type,label_ko,label_en,anchor\n'+K.nodes.map(function(n){return [n.id,n.type,n.label.ko,n.label.en,n.page+n.anchor].map(function(v){return '"'+String(v).replace(/"/g,'""')+'"';}).join(',');}).join('\n');c+='\n\nsource,relation,target\n'+K.edges.map(function(e){return [e.s,e.p,e.o].join(',');}).join('\n');dl(base+'.csv',c,'text/csv');}
    if(x==='bib')dl(base+'.bib',refs.map(function(r){return '@misc{'+r.id+',\n  title = {'+r.title+'},\n  author = {'+r.author+'},\n  note = {'+(r.note||'')+'},\n  year = {'+r.year+'}\n}';}).join('\n\n'));
    if(x==='ris')dl(base+'.ris',refs.map(function(r){return 'TY  - GEN\nTI  - '+r.title+'\nAU  - '+r.author+'\nPY  - '+r.year+'\nN1  - '+(r.note||'')+'\nER  - ';}).join('\n'));});});}

function boot(){document.querySelectorAll('[data-panel]').forEach(function(h){var k=h.getAttribute('data-panel');if(P[k]){try{P[k](h);}catch(e){h.textContent='실험을 불러오지 못했습니다.';if(window.console)console.warn(k,e);}}});
  document.querySelectorAll('.quiz').forEach(quiz);kg();practice();
  var pr=document.getElementById('prog');if(pr)window.addEventListener('scroll',function(){var d=document.documentElement;pr.style.width=(100*d.scrollTop/Math.max(1,d.scrollHeight-d.clientHeight))+'%';},{passive:true});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
})();
