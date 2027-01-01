import re,json,sys; sys.path.insert(0,'/home/claude/kit')
import base64
from fontTools import subset
from fontTools.ttLib import TTFont
K='/home/claude/kit/'; L=open('/home/claude/dora-teaching-toolbox/catalog.html').read()
icons=L[L.index('const icons={'):L.index('const groups=[')]
items=L[L.index('const items='):] if 'const items=' in L else ''
IT=[dict(re.findall(r"(?<!\w)(\w):'([^']*)'",m)) for m in re.findall(r"\{g:'.*?\}(?=,?\n)",L)]
U=json.load(open('/home/claude/units.json'))
U['circle']={'3':['圓心、半徑、直徑','摺紙找圓心','圓規畫圓'],'6':['圓周率','圓周長','圓面積','扇形']}
U['symmetry']={'5':['找對稱軸','畫出另一半','正方體展開圖','長方體展開圖']}
U['fractions']={g:['有故事的分數遊戲'] for g in '3456'}
U['speed']={'6':['誰比較快','換單位','相遇追上','有多快','公式','比例表','平均','生活題']}
U['ratio']={'6':['比值','相等的比','最簡整數比','認識比','占全部','分一分','比濃淡','生活題']}
# 新版單元：主題和題型直接從單元的原始檔抓
def topics(src,js):
    tabs=re.findall(r"'(\w+)'",re.search(r'KIT\.tabs=\{6:\[(.*?)\]',js)[1]);o={}
    for t in tabs:
        m=re.search(r'(?:^|[,{\n])'+t+r":U\('([^']+)',\[(.*?)\]\],",js,re.M);o[t]=[m[1],dict(re.findall(r"\['(\w)','([^']+)'",m[2]+']'))]
    return o
import sp2,rt2
new={'speed':{'t':'速率','T':topics('sp2',sp2.js)},'ratio':{'t':'比與比值','T':topics('rt2',rt2.js)}}
for k,v in new.items():
    assert sorted(x[0] for x in v['T'].values())==sorted(U[k]['6']),k
ORD='place-value multiply-divide factors fraction-bars fractions decimals ratio scale clock weight speed angles plane-shapes circle area symmetry volume statistics'.split()
G={'num':'數','qty':'量','shape':'形','data':'資料'}
NM={'speed':'速率','ratio':'比與比值','weight':'重量'}
units=[]
for d in ORD:
    x=next(i for i in IT if i['u']=='./'+d+'/')
    units.append({'id':d,'t':NM.get(d,x['t']),'i':x['i'],'c':x['c'],'g':G[x['g']],'gr':{g:[t for t in v if t not in('闖關','自訂資料')] for g,v in U[d].items()}})
