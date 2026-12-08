import sys
OUT = sys.argv[1]

SYMBOLS = '''
<svg width="0" height="0" style="position:absolute">
<defs>
<symbol id="rabbit" viewBox="0 0 100 100">
 <ellipse cx="37" cy="26" rx="9" ry="22" fill="#fff" stroke="#333" stroke-width="3"/>
 <ellipse cx="37" cy="28" rx="4" ry="14" fill="#F7B6C2"/>
 <ellipse cx="63" cy="26" rx="9" ry="22" fill="#fff" stroke="#333" stroke-width="3"/>
 <ellipse cx="63" cy="28" rx="4" ry="14" fill="#F7B6C2"/>
 <circle cx="50" cy="64" r="30" fill="#fff" stroke="#333" stroke-width="3"/>
 <circle cx="40" cy="59" r="3.6" fill="#333"/><circle cx="60" cy="59" r="3.6" fill="#333"/>
 <circle cx="32" cy="71" r="5" fill="#F7B6C2"/><circle cx="68" cy="71" r="5" fill="#F7B6C2"/>
 <ellipse cx="50" cy="68" rx="4" ry="3" fill="#F28CA0"/>
 <path d="M50 71 q-4 6 -8 2 M50 71 q4 6 8 2" fill="none" stroke="#333" stroke-width="2" stroke-linecap="round"/>
</symbol>
<symbol id="bear" viewBox="0 0 100 100">
 <circle cx="27" cy="36" r="12" fill="#C98B5B" stroke="#333" stroke-width="3"/><circle cx="27" cy="36" r="6" fill="#EBC8A5"/>
 <circle cx="73" cy="36" r="12" fill="#C98B5B" stroke="#333" stroke-width="3"/><circle cx="73" cy="36" r="6" fill="#EBC8A5"/>
 <circle cx="50" cy="61" r="31" fill="#C98B5B" stroke="#333" stroke-width="3"/>
 <ellipse cx="50" cy="71" rx="14" ry="10" fill="#F1DCC4"/>
 <circle cx="39" cy="55" r="3.6" fill="#333"/><circle cx="61" cy="55" r="3.6" fill="#333"/>
 <ellipse cx="50" cy="67" rx="5" ry="3.5" fill="#333"/>
 <path d="M50 70 v4 M45 76 q5 4 10 0" fill="none" stroke="#333" stroke-width="2" stroke-linecap="round"/>
</symbol>
<symbol id="carrot" viewBox="0 0 100 100">
 <path d="M50 30 q-16 -14 -10 -26 q8 6 10 20 q2 -14 10 -20 q6 12 -10 26z" fill="#6CBF73" stroke="#333" stroke-width="3" stroke-linejoin="round"/>
 <path d="M50 94 L31 40 Q50 26 69 40 Z" fill="#F39237" stroke="#333" stroke-width="3" stroke-linejoin="round"/>
 <path d="M40 50 h8 M45 64 h8 M44 78 h6" stroke="#333" stroke-width="2.5" stroke-linecap="round"/>
</symbol>
<symbol id="tree" viewBox="0 0 100 100">
 <rect x="44" y="58" width="12" height="32" rx="3" fill="#A0703F" stroke="#333" stroke-width="3"/>
 <circle cx="31" cy="52" r="18" fill="#7CC47F" stroke="#333" stroke-width="3"/>
 <circle cx="69" cy="52" r="18" fill="#7CC47F" stroke="#333" stroke-width="3"/>
 <circle cx="50" cy="36" r="24" fill="#7CC47F" stroke="#333" stroke-width="3"/>
 <path d="M28 56 q22 12 44 0" fill="#7CC47F"/>
</symbol>
<symbol id="rock" viewBox="0 0 100 100">
 <path d="M14 78 Q10 52 30 40 Q40 20 62 28 Q86 30 88 58 Q92 80 70 82 Z" fill="#B7B7B7" stroke="#333" stroke-width="3" stroke-linejoin="round"/>
 <path d="M36 48 q8 -8 18 -6 M60 60 q8 2 12 10" fill="none" stroke="#777" stroke-width="3" stroke-linecap="round"/>
</symbol>
<symbol id="bridge" viewBox="0 0 100 100">
 <rect x="4" y="30" width="92" height="40" rx="6" fill="#BFE3F7"/>
 <path d="M10 40 q6 -5 12 0 t12 0 M64 62 q6 -5 12 0 t12 0" fill="none" stroke="#5AA9D6" stroke-width="2.5"/>
 <g fill="#D9A46C" stroke="#333" stroke-width="2.5"><rect x="22" y="16" width="12" height="68" rx="2"/><rect x="38" y="16" width="12" height="68" rx="2"/><rect x="54" y="16" width="12" height="68" rx="2"/><rect x="70" y="16" width="12" height="68" rx="2"/></g>
</symbol>
<symbol id="puddle" viewBox="0 0 100 100">
 <path d="M12 60 Q14 36 40 38 Q56 24 76 36 Q94 44 86 64 Q78 80 50 76 Q16 82 12 60Z" fill="#BFE3F7" stroke="#5AA9D6" stroke-width="3"/>
 <path d="M34 56 q6 -4 12 0 M58 50 q6 -4 12 0" fill="none" stroke="#5AA9D6" stroke-width="2.5" stroke-linecap="round"/>
</symbol>
<symbol id="arrow" viewBox="0 0 100 100"><path d="M50 10 L86 50 H63 V90 H37 V50 H14 Z" stroke="#333" stroke-width="3" stroke-linejoin="round"/></symbol>
<symbol id="scissors" viewBox="0 0 24 24"><g fill="none" stroke="#333" stroke-width="2" stroke-linecap="round"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.5 7.5 L20 18 M8.5 16.5 L20 6"/></g></symbol>
</defs></svg>
'''

