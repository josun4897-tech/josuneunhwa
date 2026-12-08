// Figma 파일 "스크린프리 조작 워크북 사업 정리" (HtBxLzKv5i3srv3Uq0dqsR)
// 페이지 "01 워크북 디자인 시스템" > 섹션 4:74 "6 패키지" 를 채우는 스크립트.
// Figma MCP use_figma 호출 한도 때문에 실행하지 못해 보관해 둔 것. 한도가 풀리면 그대로 실행.
// 치수는 모두 초안 (인쇄소 견적·샘플 후 확정).
for (const [f,s] of [['Jua','Regular'],['Gowun Dodum','Regular'],['Noto Sans KR','Regular'],['Noto Sans KR','Medium'],['Noto Sans KR','Bold']]) await figma.loadFontAsync({family:f,style:s});
const hex = h => ({ r: parseInt(h.slice(1,3),16)/255, g: parseInt(h.slice(3,5),16)/255, b: parseInt(h.slice(5,7),16)/255 });
const solid = h => [{ type: 'SOLID', color: hex(h) }];
const T = (c,f,s,z,h,lh) => { const t=figma.createText(); t.fontName={family:f,style:s}; t.fontSize=z; t.characters=c; t.fills=solid(h); if(lh) t.lineHeight={unit:'PERCENT',value:lh}; return t; };
const fillText = (p,t) => { p.appendChild(t); t.layoutSizingHorizontal='FILL'; t.textAutoResize='HEIGHT'; return t; };
const AL = (dir,name,gap,parent) => { const f=figma.createAutoLayout(dir,{name,itemSpacing:gap}); f.fills=[]; if(parent) parent.appendChild(f); return f; };
const pad = (f,t,r,b,l) => { f.paddingTop=t; f.paddingRight=r??t; f.paddingBottom=b??t; f.paddingLeft=l??r??t; return f; };

const S=1.4; // px per mm
const net = (name,wmm,hmm) => { const f=figma.createFrame(); f.name=name; f.resize(wmm*S+60,hmm*S+40); f.fills=[]; f.clipsContent=false; return f; };
const panel = (p,x,y,w,h,label,fill='#FFFFFF',fs=14,tc='#555555') => { const r=figma.createFrame(); r.name=label||'면'; r.x=30+x*S; r.y=20+y*S; r.resize(w*S,h*S); r.fills=solid(fill); r.strokes=solid('#2B2B2B'); r.strokeWeight=1.5; p.appendChild(r);
  if(label){ const t=T(label,'Gowun Dodum','Regular',fs,tc); r.appendChild(t); t.x=Math.max(4,(r.width-t.width)/2); t.y=Math.max(2,(r.height-t.height)/2); } return r; };
const fold = (p,x1,y1,x2,y2) => { const l=figma.createLine(); p.appendChild(l); const dx=(x2-x1)*S, dy=(y2-y1)*S; l.x=30+x1*S; l.y=20+y1*S; if(dx===0){ l.rotation=-90; l.resize(Math.abs(dy),0);} else l.resize(Math.abs(dx),0); l.strokes=solid('#E85D5D'); l.strokeWeight=2; l.dashPattern=[6,4]; l.name='접는 선'; };
const dim = (p,txt,x,y) => { const t=T(txt,'Noto Sans KR','Medium',13,'#3FA7D6'); p.appendChild(t); t.x=30+x*S; t.y=20+y*S; };

const sec=await figma.getNodeByIdAsync('4:74');
sec.appendChild(T('6  패키지','Noto Sans KR','Bold',22,'#F39237'));
fillText(sec,T('상자를 여는 순간부터 놀이가 시작된다','Jua','Regular',56,'#2B2B2B'));
fillText(sec,T('세 가지 판형: 월 구독 메일러 · 분기 3권 슬립케이스 · 레벨 12권 세트 박스. 아래 전개도는 1mm = 1.4px 비례 초안이며 칼선·치수는 인쇄소 견적과 샘플 제작 후 확정한다. 빨간 점선 = 접는 선, 검정 실선 = 칼선.','Noto Sans KR','Regular',24,'#555555',160));

const row=AL('HORIZONTAL','전개도',28,sec); row.layoutSizingHorizontal='FILL';
const card=(title,sub,parent=row,bg='#FFF8EC')=>{ const c=AL('VERTICAL',title,16,parent); pad(c,28,32); c.cornerRadius=20; c.fills=solid(bg); c.appendChild(T(title,'Jua','Regular',30,'#2B2B2B')); c.appendChild(T(sub,'Noto Sans KR','Regular',16,'#6B6B6B',150)); return c; };

