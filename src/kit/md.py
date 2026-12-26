import sys,re,subprocess; sys.path.insert(0,'/home/claude/kit')
from build import build
D='/home/claude/dora-teaching-toolbox'
old=subprocess.run(['git','-C',D,'show','739fbe2:multiply-divide/index.html'],capture_output=True).stdout.decode()
ml=re.search(r'/\* 乘法與除法：純計算邏輯.*?\n\}\)\(\);\n',old,re.S).group(0)
grab=lambda a,b:old[old.index(a):old.index(b,old.index(a))]
snaps=grab("const PU=['一','十'","function mulRender("); mr=grab("function mulRender(","const mul={lv"); dr=grab("function divRender(","const div={lv")
css='''
.tt{display:grid;gap:max(2px,.5cqmin);width:min(100cqw,100cqh);height:min(100cqw,100cqh);font-size:4.4cqmin;line-height:1}
.tt>*{display:grid;place-items:center;border-radius:1.4cqmin;border:0;padding:0;background:var(--card);font-size:inherit}.tt div{background:var(--soft);color:var(--mute)}.tt div.hx{background:color-mix(in srgb,var(--hh) 40%,var(--card));color:var(--ink)}.tt div.mx{background:color-mix(in srgb,var(--mh) 40%,var(--card));color:var(--ink)}
.tt .pat{background:color-mix(in srgb,var(--ye) 42%,var(--card))}.tt .diag{background:color-mix(in srgb,var(--ac) 38%,var(--card))}.tt .mir{box-shadow:inset 0 0 0 .7cqmin var(--hh)}.tt .sel{background:var(--mh);color:#fff}.tt .cov{color:transparent}
.vert{display:grid;justify-content:center;font-size:min(calc(96cqh / var(--r)),calc(92cqw / var(--c)));line-height:1}
.vert>span{width:1.25em;height:1.35em;display:grid;place-items:center}.vert .cy{font-size:.5em;height:1.4em;width:auto;color:var(--ng);align-self:end}
.vert .ul{border-bottom:max(3px,.06em) solid var(--ink)}.vert .tp{border-top:max(3px,.06em) solid var(--ink)}.vert .new{color:var(--mh);background:color-mix(in srgb,var(--ye) 35%,transparent);border-radius:.15em}.vert .dim{color:var(--mute)}.vert .q{color:var(--mh)}.vert .brk{font-size:1.1em;height:1.23em;transform:scaleX(.7)}.vert .dv{width:auto;padding-right:.15em;justify-items:end}
.sheet{width:100%;height:100%;container-type:size;background:var(--card);border-radius:36px;display:grid;place-items:center;padding:12px}
.pop{animation:pop .35s ease;transform-box:fill-box;transform-origin:center}@keyframes pop{from{transform:scale(.2);opacity:0}}
.turn{transition:transform .6s;transform-origin:center}
#table .big{font-size:clamp(2.6rem,11vh,6.4rem);line-height:1.2;text-align:center;font-variant-numeric:tabular-nums}
#table .msg{visibility:visible}
@media(max-width:560px){#table .big{font-size:2.5rem;white-space:nowrap}#tpat{gap:5px}#tpat button{padding:2px 9px;font-size:.9rem;min-height:44px}.sheet{border-radius:24px;padding:6px}}
'''
js=snaps+mr.replace("el.style.gridTemplateColumns=`repeat(${C},auto)`","el.style.setProperty('--r',two?7.6:4.9);el.style.setProperty('--c',Math.max(C*1.25,4));el.style.gridTemplateColumns=`repeat(${C},auto)`")+dr.replace("el.style.gridTemplateColumns=`auto auto","el.style.setProperty('--r',(D.rows.length+2)*1.36+.2);el.style.setProperty('--c',L*1.25+2.6);el.style.gridTemplateColumns=`auto auto")+r'''
/* 圖 */
const svg=(b,w=600,h=600)=>`<svg style="overflow:visible" viewBox="0 0 ${w} ${h}" aria-hidden="true">${b}</svg>`;
const dot=(x,y,r,c='--hh',k='')=>`<circle class="${k}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="var(${c})"/>`;
const tx=(x,y,t,s=30,c='--ink',k='')=>`<text class="${k}" x="${x}" y="${y}" font-size="${s}" text-anchor="middle" fill="var(${c})">${t}</text>`;
const inBox=(x,y,w,n,c,k='')=>{const C=Math.ceil(Math.sqrt(n)),R=Math.ceil(n/C),g=w/C,r=g*.36,o=(w-R*g)/2;return Array.from({length:n},(_,i)=>dot(x+(i%C+.5)*g,y+o+(Math.floor(i/C)+.5)*g,r,c,k)).join('')};
const grid=n=>{const C=n<=1?1:n<=4?2:n<=9?3:n<=16?4:n<=25?5:6;return[C,Math.ceil(n/C)]};
/* 盒子：n 盒，每盒 a 個；lab 顯示累加 */
function boxes(a,n,o={}){const[C,R]=grid(n),H=560,g=Math.min(580/C,H/R),ox=(600-C*g)/2,oy=(600-R*g)/2;let s='';
  for(let i=0;i<n;i++){const row=Math.floor(i/C),inrow=Math.min(C,n-row*C),x=ox+(C-inrow)*g/2+(i%C)*g+g*.06,y=oy+row*g+g*.06,w=g*.88,on=o.hi==null||i<o.hi,q=o.lab&&i<o.lab;
    s+=`<g opacity="${on?1:.35}"><rect x="${x}" y="${y}" width="${w}" height="${w}" rx="${w*(o.round?.5:.14)}" fill="var(--box)" stroke="var(--boxl)" stroke-width="3"/>${inBox(x+w*(o.round?.18:.09),y+w*(o.round?.18:.09),w*(o.round?.64:.82),o.cnt?o.cnt[i]:a,o.col||'--hh',o.fresh&&(o.fresh=='all'||i==n-1)?'pop':'')}</g>`+(q?`<circle cx="${x+w*.97}" cy="${y+w*.03}" r="${Math.max(20,w*.14)}" fill="var(--mh)"/><text x="${x+w*.97}" y="${y+w*.03}" dy=".36em" font-size="${Math.max(22,w*.16)}" text-anchor="middle" fill="var(--card)">${a*(i+1)}</text>`:'')}
  return svg(s)}
function rows(a,n,o={}){const g=Math.min(520/Math.max(a,o.sq?n:a),560/n),ox=(600-a*g)/2-(o.lab?30:0),oy=(600-n*g)/2;let s='';
  for(let r=0;r<n;r++){for(let c=0;c<a;c++)s+=dot(ox+(c+.5)*g,oy+(r+.5)*g,g*.38,o.hi!=null&&r>=o.hi?'--line':'--ac');if(o.lab>r)s+=`<text x="${ox+a*g+36}" y="${oy+(r+.5)*g}" dy=".36em" font-size="${Math.min(40,g*.7)}" text-anchor="middle" fill="var(--mh)">${a*(r+1)}</text>`}
  return svg(`<g class="turn">${s}</g>`)}
const seqA=(a,n)=>Array.from({length:n},(_,i)=>a*(i+1)).join('、');
const U=KIT.units={
/* 幾個幾 */
mean:{nm:'幾個幾',modes:()=>[['box','一盒一盒'],['row','一排一排']],own:m=>[[m=='row'?'每排幾個':'每盒幾個',1,9,4],[m=='row'?'有幾排':'有幾盒',1,9,3]],
  make(m,o){const a=o?o[0]:rnd(2,9),b=o?o[1]:rnd(2,m=='row'?9:6),u=m=='row'?'排':'盒';return{id:a+'x'+b,a,b,u,m,ask:'看圖寫乘法，一共有幾個？',parts:[{a,l:`每${u}幾個`,c:'h'},' × ',{a:b,l:`有幾${u}`},' = ',{a:a*b,l:'一共'}],
    ok:`${b} 個 ${a}，${Array(b).fill(a).join(' + ')} = ${a*b}<br>${a} 的 ${b} 倍是 ${a*b}`,
    wrong(v){if(v[0]==b&&v[1]==a&&a!=b)return`順序反了。每${u}有 ${a} 個寫前面，有 ${b} ${u}寫後面。`;if(v[0]!=a)return`先${CNT}一${CNT}，一${u}有幾個？`;if(v[1]!=b)return`再${CNT}一${CNT}，有幾${u}？`;return`${a} 個一${CNT}：${seqA(a,Math.min(b,3))}⋯⋯`},
    more:m=='row'&&a!=b?['轉一轉',(P,W)=>{W.alt=!W.alt;const t=$('#pic .turn');if(t)t.style.transform='rotate(90deg)';setTimeout(()=>{if(W.P==P)draw()},RM?0:600);msg(W.alt?`轉過來變成 ${a} 排，每排 ${b} 個。<br>${b} × ${a} = ${a*b}，一樣多！`:P.ok,'yes')}]:null}},
  step(P,W){W.k++;const n=W.k-2;if(W.k==1)return`先看一${P.u}：有 <b class="h">${P.a}</b> 個。`;if(W.k==2)return`再${CNT}有幾${P.u}：有 <b class="m">${P.b}</b> ${P.u}，就是 ${P.b} 個 ${P.a}。`;const k=Math.min(n,P.b);return`${P.a} 個一${CNT}：${seqA(P.a,k)}`+(k<P.b?'，再按一次提示。':'。')},
  draw(P,W,el){const n=W.done?P.b:W.k>2?Math.min(W.k-2,P.b):0,o={hi:W.done||W.k!=1?null:1,lab:n,sq:1};el.innerHTML=P.m=='row'?W.alt?rows(P.b,P.a,o.lab?{lab:P.a,sq:1}:{}):rows(P.a,P.b,o):boxes(P.a,P.b,o)}},
/* 練九九 */
drill:{nm:'練九九',modes:()=>[['lo','2～5 的段'],['hi','6～9 的段'],['all','全部']],
  make(m){const a=m=='lo'?rnd(2,5):m=='hi'?rnd(6,9):rnd(2,9),b=rnd(2,9);return{id:a+'x'+b,a,b,ask:`${a} 的 ${b} 倍是多少？`,parts:[`${a} × ${b} = `,{a:a*b}],ok:`${ML.koujue(a,b)}<br>${b} 個 ${a} 是 ${a*b}`,
    wrong(v){const p=v[0];if(p==a*(b-1)||p==a*(b+1))return`${p} 是 ${a} × ${p/a}，差一個 ${a}。`;if(p==a+b)return`這是加法。${a} × ${b} 是 ${b} 個 ${a}。`;return`想一想：${a} × ${b-1} = ${a*(b-1)}，再加 ${a} 是多少？`}}},
  step(P,W){W.k++;return W.k==1?`${a_(P)} × ${P.b-1} = ${P.a*(P.b-1)}，再加 ${P.a}。`:`${P.a} 個一${CNT}：${seqA(P.a,P.b-1)}，下一個是？`},
  draw(P,W,el){el.innerHTML=table({n:9,sel:[P.a,P.b],show:(a,b)=>a==P.a&&(b<P.b&&(W.k>1||(W.k==1&&b==P.b-1))||b==P.b&&W.done),q:!W.done})}},
/* 分糖果 */
share:{nm:'分糖果',hint:'分一次',modes:()=>[['bao','每袋裝幾顆'],['deng','平分給幾人']],own:m=>GR==2?[[m=='bao'?'每袋裝幾顆':'平分給幾人',2,9,4],[m=='bao'?'裝成幾袋':'每人幾顆',2,9,3]]:[['糖果有幾顆',5,60,23],[m=='bao'?'每袋裝幾顆':'平分給幾人',2,9,4]],
  ownBad:(n,k)=>GR==2?'':n<k?'糖果要多一點喔！':'',
  make(m,o){let n,k,q,r;if(GR==2){k=o?o[0]:rnd(2,6);q=o?o[1]:rnd(2,8);n=k*q}else if(o){[n,k]=o}else{k=rnd(3,8);n=k*rnd(2,Math.min(8,Math.floor(44/k)))+rnd(0,k-1)}q=Math.floor(n/k);r=n%k;
    const bao=m=='bao',g2=GR==2;return{id:n+'/'+k,n,k,q,r,bao,ask:`${n} 顆糖，`+(bao?`每袋裝 ${k} 顆，可以裝成幾袋？`:`平分給 ${k} 人，每人幾顆？`)+(g2?'':'剩幾顆？'),
    parts:g2?[bao?'裝成 ':'每人 ',{a:q},bao?' 袋':' 顆']:[`${n} ÷ ${k} = `,{a:q,l:'商',c:'h'},' ⋯ ',{a:r,l:'餘數'}],
    ok:g2?(bao?`${k} 顆一${CNT}：${seqA(k,q)}，裝成 ${q} 袋。`:`一人一顆，分了 ${q} 輪，每人 ${q} 顆。`):(r?`剩 ${r} 顆，比 ${k} 少，${bao?'不夠再裝一袋':'不夠再分一輪'}。`:'剛好分完，餘數是 0。')+`<br>驗算：${k} × ${q}${r?' + '+r:''} = ${n}`,
    wrong(v){if(!g2&&v[1]>=k)return`剩 ${v[1]} 顆，還可以再分喔！餘數要比 ${k} 小。`;if(!g2&&v[0]==q)return bao?`${q} 袋對了！用掉 ${k*q} 顆，剩幾顆？`:`每人 ${q} 顆對了！用掉 ${k*q} 顆，剩幾顆？`;return`按「分一次」，看看每次用掉 ${k} 顆。`}}},
  step(P,W){if(W.k<P.q)W.k++;const d=W.k*P.k,l=P.n-d;return(P.bao?`裝了 ${W.k} 袋，用掉 ${d} 顆，`:`分了 ${W.k} 輪，每人 ${W.k} 顆，`)+(W.k<P.q?`還有 ${l} 顆。`:l?`剩 ${l} 顆，不夠再分了。`:'分完了！')},
  end(P,W){W.k=P.q},
  draw(P,W,el){const l=P.n-W.k*P.k,cs=['--hh','--ye','--ac','--mh'];let s=`<rect x="6" y="6" width="588" height="${H1(P.n)}" rx="22" fill="color-mix(in srgb,var(--ye) 22%,var(--card))" stroke="var(--ye)" stroke-width="3" stroke-dasharray="9 8"/>`;
    for(let i=0;i<l;i++)s+=dot(36+(i%15)*37.7,38+Math.floor(i/15)*38,15,'--hh');
    const n=P.bao?W.k:P.k,slots=P.bao?P.q:P.k,top=H1(P.n)+18,h=600-top,C=bestC(slots,588,h),R=Math.ceil(slots/C),g=Math.min(588/C,h/R),ox=(600-C*g)/2;
    for(let i=0;i<n;i++){const x=ox+(i%C)*g+g*.05,y=top+Math.floor(i/C)*g+g*.05,w=g*.9,c=P.bao?P.k:W.k;s+=`<rect x="${x}" y="${y}" width="${w}" height="${w}" rx="${P.bao?w*.16:w*.5}" fill="var(--box)" stroke="var(--boxl)" stroke-width="3"/>`;
      if(c){const m=P.bao?P.k:Math.max(4,P.q),pd=P.bao?.1:.19,iw=w*(1-2*pd),cc=Math.ceil(Math.sqrt(m)),gg=iw/cc;for(let j=0;j<c;j++)s+=dot(x+w*pd+(j%cc+.5)*gg,y+w*pd+(iw-Math.ceil(m/cc)*gg)/2+(Math.floor(j/cc)+.5)*gg,gg*.38,'--hh',(P.bao?i==n-1:j==c-1)&&!W.done?'pop':'')}}
    el.innerHTML=svg(s)}},
/* 乘法直式 */
mulv:{nm:'乘法直式',hint:'走一步',prev:1,own:()=>[['被乘數',10,999,247],GR==4?['乘數',10,99,36]:['乘數',2,9,6]],
  make(m,o){const a=o?o[0]:GR==3?(Math.random()<.5?rnd(11,99):rnd(101,999)):rnd(12,Math.random()<.5?99:999);let b=o?o[1]:GR==3?rnd(2,9):rnd(11,99);if(!o&&b%10==0)b++;const M=mulSnaps(a,b),p=a*b;
    const nc=b<10?String(a).split('').reduce((s,d)=>s*10+d*b%10,0):0,sh=b>9?a*(b%10)+a*Math.floor(b/10):0;
    return{id:a+'x'+b,M,a,b,ask:'用直式算算看',parts:[`${a} × ${b} = `,{a:p}],ok:b>9?`${a} × ${b%10} = ${a*(b%10)}，${a} × ${b-b%10} = ${a*(b-b%10)}<br>加起來是 ${p}`:`${a} × ${b} = ${p}`,
      wrong:v=>v[0]==nc?'是不是忘了加進位的數？':v[0]==sh?`乘十位的 ${Math.floor(b/10)}，是乘 ${b-b%10}，要從十位開始寫。`:v[0]%10!=p%10?`先看個位：${a%10} × ${b%10} = ${(a%10)*(b%10)}，個位要寫幾？`:'個位對了！按「走一步」，看看後面哪一步不一樣。'}},
  say:(P,W)=>P.M.snaps[W.k].msg,step(P,W){if(W.k<P.M.snaps.length-1)W.k++;return P.M.snaps[W.k].msg},end(P,W){W.k=P.M.snaps.length-1},
  draw(P,W,el){el.innerHTML='<div class="sheet"><div class="vert"></div></div>';mulRender(P.M,W.k,el.querySelector('.vert'))}},
/* 除法直式 */
divv:{nm:'除法直式',hint:'走一步',prev:1,own:()=>GR==4?[['被除數',100,999,738],['除數',10,99,24]]:[['被除數',10,999,247],['除數',2,9,6]],ownBad:(n,d)=>n<d?'被除數要比除數大喔！':'',
  make(m,o){let d=o?o[1]:GR==3?rnd(2,9):rnd(11,99),n=o?o[0]:GR==3?(Math.random()<.4?rnd(Math.max(d+1,12),99):rnd(100,999)):rnd(Math.max(100,d),999);const D=ML.longDiv(n,d),q=D.q,r=D.r;
    return{id:n+'/'+d,D,ask:'用直式算算看',parts:[`${n} ÷ ${d} = `,{a:q,l:'商',c:'h'},' ⋯ ',{a:r,l:'餘數'}],ok:`驗算：${d} × ${q}${r?' + '+r:''} = ${n}`+(r?`<br>餘數 ${r} 比除數 ${d} 小。`:'<br>剛好整除，餘數是 0。'),
      wrong:v=>v[1]>=d?`餘數 ${v[1]} 沒有比 ${d} 小，還可以再分喔！`:String(q).includes('0')&&String(v[0])==String(q).replace(/0/g,'')?'商的 0 漏寫了。不夠分的時候，要寫 0。':v[0]==q?`商對了！${d} × ${q} = ${d*q}，剩下多少？`:`驗算看看：${d} × ${v[0]}${v[1]?' + '+v[1]:''} = ${d*v[0]+v[1]}，不是 ${n}。`}},
  say:(P,W)=>P.D.snaps[W.k].msg,step(P,W){if(W.k<P.D.snaps.length-1)W.k++;return P.D.snaps[W.k].msg},end(P,W){W.k=P.D.snaps.length-1},
  draw(P,W,el){el.innerHTML='<div class="sheet"><div class="vert"></div></div>';divRender(P.D,W.k,el.querySelector('.vert'));if(!W.k)el.querySelectorAll('.q').forEach(x=>x.textContent='')}},
/* 乘除互換 */
fam:{nm:'乘除互換',modes:()=>[['inv','找 □'],['chk','驗算']],
  make(m){const a=rnd(2,9),b=rnd(2,9),c=a*b;if(m=='chk'){const d=rnd(2,9),q=rnd(2,9),r=rnd(1,d-1),n=d*q+r;return{id:n+'/'+d,m,n,d,q,r,ask:`${n} ÷ ${d} = ${q} ⋯ ${r}，用乘法驗算`,parts:[{a:d,l:'除數',c:'h'},' × ',{a:q,l:'商'},' + ',{a:r,l:'餘數',c:'h'},' = ',{a:n,l:'被除數'}],chk:v=>(v[0]==d&&v[1]==q||v[0]==q&&v[1]==d)&&v[2]==r&&v[3]==n,ok:`${d} × ${q} + ${r} = ${n}，和被除數一樣，算對了！`,wrong:v=>v[2]!=r?`餘數是 ${r}，要加回去。`:v[3]!=n?`${d} × ${q} = ${d*q}，再加 ${r}。`:'除數 × 商 + 餘數 = 被除數。'}}
    const f=Math.random()<.5;return{id:a+'x'+b+f,m,a,b,c,f,ask:'□ 是多少？',parts:f?[{a},` × ${b} = ${c}`]:[`${a} × `,{a:b},` = ${c}`],ok:`${c} ÷ ${f?b:a} = ${f?a:b}<br>驗算：${a} × ${b} = ${c}`,wrong:v=>`${f?v[0]:a} × ${f?b:v[0]} = ${v[0]*(f?b:a)}，不是 ${c}。想想 ${c} ÷ ${f?b:a}。`}},
  step(P,W){W.k++;if(P.m=='chk')return W.k==1?'被除數 ÷ 除數 = 商 ⋯ 餘數<br>除數 × 商 + 餘數 = 被除數':`先算 ${P.d} × ${P.q} = ${P.d*P.q}，再加餘數 ${P.r}。`;const k=P.f?P.b:P.a;return W.k==1?`${P.c} 裡面有幾個 ${k}？`:`乘法反過來就是除法：${P.c} ÷ ${k} = ？`},
  draw(P,W,el){const c=(x,y,t,co)=>`<circle cx="${x}" cy="${y}" r="74" fill="var(${co})"/><text x="${x}" y="${y}" dy=".36em" font-size="68" text-anchor="middle" fill="#fffcf6">${t}</text>`;
    if(P.m=='chk'){const g=Math.min(560/P.q,470/(P.d+1.6)),ox=300-P.q*g/2;let s='';for(let x=0;x<P.q;x++)for(let y=0;y<P.d;y++)s+=dot(ox+(x+.5)*g,30+(y+.5)*g,g*.36,'--ac');for(let i=0;i<P.r;i++)s+=dot(ox+(i+.5)*g,30+(P.d+.9)*g,g*.36,'--hh');el.innerHTML=svg(s+tx(300,570,W.done||W.k?`${P.d} 的 ${P.q} 倍，再加 ${P.r}`:`一共有幾個？`,34,'--ink','z'));return}
    const u=W.done,L=[`${P.a} × ${P.b} = ${P.c}`,`${P.b} × ${P.a} = ${P.c}`,`${P.c} ÷ ${P.a} = ${P.b}`,`${P.c} ÷ ${P.b} = ${P.a}`];
    el.innerHTML=svg(`<path d="M300 100L120 350H480Z" fill="var(--card)" stroke="var(--line)" stroke-width="10" stroke-linejoin="round"/>${tx(300,262,'×  ÷',44,'--mute')}`+c(300,100,P.c,'--mh')+c(120,350,P.f&&!u?'？':P.a,'--hh')+c(480,350,!P.f&&!u?'？':P.b,'--ac')+(u?L.map((t,i)=>tx(i%2?440:160,498+Math.floor(i/2)*66,t,44,i>1?'--mh':'--ink','pop')).join(''):''))}},
/* 應用題 */
story:{nm:()=>GR==2?'兩步驟':'應用題',hint:'看一步',
  make(){const t='two'+GR;let P;do P=ML.gen(GR);while(P.type!=t);const S=ML.solution(P);return{id:P.text,T:P,S,ask:'先算什麼？再算什麼？',parts:['答：',{a:P.ans},' '+P.th[1]],ok:S.join('<br>'),wrong:v=>v[0]==+S[0].split('= ')[1]?'這是第一步的答案，還有第二步喔！':'先想第一步要算什麼，也可以按「看一步」。'}},
  step(P,W){if(W.k<P.S.length)W.k++;return W.k<P.S.length?'接下來呢？再想一想。':'兩步都算完了，答案是多少？'},end(P,W){W.k=P.S.length},
  draw(P,W,el){el.innerHTML=`<div class="paper">${fixT(P.T.text)}${W.k?`<ol>${P.S.slice(0,W.k).map((t,i)=>`<li>第 ${i+1} 步　${t}</li>`).join('')}</ol>`:''}</div>`}},
/* 九九表 */
table:{nm:'九九乘法表',show(){tdraw()}},
quiz:{}};
const a_=P=>P.a,H1=n=>24+Math.ceil(n/15)*38,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const bestC=(n,w,h)=>{let b=1,s=0;for(let c=1;c<=n;c++){const g=Math.min(w/c,h/Math.ceil(n/c));if(g>s+.01){s=g;b=c}}return b};
const fixT=t=>t.replace('…','⋯').replace('個一數','個一'+CNT).replace('數了',CNT+'了');
function table(o){const n=o.n;let h=`<div>×</div>`;for(let b=1;b<=n;b++)h+=`<div class="${b==o.sel[1]?'mx':''}">${b}</div>`;
  for(let a=1;a<=n;a++){h+=`<div class="${a==o.sel[0]?'hx':''}">${a}</div>`;for(let b=1;b<=n;b++){const s=a==o.sel[0]&&b==o.sel[1];let c=s?'sel':o.cls?o.cls(a,b):'';const v=o.show(a,b)?a*b:s&&o.q?'？':'';h+=o.btn?`<button class="${c}" data-a="${a}" data-b="${b}" aria-label="${a} 乘以 ${b}">${v}</button>`:`<span class="${c}">${v}</span>`}}
  return`<div class="tt" style="grid-template:repeat(${n+1},minmax(0,1fr))/repeat(${n+1},minmax(0,1fr))">${h}</div>`}
const T={n:9,sel:[4,3],pat:'',cov:false,open:{}};
const PT={2:'2 的段，每次多 2，都是雙數。',5:'5 的段，個位是 5、0 輪流出現。',9:'9 的段，十位多 1，個位少 1。<br>十位和個位加起來都是 9。',sym:'沿著斜線對摺，兩邊一樣。<br>兩個數交換相乘，答案不變。'};
function tdraw(){const[a,b]=T.sel,vis=!T.cov||T.open[a+'-'+b];$('#tpic').innerHTML=table({n:T.n,sel:T.sel,btn:1,q:1,show:(x,y)=>!T.cov||T.open[x+'-'+y],cls:(x,y)=>(T.pat==x?'pat':T.pat=='sym'&&x==y?'diag':'')+(x==b&&y==a&&a!=b?' mir':'')});
  $('#teq').textContent=`${a} × ${b} = ${vis?a*b:'？'}`;$('#tsay').innerHTML=vis?(a<10&&b<10?ML.koujue(a,b)+'　':'')+`${b} 個 ${a}`:'想一想，再點一次看答案。';
  setMsg('#tmsg',T.pat?PT[T.pat]:a!=b?`框起來的 ${b} × ${a}，答案也一樣。`:'點表格裡的數字看看。');$$('#tpat button').forEach(x=>x.classList.toggle('on',x.dataset.p==T.pat));$('#tcov').textContent=T.cov?'全部打開':'遮住答案';$('#tten').textContent=T.n==9?'加上 10':'只看到 9'}
$('#tpic').onclick=e=>{const b=e.target.closest('button');if(!b)return;const k=[+b.dataset.a,+b.dataset.b],same=k[0]==T.sel[0]&&k[1]==T.sel[1];if(T.cov&&same)T.open[k.join('-')]=1;T.sel=k;tdraw()};
$('#tpat').onclick=e=>{const b=e.target.closest('button');if(!b)return;T.pat=T.pat==b.dataset.p?'':b.dataset.p;if(+T.pat)T.sel=[+T.pat,3];tdraw()};
$('#tcov').onclick=()=>{T.cov=!T.cov;T.open={};tdraw()};$('#tten').onclick=()=>{T.n=T.n==9?10:9;if(Math.max(...T.sel)>T.n)T.sel=[4,3];tdraw()};
KIT.tabs={2:['mean','table','drill','share','story','quiz'],3:['share','mulv','divv','fam','story','quiz'],4:['mulv','divv','story','quiz']};
KIT.quiz={2:[['mul99','九九乘法'],['groups','幾個幾'],['ps','分東西'],['two2','兩步驟']],3:[['mulV1','乘法直式'],['divV1','除法直式'],['divWord','分東西'],['inverse','乘除互換'],['two3','兩步驟']],4:[['mulV2','乘法直式'],['divV2','除法直式'],['two4','兩步驟']]};
KIT.makeQ=(ty,g)=>{let P;const ok=t=>ty=='ps'?t=='pack'||t=='share':t==ty;do P=ML.gen(g);while(!ok(P.type));
  const u=P.th[1],bag=P.th[2],q={tx:fixT(P.text)},pick3=(c,f)=>{const A=f(P.ans),s=new Set();for(const x of c){const t=f(x);if(t!=A&&s.size<3)s.add(t)}if(s.size<3&&!P.two)for(let x=P.ans+3;s.size<3;x++)s.add(f(x));return[A,[A,...s]]};let cand,f=x=>String(x);
  if(P.two){const[a,r]=P.ans,d=P.d;f=([x,y])=>P.type=='divWord'?(P.kind=='bao'?`${x} ${bag}，剩 ${y} ${u}`:`${x} ${u}，剩 ${y} ${u}`):`${x} ⋯ ${y}`;const z=+String(a).replace(/0/g,'');cand=shuffle([[a+1,r],[a,(r+1)%d],[Math.max(1,a-1),r],[a,(r+d-1)%d],[a+1,(r+1)%d]]);if(z&&z!=a)cand.unshift([z,r]);q.tx=P.type=='divWord'?q.tx:`${P.n} ÷ ${P.d} = ？ ⋯ ？`}
  else{const p=P.ans;cand=ty=='inverse'?shuffle([p+1,p-1,p+2,p-2,p+3].filter(x=>x>0)):/V/.test(ty)?shuffle([p+10,p-10,p+P.b,p+100,p-P.b,p+20]):['mul99','groups'].includes(P.type)?shuffle([P.a*(P.b+1),P.a*(P.b-1),(P.a+1)*P.b,(P.a-1)*P.b,P.a+P.b]):/^two/.test(P.type)?shuffle([+ML.solution(P)[0].split('= ')[1],p+1,p+2,p-1,p+10].filter(x=>x>0)):shuffle([p+1,p-1,p+2,p+3].filter(x=>x>0));if(['groups','pack','share'].includes(P.type)||/^two/.test(P.type))f=x=>`${x} ${P.type=='pack'?bag:u}`}
  [q.ans,q.opts]=pick3(cand,f);const S=ML.solution(P).map(fixT);q.ex=(S.length>2?S.slice(-2):S).join('<br>');
  q.pic=P.type=='mul99'||P.type=='groups'?el=>el.innerHTML=P.type=='groups'?boxes(P.a,P.b,{lab:P.b}):rows(P.a,P.b,{lab:P.b,sq:1}):P.type=='pack'?el=>el.innerHTML=boxes(P.a,P.k,{lab:P.k}):P.type=='share'?el=>el.innerHTML=boxes(P.a,P.k,{round:1}):/^mulV/.test(P.type)?el=>{const M=mulSnaps(P.a,P.b);el.innerHTML='<div class="sheet"><div class="vert"></div></div>';mulRender(M,M.snaps.length-1,el.querySelector('.vert'))}:P.two?el=>{const D=ML.longDiv(P.n,P.d);el.innerHTML='<div class="sheet"><div class="vert"></div></div>';divRender(D,D.snaps.length-1,el.querySelector('.vert'))}:null;return q};
'''
js="const esc=s=>String(s);\n"+js
sec='''<section id="table" class="stage">
  <div class="rc" id="tpic"></div>
  <div class="rp">
    <div class="big" id="teq"></div>
    <div class="ask" id="tsay"></div>
    <div class="chips" id="tpat" style="justify-content:center"><button data-p="2">2 的段</button><button data-p="5">5 的段</button><button data-p="9">9 的段</button><button data-p="sym">交換看看</button></div>
    <div class="msg" id="tmsg"><span></span></div>
    <div class="acts"><button class="btn pri" id="tcov">遮住答案</button><button class="btn" id="tten">加上 10</button></div>
  </div>
</section>'''
C=lambda a,b,c:f'<div><b>{a}</b><p>{b}</p><small>對應：{c}</small></div>'
cg=''.join([C('二年級 N-2-6','乘法：乘法的意義與應用。','幾個幾、闖關'),C('二年級 N-2-7','十十乘法：乘除直式計算的基礎，以熟練為目標。','九九乘法表（可加上 10）、練九九'),C('二年級 N-2-8','解題：兩步驟應用問題（加、減、乘）。','兩步驟'),C('二年級 N-2-9','解題：分裝與平分。','分糖果（不寫除法算式）'),C('二年級 R-2-3','兩數相乘的順序不影響其積：乘法交換律。','一排一排「轉一轉」、乘法表「交換看看」'),
C('三年級 N-3-3','乘以一位數：乘法直式計算。','乘法直式'),C('三年級 N-3-4','除法：除法的意義與應用。','分糖果、除法直式'),C('三年級 N-3-6','解題：乘除應用問題。','闖關「分東西」'),C('三年級 N-3-7','解題：兩步驟應用問題（加減與除、連乘）。','應用題'),C('三年級 R-3-1','乘法與除法的關係：乘除互逆。應用於驗算與解題。','乘除互換'),
C('四年級 N-4-2','較大位數之乘除計算：處理乘數與除數為多位數之乘除直式計算。','乘法直式、除法直式'),C('四年級 N-4-3','解題：兩步驟應用問題（乘除，連除）。','應用題'),'<div><b>學習表現</b><p>n-Ⅰ-4、r-Ⅰ-2、n-Ⅱ-2、n-Ⅱ-3</p></div>'])
icon='<svg class="ic" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="26" fill="var(--soft)"/><rect x="11" y="13" width="34" height="30" rx="6" fill="var(--box)" stroke="var(--boxl)" stroke-width="2"/>'+''.join(f'<circle cx="{18+x*10}" cy="{22+y*12}" r="4" fill="var(--hh)"/>' for y in (0,1) for x in (0,1,2))+'</svg>'
build(D+'/multiply-divide/index.html','乘法與除法','國小二、三、四年級數學互動教學網頁「乘法與除法」。依年級切換：幾個幾、九九乘法表、練九九、分糖果、乘法直式、除法直式、乘除互換、兩步驟應用題與分組闖關，適合投影與平板。',icon,'md2-',[2,3,4],css,js,sec,cg,ml)