def icon(sym, size="100%", extra=""):
    return f'<svg viewBox="0 0 100 100" style="width:{size};height:{size}" {extra}><use href="#{sym}"/></svg>'

DIRS = {"up":(0,"#E85D5D","위로"),"right":(90,"#4CAF7A","오른쪽"),"down":(180,"#4A90D9","아래로"),"left":(270,"#F2B630","왼쪽")}
def arrow(d, size="100%"):
    rot,col,_ = DIRS[d]
    return f'<svg viewBox="0 0 100 100" style="width:{size};height:{size}"><g transform="rotate({rot} 50 50)"><use href="#arrow" fill="{col}"/></g></svg>'

def header(no, title, sub, tools):
    chips = "".join(f'<span class="chip">{t}</span>' for t in tools)
    return f'''<div class="hd"><div class="badge">{no}</div><div class="ht"><h2>{title}</h2><p>{sub}</p></div><div class="tools"><small>준비물</small>{chips}</div></div>'''

def footer(n):
    return f'<div class="ft"><span>길을 찾아라! · 토리의 당근 여행 (샘플)</span><span>{n}</span></div>'

LEGEND = '''<div class="legend"><span><i class="lcut"></i>자르는 선</span><span><i class="lfold"></i>접는 선</span><span><i class="lglue"></i>풀칠하는 곳</span></div>'''

pages = []

# ---------- cover
pages.append(f'''
<section class="page cover">
 <div class="cv-top">손으로 조작하는 워크북 · 4~5세 · 샘플</div>
 <h1>길을 찾아라!</h1>
 <div class="cv-sub">토리의 당근 여행</div>
 <div class="cv-art">
   <div class="cv-path">
     {''.join('<div class="cv-c"></div>' for _ in range(5))}
   </div>
   <div class="cv-rabbit">{icon("rabbit")}</div>
   <div class="cv-carrot">{icon("carrot")}</div>
   <div class="cv-tree t1">{icon("tree")}</div><div class="cv-tree t2">{icon("tree")}</div>
 </div>
 <div class="cv-learn">
   <div><b>오리고</b><span>소근육</span></div>
   <div><b>들추고</b><span>관찰·예측</span></div>
   <div><b>순서대로 놓고</b><span>방향·순서 (코딩 씨앗)</span></div>
   <div><b>직접 만들어</b><span>규칙 안의 자유</span></div>
 </div>
 <div class="cv-toc">
   <h3>이 샘플에 들어 있어요</h3>
   <ol>
     <li><b>1</b> 방향 카드와 친구 인형 만들기 <em>오리기 · 접기</em></li>
     <li><b>2</b> 덮개 속 숨은 길 <em>플랩 · 예측</em></li>
     <li><b>3</b> 카드로 길 알려주기 <em>순서 · 방향</em></li>
     <li><b>4</b> 내가 만든 길, 당근 먼저! <em>2인 보드게임</em></li>
     <li><b>+</b> 부모 가이드 · 테스트 기록표</li>
   </ol>
 </div>
 <div class="cv-name">이름 <span></span></div>
 <div class="ft"><span>© 브랜드명 미정 · 베타 테스트용 샘플</span><span>A4 출력 · 두꺼운 종이(180g 이상) 추천</span></div>
</section>''')