units.insert(next(i for i,u in enumerate(units) if u['id']=='speed')+1,{'id':'speed-basics','t':'速率小教室','i':'turtle','c':'#6FB7D6','g':'量','gr':{'6':['跑道動畫','解題步驟','教師備課與形成性評量']}})
tools=[{'t':x['t'],'d':x['d'],'i':x['i'],'c':x['c'],'u':x['u']} for x in IT if x['g'] in('class','art')]
sh=re.search(r'<svg class="shelf".*?</svg>',L,re.S)[0]
kit=open(K+'kit.css').read()+open(K+'kit2.css').read()+open(K+'skinb.css').read()
css='''
.view[hidden]{display:none}.gt{flex:1;font-size:1.7rem;line-height:1.2;margin:0;color:#fff;font-weight:700}.bar1 .nt{color:#dfeaf1}.gr button{color:var(--ink)}
/* 校園 */
#home{position:fixed;inset:0;overflow:hidden;--k1:#a9d3df;--k2:#e3f0ea;--k3:#b9d2a4;--k4:#94b987;background:var(--k4);font-family:Huninn,"Noto Sans TC",sans-serif}[data-theme=dark] #home{--k1:#1d2b46;--k2:#4a5f7d;--k3:#4d6a57;--k4:#3a5546}
.bgs{position:absolute;inset:0;width:100%;height:100%}.sch{position:absolute;left:50%;bottom:20px;transform:translateX(-50%);height:min(100dvh - 34px,64vw);aspect-ratio:656/732;overflow:visible}
.wn{cursor:pointer;outline:none;transition:.15s}.wn text{font-family:Huninn,sans-serif;pointer-events:none}.wn:hover .gl,.wn:focus-visible .gl{stroke:#fff;stroke-width:8;filter:brightness(1.08)}.wn:active .gl{filter:brightness(.92)}
.hd{position:absolute;left:clamp(16px,3.4vw,44px);top:clamp(14px,3.6vh,30px)}.hd h1{margin:0;font-weight:400;font-size:clamp(1.7rem,min(6.4vh,3.7vw),3.2rem);line-height:1.18;color:#33394a}[data-theme=dark] .hd h1{color:#fff}
.hr,.hd,.tip,.who button{z-index:2}.hr{position:absolute;right:calc(clamp(16px,3.4vw,44px) + 86px);top:clamp(12px,3.4vh,28px);display:flex;gap:10px}.hb{border:0;background:#fff;color:#33394a;border-radius:14px;min-height:48px;padding:0 18px;font:1.05rem Huninn,sans-serif}
.athome .top{position:fixed;inset:clamp(12px,3.4vh,28px) clamp(16px,3.4vw,44px) auto auto;z-index:20}.athome .top.top{padding:0;height:auto;display:block}.athome .top .set.set{margin:0}.athome .top .wrap{padding:0}.athome .bar1{padding:0}.athome .set summary{background:#33394a;border:0;color:#fff;border-radius:14px;min-height:48px;font-family:Huninn,sans-serif}.athome footer{position:fixed;bottom:0;left:0;right:0;z-index:3;padding:3px 8px;pointer-events:none;color:#33402f;background:#ffffff70}.athome footer span{font-size:.72rem!important;line-height:1.5!important}[data-theme=dark] .athome footer{color:#fff;background:#0006}
.who button{position:absolute;bottom:clamp(34px,7vh,60px);width:min(23.5vw,300px);border:0;background:none;padding:0;color:#4a3626}.who [data-m=class]{left:clamp(10px,4vw,60px);transform:rotate(-2deg)}.who [data-m=self]{right:clamp(10px,4vw,60px);transform:rotate(2deg)}.who button::before{content:"";position:absolute;left:50%;top:60%;width:14px;height:140px;margin-left:-7px;background:#8a6a4f}.who span{position:relative;display:grid;place-items:center;height:clamp(64px,11.6vh,88px);border-radius:12px;background:#f6e8cd;font:clamp(1.3rem,min(4.8vh,2.7vw),2.2rem) Huninn,sans-serif;box-shadow:inset 0 0 0 7px #f6e8cd,inset 0 0 0 9.5px #c9ab7c;margin-bottom:44px}.who [aria-pressed=true]{color:#fff}.who [aria-pressed=true] span{background:#c9573f;box-shadow:inset 0 0 0 7px #c9573f,inset 0 0 0 10px #ffe2b0}.who [aria-pressed=true] span::after{content:"";position:absolute;right:-6px;top:-14px;width:40px;height:40px;border-radius:50%;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Cpath d='M10 21l7 7 14-16' fill='none' stroke='%232f7f55' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")}
.tip{position:absolute;left:clamp(16px,3.4vw,44px);top:calc(clamp(14px,3.6vh,30px) + clamp(4.3rem,min(15.5vh,9vw),7.9rem));margin:0;font-size:1.15rem;color:#33394a;line-height:1.5}[data-theme=dark] .tip{color:#fff}
@media(max-width:900px),(orientation:portrait){.sch{bottom:clamp(120px,15vh,190px);height:min(66dvh,103vw)}.who button{width:43vw;bottom:clamp(20px,3vh,40px)}.who span{font-size:clamp(1.35rem,5vw,2.3rem);margin-bottom:34px}.hd h1{font-size:clamp(1.9rem,6vw,3.2rem)}.tip{top:calc(clamp(14px,3.6vh,30px) + clamp(5.2rem,15vw,8.4rem))}.athome .top{top:clamp(12px,3.4vh,28px)}}
@media(max-width:560px){.hr{top:66px;right:16px;gap:6px;flex-direction:column}.hb{min-height:44px;padding:0 13px}.athome .top{top:14px;right:16px}}
.hubp .gt,.hubp .bar1 .nt,.hubp #gsel{align-self:center;margin-bottom:6px}
@media(max-width:900px),(orientation:portrait){body.hubp:not(.athome) .bar1{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:8px 10px}.hubp .gt.gt{white-space:nowrap;grid-area:2/1;margin:0}.hubp #mdt.nt{grid-area:1/2;margin:0;white-space:nowrap}.hubp .set{grid-area:1/3}.hubp #gsel.seg{grid-area:2/2/3/4;justify-self:end;margin:0}.seg.gr#gsel button{min-width:35px;padding:0}.zy .hubp #mdt.nt{display:none}.zy .hubp .gt.gt{grid-area:2/1/3/4}.zy .hubp #gsel.seg{grid-area:3/1/4/4;justify-self:start}}
@media(max-width:560px){.hubp .gt.gt{font-size:1.35rem}}
/* 完整教具入口：保留校園首頁原本的構圖 */
.catalog-link{display:inline-flex;align-items:center;justify-content:center;text-decoration:none;white-space:nowrap}.catalog-link:focus-visible{outline:3px solid #27405e;outline-offset:3px}
/* 目錄頁 */
.sheet{background:linear-gradient(var(--gl) 1px,transparent 1px) 0 0/26px 26px,linear-gradient(90deg,var(--gl) 1px,transparent 1px) 0 0/26px 26px,var(--card);border-radius:4px 14px 14px 10px;box-shadow:0 7px 0 var(--edge),7px 7px 0 var(--edge),-7px 7px 0 var(--edge);padding:22px 26px 28px;margin:6px 0 20px;min-height:70vh}#grade.view,#tools.view,#me.view{max-width:1500px;margin-inline:auto}
.nt{color:var(--mute);margin:0;font-size:1rem}.gn{display:flex;flex-wrap:wrap;gap:2px 24px;justify-content:space-between}.cardz{display:grid;grid-template-columns:repeat(auto-fill,minmax(204px,1fr));gap:22px;padding:0;margin:14px 0 0;list-style:none}
.uc{position:relative;display:flex;border-radius:4px 4px 34px 4px;background:var(--n);box-shadow:3px 6px 0 #27405e24;color:#27405e;transition:transform .15s}.uc:nth-child(6n+1){--n:#ffdf85}.uc:nth-child(6n+2){--n:#f7b9a9}.uc:nth-child(6n+3){--n:#a9d9d2}.uc:nth-child(6n+4){--n:#bfd0f0}.uc:nth-child(6n+5){--n:#dfc5e6}.uc:nth-child(6n){--n:#f7cb97}.uc:nth-child(odd){transform:rotate(-.8deg)}.uc:nth-child(even){transform:rotate(.7deg)}.uc:hover{transform:translateY(-4px)}
.uc::before{content:"";position:absolute;left:50%;top:-10px;width:74px;height:22px;margin-left:-37px;background:#ffffffb8;transform:rotate(-2deg);box-shadow:0 1px 2px #27405e22}
.uc>a{flex:1;display:flex;flex-direction:column;align-items:center;text-align:center;padding:24px 14px 18px;color:inherit;text-decoration:none;gap:4px}.uc .ico{width:clamp(84px,14vh,112px);height:clamp(84px,14vh,112px);display:grid;place-items:center;border-radius:50%;background:color-mix(in srgb,var(--c) 72%,#27405e)}.uc .ico svg{width:66%;height:66%}.uc h2{font-size:1.55rem;line-height:1.3;font-weight:700;margin:6px 0 0;text-wrap:balance}.uc p{margin:0;line-height:1.5;font-size:1rem;word-break:keep-all;overflow-wrap:anywhere;text-wrap:balance}
.uc .no{position:absolute;left:14px;top:10px;font-size:1.6rem;line-height:1.3;font-weight:700;color:#c9432d}.qb{position:absolute;right:8px;top:8px;width:46px;height:46px;border:0;border-radius:12px;background:#ffffff80;color:#27405e;display:grid;place-items:center}.qb svg{width:27px;height:27px}
.nw{outline:4px solid #c9432d;outline-offset:4px}.pr{display:flex;gap:8px;margin-top:auto;padding-top:6px}.pr i{font-style:normal;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;border:2.5px solid #27405e;background:linear-gradient(0deg,#fff var(--p),#ffffff50 var(--p));font-size:1.05rem}
#tl .uc>a{display:flex}#tl .no{display:none}#tl p{word-break:normal;text-wrap:pretty}
.mec{margin:0 0 26px}.mec h2{font-size:1.6rem;margin:0 0 6px;display:inline;background:linear-gradient(transparent 55%,var(--mk) 55% 92%,transparent 92%)}.mec .chips{margin-top:12px}.mec .chips button{border:2.5px solid var(--ink);border-radius:14px 10px 16px 9px;padding:2px 14px;background:var(--card)}.mec ul{list-style:none;margin:12px 0;padding:0}.mec li{display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:14px;align-items:center;border-bottom:1.5px solid var(--line);padding:7px 0;font-size:1.12rem}.st{color:var(--mute)}.st.y{color:var(--ok)}
#fr{position:fixed;inset:0;width:100%;height:100%;border:0;z-index:60;background:var(--bg)}#qrw{position:fixed;inset:0;background:#0f1c2ab8;z-index:70;display:grid;place-items:center;padding:16px}#qrw>div{background:#fff;color:#27405e;border-radius:14px;padding:24px;display:grid;gap:12px;justify-items:center;text-align:center;width:min(94vw,560px)}#qrw h2{margin:0;font-size:1.8rem}#qr{width:min(74vw,52vh);aspect-ratio:1;display:grid;place-items:center}#qr img,#qr canvas{width:100%!important;height:auto!important;image-rendering:pixelated}#qrw .btn{background:#fff;border-color:#27405e;color:#27405e}#qru{word-break:break-all;font-size:.95rem;user-select:all;-webkit-user-select:all}
#qrw{overflow:auto;align-items:safe center}
#qrw>div{width:min(100%,560px);min-width:0;padding:16px;grid-template-columns:minmax(0,1fr)}
#qr{width:min(100%,48vh,420px)}
@media(min-width:600px) and (max-height:500px){
  #qrw>div{width:min(100%,800px);grid-template-columns:minmax(0,2fr) minmax(0,3fr);align-items:center}
  #qr{grid-column:1;grid-row:1/4;width:min(100%,70vh)}
}
.shareBtns,.finder{display:flex;align-items:center;justify-content:center;gap:8px;flex-wrap:wrap}
.finder{margin:0 auto 12px;max-width:42rem}
.finder input{flex:1 1 9rem;min-width:0;padding:6px 12px;border:1px solid var(--ac);border-radius:12px;background:var(--card);color:var(--ink);font:inherit;font-size:max(16px,1rem)}
.finder input::placeholder{color:inherit;opacity:.75}
.finder input,.finder button,.shareBtns button{min-height:44px;min-width:44px}
#matches{text-align:center;margin:0 0 12px}
@media(min-width:901px) and (orientation:landscape){.wrap{padding-inline:32px}}
@media(max-width:560px){.sheet{padding:16px 12px 22px}.cardz{grid-template-columns:1fr 1fr;gap:20px 12px}.uc>a{padding:20px 8px 14px}.uc .ico{width:70px;height:70px}.uc h2{font-size:1.3rem}.uc p{font-size:.92rem}.uc .no{left:9px}.qb{width:44px;height:44px;right:3px;top:3px}.mec li{grid-template-columns:minmax(0,1fr) auto}.mec li .btn{grid-column:1/-1}.seg.gr button{min-width:40px;padding:0 4px}}
'''
js=r'''const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],root=document.documentElement,body=document.body,CN='一二三四五六',LIVE=new URL('../',location.href).href;
const all={get(k){try{return localStorage.getItem('dora-'+k)}catch(e){return null}},set(k,v){try{localStorage.setItem('dora-'+k,v)}catch(e){}}};
let MODE=all.get('mode')=='self'?'self':'class',PG={},G=+all.get('gr')||6;try{PG=JSON.parse(all.get('prog')||'{}')||{}}catch(e){}
const press=(q,f)=>$$(q).forEach(b=>b.setAttribute('aria-pressed',!!f(b)));
const TP={see:'看一看',go:'練習',quiz:'闖關'},ico=x=>`<span class="ico" style="--c:${x.c}"><svg viewBox="0 0 48 48" aria-hidden="true">${icons[x.i]||icons.grid}</svg></span>`;
/* 做到哪裡：只有新樣板的單元有紀錄 */
const stat=u=>{const p=PG[u.id];if(!u.nw)return null;const T=u.gr[G]||Object.values(u.gr)[0],n=T.length,q=p||{see:{},go:{}};return{see:[Object.keys(q.see).length,n],go:[Object.values(q.go).filter(x=>x[0]>=.8*x[1]).length,n],quiz:q.quiz?[q.quiz[0],q.quiz[1]]:[0,0],p:q}};
const qrI='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2.5v2.5H14zM17.5 17.5H20V20h-2.5zM14 19.5v.5M19.5 14h.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>';
const card=(u,i)=>{const s=stat(u),T=u.gr[G];return`<li class="uc${u.nw?' nw':''}"><a href="${u.nw?'#':LIVE+u.id+'/'}" ${u.nw?`data-open="${u.id}"`:'target="_blank" rel="noopener"'}>${ico(u)}<h2>${u.t}</h2><p>${T.slice(0,3).join('、')}${T.length>3?'…':''}</p>${MODE=='self'&&s?`<div class="pr" aria-label="做到哪裡"><i style="--p:${100*s.see[0]/s.see[1]}%">看</i><i style="--p:${100*s.go[0]/s.go[1]}%">練</i><i style="--p:${s.quiz[1]?100:0}%">闖</i></div>`:''}</a><span class="no">${i+1}</span>${MODE=='self'?'':`<button class="qb" data-qr="${u.id}" aria-label="${u.t}的 QR 碼，給學生掃">${qrI}</button>`}</li>`};
const byG=g=>UNITS.filter(u=>u.gr[g]);
/* NEW：新版單元的主題和題型 */
const has=p=>!!p&&(Object.keys(p.see||{}).length+Object.keys(p.go||{}).length>0||!!p.quiz);
function me(){const L=Object.keys(NEW).filter(u=>has(PG[u])),rest=Object.keys(NEW).filter(u=>!L.includes(u)),st=u=>`<button class="btn${L.length?'':' pri'}" data-go="${u}" data-h="see-${Object.keys(NEW[u].T)[0]}">從「${NEW[u].t}」開始</button>`;if(!L.length){$('#meb').innerHTML=`<div class="mec"><h2>還沒有紀錄</h2><p>用「學生自學」做一個單元，這裡就會記下來。</p><div class="acts">${rest.map(st).join('')}</div></div>`;return}
  const wk=L.flatMap(u=>Object.entries(PG[u].weak||{}).map(([k,n])=>{const[a,b]=k.split('.'),T=NEW[u].T[a];return T&&T[1][b]?[n,u,a,(L.length>1?NEW[u].t+' ':'')+T[0]+'：'+T[1][b]]:null}).filter(Boolean)).sort((a,b)=>b[0]-a[0]).slice(0,4);
  $('#meb').innerHTML=(wk.length?`<div class="mec"><h2>這些再練一下</h2><div class="chips">${wk.map(([,u,a,t])=>`<button data-go="${u}" data-h="go-${a}">${t}</button>`).join('')}</div></div>`:'')+L.map(u=>{const p=PG[u],T=NEW[u].T;return`<div class="mec"><h2>${NEW[u].t}</h2><ul>${Object.keys(T).map(k=>{const g=p.go[k];return`<li><span>${T[k][0]}</span><span class="st ${g&&g[0]>=.8*g[1]?'y':''}">${p.see[k]?'看過了':'還沒看'}，${g?g[2]?`練習會了 ${g[0]}／${g[1]} 種`:`練習最好 ${g[0]}／${g[1]}`:'還沒練習'}</span><button class="btn" data-go="${u}" data-h="${p.see[k]?'go':'see'}-${k}">${p.see[k]?'去練習':'去看看'}</button></li>`}).join('')}</ul><p class="nt">闖關最好成績：${p.quiz?`${p.quiz[0]}／${p.quiz[1]}`:'還沒玩'}</p></div>`}).join('')+(rest.length?`<div class="acts">${rest.map(st).join('')}</div>`:'')+'<p class="nt">紀錄只存在這台裝置，不用填名字。</p><button class="btn" id="clr">清除紀錄</button>';let sure=false;$('#clr').onclick=e=>{if(!sure){sure=true;e.target.textContent='真的要清除嗎？再按一次';return}PG={};all.set('prog','{}');me()}}
const field=$('#findUnit');
function filterUnits(){
  const term=field.value.trim().normalize('NFKC').toLowerCase();
  let count=0;
  byG(G).forEach((unit,i)=>{
    const match=[unit.t,...unit.gr[G]].some(t=>t.normalize('NFKC').toLowerCase().includes(term));
    $('#ul').children[i].hidden=!match;
    if(match)count++;
  });
  $('#matches').hidden=!term;
  $('#matches').textContent=count?'找到 '+count+' 項教具':'本年級找不到，請換個關鍵字或切換年級。';
}
field.oninput=filterUnits;
field.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing){filterUnits();field.blur()}};
$('#clearUnit').onclick=()=>{field.value='';filterUnits();field.focus()};
const HS=[];let hv=null;
function show(){const h=location.hash.slice(1),v=/^g[1-6]$/.test(h)?'grade':h=='tools'?'tools':h=='me'?'me':'home';if(v=='grade'){G=+h[1];all.set('gr',G)}['home','grade','tools','me'].forEach(x=>$('#'+x).hidden=x!=v);$('#nav2').hidden=v=='home';if(hv!==h){if(hv!=null){if(HS[HS.length-1]===h)HS.pop();else HS.push(hv)}hv=h}body.classList.toggle('athome',v=='home');$('#tip').textContent=MODE=='self'?'先選年級，一步一步學':'先選年級，開始上課';$('#gsel').hidden=v!='grade';$('#gt').textContent={home:'',grade:`${CN[G-1]}年級數學`,tools:'班級工具',me:'我的進度'}[v];$('#mdt').hidden=v!='grade';$('#mdt').textContent=MODE=='self'?'學生自學':'老師上課';
  press('#who button',b=>b.dataset.m==MODE);press('#mds button',b=>b.dataset.m==MODE);press('#gsel button',b=>b.dataset.g==G);root.dataset.mode=MODE;
  if(field.dataset.grade!==String(G)||v!=='grade')field.value='';
  field.dataset.grade=G;
  $('#ul').innerHTML=byG(G).map(card).join('');filterUnits();{const n=byG(G).filter(u=>u.nw).map(u=>`「${u.t}」`).join('');$('#gn2').textContent=n?`有紅框的${n}使用筆記本版面，其他開啟原有互動教具。`:'此年級可使用原有互動教具。'}$('#gn').textContent=MODE=='self'?'照號碼一個一個學。':'號碼是建議順序，可以照課本調整。';if(v=='me')me();zy();scrollTo(0,0)}
const zy=()=>{const s=all.get('hzy'),v=s==null?G<=2&&!$('#grade').hidden:s=='1';body.classList.toggle('nozy',!v);root.classList.toggle('zy',v);$('#zyb').setAttribute('aria-pressed',v)};
const setM=m=>{MODE=m;all.set('mode',m);show()};
$('#back2').onclick=()=>{location.hash=HS.length?HS[HS.length-1]:''};
$('#who').onclick=e=>{const b=e.target.closest('button');if(b)setM(b.dataset.m)};$('#mds').onclick=e=>{const b=e.target.closest('button');if(b){setM(b.dataset.m);$('#set').open=false}};
$('#grs').onclick=$('#gsel').onclick=e=>{const b=e.target.closest('[data-g]');if(b)location.hash='g'+b.dataset.g};$('#grs').onkeydown=e=>{const b=e.target.closest('[data-g]');if(b&&(e.key=='Enter'||e.key==' ')){e.preventDefault();location.hash='g'+b.dataset.g}};
$('#fsz').onclick=e=>{const b=e.target.closest('button');if(b)fs(b.dataset.fs)};const fs=v=>{root.dataset.fs=v;press('#fsz button',b=>b.dataset.fs==v);all.set('hfs',v)},th=v=>{root.dataset.theme=v;$('#thb').textContent=v=='dark'?'淺色':'深色';all.set('hth',v)};$('#thb').onclick=()=>th(root.dataset.theme=='dark'?'light':'dark');$('#zyb').onclick=()=>{all.set('hzy',body.classList.contains('nozy')?1:0);zy()};
document.addEventListener('pointerdown',e=>{if($('#set').open&&!e.target.closest('#set'))$('#set').open=false});
/* 打開單元 */
const open=(id,h)=>{const f=document.createElement('iframe');f.id='fr';f.title='單元';f.name='dora:'+MODE;f.src=id+'.html'+(h?'#'+h:'');$('#fr').replaceWith(f);f.focus();body.style.overflow='hidden'};
document.addEventListener('click',e=>{const a=e.target.closest('[data-open],[data-go]');if(a){e.preventDefault();open(a.dataset.open||a.dataset.go,a.dataset.h);return}const q=e.target.closest('[data-qr]');if(q)qr(q.dataset.qr)});
addEventListener('message',e=>{if(e.source!==$('#fr').contentWindow)return;const d=e.data||{};if(d.dora=='home'||d.dora=='top'){$('#fr').remove();{const x=document.createElement('iframe');x.id='fr';x.hidden=true;body.append(x)}body.style.overflow='';if(d.dora=='top')location.hash='';else if(!/^#(g[1-6]|me)$/.test(location.hash))location.hash='g6';show()}else if(d.dora=='mode')MODE=d.m=='self'?'self':'class';else if(d.dora=='prog'&&NEW[d.id]&&d.p){PG[d.id]=d.p;all.set('prog',JSON.stringify(PG))}});
function qr(id){const x=UNITS.find(z=>z.id==id),u=x.nw?LIVE+'new/'+id+'.html?m=self':LIVE+id+'/';$('#copyLink').textContent='複製連結';$('#qrw').hidden=false;$('main').inert=true;$('header').inert=true;qrButton=document.querySelector('[data-qr="'+id+'"]');$('#qrt').textContent=x.t;$('#qru').textContent=u;$('#qr').textContent='';try{new QRCode($('#qr'),{text:u,width:512,height:512,colorDark:'#22302A',colorLight:'#ffffff',correctLevel:QRCode.CorrectLevel.M})}catch(er){$('#qr').textContent='QR 暫時出不來，請用下面的網址。'}$('#qrx').focus()}
let qrButton;
function closeQR(){
  $('#qrw').hidden=true;$('main').inert=false;$('header').inert=false;
  qrButton?.focus();
}
$('#qrx').onclick=closeQR;
$('#qrw').onclick=e=>{if(e.target.id==='qrw')closeQR()};
$('#qrw').onkeydown=e=>{
  if(e.key==='Escape')closeQR();
  if(e.key==='Tab'){e.preventDefault();$(e.target.id==='qrx'?'#copyLink':'#qrx').focus()}
};
$('#copyLink').onclick=async()=>{
  const link=$('#qru'),url=link.textContent;
  try{
    await navigator.clipboard.writeText(url);
    if(url===link.textContent)$('#copyLink').textContent='已複製';
  }catch{
    if($('#qrw').hidden||url!==link.textContent)return;
    const range=document.createRange();range.selectNodeContents(link);
    const sel=getSelection();sel.removeAllRanges();sel.addRange(range);
    $('#copyLink').textContent='請手動複製網址';
  }
};
$('#tl').innerHTML=TOOLS.map(x=>`<li class="uc"><a href="${x.u}" target="_blank" rel="noopener">${ico(x)}<h2>${x.t}</h2><p>${x.d}</p></a></li>`).join('');
addEventListener('hashchange',show);fs(all.get('hfs')||'m');th(all.get('hth')||'light');show();
'''
BG=r'''<svg class="bgs" viewBox="0 0 1280 720" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="sk" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="var(--k1)"/><stop offset="1" stop-color="var(--k2)"/></linearGradient></defs><rect width="1280" height="720" fill="url(#sk)"/><path transform="translate(330 40) scale(1)" d="M0 40q-24 0-24-18t24-16q6-24 34-22t30 22q26-4 28 16t-24 18z" fill="#fff"/><path transform="translate(980 96) scale(1.4)" d="M0 40q-24 0-24-18t24-16q6-24 34-22t30 22q26-4 28 16t-24 18z" fill="#fff"/><path transform="translate(120 190) scale(0.8)" d="M0 40q-24 0-24-18t24-16q6-24 34-22t30 22q26-4 28 16t-24 18z" fill="#fff"/><path d="M0 470Q200 360 470 430T900 400T1280 440V720H0z" fill="var(--k3)"/><path d="M0 560Q300 470 700 520T1280 520V720H0z" fill="var(--k4)"/><g transform="translate(90 520) scale(1.7)"><path d="M-5 0v-40h10V0z" fill="#8a6a4f"/><path d="M0-112C-34-112-46-84-38-68C-54-58-44-32-22-34C-10-26 12-26 22-34C46-32 54-58 38-68C46-86 32-112 0-112z" fill="#7fa07a"/><path d="M-20-80q8-14 20-14M4-56q12 2 18-8" stroke="#fff" stroke-width="4" opacity=".35" fill="none" stroke-linecap="round"/></g><g transform="translate(200 560) scale(1.2)"><path d="M-5 0v-40h10V0z" fill="#8a6a4f"/><path d="M0-112C-34-112-46-84-38-68C-54-58-44-32-22-34C-10-26 12-26 22-34C46-32 54-58 38-68C46-86 32-112 0-112z" fill="#8fb283"/><path d="M-20-80q8-14 20-14M4-56q12 2 18-8" stroke="#fff" stroke-width="4" opacity=".35" fill="none" stroke-linecap="round"/></g><g transform="translate(1190 520) scale(1.8)"><path d="M-5 0v-40h10V0z" fill="#8a6a4f"/><path d="M0-112C-34-112-46-84-38-68C-54-58-44-32-22-34C-10-26 12-26 22-34C46-32 54-58 38-68C46-86 32-112 0-112z" fill="#76987a"/><path d="M-20-80q8-14 20-14M4-56q12 2 18-8" stroke="#fff" stroke-width="4" opacity=".35" fill="none" stroke-linecap="round"/></g><g transform="translate(1075 556) scale(1.1)"><path d="M-5 0v-40h10V0z" fill="#8a6a4f"/><path d="M0-112C-34-112-46-84-38-68C-54-58-44-32-22-34C-10-26 12-26 22-34C46-32 54-58 38-68C46-86 32-112 0-112z" fill="#7fa07a"/><path d="M-20-80q8-14 20-14M4-56q12 2 18-8" stroke="#fff" stroke-width="4" opacity=".35" fill="none" stroke-linecap="round"/></g></svg>'''
SCH=r'''<svg class="sch" id="grs" viewBox="320 30 656 732" role="group" aria-label="選年級"><path d="M530 770Q596 700 604 640H692Q700 700 770 770V1400H530z" fill="#ecd9b3"/><path d="M326 250L648 118L970 250z" fill="#c9705a"/><path d="M430 228h64M560 228h70M700 228h70M830 228h50M500 200h60M730 200h64M560 172h40M700 172h36" stroke="#b25c48" stroke-width="5" stroke-linecap="round"/><rect x="352" y="248" width="592" height="404" fill="#fbf3e2"/><rect x="352" y="628" width="592" height="24" fill="#d9c39b"/><path d="M596 652V592a52 52 0 0 1 104 0v60z" fill="#8a5a45"/><path d="M608 652V594a40 40 0 0 1 80 0v58z" fill="#b97a56"/><path d="M648 554V652" stroke="#8a5a45" stroke-width="5"/><circle cx="638" cy="612" r="4.5" fill="#f2c65a"/><circle cx="658" cy="612" r="4.5" fill="#f2c65a"/><rect x="582" y="650" width="132" height="12" rx="4" fill="#e9d9b9"/><g fill="#76987a"><path d="M352 654q4-34 34-32 14-22 40-10 26-12 38 12 26-2 28 30z"/><path d="M804 654q2-30 30-30 12-22 38-10 24-10 36 12 28 0 32 28z"/></g><g fill="#f2a68a"><circle cx="392" cy="636" r="6"/><circle cx="438" cy="630" r="6"/><circle cx="848" cy="632" r="6"/></g><g fill="#f2c65a"><circle cx="414" cy="642" r="6"/><circle cx="466" cy="640" r="6"/><circle cx="878" cy="638" r="6"/><circle cx="914" cy="642" r="6"/></g><rect x="352" y="248" width="592" height="14" fill="#e9d9b9"/><circle cx="648" cy="204" r="36" fill="#fff" stroke="#8a5a45" stroke-width="6"/><path d="M648 204V182M648 204l14 9" stroke="#33394a" stroke-width="5" stroke-linecap="round"/><path d="M648 118V56" stroke="#8a6a4f" stroke-width="6"/><path d="M651 58h62l-14 17 14 17h-62z" fill="#e4a93c"/><g class="wn" role="button" tabindex="0" data-g="1" aria-label="一年級" transform="translate(386 270)"><rect x="-8" y="-4" width="140" height="136" fill="transparent"/><rect width="124" height="118" rx="10" fill="#fff"/><rect class="gl" x="8" y="8" width="108" height="102" rx="5" fill="#f2c65a"/><path d="M8 40Q30 34 34 8M116 40Q94 34 90 8" fill="none" stroke="#fff" stroke-width="7" opacity=".75"/><text x="62" y="84" text-anchor="middle" font-size="58" fill="#33394a">一</text><rect x="-8" y="116" width="140" height="12" rx="4" fill="#d9b98c"/></g><g class="wn" role="button" tabindex="0" data-g="2" aria-label="二年級" transform="translate(586 270)"><rect x="-8" y="-4" width="140" height="136" fill="transparent"/><rect width="124" height="118" rx="10" fill="#fff"/><rect class="gl" x="8" y="8" width="108" height="102" rx="5" fill="#f2a68a"/><path d="M8 40Q30 34 34 8M116 40Q94 34 90 8" fill="none" stroke="#fff" stroke-width="7" opacity=".75"/><text x="62" y="84" text-anchor="middle" font-size="58" fill="#33394a">二</text><rect x="-8" y="116" width="140" height="12" rx="4" fill="#d9b98c"/></g><g class="wn" role="button" tabindex="0" data-g="3" aria-label="三年級" transform="translate(786 270)"><rect x="-8" y="-4" width="140" height="136" fill="transparent"/><rect width="124" height="118" rx="10" fill="#fff"/><rect class="gl" x="8" y="8" width="108" height="102" rx="5" fill="#9cc9d6"/><path d="M8 40Q30 34 34 8M116 40Q94 34 90 8" fill="none" stroke="#fff" stroke-width="7" opacity=".75"/><text x="62" y="84" text-anchor="middle" font-size="58" fill="#33394a">三</text><rect x="-8" y="116" width="140" height="12" rx="4" fill="#d9b98c"/></g><g class="wn" role="button" tabindex="0" data-g="4" aria-label="四年級" transform="translate(386 412)"><rect x="-8" y="-4" width="140" height="136" fill="transparent"/><rect width="124" height="118" rx="10" fill="#fff"/><rect class="gl" x="8" y="8" width="108" height="102" rx="5" fill="#a9c98b"/><path d="M8 40Q30 34 34 8M116 40Q94 34 90 8" fill="none" stroke="#fff" stroke-width="7" opacity=".75"/><text x="62" y="84" text-anchor="middle" font-size="58" fill="#33394a">四</text><rect x="-8" y="116" width="140" height="12" rx="4" fill="#d9b98c"/></g><g class="wn" role="button" tabindex="0" data-g="5" aria-label="五年級" transform="translate(586 412)"><rect x="-8" y="-4" width="140" height="136" fill="transparent"/><rect width="124" height="118" rx="10" fill="#fff"/><rect class="gl" x="8" y="8" width="108" height="102" rx="5" fill="#c9b2d8"/><path d="M8 40Q30 34 34 8M116 40Q94 34 90 8" fill="none" stroke="#fff" stroke-width="7" opacity=".75"/><text x="62" y="84" text-anchor="middle" font-size="58" fill="#33394a">五</text><rect x="-8" y="116" width="140" height="12" rx="4" fill="#d9b98c"/></g><g class="wn" role="button" tabindex="0" data-g="6" aria-label="六年級" transform="translate(786 412)"><rect x="-8" y="-4" width="140" height="136" fill="transparent"/><rect width="124" height="118" rx="10" fill="#fff"/><rect class="gl" x="8" y="8" width="108" height="102" rx="5" fill="#e4887c"/><path d="M8 40Q30 34 34 8M116 40Q94 34 90 8" fill="none" stroke="#fff" stroke-width="7" opacity=".75"/><text x="62" y="84" text-anchor="middle" font-size="58" fill="#33394a">六</text><rect x="-8" y="116" width="140" height="12" rx="4" fill="#d9b98c"/></g><g transform="translate(474 688)"><g><ellipse cx="2" cy="62" rx="54" ry="7" fill="#000" opacity=".12"/><path d="M-30 52q-14 2-22 10M22 50q14 2 22 12M-14 54q-8 8-18 8M8 54q10 6 18 6" stroke="#f4efe6" stroke-width="11" stroke-linecap="round" fill="none"/><ellipse cx="-4" cy="32" rx="40" ry="27" fill="#fbf7ef"/><circle cx="-43" cy="24" r="10" fill="#fff"/><path d="M22 -14Q4 -58 14 -64Q28 -62 34 -18z" fill="#fbf7ef"/><path d="M34 -16Q24 -62 36 -66Q50 -60 46 -14z" fill="#fff"/><path d="M36 -22Q31 -52 37 -56Q43 -50 41 -20z" fill="#eeb7a8"/><circle cx="36" cy="4" r="25" fill="#fff"/><circle cx="46" cy="0" r="3.6" fill="#3b3a4a"/><circle cx="46" cy="11" r="5" fill="#f0b9aa" opacity=".8"/><path d="M58 5q4 2 1 6" stroke="#3b3a4a" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M8 18q16 14 36 10l-2 8q-20 4-36-8z" fill="#e4a93c"/></g></g><g transform="translate(824 692) scale(.95)"><g><ellipse cx="0" cy="62" rx="58" ry="7" fill="#000" opacity=".12"/><path d="M-30 46v14M20 46v14" stroke="#8fae6b" stroke-width="16" stroke-linecap="round"/><path d="M-46 44l-14 6 14 4z" fill="#8fae6b"/><path d="M36 40q12-30 30-26 16 4 14 18-2 14-22 16z" fill="#a3c07c"/><circle cx="66" cy="22" r="3.6" fill="#3b3a4a"/><path d="M70 33q6 1 8-3" stroke="#3b3a4a" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M-48 48Q-46 -8 0 -8Q44 -8 48 48z" fill="#4f7f6b"/><path d="M-20 48L-26 22L-8 6H12L28 22L22 48M-26 22L-44 30M28 22L44 30M-8 6L-14 -5M12 6L18 -5" stroke="#d9c98a" stroke-width="4" fill="none" stroke-linejoin="round"/><path d="M-52 46h104q0 10-10 10h-84q-10 0-10-10z" fill="#d9c98a"/></g></g></svg>'''
gb=''.join(f'<button data-g="{i+1}" aria-label="{c}年級">{c}</button>' for i,c in enumerate('一二三四五六'))
s=f'''<!DOCTYPE html>
<html lang="zh-Hant" data-theme="light" data-fs="m"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dora 教學百寶箱</title>
<meta name="claude:search" content="國小數學互動教具的入口樣板。先選老師上課或學生自學，再選年級，進到單元後有看一看、動手玩、練習、闖關四個步驟，也有我的進度。目前「速率」和「比與比值」是完整的新單元。">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Huninn&family=LXGW+WenKai+TC:wght@400;700&family=Noto+Sans+TC:wght@400;500;700&display=swap" rel="stylesheet">
<style>
@font-face{{font-family:BpmfH;src:url(data:font/woff2;base64,FONT) format("woff2");font-display:swap}}
{kit}{css}
</style></head><body class="nozy hubp">
<header class="top"><div class="wrap bar1"><div class="nav2" id="nav2" hidden><button class="home" id="back2"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12H5M11 5.5 4.5 12l6.5 6.5"/></svg><span>上一頁</span></button><a class="home" id="home2" href="#"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 11.5 12 5l8 6.5M6.5 10v9h11v-9"/></svg><span>首頁</span></a></div><p class="gt" id="gt"></p><span class="nt" id="mdt"></span><div class="seg gr" id="gsel" role="group" aria-label="選年級">{gb}</div>
<details class="set" id="set"><summary>設定</summary><div class="setp"><div><span>模式</span><div class="seg" id="mds" role="group" aria-label="模式"><button data-m="class">老師上課</button><button data-m="self">學生自學</button></div></div><div><span>字級</span><div class="seg" id="fsz" role="group" aria-label="字級"><button data-fs="s">小</button><button data-fs="m">中</button><button data-fs="l">大</button><button data-fs="xl">特大</button></div></div><div><span>畫面</span><button class="tbtn" id="zyb">注音</button><button class="tbtn" id="thb">深色</button></div></div></details></div></header>
<main class="wrap">
<section class="view" id="home">{BG}<div class="hd"><h1>Dora<br>教學百寶箱</h1></div><div class="hr"><button class="hb" onclick="location.hash='me'">我的進度</button><button class="hb" onclick="location.hash='tools'">班級工具</button><a class="hb catalog-link" href="../catalog.html">全部教具</a></div>{SCH}<div class="who" id="who" role="group" aria-label="誰要用"><button data-m="class"><span>老師上課</span></button><button data-m="self"><span>學生自學</span></button></div><p class="tip" id="tip"></p></section>
<section class="view sheet" id="grade" hidden><p class="nt gn"><span id="gn"></span><span id="gn2"></span></p><div class="finder" role="search"><input id="findUnit" type="search" aria-label="搜尋本年級教具或活動" placeholder="搜尋教具或活動" enterkeyhint="search"><button class="btn" id="clearUnit">清除</button></div><p id="matches" role="status" hidden></p><ol class="cardz" id="ul"></ol></section>
<section class="view sheet" id="tools" hidden><ul class="cardz" id="tl"></ul></section>
<section class="view sheet" id="me" hidden><div id="meb"></div></section>
</main>
<footer><span style="display:block;font-family:'Noto Sans TC',sans-serif!important;font-size:.875rem;line-height:1.6;letter-spacing:normal;text-wrap:balance">© 2026 Dora 製作｜歡迎教學使用，請勿改作、轉載或商用</span></footer>
<iframe id="fr" title="單元" hidden></iframe>
<div id="qrw" hidden><div role="dialog" aria-modal="true" aria-labelledby="qrt"><h2 id="qrt"></h2><div id="qr"></div><span id="qru"></span><div class="shareBtns"><button class="btn" id="copyLink" aria-live="polite">複製連結</button><button class="btn" id="qrx">關閉</button></div></div></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
<script>
{{
{icons}
const UNITS={json.dumps(units,ensure_ascii=False)},TOOLS={json.dumps(tools,ensure_ascii=False)};NEW={json.dumps(new,ensure_ascii=False)};UNITS.forEach(u=>{{if(NEW[u.id])u.nw=1}});
{js}
}}
</script></body></html>'''
s=s.replace('1rem/1.7 "Noto Sans TC"','1.06rem/1.6 "LXGW WenKai TC","Noto Sans TC"').replace('BpmfH,Huninn,"Noto Sans TC"','BpmfH,"LXGW WenKai TC","Noto Sans TC"')
from build2 import ZY
s=ZY(s)
ch={0xE01E1,0xE01E0}|{ord(x) for x in s if ord(x)>31}
f=TTFont('/home/claude/fnt/x/package/files/bpmf-huninn-chinese-traditional-400-normal.woff2')
o=subset.Options(); o.flavor='woff2'; o.layout_features=['*']; sb=subset.Subsetter(o); sb.populate(unicodes=ch); sb.subset(f); f.flavor='woff2'; f.save('/tmp/h.woff2')
s=s.replace('base64,FONT','base64,'+base64.b64encode(open('/tmp/h.woff2','rb').read()).decode())
open('/home/claude/proto/index.html','w').write(s); open('/home/claude/c2.js','w').write(re.findall(r'<script>\n(.*?)</script>',s,re.S)[-1]); print(len(s),len(units),len(tools))