// 1. 메일러 230x310x20
const c1=card('① 월 구독 메일러 박스','내치수 230 × 310 × 20mm · E골 골판지 · 우편함 투입 가능 두께');
const m=net('메일러 전개도',270,675);
const W=230,H=310,D=20,ox=20;
panel(m,ox+2,0,W-4,15,'꽂는 날개','#FFFFFF',11);
panel(m,ox,15,W,H,'뚜껑 (바깥 = 월 테마 일러스트)','#E6F5F3',15,'#26A69A');
panel(m,2,15+8,D-2,H-16,'','#FFFFFF');
panel(m,ox+W,15+8,D-2,H-16,'','#FFFFFF');
panel(m,ox,15+H,W,D,'뒷벽','#FFFFFF',11);
panel(m,ox,15+H+D,W,H,'바닥 (안쪽 = “열면 바로 보이는 첫 장”)','#FFFFFF',15);
panel(m,0,15+H+D,D,H,'옆벽','#FFFFFF',11);
panel(m,ox+W,15+H+D,D,H,'옆벽','#FFFFFF',11);
panel(m,ox,15+H+D+H,W,D,'앞벽','#FFFFFF',11);
fold(m,ox,15,ox+W,15); fold(m,ox,15+H,ox+W,15+H); fold(m,ox,15+H+D,ox+W,15+H+D); fold(m,ox,15+H+D+H,ox+W,15+H+D+H);
fold(m,ox,15+H+D,ox,15+H+D+H); fold(m,ox+W,15+H+D,ox+W,15+H+D+H);
dim(m,'← 230 →',ox+95,15+H+D+H+D+2);
c1.appendChild(m);
const n1=AL('VERTICAL','메모',6,c1); n1.layoutSizingHorizontal='FILL';
for(const s of ['• 안쪽 바닥 인쇄: 토리가 “이번 달은 길을 찾아라!” 한 마디','• 겉면 단색 + 스티커 라벨로 월 교체 → 판 1개로 12개월','• 소량 단계는 무지 박스 + 라벨 스티커로 대체 가능']) fillText(n1,T(s,'Noto Sans KR','Regular',16,'#444444',150));

// 2. 슬립케이스 215x302x25
const c2=card('② 분기 3권 슬립케이스','내치수 215 × 302 × 25mm · 아이보리 350g · 한쪽 열림(책등 쪽 노출)');
const s=net('슬립케이스 전개도',470,352);
const g=15, w=215, d=25, h=302, top=25;
panel(s,0,top+6,g,h-12,'풀','#FFE9A8',11,'#8A6D1E');
panel(s,g,top,w,h,'앞면 · 레벨 색 + 분기 번호','#E6F5F3',15,'#26A69A');
panel(s,g+w,top,d,h,'','#FFFFFF');
panel(s,g+w+d,top,w,h,'뒷면 · 3권 구성 안내','#FFFFFF',15);
panel(s,g,0,w,top,'윗면','#FFFFFF',11); panel(s,g+w+d,0,w,top,'윗면 날개','#FFFFFF',11);
panel(s,g,top+h,w,top,'아랫면','#FFFFFF',11); panel(s,g+w+d,top+h,w,top,'아랫면 날개','#FFFFFF',11);
fold(s,g,top,g,top+h); fold(s,g+w,top,g+w,top+h); fold(s,g+w+d,top,g+w+d,top+h);
fold(s,g,top,g+w,top); fold(s,g,top+h,g+w,top+h); fold(s,g+w+d,top,g+w+d+w,top); fold(s,g+w+d,top+h,g+w+d+w,top+h);
dim(s,'← 215 →',g+90,top+h+top+2); dim(s,'25',g+w+6,top+h+top+2);
c2.appendChild(s);
const n2=AL('VERTICAL','메모',6,c2); n2.layoutSizingHorizontal='FILL';
for(const s2 of ['• 3권(각 32쪽 ≈ 3~4mm) + 교구 여유 → 두께 25mm','• 책등이 보이게 꽂으면 권 번호·레벨 색이 책장에서 이어진다','• 와디즈 리워드 “1분기 세트” 기본 포장']) fillText(n2,T(s2,'Noto Sans KR','Regular',16,'#444444',150));