# ---------- page 1: cards & pieces
cards = ""
for d in ["up","right","down","left"]:
    for _ in range(4):
        cards += f'<div class="card cut">{arrow(d,"14mm")}<span>{DIRS[d][2]}</span></div>'

def tent(sym, name):
    return f'''<div class="tent cut">
      <div class="tp flip">{icon(sym,"19mm")}<span>{name}</span></div>
      <div class="foldline"></div>
      <div class="tp">{icon(sym,"19mm")}<span>{name}</span></div>
    </div>'''

pages.append(f'''
<section class="page">
 {header(1,"방향 카드와 친구 인형 만들기","오리기 · 접기 — 앞으로 계속 쓰는 놀잇감을 만들어요",["가위","두꺼운 종이"])}
 {LEGEND}
 <div class="say">“토리가 당근을 찾으러 가요! 길을 알려 줄 <b>방향 카드</b>와 <b>친구 인형</b>을 만들어요.”</div>
 <div class="p1">
   <div>
     <h4>① 방향 카드 16장 <small>선을 따라 오려요</small></h4>
     <div class="cards">{cards}</div>
   </div>
 </div>
 <h4 style="margin-top:5mm">② 세워 놓는 인형 <small>오린 뒤 가운데 접는 선을 접어 세워요 ⌃</small></h4>
 <div class="tents">{tent("rabbit","토리")}{tent("bear","보리")}{tent("carrot","당근")}
   <div class="howto">
     <div class="how-step"><b>1</b>바깥 선을 오려요</div>
     <div class="how-step"><b>2</b>점선을 따라 반으로 접어요</div>
     <div class="how-step"><b>3</b>지붕 모양으로 벌려 세워요</div>
     <p class="tip">어른 팁 · 4세는 곧은 선 위주로 맡기고, 둥근 곳은 함께 잘라 주세요. 다 만든 카드와 인형은 3·4쪽에서 계속 써요.</p>
   </div>
 </div>
 {footer(1)}
</section>''')

# ---------- page 2: flap map
# grid 4x4: S=(3,0), G=(0,3), trees middle, flaps at (0,1) and (2,3)
g2 = {(3,0):"S",(0,3):"G",(1,1):"T",(1,2):"T",(2,1):"T",(2,2):"T",(0,1):"F",(2,3):"F"}
cells = ""
for r in range(4):
    for c in range(4):
        k = g2.get((r,c),"P")
        if k=="S": inner = f'{icon("rabbit","19mm")}<span class="tag">출발</span>'; cls="path"
        elif k=="G": inner = f'{icon("carrot","19mm")}<span class="tag">도착</span>'; cls="path goal"
        elif k=="T": inner = icon("tree","26mm"); cls="forest"
        elif k=="F": inner = '<div class="fspot"><b>★</b>덮개<br>붙이는 곳</div>'; cls="path"
        else: inner = '<div class="steps"></div>'; cls="path"
        cells += f'<div class="c2 {cls}">{inner}</div>'

