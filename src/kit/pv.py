import sys,re,subprocess; sys.path.insert(0,'/home/claude/kit')
from build import build
D='/home/claude/dora-teaching-toolbox'
old=subprocess.run(['git','-C',D,'show','a7affbe:place-value/index.html'],capture_output=True).stdout.decode()
core=re.search(r'/\*CORE-START\*/(.*?)/\*CORE-END\*/',old,re.S).group(1)
core=re.sub(r'^function (ri|pick|shuffle)\(.*?\n','',core,flags=re.M).replace('ri(','rnd(').replace('const GR=','const GI=').replace('GR[','GI[')
core=core.replace("'比較大':'>' ","'比較大':'>'")
css='''
.pb{display:grid;gap:max(3px,.8cqmin);--s:min(calc(98cqw / var(--c)),calc(98cqh / var(--r)));grid-auto-rows:max-content;justify-content:center;font-family:Huninn,sans-serif;line-height:1.1}
.pb>*{border:0;padding:0;display:grid;place-items:center;border-radius:.18em;font-size:calc(var(--s)*.6);width:calc(var(--s)*.94);height:calc(var(--s)*.94);background:var(--card)}
.pb .h{background:none;height:auto;font-size:calc(var(--s)*var(--hf,.24));color:var(--mute);white-space:nowrap;padding:.15em 0}.pb .g{background:none;font-size:calc(var(--s)*.42);color:var(--mh)}
.pb .hi{background:color-mix(in srgb,var(--ye) 55%,var(--card))}.pb .up{background:color-mix(in srgb,var(--mh) 40%,var(--card))}.pb .on{box-shadow:inset 0 0 0 4px var(--mh)}.pb .nil{background:color-mix(in srgb,var(--card) 45%,transparent);color:var(--mute)}
.pb .g1x{background:color-mix(in srgb,var(--hh) 24%,var(--card))}.pb .g2x{background:color-mix(in srgb,var(--mh) 24%,var(--card))}.pb .g3x{background:color-mix(in srgb,var(--ac) 28%,var(--card))}
.word{font-size:clamp(1.8rem,min(9vh,8cqw),5rem);line-height:1.6}.nw{overflow-wrap:anywhere}
.two{width:100%;height:100%;display:grid;grid-template-rows:auto minmax(0,1fr);gap:14px;place-items:center}.two>div:last-child{container-type:size;width:100%;height:100%;display:grid;place-items:center}
.pop{animation:pop .4s;transform-box:fill-box;transform-origin:center}@keyframes pop{from{transform:scale(.2);opacity:0}}
#btray{display:grid;grid-template-rows:minmax(0,1fr);grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:10px;place-items:stretch}#btray>div{display:grid;grid-template-rows:auto minmax(0,1fr) auto;gap:6px;background:var(--card);border-radius:26px;padding:8px;text-align:center}#btray svg{width:100%;height:100%;min-height:0}#btray .full{box-shadow:inset 0 0 0 4px var(--ye)}
.bc{display:grid;grid-template-columns:1fr 1fr;gap:6px}.bc .btn{min-height:50px;padding:2px;border-radius:14px}.bc .w{grid-column:1/-1;visibility:hidden}.bc .w.v{visibility:visible}
.tg{font:clamp(3.4rem,17vh,10rem)/1.05 Huninn,sans-serif;text-align:center;font-variant-numeric:tabular-nums}
#sorts{display:flex;flex-direction:column;gap:2cqh;align-items:center;justify-content:center;place-items:center}#sorts>*{width:min(100%,640px);height:20cqh;border-radius:24px;border:4px dashed var(--line);display:flex;align-items:center;justify-content:center;gap:.5em;font:min(11cqh,8.6cqw)/1 Huninn,sans-serif;color:var(--ink)}#sorts .f{border:0;background:var(--card)}#sorts .yes{background:color-mix(in srgb,var(--ok) 24%,var(--card))}#sorts .no{background:color-mix(in srgb,var(--ng) 20%,var(--card))}#sorts small{font-size:clamp(.8rem,4cqh,1.4rem);color:var(--mute)}
.pk{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}.pk button{border:0;border-radius:16px;background:var(--card);box-shadow:0 3px 0 var(--line);min-height:clamp(46px,8vh,84px);font:clamp(1.5rem,4.4vh,2.7rem)/1 Huninn,sans-serif}
@media(max-width:560px){.tg{font-size:3.4rem}#btray{gap:5px}#btray>div{padding:4px;border-radius:18px}.bc .btn{min-height:44px;font-size:.95rem}#blocks .rc{height:46dvh!important}.opts.lg button{min-height:44px}}
@media(max-width:800px),(orientation:portrait){#blocks .rc{height:42dvh}#pvb .rc{height:29dvh}.paper.word{font-size:clamp(1.1rem,min(3.4dvh,6.4cqw),2.6rem);line-height:1.4;padding:6px 12px}.two{gap:8px}.two .paper{padding-block:6px}}
'''
js=core+r'''
const PL='千百十個',nzy=()=>body.classList.contains('nozy');
const digs=n=>digitsOf(n),plc=k=>PLACE[k]+'位',col=k=>GI[GR].cols;
/* 定位板：低年級一列；四、五年級四位一節 */
function board1(f,o={}){const n=o.n||GI[GR].cols,cell=k=>{const[t,c]=f(k);return o.btn?`<button data-k="${k}" class="${c||''}" aria-label="${plc(k)}">${t}</button>`:`<span class="${c||''}">${t}</span>`};
  if(n<=4){const ks=Array.from({length:n},(_,i)=>n-1-i);return`<div class="pb" style="--c:${n};--r:1.6;--hf:${nzy()?.26:.2};grid-template-columns:repeat(${n},max-content)">${ks.map(k=>`<span class="h">${plc(k)}</span>`).join('')}${ks.map(cell).join('')}</div>`}
  const R=Math.ceil(n/4);let h='<span class="h"></span>'+[...PL].map(x=>`<span class="h">${x}</span>`).join('');for(let g=R-1;g>=0;g--){h+=`<span class="g">${GUNIT[g]||''}</span>`;for(let i=3;i>=0;i--){const k=g*4+i;h+=k<n?cell(k):'<span style="background:none"></span>'}}
  return`<div class="pb" style="--c:5;--r:${R+.5};grid-template-columns:repeat(5,max-content)">${h}</div>`}
const G3=['','g1x','g2x','g3x'],numB=(n,o={})=>{const d=digs(n);return board1(k=>k<d.length?[d[k],o.hi===k?'hi':n>9999&&o.grp?G3[Math.floor(k/4)]:'']:['','nil'])};
/* 積木 */
const U1={1:26,2:17,3:13},BC={1:'--hh',10:'--mh',100:'--ac',1000:'--ye'},BN={1:'個',10:'十',100:'百',1000:'千'};
function blk(u,c,W,H,uu,fresh){let s='';const q=(x,y,w,h,i)=>`<rect class="${fresh&&i==c-1?'pop':''}" x="${x}" y="${y}" width="${w}" height="${h}" rx="2" fill="var(${BC[u]})" stroke="var(--card)" stroke-width="2"/>`,ln=(x,y,w,h,a,b)=>{let t='';for(let i=1;i<a;i++)t+=`M${x+w*i/a} ${y}v${h}`;for(let i=1;i<b;i++)t+=`M${x} ${y+h*i/b}h${w}`;return`<path d="${t}" stroke="var(--card)" stroke-opacity=".7" stroke-width="1.4" fill="none"/>`};
  if(u==1){const v=uu*1.25,g=v+7,C=c>10?4:2,R=Math.ceil(c/C);for(let i=0;i<c;i++)s+=q((W-C*g)/2+(i%C)*g+3,(H-R*g)/2+Math.floor(i/C)*g,v,v,i)}
  if(u==10){const p=Math.min(10,Math.max(5,c)),g=Math.min(uu+5,(W-6)/p),w=g-4,h=uu*10,R=Math.ceil(c/10);for(let i=0;i<c;i++){const inr=Math.min(10,c-Math.floor(i/10)*10),x=(W-inr*g)/2+(i%10)*g+2,y=(H-R*(h+12))/2+Math.floor(i/10)*(h+12);s+=`<g>${q(x,y,w,h,i)}${ln(x,y,w,h,1,10)}</g>`}}
  if(u>=100){const S=Math.min(uu*10,W*.72),of=Math.min(24,(W-S-(u>100?S*.16:0)-6)/Math.max(1,c-1),(H-S*1.2)/Math.max(1,c-1)),yf=Math.min(34,(H-S*1.25)/Math.max(1,c-1));const e=u>100?S*.16:0,tw=S+e+of*(c-1),th=S+e+yf*(c-1);for(let i=0;i<c;i++){const x=(W-tw)/2+of*i,y=(H-th)/2+yf*i+e;s+=`<g>${u>100?`<path d="M${x} ${y}l${e} ${-e}h${S}v${S}l${-e} ${e}z" fill="color-mix(in srgb,var(--ye) 72%,#4a3b1c)" stroke="var(--card)" stroke-width="2"/>`:''}${q(x,y,S,S,i)}${ln(x,y,S,S,10,10)}</g>`}}
  return s}
const units=()=>GI[GR].units.slice().reverse();
function blocks(c,o={}){const us=units(),n=us.length,wt={1:.75,10:1.1,100:1.1,1000:1.15},T=us.reduce((s,u)=>s+wt[u],0),W=640;let x=0,s='';us.forEach((u,i)=>{const w=W*wt[u]/T,k=c[u]||0;s+=`<g transform="translate(${x} 60)"><text class="z" x="${w/2}" y="-14" font-size="34" text-anchor="middle" fill="var(--mute)">${BN[u]}位</text>${i?`<path d="M0 -40V500" stroke="var(--line)" stroke-width="3"/>`:''}${blk(u,k,w,430,U1[GR]*(GR==3?.92:1))}${o.cnt&&i<o.cnt?`<text x="${w/2}" y="492" font-size="58" text-anchor="middle" fill="var(${BC[u]})">${k}</text>`:''}</g>`;x+=w});
  return`<svg viewBox="0 0 ${W} 570" aria-hidden="true">${s}</svg>`}
const cOf=n=>{const d=digs(n),c={};units().forEach(u=>c[u]=d[Math.round(Math.log10(u))]||0);return c};
const small=g=>{let n;do n=genNum(g);while(n<10||String(n).length>GI[g].cols);return n};
const readZ=n=>readNum(n);
const FACTS={4:[[86400,'一天有幾秒'],[31536000,'一年（365 天）有幾秒'],[384400,'地球到月球大約幾公里'],[36197,'臺澎金馬的面積大約幾平方公里'],[23235002,'2026 年 7 月臺灣的人口']],5:[[149600000,'地球到太陽大約幾公里'],[8000000000,'全世界的人口大約有'],[1000000000000,'10000 個億是一兆'],[9460000000000,'光走一年大約幾公里'],[384400000,'地球到月球大約幾公尺']]};
KIT.units={
/* 看積木寫數 */
count:{nm:'看積木',own:()=>GR>1?[['大的數',1,GI[GR].max/100-1,GR==2?3:12],['後兩位',0,99,25]]:[['幾個十',1,9,3],['幾個一',0,9,4]],
  make(m,o){const n=o?(GR==1?o[0]*10+o[1]:o[0]*100+o[1]):small(GR),d=digs(n),us=units();return{id:n,n,us,ask:'看積木，一共是多少？',parts:[...us.flatMap((u,i)=>[{a:d[us.length-1-i]||0,l:BN[u]=='個'?'個一':'個'+BN[u],c:'h'},' ']),'= ',{a:n,l:'一共'}],
    ok:`${us.map(u=>cOf(n)[u]?`${cOf(n)[u]} 個${BN[u]=='個'?'一':BN[u]}`:'').filter(x=>x).join('、')}，合起來是 ${n}<br>讀作「${readZ(n)}」`,
    wrong(v){const i=us.findIndex((u,i)=>v[i]!=(d[us.length-1-i]||0));if(i>=0)return`再${CNT}一${CNT}，有幾個${us[i]==1?'一':BN[us[i]]}？沒有就寫 0。`;return'每一位的數字，照順序寫下來就對了。'}}},
  step(P,W){if(W.k<P.us.length)W.k++;const u=P.us[W.k-1];return`${BN[u]}位：有 ${cOf(P.n)[u]} 個${u==1?'一':BN[u]}。`},end(P,W){W.k=9},draw(P,W,el){el.innerHTML=blocks(cOf(P.n),{cnt:W.k})}},
/* 排積木：自訂區 */
blocks:{nm:'排積木',show(){bnew()}},
/* 寫數字 */
write:{nm:'寫數字',modes:()=>[['w','國字寫成數字'],['p','表示多少']],own:0,
  make(m){if(m=='p'){let n,d,k,i=0;do{n=small(GR);d=digs(n);k=rnd(0,d.length-1)}while((!d[k]||d.filter(x=>x==d[k]).length>1)&&i++<400);const v=d[k]*10**k;return{id:n+'-'+k,m,n,k,max:13,ask:`${n} 裡面的 ${d[k]}，表示多少？`,parts:[`${d[k]} 表示 `,{a:v}],ok:`${d[k]} 在${plc(k)}，是 ${d[k]} 個${UNITNAME[10**k]}<br>就是 ${v}${v>9999?`（${mixedForm(v)}）`:''}`,wrong:x=>String(x[0])[0]==d[k]&&/^\d0*$/.test(String(x[0]))?`0 的個數不對。${d[k]} 在哪一位？`:`先看 ${d[k]} 在哪一位，再想是幾個${UNITNAME[10**k]}。`.replace(UNITNAME[10**k],'什麼')}}
    const n=genNum(GR),L=String(n).length;return{id:n,m,n,max:13,ask:'照著讀法，寫成數字',parts:[{a:n}],ok:n>9999?`一共 ${L} 位數，也可以寫成 ${mixedForm(n)}`:`${readNum(n)}，寫成 ${n}`,wrong(v){const s=String(v[0]);if(s.replace(/0/g,'')==String(n).replace(/0/g,''))return'數字對了，可是 0 的個數不對。沒有的位要用 0 占位。';if(s.length!=L)return`要寫 ${L} 位數喔！你寫了 ${s.length} 位。`;return'一位一位對對看，哪一位不一樣？'}}},
  step(P,W){W.k++;if(P.m=='p')return W.k==1?`看定位板：在${plc(P.k)}。`:`是 ${digs(P.n)[P.k]} 個${UNITNAME[10**P.k]}。`;return W.k==1?`最高位是${plc(String(P.n).length-1)}，一共 ${String(P.n).length} 位數。`:'一位一位放進定位板，沒有的位放 0。'},
  draw(P,W,el){if(P.m=='p'){el.innerHTML=numB(P.n,{hi:P.k});return}const L=String(P.n).length,big=L>GI[GR].cols;
    el.innerHTML=`<div class="two"><div class="paper word">${readNum(P.n)}</div><div>${big?W.done?`<div class="tg">${P.n}</div>`:'':W.done||W.k>1?numB(P.n,{grp:1}):W.k?board1(k=>[k<L?'？':'',k<L?'':'nil']):''}</div></div>`}},
/* 讀大數 */
big:{nm:'讀大數',modes:()=>[['r','四位一節'],['f','生活中的數']],
  make(m){let n,t='';if(m=='f')[n,t]=pick(FACTS[GR]);else do n=genNum(GR);while(String(n).length>GI[GR].cols);const g=[];let x=n;while(x){g.push(x%10000);x=Math.floor(x/10000)}
    const parts=[];for(let i=g.length-1;i>=0;i--){parts.push({a:g[i],l:'',c:i%2?'h':''},i?' '+GUNIT[i]+' ':'')}return{id:n+t,n,t,g,ask:t?t+'？':'從右邊開始，四位分成一節',parts:parts.filter(x=>x),ok:`讀作「${readNum(n)}」${t?'':`<br>一共 ${String(n).length} 位數`}`,wrong:v=>{const i=v.findIndex((x,j)=>x!=g[g.length-1-j]),gi=g.length-1-i;return`看看「${GUNIT[gi]||'個'}」這一節，從右邊${CNT}過來是哪四位？`}}},
  step(P,W){W.k++;return W.k==1?`從右邊${CNT}，每四位分一節，顏色不一樣就是不同節。`:P.g.length>1?`最左邊這一節是「${GUNIT[P.g.length-1]}」。`:'這個數只有一節。'},
  draw(P,W,el){const s=String(P.n);el.innerHTML=`<div class="two"><div class="paper nw" style="font:min(12vh,calc(${120/Math.max(8,s.length)}cqw))/1.4 Huninn,sans-serif">${W.k||W.done?P.g.map((x,i)=>{const e=s.length-i*4;return`<span style="color:var(${['--ink','--hh','--mh','--ac'][i]})">${s.slice(Math.max(0,e-4),e)}</span>`}).reverse().join(' '):s}</div><div>${W.k>1||W.done?numB(P.n,{grp:1}):''}</div></div>`}},
/* 比大小 */
cmp:{nm:'比大小',hint:'比一位',make(){let[a,b]=cmpPair(GR);const g1=GR==1;const c=compareSteps(a,b,GR);
    return g1?{id:a+'-'+b,a,b,c,ask:'哪一個比較大？',cho:[a,b],parts:[{a:a>b?a:b},' 比較大'],ok:c.steps[c.steps.length-1].t,wrong:()=>c.steps[0].k==null&&String(a).length!=String(b).length?'先看位數，位數多的比較大。':'先看十位，十位一樣再看個位。'}
      :{id:a+'-'+b,a,b,c,ask:'○ 裡面要填什麼？',cho:['＞','＜','＝'],parts:[a+' ',{a:c.res>0?'＞':c.res<0?'＜':'＝'},' '+b],ok:c.steps[c.steps.length-1].t,wrong:x=>x=='＝'?'一位一位比，有沒有不一樣的？':'先比位數；位數一樣，從最高位開始比。開口要對著大的數。'}},
  step(P,W){if(W.k<P.c.steps.length)W.k++;return P.c.steps[W.k-1].t},end(P,W){W.k=P.c.steps.length},
  draw(P,W,el){const A=digs(P.a),B=digs(P.b),n=Math.max(A.length,B.length),st=P.c.steps[W.k-1],hk=st?st.k:null,ks=Array.from({length:n},(_,i)=>n-1-i),seen=k=>hk!=null&&k>hk;
    const cls=(X,Y,k)=>k==hk?(X[k]>Y[k]?'up':'hi'):X[k]==null?'nil':seen(k)?'nil':'';const row=(X,Y)=>ks.map(k=>`<span class="${cls(X,Y,k)}">${X[k]??''}</span>`).join('');
    el.innerHTML=`<div class="pb" style="--c:${n};--r:${n>4?3.4:2.6};--hf:${n>4?.5:nzy()?.24:.2};grid-template-columns:repeat(${n},max-content)">${n>4?ks.map(k=>`<span class="h" style="color:var(--mh)">${k%4==0&&k?GUNIT[k/4]:''}</span>`).join('')+ks.map(k=>`<span class="h">${PL[3-k%4]}</span>`).join(''):ks.map(k=>`<span class="h">${plc(k)}</span>`).join('')}${row(A,B)}${row(B,A)}</div>`}},
/* 換單位 */
conv:{nm:'換一換',modes:()=>[['d','大換小'],['u','小換大']],
  make(m){const[B,S]=pick(convPairs(GR)),r=B/S;let k=rnd(2,9);if(k*B>GI[GR].max)k=1;const b=UNITNAME[B],s=UNITNAME[S];return{id:k+b+s,B,S,r,k,m,max:6,ask:m=='d'?`${k} 個${b}，可以換成幾個${s}？`:`${k*r} 個${s}，可以換成幾個${b}？`,parts:m=='d'?[`${k} 個${b} = `,{a:k*r},` 個${s}`]:[`${k*r} 個${s} = `,{a:k},` 個${b}`],ok:`1 個${b}是 ${r} 個${s}<br>${k} 個${b}就是 ${k*r} 個${s}`,wrong:()=>`先想：1 個${b}是幾個${s}？`}},
  step(P,W){W.k++;return W.k==1?`10 個小的，換 1 個大的。1 個${UNITNAME[P.B]}是 ${P.r} 個${UNITNAME[P.S]}。`:P.m=='d'?`${P.k} 個 ${P.r}，是多少？`:`${P.k*P.r} 裡面有幾個 ${P.r}？`},
  draw(P,W,el){if(GR<4){const c={};c[P.B]=P.k;el.innerHTML=blocks(c,{});return}
    const n=Math.round(Math.log10(P.r))+1,b=Math.round(Math.log10(P.B)),show=W.done||W.k;let h='';for(let i=0;i<n;i++)h+=`<span class="h">${PLACE[b-i]}</span>`;for(let i=0;i<n;i++)h+=`<span class="${i?'hi':'up'}">${show||P.m=='u'?i?0:P.m=='u'&&!show?'？':P.k:i?'？':P.k}</span>`;el.innerHTML=`<div class="pb" style="--c:${Math.max(3,n)};--r:1.6;--hf:.3;grid-template-columns:repeat(${n},max-content)">${h}</div>`}},
pvb:{nm:'定位板',show(){PB.cov=true;pbNew()}},sort:{nm:'排一排',show(){snew()}},quiz:{}};
function cmpPair(g){const a=genNum(g);let b,i=0;do{const s=String(a).split(''),j=rnd(0,Math.min(s.length-1,Math.floor(s.length/2)));s[j]=String(j===0?rnd(1,9):rnd(0,9));b=Number(s.join(''))}while((b==a||b>GI[g].max)&&i++<60);if(Math.random()<.25||b==a||b>GI[g].max)do b=genNum(g);while(b==a);if(g>1&&Math.random()<.08)b=a;return[a,b]}
/* 排積木 */
const B={c:{},t:0,done:false,f:0};
const btot=()=>units().reduce((s,u)=>s+u*B.c[u],0);
function bnew(){let n;do n=small(GR);while(n==B.t);B.t=n;B.c=Object.fromEntries(units().map(u=>[u,0]));B.done=false;setMsg('#bmsg','按＋放積木。滿 10 個可以換成 1 個大的。');bdraw()}
function bdraw(){const us=units(),mx=GI[GR].max;$('#btray').style.setProperty('--n',us.length);
  $('#btray').innerHTML=us.map(u=>{const c=B.c[u],w=u>=100?230:u==10?250:170,up=c>=10&&us.includes(u*10),br=u>1&&c>0;return`<div class="${c>=10?'full':''}"><span>${BN[u]}位　${c}</span><svg viewBox="0 0 ${w} 460" aria-hidden="true">${blk(u,c,w,460,GR==1?22:18,B.f==u)}</svg><div class="bc"><button class="btn" data-a="1" data-u="${u}" aria-label="加 1 個${u==1?'一':BN[u]}" ${c>18||btot()+u>mx?'disabled':''}>＋</button><button class="btn" data-a="-1" data-u="${u}" aria-label="拿走 1 個${u==1?'一':BN[u]}" ${c?'':'disabled'}>−</button><button class="btn w${up?' v pri':br?' v':''}" data-a="${up?'x':'b'}" data-u="${u}">${up?'換一換':'拆開'}</button></div></div>`}).join('');B.f=0;
  $('#btg').textContent=B.t;$('#bok').textContent=B.done?'下一題 →':'排好了';$('#bask').innerHTML=B.done?`讀作「${readNum(B.t)}」`:'用積木排出這個數'}
$('#btray').onclick=e=>{const b=e.target.closest('button');if(!b)return;const u=+b.dataset.u,a=b.dataset.a,nm=u=>u==1?'一':BN[u];B.done=false;
  if(a=='x'){B.c[u]-=10;B.c[u*10]++;B.f=u*10;setMsg('#bmsg',`10 個${nm(u)}，換成 1 個${nm(u*10)}！`,'yes')}else if(a=='b'){if(B.c[u/10]>9){setMsg('#bmsg',`先把${BN[u/10]}位的 10 個換掉喔！`,'no');return}B.c[u]--;B.c[u/10]+=10;setMsg('#bmsg',`1 個${nm(u)}，拆成 10 個${nm(u/10)}。`)}
  else{B.c[u]+=+a;if(+a>0)B.f=u;setMsg('#bmsg',B.c[u]>=10&&units().includes(u*10)?`滿 10 個${nm(u)}了，按「換一換」。`:'')}bdraw()};
$('#bok').onclick=()=>{if(B.done)return bnew();const t=btot(),d=t-B.t,big=units().find(u=>B.c[u]>=10&&units().includes(u*10));if(!d){B.done=true;bdraw();setMsg('#bmsg',YES()+'<br>'+(big?`${B.c[big]} 個${big==1?'一':BN[big]}還可以再換一換喔！`:units().filter(u=>B.c[u]).map(u=>`${B.c[u]} 個${u==1?'一':BN[u]}`).join('、')),'yes')}else setMsg('#bmsg',`現在是 ${t}，${d>0?'太多了，要拿走一些。':'還不夠，要再加一些。'}`,'no')};
$('#bans').onclick=()=>{B.c=cOf(B.t);B.done=true;setMsg('#bmsg',units().filter(u=>B.c[u]).map(u=>`${B.c[u]} 個${u==1?'一':BN[u]}`).join('、'));bdraw()};
$('#bclr').onclick=()=>{units().forEach(u=>B.c[u]=0);B.done=false;setMsg('#bmsg','');bdraw()};
/* 定位板 */
const PB={n:0,k:0,cov:true};
function pbNew(){do PB.n=genNum(GR);while(String(PB.n).length>GI[GR].cols);PB.k=0;PB.cov=true;pbd()}
function pbd(){const d=digs(PB.n),k=PB.k,mx=10**GI[GR].cols-1;$('#ppic').innerHTML=board1(i=>i<d.length?[d[i],i==k?'hi on':PB.n>9999?G3[Math.floor(i/4)]:'']:['',i==k?'hi on':'nil'],{btn:1});
  $('#pnum').textContent=PB.n;$('#pnum').style.fontSize=`min(13vh,calc(${GR>3?70:40}vw / ${Math.max(5,String(PB.n).length)}))`;$('#pread').innerHTML=PB.cov?'讀作什麼？先讀讀看。':`讀作「${readNum(PB.n)}」`;
  const v=(d[k]||0)*10**k;setMsg('#pmsg',`${plc(k)}是 ${d[k]||0}，表示 ${v>9999?mixedForm(v):v}`+(PB.cov?'':`<br>${d.map((x,i)=>x*10**i).reverse().filter(x=>x).map(x=>x>9999?mixedForm(x):x).slice(0,9).join(' + ')||0}`));
  $('#pup').textContent=`＋1 個${UNITNAME[10**k]}`;$('#pdn').textContent=`−1 個${UNITNAME[10**k]}`;$('#pup').disabled=PB.n+10**k>mx;$('#pdn').disabled=PB.n<10**k;$('#prd').textContent=PB.cov?'看讀法':'換一個數'}
$('#ppic').onclick=e=>{const b=e.target.closest('button');if(b){PB.k=+b.dataset.k;pbd()}};$('#pup').onclick=()=>{PB.n+=10**PB.k;pbd()};$('#pdn').onclick=()=>{PB.n-=10**PB.k;pbd()};
$('#ptile').innerHTML=[0,1,2,3,4,5,6,7,8,9].map(x=>`<button aria-label="放 ${x}">${x}</button>`).join('');$('#ptile').onclick=e=>{const b=e.target.closest('button');if(!b)return;const d=digs(PB.n)[PB.k]||0;PB.n+=(+b.textContent-d)*10**PB.k;pbd()};
$('#prd').onclick=()=>{if(PB.cov){PB.cov=false;pbd()}else pbNew()};
/* 排一排 */
const SO={p:[],a:[],d:0};
function snew(){const S=new Set(),b=genNum(GR);let g=0;while(S.size<4&&g++<300){const v=Math.random()<.6?mutate(b,GR):genNum(GR);if(v&&v>0)S.add(v)}while(S.size<4)S.add(genNum(GR));SO.p=shuffle([...S]);SO.a=[];SO.d=0;sdraw();setMsg('#smsg','')}
function sdraw(){const ok=SO.p.slice().sort((a,b)=>a-b);$('#sorts').innerHTML=[0,1,2,3].map(i=>{const v=SO.a[i];return`<div class="${v==null?'':'f '+(SO.d?v==ok[i]?'yes':'no':'')}">${v==null?`<small>${i==0?'最小':i==3?'最大':''}</small>`:v}</div>`}).join('');
  $('#spool').innerHTML=SO.p.map(v=>`<button data-v="${v}" ${SO.a.includes(v)?'disabled style="opacity:.3"':''}>${v}</button>`).join('');$('#spool').classList.toggle('lg',GR>3);$('#sback').disabled=!SO.a.length||SO.d==1;$('#sok').textContent=SO.d==1?'下一題 →':'看答案'}
$('#spool').onclick=e=>{const b=e.target.closest('button');if(!b||b.disabled||SO.d)return;SO.a.push(+b.dataset.v);setMsg('#smsg','');if(SO.a.length==4){const ok=SO.a.every((v,i)=>!i||SO.a[i-1]<v);SO.d=ok?1:2;setMsg('#smsg',ok?YES()+'從小排到大。':'紅色的位置不對。按「退一步」再排排看。',ok?'yes':'no')}sdraw()};
$('#sback').onclick=()=>{SO.a.pop();SO.d=0;setMsg('#smsg','');sdraw()};$('#sok').onclick=()=>{if(SO.d==1)return snew();SO.a=SO.p.slice().sort((a,b)=>a-b);SO.d=1;setMsg('#smsg','先比位數，再從最高位一位一位比。');sdraw()};
KIT.tabs={1:['count','blocks','write','pvb','cmp','sort','conv','quiz'],2:['count','blocks','write','pvb','cmp','sort','conv','quiz'],3:['count','blocks','write','pvb','cmp','sort','conv','quiz'],4:['big','write','pvb','cmp','sort','conv','quiz'],5:['big','write','pvb','cmp','sort','conv','quiz']};
const QT=[['read','讀數字'],['write','寫數字'],['place','表示多少'],['compare','比大小'],['convert','換一換']];KIT.quiz=Object.fromEntries([1,2,3,4,5].map(g=>[g,QT]));
KIT.makeQ=(ty,g)=>{const q=genQ(g,ty),fx=x=>String(x).replace(/^>$/,'＞').replace(/^<$/,'＜').replace(/^=$/,'＝'),r={tx:q.text.replace('讀作什麼','<br>讀作什麼').replace('寫成數字','<br>寫成數字').replace('裡，','裡，<br>').replace('，哪一個','<br>哪一個').replace('，○','<br>○'),opts:q.opts.map(fx),ans:fx(q.ans),keep:ty=='compare'};
  if(ty=='convert'){r.ex=`1 個${UNITNAME[q.B]}是 ${q.B/q.S} 個${UNITNAME[q.S]}<br>${q.k} 個${UNITNAME[q.B]}就是 ${q.k*q.B/q.S} 個${UNITNAME[q.S]}`}
  else if(ty=='compare'){const c=compareSteps(q.a,q.b,g);r.ex=c.steps[c.steps.length-1].t;r.pic=el=>KIT.units.cmp.draw({a:q.a,b:q.b,c},{k:c.steps.length},el)}
  else{r.ex=ty=='place'?`${q.d} 在${plc(q.k)}，是 ${q.d} 個${UNITNAME[10**q.k]}。`:`${q.n} 讀作「${readNum(q.n)}」`;r.pic=el=>{el.innerHTML=String(q.n).length>GI[g].cols?`<div class="tg">${q.n}</div>`:numB(q.n,{grp:1,hi:ty=='place'?q.k:null})}}return r};
'''
sec='''<section id="blocks" class="stage"><div class="rc" id="btray"></div><div class="rp"><div class="ask" id="bask"></div><div class="tg" id="btg"></div><div class="msg" id="bmsg"><span></span></div><div class="acts"><button class="btn" id="bclr">清空</button><button class="btn pri" id="bok">排好了</button><button class="btn" id="bans">看答案</button></div></div></section>
<section id="pvb" class="stage"><div class="rc" id="ppic"></div><div class="rp"><div class="tg" id="pnum"></div><div class="ask" id="pread"></div><div class="msg" id="pmsg"><span></span></div><div class="pk" id="ptile"></div><div class="acts"><button class="btn" id="pdn"></button><button class="btn" id="pup"></button><button class="btn pri" id="prd">看讀法</button></div></div></section>
<section id="sort" class="stage"><div class="rc" id="sorts"></div><div class="rp"><div class="ask">從最小的開始，一個一個點</div><div class="opts" id="spool"></div><div class="msg" id="smsg"><span></span></div><div class="acts"><button class="btn" id="sback">退一步</button><button class="btn pri" id="sok">看答案</button></div></div></section>'''
rows=re.findall(r"\[?\s*'?(N-[1-5]-\d+)",old)


CG='@@'
icon='<svg class="ic" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="26" fill="var(--soft)"/><rect x="15" y="12" width="7" height="32" rx="2" fill="var(--mh)"/><rect x="25" y="12" width="7" height="32" rx="2" fill="var(--mh)"/>'+''.join(f'<rect x="36" y="{y}" width="7" height="7" rx="2" fill="var(--hh)"/>' for y in (17,27,37))+'</svg>'
try: from pvcg import cg
except ImportError: cg=''
build(D+'/place-value/index.html','整數與位值','國小一到五年級數學互動教學網頁「整數與位值」。依年級切換：看積木、排積木、寫數字、讀大數、定位板、比大小、排一排、換一換與分組闖關，適合投影與平板。',icon,'pv2-',[1,2,3,4,5],css,js,sec,cg)
