import sys,re,subprocess; sys.path.insert(0,'/home/claude/kit')
from build import build
D='/home/claude/dora-teaching-toolbox'
old=subprocess.run(['git','-C',D,'show','af5cc54:weight/index.html'],capture_output=True).stdout.decode()
def cutt(a,b):
    assert a in old,a; i=old.index(a); assert b in old[i:],b; return old[i:old.index(b,i)]
def rp(s,*L):
    for a,b,*n in L:
        assert s.count(a)==(n[0] if n else 1),(a[:80],s.count(a)); s=s.replace(a,b)
    return s
syms=re.search(r'<svg width="0" height="0" style="position:absolute".*?</svg>',old,re.S).group(0)
syms=syms.replace('</svg>','''<symbol id="i-ball" viewBox="0 0 60 60"><circle cx="30" cy="30" r="27" fill="#f7f0e2" stroke="#cfc3b2" stroke-width="2"/><path d="M30 3c-12 12-12 42 0 54C15 57 3 45 3 30S15 3 30 3z" fill="#e2a58d"/><path d="M30 3c12 12 12 42 0 54 15 0 27-12 27-27S45 3 30 3z" fill="#9dbfd2"/><circle cx="30" cy="30" r="5" fill="#fffdf7"/></symbol><symbol id="i-stone" viewBox="0 0 60 60"><path d="M12 48c-7-8 2-24 14-27 11-3 25 4 27 16 1 8-3 13-9 14-10 2-26 3-32-3z" fill="#9a958c"/><path d="M20 30c5-5 13-6 19-3" stroke="#c4bfb5" stroke-width="3" fill="none" stroke-linecap="round"/></symbol><symbol id="i-pillow" viewBox="0 0 60 60"><path d="M6 15c15 4 33 4 48 0-4 12-4 20 0 32-15-4-33-4-48 0 4-12 4-20 0-32z" fill="#c9d8e0" stroke="#9db4c0" stroke-width="2"/></symbol></svg>''')
core=rp(cutt("/* ---------- 秤面設定","function hint(v,C)"),("$('.tk',svg),nd=$('.nd',svg),gh=$('.gh',svg),it=$('.items',svg)","svg.querySelector('.tk'),nd=svg.querySelector('.nd'),gh=svg.querySelector('.gh'),it=svg.querySelector('.items')"),("C.cap>1000?108:103,fs=C.cap>1000?12:21","C.cap>1000?107:98,fs=C.cap>1000?12.5:19"),("$('.cp',svg)","svg.querySelector('.cp')"),("const r=svg.getBoundingClientRect();return{x:(e.clientX-r.left)/r.width*400,y:(e.clientY-r.top)/r.height*H}","return new DOMPoint(e.clientX,e.clientY).matrixTransform(svg.getScreenCTM().inverse())"))
drag=cutt("function trayDrag(","$$('#tray .item')")
css='''
:root{--clay:var(--hh);--body:#a8c5b7}:root[data-theme=dark]{--body:#5d7b6e}
.rc{grid-template-rows:minmax(0,1fr);grid-template-columns:minmax(0,1fr)}.dl{width:100%;height:100%;display:grid;grid-template-rows:minmax(0,1fr) auto;gap:8px;place-items:stretch}.dl>div{min-height:0}
.dial{width:100%;height:100%;display:block;user-select:none;-webkit-user-select:none}.dial.drag{touch-action:none;cursor:grab}
'''+cutt(".dial .sb{fill","</style>").split('.info ul')[0]+'''
.t0{stroke-width:1.5}.mag{margin:0;max-height:22cqh}.stage .item{min-height:0}
.tray{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}.item{touch-action:none;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:4px 2px;border-radius:18px;border:3px solid transparent;background:var(--card);cursor:grab;line-height:1.3;font-size:clamp(.8rem,2.1vh,1.15rem);user-select:none;-webkit-user-select:none}.item svg{width:clamp(36px,8vh,72px);height:clamp(36px,8vh,72px)}.item.on{border-color:var(--mh);background:color-mix(in srgb,var(--mh) 16%,var(--card))}
.ghost{position:fixed;left:0;top:0;width:72px;height:72px;pointer-events:none;z-index:60}.ghost svg{width:72px;height:72px}
.two2>div{min-width:0}#esi svg{height:100%;width:auto;aspect-ratio:1}#qop.lg{grid-template-columns:repeat(2,minmax(0,1fr))!important}#qop.lg button{min-height:clamp(52px,10vh,104px);font-size:clamp(1.05rem,min(3.2vh,1.9vw + .55rem),2rem)}.ct{justify-content:center}.rd{font:clamp(1.7rem,6.4vh,3.8rem)/1.35 Huninn,"Noto Sans TC",sans-serif;text-align:center}
.bl{width:100%;height:100%;display:grid;grid-auto-rows:minmax(0,1fr);gap:8px;place-items:stretch}.bl svg{width:100%;height:100%;min-height:0;display:block;background:var(--card);border-radius:32px}
.bl .st{fill:var(--boxl)}.bl .bm{fill:var(--mh)}.bl .ro{stroke:var(--mute);stroke-width:3;fill:none}.bl .pa{fill:var(--ye)}.bl .cu{fill:var(--ac);stroke:var(--card);stroke-width:2}.bl .bx{stroke:var(--card);stroke-width:3}.bl [data-it]{cursor:pointer}
.two2{width:100%;height:100%;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:minmax(0,1fr);gap:14px;place-items:stretch}.two2>div{background:var(--card);border-radius:32px;display:grid;grid-template-rows:minmax(0,1fr) auto;padding:12px;text-align:center;font-size:clamp(1.1rem,3vh,2rem)}.two2 svg{width:100%;height:100%;min-height:0}
.kb{width:100%;height:100%;display:flex;flex-wrap:wrap;align-content:center;justify-content:center;gap:clamp(6px,1.6cqh,14px)}.kb span{width:min(28cqw,30cqh);height:min(17cqw,19cqh);border-radius:18px;background:color-mix(in srgb,var(--ye) 48%,var(--card));display:grid;place-items:center;font:min(6.4cqw,7cqh)/1.1 Huninn,"Noto Sans TC",sans-serif;text-align:center}.kb .r{background:color-mix(in srgb,var(--ac) 34%,var(--card))}
.vt{width:100%;height:100%;display:flex;flex-direction:column;gap:2cqh;align-items:center;justify-content:center;background:var(--card);border-radius:36px;padding:12px}.vt>p{margin:0;font-size:clamp(1rem,min(4.4cqh,4.4cqw),1.9rem);line-height:1.5;text-align:center;text-wrap:balance}.vt table{border-collapse:collapse;font:min(11cqh,9.4cqw)/1.25 Huninn,sans-serif}.vt td,.vt th{padding:0 .32em;text-align:right;font-weight:400}.vt th{font-size:.45em;color:var(--mute)}.vt .mk td{font-size:.46em;color:var(--hh);height:1.4em}.vt .res td{border-top:4px solid var(--ink);height:1.3em}.vt s{color:var(--mute);text-decoration-thickness:.06em}
.obj{width:100%;height:100%;background:var(--card);border-radius:36px;display:grid;grid-template-rows:minmax(0,1fr) auto;padding:16px;text-align:center;font-size:clamp(1.2rem,4vh,2.4rem)}.obj svg{width:100%;height:100%;min-height:0}
.ap{width:100%;height:100%;display:flex;flex-direction:column;gap:3cqh;justify-content:center;background:var(--card);border-radius:36px;padding:16px 26px}.ap p{margin:0;text-align:center;font-size:clamp(1.05rem,min(5.6cqh,4.8cqw),2.4rem);line-height:1.55;text-wrap:balance}.ap .br{position:relative;height:9cqh;border-radius:99px;background:var(--soft);margin-bottom:8cqh}.ap .br>i{position:absolute;inset:0 auto 0 0;border-radius:99px;background:var(--mh)}.ap .br.o>i{background:var(--hh)}.ap .br>b{position:absolute;top:-1.4cqh;bottom:-1.4cqh;width:4px;background:var(--ink)}.ap .br>small{position:absolute;top:10.6cqh;transform:translateX(-50%);white-space:nowrap;font-size:clamp(.9rem,4cqh,1.4rem)}
.tk2{width:100%;height:100%;background:var(--card);border-radius:36px;padding:14px;display:grid;grid-template-rows:minmax(0,1fr) auto;gap:10px;container-type:size}.tk2 .g{display:grid;grid-template-columns:repeat(var(--c),minmax(0,1fr));grid-auto-rows:minmax(0,1fr);gap:4px;min-height:0}.tk2 .g svg{width:100%;height:100%;min-height:0}.tk2 .ap{height:auto;padding:0 8px;container-type:normal;background:none}.tk2 .ap{overflow:visible}.tk2 .ap .br{height:26px;margin:4px 0 34px}.tk2 .ap .br>small{top:30px}.tk2 .g .f{border-radius:10px;background:color-mix(in srgb,var(--ye) 40%,transparent)}
.sl{display:grid;grid-template-columns:auto auto minmax(0,1fr) auto auto;gap:6px;align-items:center}.sl .btn{padding:4px 8px;min-width:52px}input[type=range]{width:100%;height:44px;accent-color:var(--hh);margin:0}
.qp{width:100%;height:100%;display:grid;grid-template-rows:auto minmax(0,1fr);gap:8px;place-items:stretch}.qp>p{margin:0;text-align:center;font-size:clamp(1.15rem,3.6vh,2.2rem);line-height:1.5;text-wrap:balance}.qp>div{container-type:size;grid-template:minmax(0,1fr)/minmax(0,1fr);min-height:0;display:grid;place-items:center}
@media(max-width:800px),(orientation:portrait){.paper,.obj,.vt,.ap,.tk2,.bl svg{border-radius:24px}#lab .rc,#kg .rc,#gus .rc{min-height:19rem}.item svg{width:clamp(34px,5vh,60px);height:clamp(34px,5vh,60px)}#quiz .rc.rc{min-height:17rem}}
@media(max-width:560px){.tray{gap:5px}.item{font-size:.76rem;border-radius:12px}.ap{padding:8px 12px}.sl .btn{min-width:44px;padding:4px;font-size:.9rem}.rd{font-size:1.6rem}}
'''
js=r'''const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fmt=(v,B,S)=>{const k=Math.floor(v/1000),s=v%1000;return k?(s?`${k} ${B} ${s} ${S}`:`${k} ${B}`):`${s} ${S}`};
const fG=v=>fmt(v,'公斤','公克'),fT=v=>fmt(v,'公噸','公斤'),dec=n=>String(+(n/1000).toFixed(3)),r10=x=>Math.round(x/10)*10;
const BS=()=>GR==5?['公噸','公斤']:['公斤','公克'],fU=v=>fmt(v,...BS()),ic=(n,x='')=>`<svg viewBox="0 0 60 60" aria-hidden="true" ${x}><use href="#i-${n}"/></svg>`;
'''+core+drag+r'''
/* 秤面讀法 */
const rdSay=(v,C)=>{const k=Math.floor(v/1000),r=v%1000,b=Math.floor(r/C.major)*C.major,t=(r-b)/C.minor,S=C.kind=='t'?'公斤':'公克',Bn=C.kind=='t'?'公噸':'公斤';if(v==0)return'指針在 0，秤上沒有東西';
  const p=t?`${b?b+' ':'0 '}再過去 ${t} 小格，是 ${r} ${S}`:r?`剛好指在 ${r} ${S}`:'';return C.kind=='g1'?(v==1000?'指針轉一圈，是 1 公斤':p):(k?`過了 ${k} ${Bn}`:`不到 1 ${Bn}`)+(p?`；${p}`:'')+(k?`<br>也就是 ${v} ${S}`:'')};
const rdHint=(C,k)=>[`一大格是 ${C.major} ${C.kind=='t'?'公斤':'公克'}，一小格是 ${C.minor} ${C.kind=='t'?'公斤':'公克'}。`,C.kind=='g1'?'先找指針前面最近的數字，再往後'+CNT+'小格。':`先看紅色的字，指針過了幾${C.kind=='t'?'公噸':'公斤'}？再${CNT}小格。`][Math.min(k,1)];
const near=(v,L,f,mx)=>{const s=[...new Set(L.filter(x=>x>0&&x!=v&&x<(mx||1e9)))];return shuffle([v,...shuffle(s).slice(0,3)]).map(f)};
/* 天平 */
const G2=[['eraser','橡皮擦',1,3],['banana','香蕉',5,7],['apple','蘋果',8,11],['pencil','鉛筆盒',12,15],['book','故事書',16,19]],nmOf=i=>(G2.find(x=>x[0]==i)||{ball:[0,'海灘球'],stone:[0,'石頭'],pillow:[0,'枕頭'],cube:[0,'積木']}[i])[1];
const BXC={r:['--hh','紅盒子'],y:['--ye','黃盒子'],b:['--ac','藍盒子']};
function bal(L,R,t){const a=t*11*Math.PI/180,cx=320,cy=96,A=205,H=150,side=(S,s)=>{const x=cx+s*A*Math.cos(a),y=cy+s*A*Math.sin(a),py=y+H;let o='';const cs=S.filter(i=>i=='cube').length,it=S.filter(i=>i!='cube');
    it.forEach((i,j)=>{const n=it.length,z=n>1?Math.min(74,190/n):cs?80:104,X=x-n*z/2+j*z,at=`data-it="${i}" data-s="${s}"`;o+=BXC[i]?`<rect class="bx" ${at} x="${x-42}" y="${py-76}" width="84" height="76" rx="12" fill="var(${BXC[i][0]})"/>`:`<use ${at} href="#i-${i}" x="${X}" y="${py-z*.94}" width="${z}" height="${z}"/>`});
    const up=it.length?84:0;for(let j=0;j<cs;j++){const q=29,rw=Math.floor(j/5),m=Math.min(5,cs-rw*5);o+=`<rect class="cu" data-it="cube" data-s="${s}" x="${x-m*q/2+(j%5)*q}" y="${py-up-(rw+1)*q}" width="${q}" height="${q}" rx="5"/>`}
    return`<path class="ro" d="M${x} ${y}L${x-92} ${py}M${x} ${y}L${x+92} ${py}"/><g>${o}</g><path class="pa" d="M${x-100} ${py}h200q-14 26-50 26h-100q-36 0-50-26z"/>`};
  return`<svg viewBox="0 0 640 400" data-t="${t}" role="img" aria-label="天平"><rect class="st" x="309" y="90" width="22" height="270" rx="8"/><rect class="st" x="220" y="352" width="200" height="24" rx="12"/><g transform="rotate(${t*11} ${cx} ${cy})"><rect class="bm" x="${cx-A-10}" y="${cy-9}" width="${A*2+20}" height="18" rx="9"/></g><circle class="st" cx="${cx}" cy="${cy}" r="17"/>${side(L,-1)}${side(R,1)}</svg>`}
const sg=x=>x>0?1:x<0?-1:0,cubes=n=>Array(n).fill('cube'),w2=i=>{const x=G2.find(y=>y[0]==i);return rnd(x[2],x[3])};
/* 量感 */
const EST={3:[['一顆蘋果',250,'apple'],['一根香蕉',150,'banana'],['一塊橡皮擦',30,'eraser'],['一本故事書',400,'book'],['一瓶 1 公升的鮮奶',1000,'milk'],['一個小玉西瓜',2000,'melon'],['裝了書的書包',3000,'bag']],5:[['一輛小汽車',1500,'car'],['一頭成年亞洲象',4000,'elephant'],['一台機車',100,'scooter'],['一位五年級學生',40,'kid'],['一輛公車',12000,'bus'],['一大袋米',25,'rice']]};
const NEAR={3:[['一瓶 1 公升的鮮奶','milk'],[['一顆蘋果','apple'],['一塊橡皮擦','eraser'],['一根香蕉','banana'],['一輛機車','scooter']],'1 公斤'],5:[['10 台機車','scooter'],[['10 位五年級學生','kid'],['10 包 1 公斤的米','rice'],['10 輛小汽車','car']],'1 公噸']};
/* 換算 */
const vtab=(P,k)=>{const{a,b,op,r}=P,[B,S]=BS(),ka=Math.floor(a/1000),ga=a%1000,kb=Math.floor(b/1000),gb=b%1000,c=op=='+'&&ga+gb>=1000,w=op=='-'&&ga<gb,s=k>1;
  return`<table><tr><th></th><th>${B}</th><th>${S}</th></tr><tr class="mk"><td></td><td>${s?c?'＋1':w?ka-1:'':''}</td><td>${s&&w?ga+1000:''}</td></tr><tr><td></td><td>${s&&w?`<s>${ka}</s>`:ka}</td><td>${s&&w?`<s>${ga}</s>`:ga}</td></tr><tr><td>${op=='+'?'＋':'－'}</td><td>${kb}</td><td>${gb}</td></tr><tr class="res"><td></td><td>${k>2?Math.floor(r/1000):''}</td><td>${k>1?r%1000:''}</td></tr></table>`};
const ST={'+':[['一袋蘋果','一袋橘子','兩袋'],['一包豬肉','一包雞肉','兩包'],['書包','餐袋','兩個'],['一箱文具','一箱圖書','兩箱']],'-':[['西瓜','鳳梨'],['一箱書','一箱玩具'],['哥哥的書包','妹妹的書包'],['一袋米','一袋麵粉']]};
const pv3=n=>[n,n+10,n-10,n+100,n-100,n+1000,n-1000];
KIT.units={
play2:{nm:'放放看',show(){f2clr()}},
cmp:{nm:'比輕重',hint:'提示',modes:()=>[['d','看天平'],['s','先猜再秤'],['t','三個一起比']],
  make(m){if(m=='t'){const o=shuffle(['r','y','b']),h=Math.random()<.5,n=o.map(x=>BXC[x][1]),fl=[rnd(0,1),rnd(0,1)],p=shuffle([[o[0],o[1],fl[0]],[o[1],o[2],fl[1]]]);return{id:o.join('')+h+fl,m,p,ask:`哪一個最${h?'重':'輕'}？`,cho:['紅盒子','黃盒子','藍盒子'],parts:[{a:h?n[0]:n[2]},` 最${h?'重':'輕'}`],ok:`${n[0]}比${n[1]}重，${n[1]}比${n[2]}重<br>所以${n[0]}最重，${n[2]}最輕`,wrong:()=>'兩個天平都要看。哪一個盒子出現兩次？'}}
    let a,b,x,y,small=0;if(m=='s'){[a,b]=pick([['ball','stone'],['pillow','book'],['ball','apple'],['pillow','stone'],['banana','apple'],['pencil','eraser']]);x={ball:2,stone:14,pillow:12,book:18,apple:9,banana:6,pencil:13,eraser:2}[a];y={stone:16,book:18,apple:9,eraser:2}[b];if(b=='stone')y=20;small=/ball|pillow/.test(a);if(Math.random()<.5)[a,b,x,y]=[b,a,y,x]}
    else{[a,b]=shuffle(G2).slice(0,2).map(z=>z[0]);x=w2(a);y=w2(b)}
    const H=x>y?a:b,l=x>y?b:a;return{id:a+b,m,a,b,t:sg(y-x),ask:m=='s'?'猜猜看，哪一個比較重？':'哪一個比較重？',cho:[nmOf(a),nmOf(b)],parts:[{a:nmOf(H)},' 比較重'],ok:small?`${nmOf(H)}那一邊往下<br>大的東西，不一定比較重`:`${nmOf(H)}那一邊往下，${nmOf(H)}比${nmOf(l)}重`,wrong:()=>m=='s'?'放上天平看看！哪一邊往下？':'往下的那一邊比較重喔！'}},
  step(P,W){W.k++;return P.m=='t'?W.k==1?'先看上面的天平，哪一個比較重？':'兩個天平都有的盒子，拿來當中間。':P.m=='s'?'放上天平，看哪一邊往下。':'重的那一邊會往下。'},
  draw(P,W,el){el.innerHTML=P.m=='t'?`<div class="bl">${P.p.map(([h,l,f])=>f?bal([h],[l],-1):bal([l],[h],1)).join('')}</div>`:P.m=='s'&&!W.k&&!W.done?`<div class="two2">${[P.a,P.b].map(i=>`<div>${ic(i,/ball|pillow/.test(i)?'':/stone|eraser/.test(i)?'style="padding:22%"':'style="padding:12%"')}<span>${nmOf(i)}</span></div>`).join('')}</div>`:`<div class="bl">${bal([P.a],[P.b],P.t)}</div>`}},
unit:{nm:'用積木秤',modes:()=>[['n','有多重'],['c','比一比']],
  make(m){let[a,b]=shuffle(G2).slice(0,2).map(z=>z[0]),x=w2(a),y=w2(b);if(m=='n')return{id:a+x,m,a,x,ask:`${nmOf(a)}和幾個積木一樣重？`,parts:[{a:x},' 個積木'],q:near(x,[x+1,x-1,x+2,x-2,x+5],v=>v+' 個'),qa:x+' 個',ok:`兩邊一樣高，就是一樣重<br>${nmOf(a)}和 ${x} 個積木一樣重`,wrong:v=>v[0]>x?`太多了，再${CNT}一次。`:`太少了，再${CNT}一次。`};
    if(x<y)[a,b,x,y]=[b,a,y,x];const f=Math.random()<.5;return{id:a+b+x+y,m,a,b,x,y,f,ask:`${nmOf(a)}比${nmOf(b)}重幾個積木？`,parts:[{a:x-y},' 個積木'],q:near(x-y,[x-y+1,x-y-1,x-y+2,x,y],v=>v+' 個'),qa:x-y+' 個',ok:`${x} − ${y} = ${x-y}<br>${nmOf(a)}重 ${x-y} 個積木`,wrong:v=>v[0]==x+y?'問「重幾個」，要用減法喔！':`${nmOf(a)}是幾個積木？${nmOf(b)}是幾個積木？`}},
  step(P,W){W.k++;return P.m=='n'?W.k==1?'兩邊一樣高，就是一樣重。':P.x<5?`一個一個${CNT}。`:`一排有 5 個，5 個 5 個${CNT}。`:W.k==1?`先${CNT}一${CNT}，兩邊各有幾個積木。`:`${nmOf(P.a)}是 ${P.x} 個積木，${nmOf(P.b)}是 ${P.y} 個積木。`},
  draw(P,W,el){const A=()=>bal([P.a],cubes(P.x),0),B=()=>bal([P.b],cubes(P.y),0);el.innerHTML=`<div class="bl">${P.m=='n'?A():P.f?A()+B():B()+A()}</div>`}},
lab:{nm:'放上秤',show(){lbDial.build(CFG[L3.k]);lbUp()}},
read:{nm:()=>GR==5?'看磅秤':'看秤',modes:()=>GR==5?[['t5','5 公噸磅秤']]:[['k1','1 公斤秤'],['k3','3 公斤秤']],
  make(m){const C=CFG[m],v=m=='t5'?rnd(1,49)*100:m=='k1'?rnd(3,97)*10:rnd(12,295)*10,[B,S]=BS(),k=Math.floor(v/1000),f=m=='k1'?x=>x+' 公克':fU,s=C.minor;return{id:m+v,m,v,ask:m=='k1'?'指針指在幾公克？':`指針指在幾${B}幾${S}？`,parts:m=='k1'?[{a:v},' 公克']:[{a:k,l:B,c:'h'},' ',{a:v%1000,l:S}],q:near(v,[v+s,v-s,v+C.major,v-C.major,v+s*5,m=='k1'?v+200:v>1000?v-1000:v+1000],f,C.cap),qa:f(v),ok:rdSay(v,C),
    wrong(x){if(m!='k1'&&x[0]!=k)return`先看紅色的字，指針過了幾${B}？還沒到就不算。`;return`一小格是 ${s} ${S}，再${CNT}一次。`}}},
  step(P,W){return rdHint(CFG[P.m],W.k++)},
  draw(P,W,el){const z=W.k||W.done;el.innerHTML=`<div class="dl"><div></div>${z?'<svg class="mag" viewBox="0 0 600 100"></svg>':''}</div>`;Dial(el.querySelector('.dl>div'),CFG[P.m]).set(P.v,false);if(z)drawMag(el.querySelector('.mag'),P.v,CFG[P.m])}},
turn:{nm:'撥指針',show(){tnew()}},
kg:{nm:'1 公斤',show(){SG.n=0;sgUp()}},
gus:{nm:'猜重量',show(){enew()}},
conv:{nm:'換算',modes:()=>GR==5?[['a','換成公斤'],['b','換成公噸'],['c','用小數']]:[['a','換成公克'],['b','換成公斤']],own:m=>m=='c'?null:GR==5?[['公噸',1,9,3],['公斤',0,999,250]]:[['公斤',1,9,2],['公克',0,999,50]],
  make(m,o){const[B,S]=BS();let k=o?o[0]:rnd(1,9),g=o?o[1]:pick([0,rnd(1,9)*10,rnd(11,99)*10,rnd(1,9)*100,rnd(1,9),rnd(101,999)]);if(m=='c')g=pick([rnd(1,9)*100,rnd(11,99)*10,rnd(1,9)*10]);const n=k*1000+g,pt=`${k} ${B}`+(g?` ${g} ${S}`:'');
    if(m=='c'){const u=Math.random()<.5,d=dec(n),L=[...new Set([d,dec(n*10),dec(n/10),`${k}.${g<100?String(g/10):'0'+g}`].map(String))].filter(x=>x==d||+x!=+d).slice(0,4);return u?{id:'u'+n,m,k,g,n,ask:`${d} 公噸是幾公斤？`,parts:[`${d} 公噸 = `,{a:n},' 公斤'],q:near(n,[n*10,n/10,k*1000+g/10,k*1000+g/100,k*1000+g*10].filter(Number.isInteger),v=>v+' 公斤'),qa:n+' 公斤',ok:`${d} × 1000 = ${n}<br>${d} 公噸是 ${fT(n)}`,wrong:()=>`1 公噸是 1000 公斤，${d} × 1000 是多少？`}
      :{id:'d'+n,m,k,g,n,ask:`${n} 公斤是幾公噸？`,cho:shuffle(L),parts:[`${n} 公斤 = `,{a:d},' 公噸'],q:shuffle(L).map(x=>x+' 公噸'),qa:d+' 公噸',ok:`${n} ÷ 1000 = ${d}<br>${fT(n)}，就是 ${d} 公噸`,wrong:()=>'1000 公斤是 1 公噸，先看有幾個 1000。'}}
    if(m=='a')return{id:'a'+n,m,k,g,n,ask:`${pt}是幾${S}？`,parts:[`${pt} = `,{a:n},' '+S],q:near(n,[k*100+g,k*10000+g,k*1000+g*10,+(k+''+g),n+100,n+1000],v=>`${v} ${S}`),qa:`${n} ${S}`,ok:`${k} ${B}是 ${k*1000} ${S}`+(g?`<br>${k*1000} + ${g} = ${n}`:''),wrong:v=>v[0]==+(k+''+g)&&g<100?`${g} 不到 100，沒有的位要補 0 喔！`:`1 ${B}是 1000 ${S}，${k} ${B}是多少？`};
    return{id:'b'+n,m,k,g,n,ask:`${n} ${S}是幾${B}幾${S}？`,parts:[`${n} ${S} = `,{a:k,l:B,c:'h'},' ',{a:g,l:S}],q:near(n,[k*1000+g*10,k*1000+Math.floor(g/10),n+1000,n+100,n-100].filter(x=>x%1000<1000),x=>`${Math.floor(x/1000)} ${B} ${x%1000} ${S}`),qa:`${k} ${B} ${g} ${S}`,ok:`${n} 裡面有 ${k} 個 1000，是 ${k} ${B}`+(g?`<br>剩下 ${g} ${S}`:''),wrong:v=>v[0]!=k?`${n} 裡面有幾個 1000？`:`拿走 ${k*1000}，還剩多少？`}},
  step(P,W){const[B,S]=BS();W.k++;return W.k==1?`1 ${B}是 1000 ${S}。`:P.m=='c'?`${P.n} 公斤是 ${P.k} 公噸${P.g} 公斤。`:P.m=='a'?`${P.k} 個 1000 是 ${P.k*1000}${P.g?`，再加 ${P.g}`:''}。`:`有 ${P.k} 個 1000，剩下的就是${S}。`},
  draw(P,W,el){const[B,S]=BS(),z=W.k||W.done,u=P.m=='b'||(P.m=='c'&&P.id[0]=='d');el.innerHTML=u&&!z?`<div class="paper sh">${P.n} ${S}</div>`:`<div class="kb">${`<span>${z?`1000<br>${S}`:`1 ${B}`}</span>`.repeat(P.k)}${P.g&&(P.m!='c'||z)?`<span class="r">${P.g}<br>${S}</span>`:P.g?`<span class="r">${dec(P.g)}<br>公噸</span>`:''}</div>`}},
calc:{nm:'加減',modes:()=>[['+','加法'],['-','減法']],
  make(op){const[B,S]=BS(),big=GR==5;let a,b,r;do{a=rnd(big?2:1,big?5:6)*1000+rnd(1,99)*10;b=rnd(big?1:0,big?3:4)*1000+rnd(1,99)*10;r=op=='+'?a+b:a-b}while(r<1000||b<100);let s,q;
    if(big)[s,q]=op=='+'?[`貨車空車重 ${fT(a)}，載了 ${fT(b)} 的貨物。`,'現在一共重多少？']:[`大象重 ${fT(a)}，河馬重 ${fT(b)}。`,'大象比河馬重多少？'];
    else{const t=pick(ST[op]);[s,q]=op=='+'?[`${t[0]}重 ${fG(a)}，${t[1]}重 ${fG(b)}。`,`${t[2]}一共重多少？`]:[`${t[0]}重 ${fG(a)}，${t[1]}重 ${fG(b)}。`,`${t[0]}比${t[1]}重多少？`]}
    const ga=a%1000,gb=b%1000,c=op=='+'&&ga+gb>=1000,w=op=='-'&&ga<gb;return{id:s,a,b,op,r,s,ask:q,parts:[{a:Math.floor(r/1000),l:B,c:'h'},' ',{a:r%1000,l:S}],q:near(r,[r+1000,r-1000,r+100,r-100,r+200],fU),qa:fU(r),
      ok:c?`${ga} + ${gb} = ${ga+gb}，滿 1000 ${S}，進 1 ${B}`:w?`${ga} 不夠減 ${gb}，借 1 ${B}是 1000 ${S}<br>${ga+1000} − ${gb} = ${r%1000}`:`先算${S}：${ga} ${op=='+'?'+':'−'} ${gb} = ${r%1000}<br>再算${B}`,
      wrong:v=>v[1]>=1000?`${S}滿 1000，要換成 1 ${B}。`:v[1]!=r%1000?`先算${S}：${ga} ${op=='+'?'+':'−'} ${gb}。`+(w?`不夠減，向${B}借 1。`:''):c?`${S}有進位，${B}要多加 1。`:w?`借走 1 ${B}了，${B}要少 1。`:`再算一次${B}。`}},
  step(P,W){const[B,S]=BS();W.k=Math.min(3,W.k+1);return W.k==1?`${B}對${B}，${S}對${S}，寫成直式。`:W.k==2?P.ok:`再算${B}。`},end(P,W){W.k=3},
  draw(P,W,el){el.innerHTML=W.k?`<div class="vt"><p>${P.s}</p>${vtab(P,W.k)}</div>`:`<div class="paper">${P.s}</div>`}},
est:{nm:'大約多重',modes:()=>[['w','選重量'],['n',GR==5?'接近 1 公噸':'接近 1 公斤']],
  make(m){const f=GR==5?x=>x>=1000?dec(x)+' 公噸':x+' 公斤':x=>x>=1000?dec(x)+' 公斤':x+' 公克';if(m=='n'){const[A,O,u]=NEAR[GR],L=shuffle([A,...shuffle(O).slice(0,2)]);return{id:L.join(),m,L,A,ask:`哪一個最接近 ${u}？`,cho:L.map(x=>x[0]),parts:[{a:A[0]}],q:L.map(x=>x[0]),qa:A[0],ok:GR==5?'一台機車大約 100 公斤<br>10 台大約 1000 公斤，就是 1 公噸':'1 公升的鮮奶，大約重 1 公斤',wrong:()=>GR==5?'1 公噸是 1000 公斤。10 個合起來，大約多重？':'1 公斤是 1000 公克。蘋果大約只有 250 公克喔。'}}
    const[n,w,i]=pick(EST[GR]),L=[w,...shuffle([w/100,w/10,w*10,w*100].filter(x=>x>=1&&Number.isInteger(x))).slice(0,2)].sort((a,b)=>a-b).map(f);return{id:n,m,n,w,i,ask:`${n}，大約多重？`,cho:L,parts:['大約 ',{a:f(w)}],q:L,qa:f(w),ok:`${n}大約 ${f(w)}<br>每一個實際的重量會有一點不同`,wrong:()=>GR==5?'想一想：一位五年級學生大約 40 公斤，一輛小汽車大約 1.5 公噸。':'想一想：1 公升的鮮奶，大約 1 公斤。'}},
  step(P,W){W.k++;return P.m=='n'?P.wrong():GR==5?'10 台機車合起來，大約是 1 公噸。':'1 公升的鮮奶，大約 1 公斤（1000 公克）。'},
  draw(P,W,el){el.innerHTML=P.m=='n'?`<div class="two2" style="grid-template-columns:repeat(3,minmax(0,1fr))">${P.L.map(x=>`<div style="font-size:clamp(.95rem,2.6vh,1.6rem)">${ic(x[1])}<span>${x[0]}</span></div>`).join('')}</div>`:`<div class="obj">${ic(P.i)}<span>${P.n}</span></div>`}},
ton:{nm:'湊 1 公噸',show(){fnew(FI.i)}},
apx:{nm:'估一估',modes:()=>[['l','電梯'],['t','貨車']],
  make(m){let L,n,w,en,ew,e,x,i=0;do{if(m=='l'){L=pick([800,1000,1200]);n=rnd(8,18);w=rnd(41,79);en=n}else{L=pick([3000,3500,5000]);n=rnd(21,79);w=rnd(31,89);en=r10(n)}ew=r10(w);e=en*ew;x=n*w}while(((e>L)!=(x>L)||Math.abs(e-L)/L<=.06||e>L*1.7||e<L*.4||(ew==w&&en==n))&&i++<500);
    const o=e>L,u=m=='l'?'人':'箱',A=o?'會超過':'不會超過';return{id:L+'-'+n+'-'+w,m,L,n,w,en,ew,e,x,o,u,s:m=='l'?`電梯最多載 ${L} 公斤。有 ${n} 個人，平均每人 ${w} 公斤。`:`貨車最多載 ${fT(L)}。要載 ${n} 箱貨，每箱 ${w} 公斤。`,ask:'用概數估一估，會不會超過？',cho:['會超過','不會超過'],parts:[{a:A}],q:['會超過','不會超過'],qa:A,ok:`${en} × ${ew} = ${e}，比 ${L} ${o?'多':'少'}<br>精算：${n} × ${w} = ${x} 公斤`,wrong:()=>'先用四捨五入到十位，再乘乘看。',more:0}},
  step(P,W){W.k++;return W.k==1?'把數字四捨五入到十位。':`${P.en} × ${P.ew} = ${P.e}，和 ${P.L} 比比看。`},
  draw(P,W,el){const z=W.done?2:W.k,q=P.L*1.75;el.innerHTML=`<div class="ap"><p>${P.s}</p>${z?`<p>${P.en!=P.n?`${P.n} ${P.u} → 大約 ${P.en} ${P.u}<br>`:''}${P.ew!=P.w?`${P.w} 公斤 → 大約 ${P.ew} 公斤`:''}</p>`:''}${z>1?`<div class="br${P.o?' o':''}"><i style="width:${P.e/q*100}%"></i><b style="left:${P.L/q*100}%"></b><small style="left:${P.L/q*100}%">最多 ${P.L} 公斤</small></div>`:''}</div>`}},
quiz:{}};
/* ---------- 二年級 放放看 ---------- */
const F2W={cube:1,eraser:2,banana:6,apple:10,stone:14,book:17,ball:3},F2={L:[],R:[],s:'L',see:0};
const f2t=()=>sg(F2.R.reduce((s,i)=>s+F2W[i],0)-F2.L.reduce((s,i)=>s+F2W[i],0)),f2clr=()=>{F2.L=[];F2.R=[];F2.see=0;f2up()};
function f2up(){const t=f2t(),e=!F2.L.length&&!F2.R.length;$('#f2pic').innerHTML=bal(F2.L,F2.R,t);$$('#f2s button').forEach(b=>b.classList.toggle('on',b.dataset.s==F2.s));$('#f2go').textContent=F2.see?'換一邊':'看答案';$('#f2go').disabled=e;
  setMsg('#f2msg',e?'把東西放上去，再猜猜哪一邊比較重。':!F2.see?'哪一邊比較重？你怎麼知道？':t?`${t<0?'左':'右'}邊往下，${t<0?'左':'右'}邊比較重。`:'兩邊一樣高，一樣重！',F2.see?'yes':'')}
const f2add=(i,s)=>{const A=F2[s];if(i=='cube'?A.filter(x=>x=='cube').length>=20:A.includes(i)||A.filter(x=>x!='cube').length>2){setMsg('#f2msg','這一邊放不下了，換另一邊。','no');return}if(i!='cube'){['L','R'].forEach(k=>F2[k]=F2[k].filter(x=>x!=i))}F2[s].push(i);F2.see=0;f2up()};
$('#f2tray').innerHTML=['cube','eraser','banana','apple','ball','stone','book'].map(i=>`<button class="item" data-i="${i}">${i=='cube'?'<svg viewBox="0 0 60 60"><rect x="12" y="12" width="36" height="36" rx="7" fill="var(--ac)"/></svg>':ic(i)}<span>${nmOf(i)}</span></button>`).join('')+'<button class="item" data-i="five"><svg viewBox="0 0 60 60">'+[0,1,2,3,4].map(i=>`<rect x="${3+i*11}" y="24" width="10" height="10" rx="2" fill="var(--ac)"/>`).join('')+'</svg><span>5 個積木</span></button>';
const f2put=(i,s)=>{if(i=='five')for(let j=0;j<5;j++)f2add('cube',s);else f2add(i,s)};
$$('#f2tray .item').forEach(b=>trayDrag(b,(x,y)=>{const r=$('#f2pic').getBoundingClientRect();if(x>r.left&&x<r.right&&y>r.top&&y<r.bottom)f2put(b.dataset.i,x<r.left+r.width/2?'L':'R')},()=>f2put(b.dataset.i,F2.s)));
$('#f2s').onclick=e=>{const b=e.target.closest('button');if(b){F2.s=b.dataset.s;f2up()}};$('#f2clr').onclick=f2clr;
$('#f2pic').onclick=e=>{const u=e.target.closest('[data-it]');if(!u)return;const A=F2[u.dataset.s<0?'L':'R'];A.splice(A.indexOf(u.dataset.it),1);F2.see=0;f2up()};
$('#f2go').onclick=()=>{if(F2.see){[F2.L,F2.R]=[F2.R,F2.L]}else F2.see=1;f2up()};
/* ---------- 三年級 放上秤 ---------- */
'''+rp(cutt("const ITEMS=[","const INFO="),("鮮奶一大瓶","鮮奶"),("水壺（裝水）","水壺"))+r'''const L3={k:'k1',on:[],see:0};
const lbSum=()=>L3.on.reduce((s,i)=>s+ITEMS.find(x=>x.id==i).w,0);
const lbDial=Dial($('#lbD'),CFG.k1,{pan:true,label:'指針秤',onItem:i=>lbTog(i)});
function lbTog(i){const j=L3.on.indexOf(i);if(j>=0)L3.on.splice(j,1);else L3.on.push(i);L3.see=0;lbUp()}
function lbUp(){const s=lbSum(),C=CFG[L3.k],ov=s>C.cap;$$('#lbk button').forEach(b=>b.classList.toggle('on',b.dataset.k==L3.k));$$('#lbt .item').forEach(b=>b.classList.toggle('on',L3.on.includes(b.dataset.id)));lbDial.items(L3.on.map(i=>ITEMS.find(x=>x.id==i)));lbDial.set(s);
  $('#lbr').textContent=ov?'秤不出來':L3.see||!s?(L3.k=='k1'&&s<1000?s+' 公克':fG(s)):'？';setMsg('#lbm',ov?`超過 ${C.cap/1000} 公斤了！`+(L3.k=='k1'?'換 3 公斤秤試試看。':'拿一些下來。'):!s?'先歸零：秤上沒有東西，指針要指在 0。':L3.see?rdSay(s,C):'指針指在哪裡？先讀讀看。',ov?'no':'');$('#lbs').disabled=ov||!s||L3.see}
$('#lbt').innerHTML=ITEMS.map(i=>`<button class="item" data-id="${i.id}">${ic(i.icon)}<span>${i.name}</span></button>`).join('');
$$('#lbt .item').forEach(b=>trayDrag(b,(x,y)=>{const r=$('#lbD').getBoundingClientRect();if(x>r.left&&x<r.right&&y>r.top&&y<r.bottom&&!L3.on.includes(b.dataset.id))lbTog(b.dataset.id)},()=>lbTog(b.dataset.id)));
$('#lbk').onclick=e=>{const b=e.target.closest('button');if(b){L3.k=b.dataset.k;L3.see=0;lbDial.build(CFG[L3.k]);lbUp()}};$('#lbz').onclick=()=>{L3.on=[];L3.see=0;lbUp()};$('#lbs').onclick=()=>{L3.see=1;lbUp()};
/* ---------- 撥指針 ---------- */
const T={k:'k1',v:0,done:0};const tD=Dial($('#tnD'),CFG.k1,{drag:true,label:'可以轉動指針的秤',onChange:()=>{if(!T.done)setMsg('#tnm','')}});
const tf=v=>T.k=='k1'?v+' 公克':fU(v);
function tnew(){if(GR==5)T.k='t5';else if(T.k=='t5')T.k='k1';$('#tnk').hidden=GR==5;$$('#tnk button').forEach(b=>b.classList.toggle('on',b.dataset.k==T.k));const C=CFG[T.k];let v;do v=T.k=='t5'?rnd(1,49)*100:T.k=='k1'?rnd(3,97)*10:rnd(12,295)*10;while(v==T.v);T.v=v;T.done=0;tD.build(C);tD.ghost(null);tD.set(0,false);$('#tnv').textContent=tf(v);setMsg('#tnm',rdHint(C,0));$('#tnok').textContent='撥好了';$('#tna').hidden=false}
function tdone(ok){T.done=1;tD.set(T.v,!ok);tD.ghost(null);setMsg('#tnm',(ok?YES()+'<br>':'')+rdSay(T.v,CFG[T.k]),ok?'yes':'');$('#tnok').textContent='下一題 →';$('#tna').hidden=true}
$('#tnk').onclick=e=>{const b=e.target.closest('button');if(b){T.k=b.dataset.k;tnew()}};$('#tna').onclick=()=>tdone(false);
$('#tnok').onclick=()=>{if(T.done)return tnew();const g=tD.get();if(!g)return setMsg('#tnm','拖動紅色指針，或按下面的按鈕。','no');if(g==T.v)return tdone(true);setMsg('#tnm',`你撥的是 ${tf(g)}，${g>T.v?'太多了':'還不夠'}。`,'no')};
$$('[data-tn]').forEach(b=>b.onclick=()=>{if(T.done)return;const C=CFG[T.k],s=b.dataset.tn;tD.set(Math.max(0,Math.min(C.cap,Math.round(tD.get()/C.minor)*C.minor+(s[1]=='b'?C.major:C.minor)*(s[0]=='-'?-1:1))),false);setMsg('#tnm','')});
/* ---------- 1 公斤 ---------- */
const SG={n:0};const sgD=Dial($('#sgD'),CFG.k3,{pan:true,label:'放糖的 3 公斤秤'});
function sgUp(){const n=SG.n,g=n*100;sgD.items(Array.from({length:n},(_,i)=>({id:'s'+i,icon:'sugar'})));sgD.set(g);$('#sgr').textContent=`${n} 包，一共 ${g} 公克`;const f=n&&n%10==0;setMsg('#sgm',!n?'每一包糖重 100 公克。幾包合起來是 1 公斤？':f?`${g} 公克，就是 ${n/10} 公斤！`:n<10?`再 ${10-n} 包，就是 1000 公克。`:`${g} 公克是 ${fG(g)}。`,f?'yes':'');$('#sg1').disabled=n>=20;$('#sg10').disabled=n>10;$('#sg0').disabled=!n}
$('#sg1').onclick=()=>{SG.n++;sgUp()};$('#sg10').onclick=()=>{SG.n+=10;sgUp()};$('#sg0').onclick=()=>{SG.n--;sgUp()};$('#sgc').onclick=()=>{SG.n=0;sgUp()};
/* ---------- 猜重量 ---------- */
const E3={o:null,g:500,done:0};const eD=Dial($('#esD'),CFG.k3,{pan:true,label:'3 公斤秤'});
const setG=v=>{E3.g=Math.max(0,Math.min(3000,v));$('#esr').textContent='我猜 '+fG(E3.g);$('#esx').value=E3.g};
function enew(){let o;do o=pick(ITEMS);while(o==E3.o);E3.o=o;E3.done=0;eD.items([]);eD.set(0);eD.ghost(null);$('#esa').textContent=`${o.name}大約多重？先猜再秤`;$('#esi').innerHTML=ic(o.icon);setG(500);setMsg('#esm','1 公升的鮮奶，大約 1 公斤。比它重，還是比它輕？');$('#esok').textContent='放上秤';$('#esl').hidden=false}
$('#esok').onclick=()=>{if(E3.done)return enew();E3.done=1;const d=Math.abs(E3.g-E3.o.w);eD.items([E3.o]);eD.set(E3.o.w);eD.ghost(E3.g);setMsg('#esm',(d?`${E3.o.name}重 ${fG(E3.o.w)}，猜得太${E3.g>E3.o.w?'重':'輕'}了，差 ${fG(d)}。`:`${E3.o.name}重 ${fG(E3.o.w)}，完全猜中！`)+'<br>'+(d<=150?'很接近，好厲害！':'綠色虛線是你猜的位置。'),d<=150?'yes':'');$('#esok').textContent='換一樣 →';$('#esl').hidden=true};
$('#esx').oninput=e=>setG(+e.target.value);$$('[data-es]').forEach(b=>b.onclick=()=>setG(E3.g+ +b.dataset.es));
/* ---------- 湊 1 公噸 ---------- */
const FL=[['kid','學生',40,'位',50,1],['rice','米',25,'袋',60,1],['scooter','機車',100,'台',20,1],['milk','1 公斤的鮮奶',100,'瓶',15,100]],FI={i:0,n:0,see:0};
function fnew(i){FI.i=i;FI.n=Math.round(FL[i][4]/4);FI.see=0;$('#fir').max=FL[i][4];fiUp()}
function fiUp(){const[ic1,nm,w,u,mx,q]=FL[FI.i],n=FI.n,t=n*w,c=q>1||mx<=20?5:10,F=1000/w;$$('#fik button').forEach((b,j)=>b.classList.toggle('on',j==FI.i));$('#fir').value=n;$('#fia').textContent=`${nm}${q>1?'':`每${u}大約 ${w} 公斤`}，幾${u}合起來是 1 公噸？`;
  const R=Math.ceil(Math.max(mx,F)/c),M=mx*w;$('#fip').innerHTML=`<div class="g" style="--c:${c};grid-template-rows:repeat(${R},minmax(0,1fr))">${Array.from({length:n},(_,j)=>ic(ic1,j<F&&t>=1000?'class="f"':'')).join('')}</div><div class="ap"><div class="br${t>1000?' o':''}"><i style="width:${t/M*100}%"></i><b style="left:${1000/M*100}%"></b><small style="left:${1000/M*100}%">1 公噸</small></div></div>`;
  $('#fiq').textContent=`${n*q} ${u}，${t} 公斤`;setMsg('#fim',t==1000?`剛好 1 公噸！1 公噸是 1000 公斤。`:(q>1?'一個圖代表 100 瓶。':'')+(t<1000?`還差 ${1000-t} 公斤，才到 1 公噸。`:`${t} 公斤是 ${fT(t)}，超過了。`),t==1000?'yes':'')}
$('#fik').innerHTML=FL.map((f,i)=>`<button data-i="${i}">${f[1]}</button>`).join('');$('#fik').onclick=e=>{const b=e.target.closest('button');if(b)fnew(+b.dataset.i)};$('#fir').oninput=e=>{FI.n=+e.target.value;fiUp()};$$('[data-fi]').forEach(b=>b.onclick=()=>{FI.n=Math.max(0,Math.min(FL[FI.i][4],FI.n+ +b.dataset.fi));fiUp()});$('#fis').onclick=()=>{FI.n=1000/FL[FI.i][2];fiUp()};
/* ---------- 闖關 ---------- */
KIT.tabs={2:['play2','cmp','unit','quiz'],3:['lab','read','turn','kg','gus','est','conv','calc','quiz'],5:['ton','est','read','turn','conv','calc','apx','quiz']};
KIT.quiz={2:[['cmp.d','比輕重'],['cmp.t','三個一起比'],['unit.n','用積木秤'],['unit.c','重幾個積木']],3:[['read.k1.k3','看秤'],['conv.a.b','換算'],['est.w.n','大約多重'],['calc.+.-','加減應用']],5:[['read.t5','看磅秤'],['conv.a.b.c','換算'],['est.w.n','大約多重'],['calc.+.-','加減應用'],['apx.l.t','估一估']]};
KIT.makeQ=ty=>{const[u,...m]=ty.split('.'),U=KIT.units[u];let P;do P=U.make(pick(m));while(P.q&&new Set(P.q).size<Math.min(P.q.length,2));const lay=(el,w)=>{el.innerHTML=`<div class="qp"><p>${P.ask}</p><div></div></div>`;const W={k:w?3:0,done:w};if(w&&U.end)U.end(P,W);U.draw(P,W,el.querySelector('.qp>div'))};
  return{tx:P.id+P.ask,opts:P.q||P.cho,ans:P.qa||P.parts.find(x=>x.a!=null).a,keep:!!P.cho,ex:P.ok,show:el=>lay(el,false),pic:el=>lay(el,true)}};
'''
A=lambda *b:'<div class="acts">'+''.join(f'<button class="btn{" pri" if p else ""}" id="{i}">{t}</button>' for i,t,p in b)+'</div>'
M=lambda i:f'<div class="msg" id="{i}"><span></span></div>'
K13=lambda i:f'<div class="chips ct" id="{i}"><button data-k="k1">1 公斤秤</button><button data-k="k3">3 公斤秤</button></div>'
sec=syms+f'''
<section id="play2" class="stage"><div class="rc"><div class="bl" id="f2pic"></div></div><div class="rp"><div class="chips ct" id="f2s"><button data-s="L">放左邊</button><button data-s="R">放右邊</button></div><div class="tray" id="f2tray" style="grid-template-columns:repeat(4,minmax(0,1fr))"></div>{M('f2msg')}{A(('f2clr','清空',0),('f2go','看答案',1))}</div></section>
<section id="lab" class="stage"><div class="rc"><div id="lbD" style="width:100%;height:100%"></div></div><div class="rp">{K13('lbk')}<div class="tray" id="lbt"></div><div class="rd" id="lbr"></div>{M('lbm')}{A(('lbz','清空歸零',0),('lbs','看讀數',1))}</div></section>
<section id="turn" class="stage"><div class="rc"><div id="tnD" style="width:100%;height:100%"></div></div><div class="rp">{K13('tnk')}<div class="ask">把指針撥到</div><div class="rd" id="tnv"></div>{M('tnm')}<div class="acts"><button class="btn" data-tn="-b">−大格</button><button class="btn" data-tn="-s">−小格</button><button class="btn" data-tn="+s">＋小格</button><button class="btn" data-tn="+b">＋大格</button></div>{A(('tna','看答案',0),('tnok','撥好了',1))}</div></section>
<section id="kg" class="stage"><div class="rc"><div id="sgD" style="width:100%;height:100%"></div></div><div class="rp"><div class="ask">一包一包放，看指針怎麼轉</div><div class="rd" id="sgr"></div>{M('sgm')}{A(('sg0','拿走 1 包',0),('sg1','放 1 包',1),('sg10','放 10 包',0),('sgc','清空',0))}</div></section>
<section id="gus" class="stage"><div class="rc"><div id="esD" style="width:100%;height:100%"></div></div><div class="rp"><div class="ask" id="esa"></div><div id="esi" style="height:clamp(56px,14vh,130px);display:grid;justify-content:center"></div><div class="rd" id="esr"></div><div class="sl" id="esl"><button class="btn" data-es="-100">−100</button><button class="btn" data-es="-10">−10</button><input type="range" id="esx" min="0" max="3000" step="10" aria-label="猜的重量"><button class="btn" data-es="10">＋10</button><button class="btn" data-es="100">＋100</button></div>{M('esm')}{A(('esok','放上秤',1),)}</div></section>
<section id="ton" class="stage"><div class="rc"><div class="tk2" id="fip"></div></div><div class="rp"><div class="chips ct" id="fik"></div><div class="ask" id="fia"></div><div class="rd" id="fiq"></div><div class="sl" style="grid-template-columns:auto minmax(0,1fr) auto"><button class="btn" data-fi="-1" aria-label="少一個">−</button><input type="range" id="fir" min="0" max="50" aria-label="數量"><button class="btn" data-fi="1" aria-label="多一個">＋</button></div>{M('fim')}{A(('fis','看答案',1),)}</div></section>'''
C=lambda a,b,c:f'<div><b>{a}</b><p>{b}</p><small>對應：{c}</small></div>'
r35=re.findall(r'<tr class="r[35]"><td>(N-\d-\d+)</td><td>.*?</td><td>.*?</td><td>(.*?)</td>',old); assert len(r35)==2
cg=C('二年級 N-2-12','容量、重量、面積：以操作活動為主。此階段量的教學應包含初步認識、直接比較、間接比較（含個別單位）。','放放看、比輕重、用積木秤')+C('三年級 '+r35[0][0],r35[0][1],'放上秤、看秤、撥指針、1 公斤、猜重量、大約多重、換算、加減')+C('五年級 '+r35[1][0],r35[1][1],'湊 1 公噸、大約多重、看磅秤、撥指針、換算、加減、估一估')+'<div><b>學習表現</b><p>n-Ⅰ-8、n-Ⅱ-9、n-Ⅲ-11</p><small>物品重量是教學用的約略值。</small></div>'
icon='<svg class="ic" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="26" fill="var(--soft)"/><path d="M14 13h28l-4 5H18z" fill="var(--mute)"/><rect x="13" y="18" width="30" height="27" rx="7" fill="var(--body)"/><circle cx="28" cy="32" r="10" fill="#fffdf7"/><path d="M28 32l5-6" stroke="#d0563c" stroke-width="3" stroke-linecap="round"/></svg>'
if __name__=='__main__':
    build(D+'/weight/index.html','重量','國小二、三、五年級數學互動教學網頁「重量」。二年級用天平比輕重，三年級公斤與公克，五年級公噸：看秤、撥指針、猜重量、換算、加減、估算與分組闖關，適合投影與平板。',icon,'wt2-',[2,3,5],css,js,sec,cg)