flap = '''<div class="flap cut"><div class="glue">풀칠 (위쪽만)</div><div class="fface"><b>?</b><span>열어 봐!</span></div></div>'''
tok = lambda s,l: f'<div class="tok cut">{icon(s,"16mm")}<span>{l}</span></div>'
pages.append(f'''
<section class="page">
 {header(2,"덮개 속 숨은 길","들추기 · 예측하기 — “덮개 아래엔 뭐가 있을까?”",["가위","풀"])}
 <ol class="steps-list">
  <li><b>어른</b> 아래 덮개 2장의 <u>풀칠 칸만</u> 풀칠해서 ★칸 위에 붙여요. (아래쪽은 열려야 해요)</li>
  <li><b>어른</b> 바위·다리 카드 중 2장을 몰래 골라 덮개 아래에 쏙 넣어요.</li>
  <li><b>아이</b> 덮개를 열어 보고, 토리가 지나갈 수 있는 길을 손가락으로 따라가요. 길을 색칠해도 좋아요!</li>
 </ol>
 <div class="map2">{cells}</div>
 <div class="q">🥕 바위가 있으면 지나갈 수 없어요. 다리가 있으면 건널 수 있어요. 어느 길로 갈까?</div>
 <div class="cutzone">
   <div class="cz-label"><svg viewBox="0 0 24 24" style="width:5mm;height:5mm"><use href="#scissors"/></svg> 아래를 오려서 쓰세요</div>
   <div class="cz-row">{flap}{flap}<div class="toks">{tok("rock","바위")}{tok("rock","바위")}{tok("bridge","다리")}{tok("bridge","다리")}</div></div>
 </div>
 {footer(2)}
</section>''')

# ---------- page 3: sequencing
g3 = {(4,0):"S",(0,4):"G",(3,0):"T",(3,1):"T",(1,0):"T",(1,1):"T",(2,3):"T",(2,4):"T",(0,2):"T",(4,3):"W"}
cells = ""
for r in range(5):
    for c in range(5):
        k = g3.get((r,c),"P")
        if k=="S": inner = f'{icon("rabbit","17mm")}<span class="tag">출발</span>'
        elif k=="G": inner = f'{icon("carrot","17mm")}<span class="tag">도착</span>'
        elif k=="T": inner = icon("tree","21mm")
        elif k=="W": inner = icon("puddle","20mm")
        else: inner = ""
        cells += f'<div class="c3 {"blk" if k in "TW" else ""}">{inner}</div>'
slots = "".join(f'<div class="slot"><span>{i}</span></div>' for i in range(1,11))
pages.append(f'''
<section class="page">
 {header(3,"카드로 길 알려주기","순서 · 방향 — 화면 없이 배우는 첫 코딩",["방향 카드","토리 인형"])}
 <div class="say">“토리는 나무와 물웅덩이를 지나갈 수 없어요. 방향 카드를 <b>순서대로</b> 놓아서 당근까지 가는 길을 알려 줘!”</div>
 <div class="p3">
   <div class="map3">{cells}</div>
   <div class="rule3">
     <div class="r3t">약속</div>
     <div class="r3i">{arrow("up","9mm")}<span>카드 1장 =<br>1칸 이동</span></div>
     <div class="r3i">{icon("tree","9mm")}<span>나무·물은<br>못 지나가요</span></div>
     <div class="r3t" style="margin-top:3mm">레벨</div>
     <p><b>1</b> 손가락으로 길 따라가기</p>
     <p><b>2</b> 아래 칸에 카드 놓기</p>
     <p><b>3</b> 어른이 <strong>로봇</strong>이 되어 카드대로 인형 움직이기</p>
     <p><b>★</b> 카드 8장보다 짧은 길이 있을까?</p>
   </div>
 </div>
 <h4 style="margin-top:5mm">명령 줄 <small>왼쪽 1번부터 차례로 카드를 놓아요</small></h4>
 <div class="slots">{slots}</div>
 <p class="tip">어른 팁 · 틀려도 바로 고쳐 주지 마세요. 로봇이 카드대로 움직이다 나무에 “쿵!” 부딪히면, 아이가 스스로 어떤 카드를 바꿀지 찾게 해 주세요. 이게 코딩의 ‘디버깅’이에요.</p>
 {footer(3)}
</section>''')