// 3. 세트 박스 정면 목업
const c3=card('③ 레벨 12권 세트 박스','뚜껑 상자 225 × 312 × 70mm · 하드 합지 · 졸업장 동봉');
const mock=AL('HORIZONTAL','세트 박스 정면 · 옆면',0,c3); mock.counterAxisAlignItems='MAX';
const front=AL('VERTICAL','정면',14,mock); front.resize(315,437); front.primaryAxisSizingMode='FIXED'; front.counterAxisSizingMode='FIXED'; pad(front,28); front.fills=solid('#26A69A'); front.cornerRadius=6;
front.appendChild(T('[브랜드명]','Jua','Regular',20,'#FFFFFF'));
fillText(front,T('줄기 레벨\n1년 세트','Jua','Regular',40,'#FFFFFF',120));
front.appendChild(T('12권 · 교구 72장 · 졸업장','Gowun Dodum','Regular',15,'#E6FFFB'));
const ph=AL('VERTICAL','캐릭터 자리',0,front); ph.layoutGrow=1; ph.layoutSizingHorizontal='FILL'; ph.cornerRadius=12; ph.fills=[{type:'SOLID',color:hex('#FFFFFF'),opacity:0.18}]; ph.primaryAxisAlignItems='CENTER'; ph.counterAxisAlignItems='CENTER'; ph.appendChild(T('토리 + 12개월 테마 지도','Gowun Dodum','Regular',14,'#FFFFFF'));
const side=AL('VERTICAL','옆면',8,mock); side.resize(98,437); side.primaryAxisSizingMode='FIXED'; side.counterAxisSizingMode='FIXED'; pad(side,16,10); side.fills=solid('#1E8A80'); side.counterAxisAlignItems='CENTER';
for (const [k,hx] of [['새싹','#8BC34A'],['줄기','#FFFFFF'],['꽃','#EC6F9C'],['열매','#F39237']]) { const d2=AL('HORIZONTAL','레벨',0,side); pad(d2,4,8); d2.cornerRadius=10; d2.fills=solid(k==='줄기'?'#FFFFFF':'#1E8A80'); d2.strokes=solid(hx); d2.strokeWeight=1.5; d2.appendChild(T(k,'Jua','Regular',13,k==='줄기'?'#1E8A80':hx)); }
const n3=AL('VERTICAL','메모',6,c3); n3.layoutSizingHorizontal='FILL';
for(const s3 of ['• 옆면에 4레벨 표시, 현재 레벨만 칠해짐 → 나란히 꽂으면 성장 기록','• 낱권 구독자가 12권째 받을 때 “빈 세트 박스” 증정 옵션','• 선물·명절 수요용 (스마트스토어 단계)']) fillText(n3,T(s3,'Noto Sans KR','Regular',16,'#444444',150));
c3.layoutGrow=1;

// 구성품 + 디지털
const row2=AL('HORIZONTAL','구성품 · 디지털',28,sec); row2.layoutSizingHorizontal='FILL';
const cc=card('구성품 (월 구독 1회분)','상자를 열면 위에서부터 이 순서로 보인다',row2); cc.layoutGrow=1;
const items=AL('HORIZONTAL','구성품 목록',16,cc); items.layoutSizingHorizontal='FILL';
const item=(no,name,spec,col)=>{ const it=AL('VERTICAL',name,8,items); it.layoutGrow=1; pad(it,18); it.cornerRadius=14; it.fills=solid('#FFFFFF'); it.strokes=solid(col); it.strokeWeight=2;
  it.appendChild(T(no,'Jua','Regular',26,col)); fillText(it,T(name,'Jua','Regular',20,'#2B2B2B')); fillText(it,T(spec,'Noto Sans KR','Regular',14,'#6B6B6B',150)); };
item('1','토리의 편지','엽서 148×100 · 이달 테마 소개 + 아이 이름 쓰는 칸','#EC6F9C');
item('2','워크북 1권','A4 32쪽 중철 · 가운데 대지 교구 포함','#26A69A');
item('3','보상 스티커','별지 A5 · 활동 20칸 + 보너스','#F2B630');
item('4','종이 말·주사위','교구 대지에 전개도 포함 (별도 부품 없음)','#4CAF7A');
item('5','졸업장','레벨 마지막 달(12권째)만 · 다음 레벨 1권 미리보기','#F39237');

const dc=card('디지털 패키지 (PDF판)','인쇄 전 반응 테스트 단계의 판매 형태',row2,'#EEF4FB'); dc.resize(900,dc.height); dc.counterAxisSizingMode='FIXED';
for(const s4 of ['• 파일 1: 활동 PDF (A4, 부모 한 장이 첫 장)','• 파일 2: 교구 PDF (A4, 칼선 포함 · 두꺼운 종이 인쇄 권장)','• 파일 3: 보상판 PDF (스티커 대신 색칠 칸)','• 판매 썸네일 1080×1350: 표지 + “가정 프린터로 바로” 배지','• 미리보기 3쪽: 표지 · 활동 쪽 1 · 교구 쪽 1']) fillText(dc,T(s4,'Noto Sans KR','Regular',17,'#444444',160));
sec.placeholder=false;
return {row:row.id,row2:row2.id};
