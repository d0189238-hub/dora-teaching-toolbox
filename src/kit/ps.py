import sys,re,subprocess; sys.path.insert(0,'/home/claude/kit')
from build import build
D='/home/claude/dora-teaching-toolbox'
old=subprocess.run(['git','-C',D,'show','b01dcf6:plane-shapes/index.html'],capture_output=True).stdout.decode()
qg=re.search(r'/\*GEN-START\*/(.*?)/\*GEN-END\*/',old,re.S).group(1)
def sub(a,b,n=1):
    global qg
    assert qg.count(a)==n,(a,qg.count(a)); qg=qg.replace(a,b)
sub('return{round,rng,','return{g1pick,g1name,g1count,g2perim,g3sq,g3side,g3count,g4triSide,g4triAng,g4fam,g4quad,g4perp,g4perim,g5tri,g5quad,g5ineq,g5pg,HINTS,randPoly,fit,svg,polyEl,edgeLbl,vertLbl,rightMk,triFromSides,round,rng,')
sub('case\'pick\':return','case\'pick\':return'); sub('return{round','return{round',0) if 0 else None
qg=qg.replace("FAM,fromAngles,convex}","FAM,fromAngles,convex}").replace("randPoly,fit,svg","randPoly,fit,svg")
qg=re.sub(r'(return\{g1pick.*?),HINTS,QUADS',r'\1,QUADS',qg)
grab=lambda a,b:old[old.index(a):old.index(b,old.index(a))]
geo=grab("const D=Math.PI/180;\nconst lens","/* ================= 認識圖形").replace("function dragger(svgEl,get,set,done)","function dragger(svgEl,set)").replace("const up=()=>{if(di>=0&&done)done();di=-1;}","const up=()=>{di=-1;}")
pre=grab("const PRE={tri","const EX={"); area=grab("const area=P=>","function lenTxt")
mini=grab("function mini(","function legendHTML"); leg=grab("function legendHTML","function triA"); figw=grab("function figWith(","function clsInit")
mat=re.search(r" const Q=\{'正方形':\[\[0,0\].*?(?= const sym=)",old,re.S).group(0)
asp=grab("function asStage(","function asDraw")
css='''
:root{--green:var(--mh);--clay:var(--hh);--blue:var(--ac);--must:var(--ye);--rose:#c1848f;--paper:var(--card);--grid:var(--line)}
svg text{paint-order:stroke;stroke:var(--card);stroke-width:4px;stroke-linejoin:round}
.sheet{width:100%;height:100%;container-type:size;background:var(--card);border-radius:36px;position:relative;overflow:hidden;display:grid;place-items:center}.sheet>svg{position:absolute;inset:3%;width:94%;height:94%}
.sheet.two>svg{inset:2% 3% 20%;width:94%;height:78%}.lgd{position:absolute;inset:auto 0 8px;display:flex;flex-wrap:wrap;justify-content:center;gap:2px 16px;font-size:clamp(.72rem,2.1vh,1.15rem);color:var(--mute);line-height:1.5}.lgd span{display:inline-flex;align-items:center;gap:6px}.lgd svg{width:34px;height:28px}
.sv-grid{stroke:var(--grid);stroke-width:1}.sv-shape{fill:color-mix(in srgb,var(--blue) 24%,transparent);stroke:var(--ink);stroke-width:4;stroke-linejoin:round}
.sv-lbl{fill:var(--ink);font-size:20px}.sv-deg{fill:var(--clay);font-size:21px}.mini .sv-deg.big{font-size:26px}
.sv-rt,.q-rt{fill:color-mix(in srgb,var(--green) 18%,transparent);stroke:var(--green);stroke-width:3.2}.sv-mk,.q-mk{fill:none;stroke:var(--clay);stroke-width:3.2;stroke-linecap:round}.sv-par,.q-par{fill:none;stroke:var(--blue);stroke-width:3.6;stroke-linecap:round;stroke-linejoin:round}
.sv-h{fill:var(--paper);stroke:var(--green);stroke-width:5;cursor:grab}.sv-hit{fill:transparent;cursor:grab}.drag{touch-action:none}
.sv-wedge{stroke:var(--ink);stroke-width:1.5;stroke-linejoin:round}.w0{fill:var(--clay)}.w1{fill:var(--must)}.w2{fill:var(--blue)}.w3{fill:var(--rose)}
.sv-line{stroke:var(--ink);stroke-width:5;stroke-linecap:round}.sv-ext{stroke:var(--mute);stroke-width:1.5;stroke-dasharray:6 6}.glow .sv-line{stroke:var(--ok);stroke-width:7}.sv-walk{stroke:var(--clay);stroke-width:8;stroke-linecap:round}.sv-bug{fill:var(--clay);stroke:var(--card);stroke-width:3}
.q-shape{fill:color-mix(in srgb,var(--blue) 24%,transparent);stroke:var(--ink);stroke-width:2.6;stroke-linejoin:round}.q-good{fill:color-mix(in srgb,var(--ok) 34%,transparent);stroke:var(--ok);stroke-width:3.6}.q-lbl{fill:var(--ink);font-size:16px}.q-ans{fill:var(--clay);font-size:18px}.q-line{stroke:var(--ink);stroke-width:3;stroke-linecap:round}
.paper .qfig{display:block;width:100%;height:min(46cqh,300px);margin:8px auto 0}.paper.fg{font-size:clamp(1.1rem,min(4vh,2.6cqw + .6rem),2.2rem);line-height:1.55;padding:clamp(10px,2.4vh,28px)}
.rows{display:grid;gap:clamp(6px,1.1vh,12px)}.rows button{border:0;background:var(--card);border-radius:18px;min-height:clamp(46px,7.6vh,70px);display:flex;align-items:center;justify-content:space-between;gap:12px;padding:4px 20px;font-size:clamp(1.02rem,2.6vh,1.6rem);line-height:1.4;text-align:left}.rows b{font-weight:400;color:var(--mh);text-align:right}.rows .q{color:var(--mute)}.rows .n{color:var(--ng)}
#epre{justify-content:center}#epre button{min-height:44px;padding:2px 13px;font-size:clamp(.92rem,2.2vh,1.3rem)}
.mx{border-collapse:collapse;width:96%;font-size:clamp(.8rem,3.3cqh,1.5rem);text-align:center}.mx td,.mx th{border-bottom:2px solid var(--line);padding:.35em .2em;font-weight:400}.mx{margin-bottom:26px}.mx svg{height:min(10cqh,60px);width:15cqw;vertical-align:middle;margin-right:.4em}.mx td:first-child{text-align:left;white-space:nowrap}.mx .y{color:var(--ok)}.mx .n{color:var(--ng)}.mx .m{color:var(--mute)}.mx tr.on td{background:color-mix(in srgb,var(--ye) 30%,transparent)}
@media(max-width:800px),(orientation:portrait){.mx{font-size:clamp(.68rem,3.6cqh,1.2rem);line-height:1.3}.mx td,.mx th{padding:.12em .2em}.sheet{border-radius:24px}.paper .qfig{height:min(17dvh,40cqh)}}
@media(max-width:560px){.rows button{min-height:44px;padding:2px 14px}.rows{gap:5px}#epre{flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start;scrollbar-width:none}#epre button{flex:none}.opts.lg button{min-height:44px}.lgd{gap:0 8px;font-size:.68rem}}
'''
js=geo+pre+area+mini+leg+figw+asp+r'''
const RND=Math.random,sheet=(s,l)=>`<div class="sheet${l?' two':''}">${s}${l?`<div class="lgd">${legendHTML()}</div>`:''}</div>`;
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const pts=P=>P.map(p=>f1(p[0])+','+f1(p[1])).join(' ');
/* 題目產生器的題目 → 單元題 */
const wrap=(fn,o={})=>{let q,i=0;do q=fn(RND);while(o.ok&&!o.ok(q)&&i++<200);const H=QG.HINTS(q),num=q.kind=='num';
  return{id:q.text+q.answer,q,H,ask:o.ask?o.ask(q):q.text,cho:num?null:q.choices,parts:o.parts?o.parts(q):num?[{a:q.answer},' '+q.unit]:[{a:q.answer}],ok:o.exp?o.exp(q):q.explain,leg:o.leg,mat:o.mat,wrong:o.wrong?v=>o.wrong(q,v)||H[Math.min(W.k,1)]:()=>H[Math.min(W.k,1)]}};
const stepH=(P,W)=>{const h=P.H[Math.min(W.k,P.H.length-1)];W.k++;return h};
const drawQ=(P,W,el)=>{el.innerHTML=P.mat?sheet(matrix(P.mat)):sheet((W.done&&P.q.figA||P.q.fig)||'',P.leg)};
const matrix=on=>{'''+mat+r'''const sym={y:'✓',m:'△',n:'✗'};return'<table class="mx"><thead><tr><th>圖形</th><th>平行的對邊</th><th>四個直角</th><th>四邊等長</th></tr></thead><tbody>'+ROWS.map(([k,p,r,e])=>`<tr class="${on.includes(k)?'on':''}"><td>${figWith(Q[k])}${k}</td><td>${p}</td><td class="${r}">${sym[r]}</td><td class="${e}">${sym[e]}</td></tr>`).join('')+'</tbody></table><div class="lgd">✓ 一定有　△ 不一定　✗ 沒有</div>'};
const also=k=>ALSO[k]?`<br>${k}也是${ALSO[k].join('、')}。`:'';
KIT.units={
explore:{nm:'變形看看',show(){enew(GR<3?'三角形':GR==3?'長方形':'三角形')}},
/* 幾條邊、幾個角 */
count:{nm:'幾條邊',modes:()=>[['side','有幾條邊'],['corner','有幾個角']],hint:CNT+'一個',
  make(m){const n=rnd(3,4),P=QG.fit(QG.randPoly(RND,n),300,210,30),s=m=='side',u=s?'條邊':'個角';return{id:m+Math.round(P[0][0]*P[1][1]),P,n,s,ask:s?'這個形狀有幾條邊？':'這個形狀有幾個角？',parts:[{a:n},' '+u],ok:`${n==3?'三角形':'四邊形'}有 ${n} 條邊、${n} 個角。`,wrong:()=>s?'從一個角出發，沿著邊走一圈，走過一條就'+CNT+'一條。':'角就是兩條邊碰在一起的地方，再'+CNT+'一次。'}},
  step(P,W){if(W.k<P.n)W.k++;return`${Array.from({length:W.k},(_,i)=>i+1).join('、')}`+(W.k==P.n?`，${CNT}完了！`:'，再'+CNT+'下一個。')},end(P,W){W.k=P.n},
  draw(P,W,el){let s=QG.polyEl(P.P);for(let i=0;i<W.k;i++){const a=P.P[i],b=P.P[(i+1)%P.n];if(P.s)s+=`<line class="sv-walk" style="stroke-width:5" x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}"/>`+QG.edgeLbl(P.P,i,i+1,'q-ans',15);else{const w=wedgeOf(P.P,i);s+=`<path class="sv-wedge w${i}" d="${wedgePath(a[0],a[1],20,w.s,w.a)}"/>`+QG.vertLbl(P.P,i,i+1,'q-ans',34)}}el.innerHTML=sheet(QG.svg(300,210,s))}},
/* 找圖形 */
find:{nm:'找圖形',modes:()=>[['p','哪一個是'],['n','叫什麼']],make:m=>wrap(m=='p'?QG.g1pick:QG.g1name),step:stepH,draw:drawQ},
/* 周長 */
perim:{nm:'周長',hint:'走一條邊',modes:()=>GR==2?[['tri','三角形'],['rect','長方形'],['sq','正方形'],['miss','找邊長']]:[['rect','長方形'],['sq','正方形'],['back','反過來找邊長']],
  own:m=>m=='rect'?[['長（公分）',2,30,8],['寬（公分）',1,20,5]]:null,
  make(m,o){if(m=='back'||m=='miss')return Object.assign(wrap(m=='miss'?QG.g2perim:QG.g4perim,{ok:q=>m=='miss'?q.sub=='miss':/B$/.test(q.sub),ask:q=>m=='miss'?`三角形的周長是 ${q.data.sides.reduce((a,b)=>a+b,0)} 公分，「？」是幾公分？`:q.text}),{back:1,hint:'提示'});
    let L,R;if(m=='tri'){do L=[rnd(3,9),rnd(3,9),rnd(3,9)];while(!(L[0]+L[1]>L[2]&&L[0]+L[2]>L[1]&&L[1]+L[2]>L[0]));R=QG.triFromSides(L[1],L[2],L[0])}
    else if(m=='sq'){const a=rnd(2,GR==4?25:9);L=[a,a,a,a];R=[[0,0],[a,0],[a,-a],[0,-a]]}else{let a=o?o[0]:rnd(4,GR==4?28:9),b=o?o[1]:rnd(2,GR==4?18:7);if(!o&&a==b)a++;if(!o&&b>a)[a,b]=[b,a];L=[a,b,a,b];const y=Math.max(b,a/6),x=Math.max(a,b/6);R=[[0,0],[x,0],[x,-y],[0,-y]]}
    const t=L.reduce((a,b)=>a+b,0),nm={tri:'三角形',rect:'長方形',sq:'正方形'}[m],[a,b]=L;
    return{id:m+L,m,L,P:QG.fit(R,520,360,62),t,ask:`這個${nm}的周長是幾公分？`,parts:[{a:t},' 公分'],ok:(GR==4&&m=='sq'?`邊長 × 4：${a} × 4 = ${t}`:GR==4&&m=='rect'?`（長 + 寬）× 2：（${a} + ${b}）× 2 = ${t}`:`${L.join(' + ')} = ${t}`)+'<br>周長就是沿著邊走一圈的長度。',
      wrong(v){v=v[0];if(m!='tri'&&v==a*b&&GR==4)return`${a} × ${b} 是面積喔！周長是走一圈的長度。`;if(m=='rect'&&v==a+b)return'只加了兩條邊，還有兩條邊沒走到。';if(L.some((x,i)=>v==t-x))return'少加了一條邊，再'+CNT+`一${CNT}有幾條邊。`;return'每一條邊都要加，走一圈回到起點。'}}},
  step(P,W){if(P.back)return stepH(P,W);if(W.k<P.L.length)W.k++;const s=P.L.slice(0,W.k);return W.k<P.L.length?`走了 ${s.join(' + ')}`+(W.k>1?` = ${s.reduce((a,b)=>a+b,0)}`:'')+' 公分，還沒走完。':`${s.join(' + ')} = ？ 走完一圈了！`},
  end(P,W){W.k=9},
  draw(P,W,el){if(P.back)return drawQ(P,W,el);const n=P.P.length,k=Math.min(W.k,n);let s=`<polygon class="sv-shape" points="${pts(P.P)}"/>`;if(P.m!='tri')for(let i=0;i<4;i++)s+=rmk(P.P,i,14);
    for(let i=0;i<k;i++){const a=P.P[i],b=P.P[(i+1)%n];s+=`<line class="sv-walk" x1="${f1(a[0])}" y1="${f1(a[1])}" x2="${f1(b[0])}" y2="${f1(b[1])}"/>`}
    const known=i=>P.m=='tri'||i<(P.m=='sq'?1:2)||i<k;P.L.forEach((l,i)=>{if(known(i))s+=eLbl(P.P,i,l+'公分',(i<k?'sv-deg':'sv-lbl')+' z',30)});const g=P.P[k%n];s+=`<circle class="sv-bug" cx="${f1(g[0])}" cy="${f1(g[1])}" r="13"/>`;el.innerHTML=sheet(`<svg viewBox="0 0 520 360">${s}</svg>`)}},
/* 三年級 */
sq:{nm:'正方形和長方形',modes:()=>[['n','它叫什麼'],['s','邊有多長']],make:m=>m=='n'?wrap(RND()<.8?QG.g3sq:QG.g3count,{ask:q=>q.type=='sqrect'?'看邊和角，它最適合叫什麼？':q.text}):wrap(QG.g3side),step:stepH,draw:drawQ},
/* 四年級 */
tri:{nm:'三角形',modes:()=>[['s','看邊'],['a','看角']],make:m=>wrap(m=='s'?QG.g4triSide:QG.g4triAng,{ask:()=>m=='s'?'看三條邊，它是哪一種三角形？':'看最大的角，它是哪一種三角形？'}),step:stepH,draw:drawQ},
quad:{nm:'四邊形',modes:()=>[['q','看記號找名字'],['f','對還是錯']],make:m=>m=='q'?wrap(QG.g4quad,{leg:1,ask:()=>'看圖上的記號，它最適合叫什麼？',exp:q=>`${q.answer}：${QG.DEF[q.answer]}。`+also(q.answer)}):Object.assign(wrap(QG.g4fam),{}),
  step(P,W){if(P.q.type=='fam'&&W.k)P.mat=[P.q.data.X,P.q.data.Y];return stepH(P,W)},end(P){if(P.q.type=='fam')P.mat=[P.q.data.X,P.q.data.Y]},
  draw(P,W,el){if(P.q.type=='fam'&&!P.mat){el.innerHTML=`<div class="paper sh">${P.q.data.X}<br>一定是<br>${P.q.data.Y}嗎？</div>`}else drawQ(P,W,el)}},
perp:{nm:'垂直與平行',show(){ppSet()}},
/* 五年級 */
asum:{nm:'內角和',show(){AS.step=0;AS.t=0;asDraw()}},
ang:{nm:'算角度',modes:()=>[['t','三角形'],['q','四邊形'],['p','平行四邊形']],make:m=>m=='t'?wrap(QG.g5tri,{wrong:(q,v)=>v[0]==360-q.data.kn[0]-q.data.kn[1]?'三角形是 180 度，不是 360 度喔！':v[0]==q.data.kn[0]+q.data.kn[1]?'這是兩個角的和，還要用 180 去減。':''}):m=='q'?wrap(QG.g5quad,{wrong:(q,v)=>v[0]==q.data.A.reduce((a,b)=>a+b,0)?'這是三個角的和，還要用 360 去減。':''}):wrap(QG.g5pg,{ok:q=>/^pg/.test(q.type)}),step:stepH,draw:drawQ},
straw:{nm:'圍三角形',own:0,hint:'圍圍看',make:()=>{const P=wrap(QG.g5ineq,{ask:q=>`${q.data.s.join('、')} 公分的吸管，能圍成三角形嗎？`,wrong:()=>'找出最長的那一根，另外兩根加起來有比它長嗎？'});P.s=P.q.data.s.slice().sort((a,b)=>a-b);return P},
  step(P,W){W.k++;const[a,b,c]=P.s;return W.k==1?`最長的 ${c} 公分放下面，另外兩根接在兩邊。`:`${a} + ${b} = ${a+b}，和 ${c} 比一比。`},end(P,W){W.k=2},
  draw(P,W,el){const[a,b,c]=P.s,u=440/Math.max(c,a+b>c?c:c),C=['--clay','--must','--blue'];const ln=(x,y,l,t,k)=>{const X=x+l*u*Math.cos(t),Y=y+l*u*Math.sin(t),mx=(x+X)/2,my=(y+Y)/2;return`<line x1="${f1(x)}" y1="${f1(y)}" x2="${f1(X)}" y2="${f1(Y)}" stroke="var(${C[k]})" stroke-width="16" stroke-linecap="round"/>`+txt(mx-Math.sin(t)*0,my+(k==2?34:-26),P.s[k]+' 公分','sv-lbl')};let s='';
    if(!W.k)s=ln(40,90,a,0,0)+ln(40,190,b,0,1)+ln(40,290,c,0,2);
    else{const x0=40,x1=40+c*u,y=330;s=ln(x0,y,c,0,2);if(a+b>c){const t=Math.acos((a*a+c*c-b*b)/(2*a*c)),q=Math.acos((b*b+c*c-a*a)/(2*b*c)),h=a*u*Math.sin(t);const sc=h>250?250/h:1;s=`<g transform="translate(${260-260*sc} ${330-330*sc}) scale(${sc})">`+s+ln(x0,y,a,-t,0)+ln(x1,y,b,Math.PI+q,1)+'</g>'}else{const t=a+b==c?0:.16,Y=a+b==c?y-26:y;s+=ln(x0,Y,a,-t,0)+ln(x1,Y,b,Math.PI+t,1);if(W.k>1)s+=txt(260,130,a+b==c?'躺平了，圍不起來':'碰不到，圍不起來','sv-deg')}}
    el.innerHTML=sheet(`<svg viewBox="0 0 520 380">${s}</svg>`)}},
quiz:{}};
/* ---------- 變形看看 ---------- */
const EU=40,EX={pts:[],name:'',see:{},all:false};
const epre=()=>{const t=['三角形'],q=['四邊形'];if(GR>=3)q.push('正方形','長方形');if(GR>=4){t.push('正三角形','等腰三角形','直角三角形','銳角三角形','鈍角三角形');q.push('平行四邊形','菱形','梯形')}return[...t,...q]};
function enew(n){EX.name=n;EX.see={};EX.all=false;EX.pts=(PRE.tri[n]||PRE.quad[n]).map(p=>p.slice());edraw()}
function erand(){const n=EX.pts.length;for(let k=0;k<400;k++){const P=Array.from({length:n},()=>[1+Math.round(RND()*22)/2,1+Math.round(RND()*14)/2]),c=P.reduce((a,p)=>[a[0]+p[0]/n,a[1]+p[1]/n],[0,0]);P.sort((a,b)=>Math.atan2(a[1]-c[1],a[0]-c[0])-Math.atan2(b[1]-c[1],b[0]-c[0]));if(convex(P)&&area(P)>10&&Math.min(...angs(P))>18){EX.pts=P;EX.name='';EX.see={};EX.all=false;return edraw()}}}
const lenTxt=l=>{const r=Math.round(l);return Math.abs(l-r)<.01?r+'公分':GR<=2?'約'+r+'公分':'約'+l.toFixed(1)+'公分'};
function erows(A,L){const n=EX.pts.length,c=classify(EX.pts),yn=b=>b?'✓ 是':'✗ 不是';if(GR<=2)return[['有幾條邊？',n+' 條邊'],['有幾個角？',n+' 個角'],['有幾個頂點？',n+' 個頂點'],['叫什麼名字？',n==3?'三角形':'四邊形']];
  if(GR==3)return n==4?[['四個角都是直角嗎？',yn(c.allR)],['四條邊一樣長嗎？',yn(c.allE)],['對邊一樣長嗎？',yn(c.oppE)],['它是',c.allR&&c.allE?'正方形':c.allR?'長方形':'都不是']]:[['有幾條邊？','3 條邊'],['有幾個角？','3 個角'],['有幾個直角？',A.filter(a=>Math.abs(a-90)<.5).length+' 個']];
  if(n==3){const s=L.slice().sort((a,b)=>a-b),r=[['看邊，它是',c.side],['看角，它是',c.ang]];if(GR==5)r.push(['內角和',roundSum(A,180).join('° + ')+'° = 180°'],['兩短邊的和，比最長邊',`${(s[0]+s[1]).toFixed(1)} ＞ ${s[2].toFixed(1)}`]);return r}
  const p=(c.p1?1:0)+(c.p2?1:0),r=GR==5?[['四個內角和',roundSum(A,360).join('° + ')+'° = 360°'],['對邊相等嗎？',yn(c.oppE)],['對角相等嗎？',yn(c.oppA)]]:[['四個角都是直角嗎？',yn(c.allR)],['四條邊一樣長嗎？',yn(c.allE)],['平行的對邊有幾組？',p+' 組']];r.push(['它是',c.t+(ALSO[c.t]?`，也是${ALSO[c.t].join('、')}`:'')]);return r}
function edraw(){const P=EX.pts.map(p=>[p[0]*EU,p[1]*EU]),n=P.length,A=angs(EX.pts),L=lens(EX.pts);let s=gridLines(520,360,EU)+`<polygon class="sv-shape" points="${pts(P)}"/>`;
  if(GR<=2)P.forEach((p,i)=>{const w=wedgeOf(P,i);s+=`<path class="sv-wedge w${i}" d="${wedgePath(p[0],p[1],28,w.s,w.a)}"/>`});
  if(GR>=3)A.forEach((a,i)=>{if(Math.abs(a-90)<.5)s+=rmk(P,i)});
  if(GR>=4){const R=roundSum(A,n==3?180:360);A.forEach((a,i)=>s+=vLbl(P,i,Math.abs(a-90)<.5?'90°':R[i]+'°','sv-deg',46));const used=[];let t=1;for(let i=0;i<n;i++){if(used[i])continue;const g=[i];for(let j=i+1;j<n;j++)if(!used[j]&&near(L[i],L[j]))g.push(j);if(g.length>1){g.forEach(j=>{used[j]=1;s+=tk(P,j,t)});t++}}
    if(n==4){let k=1;if(isPar(P[0],P[1],P[2],P[3])){s+=ar(P,0,k)+ar(P,2,k);k++}if(isPar(P[1],P[2],P[3],P[0]))s+=ar(P,1,k)+ar(P,3,k)}}
  if(GR>=2)L.forEach((l,i)=>s+=eLbl(P,i,lenTxt(l),'sv-lbl z',24));
  $('#esvg').innerHTML=s+handles(P);$('#epre').innerHTML=epre().map(x=>`<button data-p="${x}" class="${x==EX.name?'on':''}">${x}</button>`).join('');
  const R=erows(A,L);$('#erows').innerHTML=R.map(([q,a],i)=>`<button data-i="${i}"><span>${q}</span><b class="${EX.see[i]?/✗/.test(a)?'n':'':'q'}">${EX.see[i]?a:'？'}</b></button>`).join('');EX.all=R.every((_,i)=>EX.see[i]);EX.n=R.length;$('#esee').textContent=EX.all?'遮起來':'看答案'}
$('#epre').onclick=e=>{const b=e.target.closest('button');if(b)enew(b.dataset.p)};$('#erows').onclick=e=>{const b=e.target.closest('button');if(b){EX.see[b.dataset.i]=!EX.see[b.dataset.i];edraw()}};$('#ernd').onclick=erand;
$('#esee').onclick=()=>{const v=!EX.all;EX.see={};if(v)for(let i=0;i<EX.n;i++)EX.see[i]=1;edraw()};
dragger($('#esvg'),(i,x,y)=>{const nx=Math.max(.5,Math.min(12.5,Math.round(x/EU*2)/2)),ny=Math.max(.5,Math.min(8.5,Math.round(y/EU*2)/2)),o=EX.pts[i];if(o[0]==nx&&o[1]==ny)return;EX.pts[i]=[nx,ny];if(!convex(EX.pts)||area(EX.pts)<1){EX.pts[i]=o;return}EX.name='';edraw()});
/* ---------- 垂直與平行 ---------- */
'''+grab("const PP={","const TASKS").replace('done:[false,false,false]','done:false')+r'''const TASKS=['把兩條黑線擺成互相垂直','把兩條黑線擺成互相平行','把兩條黑線都擺成和橘線垂直'];
'''+grab("function lineAngOf(","function ppDraw()")+r'''function ppDraw(){const[a,b,c,d]=PP.pts,phi=lineAng(),perp=Math.abs(phi-90)<.3,par=phi<.3;let s=gridLines(520,360,40);
'''+grab(" const ext=(p,q)=>"," s+=handles(PP.pts);$('ppSvg')")+r''' $('#ppsvg').innerHTML=s+handles(PP.pts);const ok=ppTaskDone();
  $('#pptask').innerHTML=TASKS.map((_,i)=>`<button data-i="${i}" class="${i==PP.task?'on':''}">任務 ${i+1}</button>`).join('');$('#ppask').textContent=TASKS[PP.task];$('#ppst').textContent=perp?'互相垂直':par?'互相平行':`約 ${Math.round(phi)} 度`;
  setMsg('#ppmsg',ok?`${PP.show?'':'完成！'}${['兩條直線相交成直角（90 度），就是互相垂直。','兩條直線怎麼延長都不會相交，就是互相平行。','兩條黑線都和橘線垂直，它們就互相平行。'][PP.task]}`:['拖動圓點，慢慢轉。接近 90 度會自動對齊。','拖動圓點，讓兩條線一樣斜。接近時會自動對齊。','拖動圓點，把黑線轉到和橘線成直角。'][PP.task],ok?'yes':'');$('#ppnext').textContent=ok?PP.task<2?'下一個任務 →':'再玩一次':'看答案'}
dragger($('#ppsvg'),'''+grab("(i,x,y)=>{x=Math.max(14","$('ppShow')").rstrip()+r'''
$('#pptask').onclick=e=>{const b=e.target.closest('button');if(b){PP.task=+b.dataset.i;PP.show=0;ppSet()}};$('#ppre').onclick=()=>{PP.show=0;ppSet()};
$('#ppnext').onclick=()=>{if(ppTaskDone()){PP.show=0;PP.task=(PP.task+1)%3;return ppSet()}PP.show=1;PP.pts=PP.task==0?[[70,200],[450,200],[260,40],[260,330]]:PP.task==1?[[60,110],[460,170],[60,240],[460,300]]:[[160,40],[160,330],[360,40],[360,330]];ppDraw()};
/* ---------- 內角和 ---------- */
const AS={shape:'tri',pts:{tri:[[100,220],[410,230],[240,50]],quad:[[110,230],[410,240],[370,60],[150,90]]},t:0,anim:0,step:0};
const AT={tri:['拖動圓點，變成你喜歡的三角形。看看三個角是幾度。','把三個角剪下來，角的大小沒有變。拼在一起會變成什麼？','三個角剛好拼成一條直線，直線是 180 度。','不管什麼樣的三角形，三個內角和都是 180 度。'],quad:['拖動圓點，變成你喜歡的四邊形。看看四個角是幾度。','把四個角剪下來，角的大小沒有變。拼在一起會變成什麼？','四個角剛好繞一整圈，一整圈是 360 度。','畫一條對角線，切成 2 個三角形，180° + 180° = 360°。']};
'''+grab("function asDraw(){"," const st=AST[AS.shape]").replace("$('asSvg')","$('#asvg')").replace("txt(c1[0]","txt(c1[0]")+r'''
  $('#asmode').innerHTML=[['tri','三角形'],['quad','四邊形']].map(([k,t])=>`<button data-s="${k}" class="${k==AS.shape?'on':''}">${t}</button>`).join('');$('#asask').textContent=n==3?'三角形的三個內角，加起來是幾度？':'四邊形的四個內角，加起來是幾度？';
  $('#aseq').innerHTML=`<span>${R.join('° + ')}° = ${AS.step>1?n==3?180:360:'？'}${AS.step>1?'°':''}</span>`;$('#aseq').style.setProperty('--n',n==3?13:17);setMsg('#asmsg',AT[AS.shape][AS.step],AS.step==3?'yes':'');$('#asprev').disabled=!AS.step;$('#asnext').textContent=['剪下來','拼起來','想一想','換個形狀'][AS.step]}
'''+grab("function asAnim(","function asGo(")+r'''const asGo=k=>{AS.step=Math.max(0,Math.min(3,k));asAnim(asT(AS.step))};
dragger($('#asvg'),'''+grab("(i,x,y)=>{if(AS.t!==0","$('asBtns')").rstrip()+r'''
$('#asmode').onclick=e=>{const b=e.target.closest('button');if(!b)return;cancelAnimationFrame(AS.anim);AS.shape=b.dataset.s;AS.t=0;AS.step=0;asDraw()};$('#asprev').onclick=()=>asGo(AS.step-1);
$('#asnext').onclick=()=>{if(AS.step<3)return asGo(AS.step+1);cancelAnimationFrame(AS.anim);const n=AS.pts[AS.shape].length;for(let k=0;k<300;k++){const P=n==3?[[rnd(8,34)*5,rnd(38,48)*5],[rnd(64,92)*5,rnd(38,48)*5],[rnd(16,90)*5,rnd(8,24)*5]]:[[rnd(10,30)*5,rnd(38,48)*5],[rnd(68,90)*5,rnd(38,48)*5],[rnd(56,86)*5,rnd(8,20)*5],[rnd(14,42)*5,rnd(8,20)*5]];if(convex(P)&&area(P)>16000&&Math.min(...angs(P))>22){AS.pts[AS.shape]=P;break}}AS.t=0;AS.step=0;asDraw()};
/* ---------- 闖關 ---------- */
KIT.tabs={1:['explore','count','find','quiz'],2:['explore','count','perim','quiz'],3:['explore','sq','quiz'],4:['explore','tri','quad','perp','perim','quiz'],5:['explore','asum','ang','straw','quiz']};
KIT.quiz={1:[['g1count','幾條邊、幾個角'],['g1pick','哪一個是'],['g1name','叫什麼']],2:[['g2perim','周長'],['g1count','幾條邊、幾個角'],['g1name','叫什麼']],3:[['g3sq','它叫什麼'],['g3side','邊有多長'],['g3count','直角和邊']],4:[['g4triSide','三角形看邊'],['g4triAng','三角形看角'],['g4quad','四邊形'],['g4fam','對還是錯'],['g4perp','垂直與平行'],['g4perim','周長']],5:[['g5tri','三角形的角'],['g5quad','四邊形的角'],['g5ineq','圍三角形'],['g5pg','平行四邊形']]};
KIT.makeQ=ty=>{const q=QG[ty](RND),T=q.type=='quadId'?'看記號，這個四邊形最適合叫什麼？':q.text,pp=f=>`<div class="paper fg">${T}${f||''}</div>`,r={tx:T+(q.fig||''),ex:q.type=='quadId'?`${q.answer}：${QG.DEF[q.answer]}。`:q.explain,keep:q.kind=='choice',pic:el=>el.innerHTML=pp(q.figA||q.fig),big:!!q.fig};
  if(q.kind=='choice'){r.opts=q.choices;r.ans=String(q.answer)}else{const a=q.answer,d=q.data,c=new Set(),add=x=>{if(x>0&&x!=a&&Number.isInteger(x)&&c.size<3)c.add(x)};
    if(q.unit=='度'){if(q.type=='triMiss')add(d.kn[0]+d.kn[1]);if(q.type=='quadMiss')add(360-d.A[0]-d.A[1]);if(q.type=='pgAng')add(180-a);if(q.type=='deg90'){add(180);add(45);add(60)}shuffle([10,-10,5,-5,20]).forEach(x=>add(a+x))}
    else{if(d.sides&&q.type=='perim'&&q.sub!='miss'){add(a-d.sides[0]);add(d.sides[0]+d.sides[1])}shuffle([1,2,-1,-2,3,4]).forEach(x=>add(a+x))}
    r.opts=[a,...c].map(x=>x+' '+q.unit);r.ans=a+' '+q.unit}return r};
'''
sec='''<section id="explore" class="stage"><div class="rc"><div class="sheet"><svg id="esvg" class="drag" viewBox="0 0 520 360"></svg></div></div><div class="rp"><div class="chips" id="epre"></div><div class="ask">拖動圓點變形，想一想再點開答案</div><div class="rows" id="erows"></div><div class="acts"><button class="btn" id="ernd">換個形狀</button><button class="btn pri" id="esee">看答案</button></div></div></section>
<section id="perp" class="stage"><div class="rc"><div class="sheet"><svg id="ppsvg" class="drag" viewBox="0 0 520 360"></svg></div></div><div class="rp"><div class="chips" id="pptask" style="justify-content:center"></div><div class="ask" id="ppask"></div><div class="bd"><div class="eqn" style="--n:7"><span id="ppst"></span></div></div><div class="msg" id="ppmsg"></div><div class="acts"><button class="btn" id="ppre">重新擺</button><button class="btn pri" id="ppnext">看答案</button></div></div></section>
<section id="asum" class="stage"><div class="rc"><div class="sheet"><svg id="asvg" class="drag" viewBox="0 0 520 390"></svg></div></div><div class="rp"><div class="chips" id="asmode" style="justify-content:center"></div><div class="ask" id="asask"></div><div class="bd"><div class="eqn" id="aseq"></div></div><div class="msg" id="asmsg"></div><div class="acts"><button class="btn" id="asprev">上一步</button><button class="btn pri" id="asnext"></button></div></div></section>'''
C=lambda a,b,c:f'<div><b>{a}</b><p>{b}</p><small>對應：{c}</small></div>'
cur=re.findall(r"\['([sS]-[^']+)','([^']+)','([^']+)',\[[^\]]+\],'([^']+)'\]",old)
use={'S-1-2':'變形看看、幾條邊、找圖形','S-2-4':'變形看看（邊長）、周長','S-3-2':'變形看看、正方形和長方形','S-4-3':'周長（本頁不含面積）','S-4-5':'垂直與平行','S-4-7':'變形看看、三角形','S-4-8':'變形看看、四邊形','S-5-1':'內角和、算角度、圍三角形'}
assert set(use)<=set(c[0] for c in cur)
cg=''.join(C(c[2]+' '+c[0],c[1],use[c[0]]) for c in cur if c[0] in use)+'<div><b>學習表現</b><p>s-Ⅰ-1、s-Ⅱ-1、s-Ⅱ-3、s-Ⅲ-5</p></div>'
icon='<svg class="ic" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="26" fill="var(--soft)"/><path d="M12 38L24 14L34 38Z" fill="var(--hh)"/><rect x="28" y="24" width="17" height="17" rx="2" fill="var(--mh)"/></svg>'
if __name__=='__main__':
    build(D+'/plane-shapes/index.html','平面圖形','國小一到五年級數學互動教學網頁「平面圖形」。依年級切換：拖動頂點變形、幾條邊幾個角、周長、正方形和長方形、三角形與四邊形分類、垂直與平行、內角和、圍三角形與分組闖關，適合投影與平板。',icon,'ps2-',[1,2,3,4,5],css,js,sec,cg,qg)