# ---------- page 4: board game
cells = ""
for r in range(7):
    for c in range(7):
        if (r,c)==(6,0): inner=f'{icon("rabbit","13mm")}'; cls="st st-a"
        elif (r,c)==(6,6): inner=f'{icon("bear","13mm")}'; cls="st st-b"
        elif (r,c)==(0,3): inner=f'{icon("carrot","14mm")}'; cls="gl"
        else: inner=""; cls=""
        cells += f'<div class="c4 {cls}">{inner}</div>'
pages.append(f'''
<section class="page">
 {header(4,"내가 만든 길, 당근 먼저!","규칙 안에서 직접 만들기 — 2인 보드게임",["방향 카드","인형 2개","색연필"])}
 <div class="say">“이번엔 내가 길을 만들 차례! 빈칸에 <b>바위 X</b>를 그려서 나만의 길을 만들고, 친구와 당근 먼저 찾기 시합을 해요.”</div>
 <div class="map4">{cells}</div>
 <div class="rules4">
   <div class="rb"><h5>준비</h5>
     <p>① 빈칸 아무 데나 <b>X</b>를 5개 그려요. (X = 바위)</p>
     <p>② 방향 카드 16장을 뒤집어 섞어요.</p>
     <p>③ 토리와 보리를 출발 칸에 세워요.</p></div>
   <div class="rb"><h5>놀이 방법</h5>
     <p>① 차례대로 카드를 1장 뒤집어요.</p>
     <p>② 그 방향으로 1칸 가요. 바위나 벽이면 쉬어요.</p>
     <p>③ 당근에 먼저 도착하면 이겨요!</p></div>
   <div class="rb alt"><h5>바꿔서 놀기</h5>
     <p>· 카드를 2장 뽑아 하나를 골라요 (전략).</p>
     <p>· 바위를 지우고 다시 그려요 (매번 새 판).</p>
     <p>· 혼자서: 카드 몇 장 만에 갈 수 있나 세어 봐요.</p></div>
 </div>
 {footer(4)}
</section>''')

# ---------- parent guide
rows = "".join(f'<tr><td>{a}</td><td></td><td><span class="ck"></span>재미있어함 <span class="ck"></span>보통 <span class="ck"></span>어려워함</td><td></td></tr>' for a in ["1 카드·인형 만들기","2 덮개 속 숨은 길","3 카드로 길 알려주기","4 당근 먼저! 게임"])
pages.append(f'''
<section class="page guide">
 <div class="hd"><div class="badge">+</div><div class="ht"><h2>부모 가이드 · 테스트 기록표</h2><p>아이와 해 본 뒤 기록해 주시면 정식판 제작에 반영돼요</p></div></div>
 <div class="gcols">
  <div class="gbox"><h5>이 워크북이 다른 점</h5>
   <p>스티커를 붙이고 끝나는 대신, <b>오리고·들추고·놓고·직접 만드는</b> 활동으로 구성했어요. 다 하고 나면 카드와 인형, 게임판이 놀잇감으로 남아요.</p></div>
  <div class="gbox"><h5>진행 원칙 3가지</h5>
   <p><b>1.</b> 하루 1활동, 15~20분이면 충분해요.</p>
   <p><b>2.</b> 정답보다 “왜 그 길을 골랐어?”를 물어봐 주세요.</p>
   <p><b>3.</b> 가위질은 꼭 옆에서 함께해 주세요.</p></div>
 </div>
 <div class="gbox"><h5>이렇게 말을 걸어 보세요</h5>
  <div class="qs"><span>“덮개 아래에 뭐가 있을 것 같아?”</span><span>“토리가 나무에 쿵! 어떤 카드를 바꿔 볼까?”</span><span>“이번엔 네가 엄마(아빠)한테 문제를 내 줄래?”</span><span>“더 짧은 길도 있을까?”</span></div></div>
 <h4 style="margin-top:5mm">테스트 기록표</h4>
 <table class="rec"><thead><tr><th>활동</th><th style="width:22mm">집중한 시간</th><th style="width:72mm">아이 반응</th><th>메모 (막힌 곳, 아이가 한 말)</th></tr></thead><tbody>{rows}</tbody></table>
 <div class="gcols" style="margin-top:4mm">
  <div class="gbox"><h5>아이 정보</h5><p>나이 <span class="ln"></span>개월 &nbsp; 가위 사용 <span class="ck"></span>능숙 <span class="ck"></span>보통 <span class="ck"></span>처음</p></div>
  <div class="gbox"><h5>한 가지만 더!</h5><p>다시 해 보자고 한 활동은? <span class="ln" style="width:30mm"></span></p><p>정식판이 나온다면 구매 의향 <span class="ck"></span>있음 <span class="ck"></span>고민 <span class="ck"></span>없음</p></div>
 </div>
 {footer(5)}
</section>''')

CSS = '''
@page{size:A4;margin:0}
*{box-sizing:border-box}
:root{--ink:#2b2b2b;--muted:#6b6b6b;--line:#9a9a9a;--path:#FFF3D6;--accent:#F39237;--soft:#FAF7F0}
html,body{margin:0;background:#fff;color:var(--ink);font-family:"Gowun Dodum","WenQuanYi Zen Hei",sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:11mm 12mm 14mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}
h1,h2,h4,h5,.badge,.cv-sub,.card span,.tag,.tp span,.tok span,.chip{font-family:"Jua","WenQuanYi Zen Hei",sans-serif;font-weight:400}
.hd{display:flex;align-items:center;gap:4mm;padding-bottom:3mm;border-bottom:1.2mm solid var(--accent);margin-bottom:4mm}
.badge{width:13mm;height:13mm;border-radius:50%;background:var(--accent);color:#fff;font-size:8mm;display:flex;align-items:center;justify-content:center;flex:none}
.ht{flex:1}.ht h2{margin:0;font-size:7.4mm}.ht p{margin:1mm 0 0;font-size:3.4mm;color:var(--muted)}
.tools{display:flex;flex-direction:column;align-items:flex-end;gap:1mm}.tools small{font-size:2.8mm;color:var(--muted)}
.chip{display:inline-block;border:0.35mm solid var(--line);border-radius:3mm;padding:0.6mm 2.4mm;font-size:3.2mm;margin-left:1mm}
.ft{position:absolute;left:12mm;right:12mm;bottom:6mm;display:flex;justify-content:space-between;font-size:2.8mm;color:var(--muted)}
h4{font-size:5mm;margin:0 0 2.5mm}h4 small{font-family:"Gowun Dodum",sans-serif;font-size:3.2mm;color:var(--muted);margin-left:2mm}
.say{background:var(--soft);border-radius:4mm;padding:3mm 4mm;font-size:4mm;line-height:1.5;margin-bottom:4mm}
.tip{font-size:3.2mm;color:var(--muted);line-height:1.55;margin:3mm 0 0}
.cut{border:0.45mm dashed #555}
.legend{display:flex;gap:6mm;font-size:3.1mm;color:var(--muted);margin-bottom:3mm}
.legend i{display:inline-block;width:9mm;height:0;vertical-align:middle;margin-right:1.5mm}
.lcut{border-top:0.45mm dashed #555}.lfold{border-top:0.5mm dotted #E85D5D}.lglue{height:3mm!important;background:repeating-linear-gradient(45deg,#ffe9a8 0 1.2mm,#fff 1.2mm 2.4mm);border:0.3mm solid #e2c46c}
/* page1 */
.cards{display:grid;grid-template-columns:repeat(4,40mm);gap:2.5mm;justify-content:center}
.card{height:28mm;border-radius:2.5mm;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1mm}
.card span{font-size:4.2mm}
.tents{display:flex;gap:4mm;align-items:flex-start}
.tent{width:34mm;border-radius:2mm}
.tp{height:31mm;display:flex;flex-direction:column;align-items:center;justify-content:center}
.tp span{font-size:4mm}
.flip{transform:rotate(180deg)}
.foldline{border-top:0.6mm dotted #E85D5D}
.howto{flex:1;padding-left:2mm}
.how-step{display:flex;align-items:center;gap:2mm;font-size:3.6mm;margin-bottom:2.5mm}
.how-step b{width:6.5mm;height:6.5mm;border-radius:50%;background:#4CAF7A;color:#fff;display:flex;align-items:center;justify-content:center;font-size:3.6mm;flex:none}
/* page2 */
.steps-list{margin:0 0 4mm;padding-left:5mm;font-size:3.6mm;line-height:1.55}
.steps-list b{display:inline-block;background:#4A90D9;color:#fff;border-radius:2mm;padding:0 1.6mm;font-size:3mm;margin-right:1mm;font-weight:400}
.map2{display:grid;grid-template-columns:repeat(4,33mm);grid-auto-rows:33mm;width:fit-content;margin:0 auto;border:0.8mm solid var(--ink);border-radius:3mm;overflow:hidden}
.c2{border:0.3mm solid #cfc6b0;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative}
.path{background:var(--path)}.forest{background:#E7F3E2}.goal{background:#FFE3C2}
.tag{position:absolute;top:1.2mm;left:1.6mm;font-size:3mm;background:#fff;border-radius:2mm;padding:0 1.4mm;border:0.3mm solid var(--line)}
.fspot{width:27mm;height:27mm;border:0.5mm dashed #E85D5D;border-radius:2mm;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:3mm;color:#E85D5D;text-align:center;line-height:1.3}
.fspot b{font-size:6mm}
.steps{width:10mm;height:10mm;border-radius:50%;background:#f4e2b8;opacity:.7}
.q{text-align:center;font-size:3.8mm;margin:3mm 0}
.cutzone{border-top:0.5mm dashed #555;padding-top:2mm;margin-top:2mm}
.cz-label{font-size:3mm;color:var(--muted);display:flex;align-items:center;gap:1.5mm;margin-bottom:2.5mm}
.cz-row{display:flex;gap:4mm;align-items:flex-start}
.flap{width:33mm;border-radius:2mm;overflow:hidden}
.glue{height:7mm;font-size:2.7mm;display:flex;align-items:center;justify-content:center;background:repeating-linear-gradient(45deg,#ffe9a8 0 1.2mm,#fff 1.2mm 2.4mm);border-bottom:0.5mm dotted #E85D5D}
.fface{height:30mm;background:#7CC47F;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff}
.fface b{font-family:"Jua",sans-serif;font-size:13mm;line-height:1;font-weight:400}.fface span{font-family:"Jua",sans-serif;font-size:3.4mm}
.toks{display:grid;grid-template-columns:repeat(2,25mm);gap:2.5mm;margin-left:auto}
.tok{height:22mm;border-radius:2mm;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff}
.tok span{font-size:3mm}
/* page3 */
.p3{display:flex;gap:5mm;align-items:flex-start}
.map3{display:grid;grid-template-columns:repeat(5,25mm);grid-auto-rows:25mm;border:0.8mm solid var(--ink);border-radius:3mm;overflow:hidden;flex:none}
.c3{border:0.3mm solid #cfc6b0;background:var(--path);display:flex;align-items:center;justify-content:center;position:relative}
.c3.blk{background:#E7F3E2}
.rule3{flex:1;font-size:3.3mm;line-height:1.5}
.r3t{font-family:"Jua",sans-serif;font-size:4.4mm;margin-bottom:1.5mm}
.r3i{display:flex;align-items:center;gap:2mm;margin-bottom:2mm;background:var(--soft);border-radius:2mm;padding:1.5mm 2mm}
.rule3 p{margin:0 0 1.4mm}.rule3 p b{display:inline-block;width:5mm;height:5mm;border-radius:50%;background:var(--accent);color:#fff;text-align:center;line-height:5mm;font-size:3mm;margin-right:1mm}
.slots{display:grid;grid-template-columns:repeat(5,34mm);grid-auto-rows:30mm;gap:2.5mm;justify-content:center}
.slot{border:0.5mm dashed #4A90D9;border-radius:3mm;background:#F2F8FD;position:relative}
.slot span{position:absolute;top:1mm;left:2mm;font-family:"Jua",sans-serif;font-size:4mm;color:#4A90D9}
/* page4 */
.map4{display:grid;grid-template-columns:repeat(7,21mm);grid-auto-rows:21mm;width:fit-content;margin:0 auto 4mm;border:0.8mm solid var(--ink);border-radius:3mm;overflow:hidden}
.c4{border:0.3mm solid #d8d0bd;background:#FFFBF1;display:flex;align-items:center;justify-content:center}
.st-a{background:#FDE7EC}.st-b{background:#F3E3D3}.gl{background:#FFE3C2}
.rules4{display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm}
.rb{background:var(--soft);border-radius:3mm;padding:3mm;font-size:3.2mm;line-height:1.5}
.rb h5,.gbox h5{margin:0 0 1.5mm;font-size:4.4mm}.rb p{margin:0 0 1mm}
.rb.alt{background:#EEF6EC}
/* cover */
.cover{background:linear-gradient(#FFF7E8,#fff 60%)}
.cv-top{font-size:3.6mm;color:var(--muted);letter-spacing:.3mm}
.cover h1{font-size:20mm;margin:6mm 0 0;color:var(--accent);line-height:1}
.cv-sub{font-size:8mm;margin-top:2mm}
.cv-art{position:relative;height:78mm;margin:8mm 0 6mm}
.cv-path{position:absolute;left:18mm;right:18mm;top:44mm;display:flex;gap:2mm}
.cv-c{flex:1;height:22mm;background:var(--path);border:0.5mm solid #e4d3a8;border-radius:3mm}
.cv-rabbit{position:absolute;left:12mm;top:4mm;width:48mm;height:48mm}
.cv-carrot{position:absolute;right:16mm;top:10mm;width:40mm;height:40mm}
.cv-tree{position:absolute;width:30mm;height:30mm}.t1{left:72mm;top:0}.t2{left:100mm;top:10mm;width:24mm;height:24mm}
.cv-learn{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin-bottom:7mm}
.cv-learn div{background:#fff;border:0.4mm solid #eadfc6;border-radius:3mm;padding:3mm;text-align:center}
.cv-learn b{display:block;font-family:"Jua",sans-serif;font-weight:400;font-size:4.6mm}.cv-learn span{font-size:3mm;color:var(--muted)}
.cv-toc h3{font-family:"Jua",sans-serif;font-weight:400;font-size:5mm;margin:0 0 2mm}
.cv-toc ol{list-style:none;padding:0;margin:0}
.cv-toc li{display:flex;align-items:center;gap:3mm;font-size:4mm;padding:2mm 0;border-bottom:0.3mm dashed #ddd}
.cv-toc li b{width:7mm;height:7mm;border-radius:50%;background:var(--accent);color:#fff;display:flex;align-items:center;justify-content:center;font-size:3.6mm;flex:none}
.cv-toc em{margin-left:auto;font-style:normal;font-size:3.2mm;color:var(--muted)}
.cv-name{margin-top:7mm;font-family:"Jua",sans-serif;font-size:5mm}.cv-name span{display:inline-block;width:70mm;border-bottom:0.4mm solid var(--ink);margin-left:3mm}
/* guide */
.gcols{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-bottom:3mm}
.gbox{background:var(--soft);border-radius:3mm;padding:3.5mm;font-size:3.4mm;line-height:1.55}.gbox p{margin:0 0 1mm}
.qs{display:grid;grid-template-columns:1fr 1fr;gap:2mm}.qs span{background:#fff;border-radius:2mm;padding:2mm 3mm}
.rec{width:100%;border-collapse:collapse;font-size:3.2mm}
.rec th{background:#FFE3C2;font-family:"Jua",sans-serif;font-weight:400;font-size:3.6mm;padding:2mm;border:0.3mm solid #d9cbb0}
.rec td{border:0.3mm solid #d9cbb0;height:15mm;padding:1.5mm 2mm}
.ck{display:inline-block;width:3.2mm;height:3.2mm;border:0.35mm solid #555;border-radius:0.6mm;vertical-align:middle;margin:0 0.8mm 0 2mm}
.ln{display:inline-block;width:14mm;border-bottom:0.3mm solid #555}
'''

html = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>길을 찾아라 샘플</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Dodum&display=block" rel="stylesheet">
<style>{CSS}</style></head><body>{SYMBOLS}{"".join(pages)}</body></html>'''
open(OUT,"w").write(html)
