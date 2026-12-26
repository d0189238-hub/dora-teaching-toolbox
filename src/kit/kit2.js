const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const mod=(a,n)=>((a%n)+n)%n,rnd=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pick=a=>a[Math.floor(Math.random()*a.length)];
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const V='\u{E01E1}',CNT='數'+V,root=document.documentElement,body=document.body;
const store={get(k){try{return localStorage.getItem(KIT.key+k)}catch(e){return null}},set(k,v){try{localStorage.setItem(KIT.key+k,v)}catch(e){}}};
const YES=()=>pick(['答對了！','好厲害！','完全正確！','太棒了！']);
/* 共用：模式、進度（所有頁面同一份） */
const all={get(k){try{return localStorage.getItem('dora-'+k)}catch(e){return null}},set(k,v){try{localStorage.setItem('dora-'+k,v)}catch(e){}}};
const IN=/^dora:/.test(window.name);let MODE=IN?window.name.slice(5):/[?&]m=self\b/.test(location.search)?(all.set('mode','self'),'self'):all.get('mode')||'class';if(MODE!='self')MODE='class';const SELF=()=>MODE=='self';
let PG={};try{PG=JSON.parse(all.get('prog')||'{}')||{}}catch(e){}
const prog=f=>{const p=PG[KIT.id]=PG[KIT.id]||{see:{},play:{},go:{},weak:{},quiz:null};f(p);all.set('prog',JSON.stringify(PG));if(IN)parent.postMessage({dora:'prog',id:KIT.id,p},'*')},pg=()=>PG[KIT.id]||{see:{},play:{},go:{},weak:{},quiz:null};
const mark=(ty,ok)=>prog(p=>{const n=Math.max(0,(p.weak[ty]||0)+(ok?-1:1));if(n)p.weak[ty]=n;else delete p.weak[ty]});
const RND5=5,SS={i:0,res:[],tr:0,ty:''},newRound=()=>Object.assign(SS,{i:0,res:[],tr:0,ty:'',lv:1,st:0,sd:0,bad:0,end:'',note:''});
let GR=+store.get('gr')||KIT.grades[0];if(!KIT.grades.includes(GR))GR=KIT.grades[0];
/* 設定 */
const press=(q,f)=>$$(q).forEach(b=>b.setAttribute('aria-pressed',f(b)));
const setFs=v=>{root.dataset.fs=v;press('#fsz button',b=>b.dataset.fs==v);store.set('fs',v)};
const setTh=v=>{root.dataset.theme=v;$('#thb').setAttribute('aria-pressed',v=='dark');$('#thb').textContent=v=='dark'?'淺色':'深色';store.set('th',v)};
const setZy=v=>{body.classList.toggle('nozy',!v);root.classList.toggle('zy',v);$('#zyb').setAttribute('aria-pressed',v)};
const zyG=()=>{const v=store.get('zy'+GR);setZy(v==null?GR<=2:v=='1')};
$$('#fsz button').forEach(b=>b.onclick=()=>setFs(b.dataset.fs));$('#thb').onclick=()=>setTh(root.dataset.theme=='dark'?'light':'dark');
$('#zyb').onclick=()=>{const v=body.classList.contains('nozy');store.set('zy'+GR,v?1:0);setZy(v)};
setFs(store.get('fs')||'m');setTh(store.get('th')||'light');
const fit=()=>root.style.setProperty('--hdh',($('.top').offsetHeight||10)+'px');
const proj=on=>{body.classList.toggle('proj',on);$('#set').open=false;try{if(on&&root.requestFullscreen)root.requestFullscreen().catch(()=>{});else if(!on&&document.fullscreenElement)document.exitFullscreen().catch(()=>{})}catch(e){}fit()};
$('#prj').onclick=()=>proj(true);$('#xprj').onclick=()=>proj(false);
document.addEventListener('fullscreenchange',()=>{if(!document.fullscreenElement&&body.classList.contains('proj'))proj(false)});
document.addEventListener('pointerdown',e=>{if($('#set').open&&!e.target.closest('#set'))$('#set').open=false});
new ResizeObserver(fit).observe($('.top'));
/* 右頁放不下時，先縮鍵盤再縮字，讓下面的按鈕留在頁面裡 */
const wide=matchMedia('(min-width:901px) and (orientation:landscape)');
function snug(){const st=$('#play.on,#see.on,#say.on,#quiz.on');if(!st)return;const rp=st.querySelector(':scope>.rp');if(!rp)return;const set=(z,k)=>{rp.style.setProperty('--z',z);rp.style.setProperty('--kz',k)};set(1,1);rp.dataset.sn='';if(!wide.matches)return;
  const pb=parseFloat(getComputedStyle(st).paddingBottom)||0,over=()=>{const l=rp.lastElementChild;let e=l;while(e&&!e.offsetParent)e=e.previousElementSibling;return e&&e.getBoundingClientRect().bottom>st.getBoundingClientRect().bottom-Math.min(pb,12)+1};
  if(!over())return;rp.dataset.sn='1';let k=1,z=1;while(over()&&k>.62){k-=.06;set(1,k)}while(over()&&z>.7){z-=.04;set(z,k)}if(over()){if($('#msg').textContent)rp.dataset.sn='2';while(over()&&z>.6){z-=.04;set(z,k)}}}
{const mo=new MutationObserver(snug);for(const s of $$('#play,#see,#say,#quiz'))mo.observe(s,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:['class','hidden']});addEventListener('resize',snug);if(document.fonts)document.fonts.ready.then(snug)}
const clampIn=i=>{const s=i.parentElement;i.value=Math.min(+s.dataset.max,Math.max(+s.dataset.min,parseInt(i.value)||0))};
document.addEventListener('click',e=>{const b=e.target.closest('.step button');if(!b)return;const i=b.parentElement.querySelector('input');i.value=(parseInt(i.value)||0)+ +b.dataset.d;clampIn(i)});
document.addEventListener('change',e=>{if(e.target.matches('.step input'))clampIn(e.target)});
const chipOne=(box,fn)=>$(box).addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;$$(box+' button').forEach(x=>x.classList.toggle('on',x==b));fn(b)});
/* 出題與作答 */
const W={id:'',u:null,P:null,pad:false,v:[],at:0,done:false,k:0,mode:''};
const setMsg=(q,x,c='')=>{$(q).className='msg '+c;$(q).innerHTML=`<span>${KIT.nb?KIT.nb(x):x}</span>`},msg=(x,c)=>setMsg('#msg',x,c);
const emOf=t=>[...t.replaceAll(V,'')].reduce((n,c)=>n+(c>'\u2e80'?(c=='：'||c=='，'?1:body.classList.contains('nozy')?1.02:1.45):c==' '?.3:.64),0);
/* 鷹架：1 一起做（填空）→ 2 少一點幫忙（給第一步）→ 3 自己做（先不給圖）
   題目帶 wk:{h 提醒,p 填空式,w 每格的提示,s1 第一步,k2 第二段的圖} 和 say:{s 句型,x 多的詞} 就會有這三段 */
const LV3=['一起做','少一點幫忙','自己做'];let WANT='';const SC=()=>!!(W.u&&W.u.sc),endR=()=>SC()?!!SS.end:SS.i>=RND5,lvP=()=>pg().lv||{};
const pickTy=()=>{const M=W.u.modes(),k=m=>lvP()[W.id+'.'+m]||[1,0],f=M.find(m=>m[0]==WANT)||M.find(m=>!k(m[0])[1])||pick(M);WANT='';SS.ty=f[0];SS.lv=k(f[0])[0]};
/* 選擇題的「一起做」：wk.p 先填空格，填好才出現選項；沒有 wk.p 就用 wk.c1（比較少的選項）。wk.f3 是「自己做」的圖 */
const fade=(P,l)=>{const w=P.wk;P.k0=0;if(l==1){Object.assign(P,{k0:w.k1==null?1:w.k1,hlp:w.h});if(w.p){if(P.cho)Object.assign(P,{c2:P.cho,cho:null,wc:P.wrong});Object.assign(P,{parts:w.p,chk:w.chk||null,max:7,dot:w.p.some(x=>x.a!=null&&!Number.isInteger(+x.a)),wrong:v=>w.w[v.findIndex((x,i)=>x!=P.bl[i].a)]})}else if(w.c1)P.cho=w.c1}else if(l==2){P.hlp='第一步：'+w.s1;P.k0=w.k2||0;if(P.st.length>1)P.st=P.st.slice(1)}else P.np=true;return P};
/* 連對兩題往前一段，連錯兩題退回一段；「自己做」要不用提示才算；選擇題容易猜中，「自己做」要連對三題 */
const need=l=>l==3&&W.P&&W.P.ca!=null?3:2;
const climb=g=>{const k=W.id+'.'+W.mode;SS.note='';if(g&&SS.lv==3&&W.k>0){SS.sd=SS.st;SS.bad=0;SS.note='看了提示也沒關係，下一題不看提示試試看。'}else if(g){SS.bad=0;SS.sd=++SS.st;if(SS.st>=need(SS.lv)){if(SS.lv==3){SS.end='ok';SS.note=`連對${SS.st==3?'三':'兩'}題，都是自己做到的！`}else{SS.lv++;SS.st=0;SS.note=SS.lv==2?'連對兩題！下一題少一點幫忙。':'連對兩題！下一題自己做做看。'}}}
  else{SS.sd=SS.st=0;if(++SS.bad>=2){SS.bad=0;if(SS.lv>1){SS.lv--;SS.note='下一題多幫你一點，慢慢來。'}else SS.note='可以先回去「看一看」，再來練習。'}}if(!SS.end&&SS.i>=10)SS.end='stop';
  prog(p=>{p.lv=p.lv||{};const o=p.lv[k]||[1,0],ok=SS.end=='ok';p.lv[k]=[ok?3:SS.lv,ok?1:o[1]]})};
function lvs(){const b=$('#lvs'),s=SELF();b.hidden=!W.lv;if(!W.lv)return;const nm=(W.u.modes().find(m=>m[0]==W.mode)||[])[1];b.innerHTML=(s?`<b>${nm}</b>`:'')+LV3.map((n,i)=>{const c=i+1==W.lv,N=need(i+1),f=i+1<W.lv?N:c?W.done?SS.sd:SS.st:0;return s?`<span class="${c?'on':''}">${n}<u aria-label="連對 ${f} 題">${[0,1,2].slice(0,N).map(j=>`<i class="${j<f?'y':''}"></i>`).join('')}</u></span>`:`<button data-l="${i+1}" class="${c?'on':''}" aria-pressed="${c}">${n}</button>`}).join('')}
/* 自己做：左頁變成計算紙 */
const scr=(el,P)=>{if(el._p===P&&el.querySelector('canvas'))return;el._p=P;el.innerHTML='<div class="pn scr"><p>這一題先不給圖，可以在這裡畫畫看。</p><canvas aria-label="畫圖和計算的地方"></canvas><button class="btn">擦掉</button></div>';const c=el.querySelector('canvas'),g=c.getContext('2d');let L=[],on=null;
  const fx=()=>{const r=c.getBoundingClientRect(),d=Math.min(2,devicePixelRatio||1);c.width=Math.round(r.width*d);c.height=Math.round(r.height*d);g.setTransform(d,0,0,d,0,0);g.lineWidth=4;g.lineCap=g.lineJoin='round';g.strokeStyle=getComputedStyle(c).color;L.forEach(s=>{g.beginPath();g.moveTo(...s[0]);s.forEach(p=>g.lineTo(...p));g.stroke()})},at=e=>{const r=c.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
  c.onpointerdown=e=>{e.preventDefault();on=[at(e)];L.push(on);try{c.setPointerCapture(e.pointerId)}catch(_){}g.beginPath();g.moveTo(...on[0]);g.lineTo(on[0][0]+.1,on[0][1]);g.stroke()};c.onpointermove=e=>{if(!on)return;const p=at(e);g.beginPath();g.moveTo(...on[on.length-1]);g.lineTo(...p);g.stroke();on.push(p)};c.onpointerup=c.onpointercancel=()=>on=null;el.querySelector('button').onclick=()=>{L=[];fx()};new ResizeObserver(fx).observe(c)};
function eqn(){const P=W.P,w1=a=>/[^\x00-\x7f]/.test(a)?emOf(String(a))/.62:String(a).length,w=x=>P.cho&&!P.c2?Math.max(...P.cho.map(w1)):Math.max(1,String(x.a).length);let n=.4,mx=0;const G=[[]];
  P.parts.map(x=>{if(x.br){mx=Math.max(mx,n);n=.4;return x}if(typeof x=='string'){n+=emOf(x);return`<span>${x}</span>`}if(x.raw!=null){n+=x.n;return x.raw}n+=w(x)*.62+.6;return x}).map((x,_,A)=>{if(x.br)return x;if(typeof x=='string')return x;const i=P.bl.indexOf(x);return`<span class="bk"><button class="cell ${x.c||''}${i==W.at&&!W.done?' on':''}" style="--w:${w(x)}" data-i="${i}" aria-label="${x.l||'答案'}">${P.cho&&KIT.ot?KIT.ot(W.v[i]||''):W.v[i]||''}</button>${x.l?`<small class="${x.c||''}">${x.l}</small>`:''}</span>`}).forEach(x=>x.br?G.push([]):G[G.length-1].push(x));const ml=G.length>1;$('#eqn').innerHTML=ml?G.map(l=>`<div class="eln">${l.join('')}</div>`).join(''):G[0].join('');$('#eqn').classList.toggle('ml',ml);
  $('#eqn').style.setProperty('--n',(Math.max(mx,n)+(ml?.4:0)).toFixed(2))}
const left1=()=>!SELF()&&W.lv==1&&!W.done&&!W.P.cho?W.v.map((x,i)=>x==''?i:-1).filter(i=>i>=0):[];
function acts(){const u=W.u,P=W.P;const pd=W.pad&&!P.cho&&!(SELF()&&W.done);$('#play').classList.toggle('pad',pd);$('#ok').textContent=W.done?'下一題 →':pd?'寫好了':left1().length>(P.c2?0:1)?'打開下一格':'看答案';$('#hlp').hidden=!P.hlp||W.done;$('#hlp').innerHTML=P.hlp||'';lvs();
  const more=W.done&&P.more;$('#hint').hidden=W.done&&!P.more;$('#hint').textContent=more?P.more[0]:P.hint||u.hint||'提示';$('#padb').textContent=W.pad?'收起來':'我來寫';$('#padb').hidden=!!more||!!P.cho;$('#cho').hidden=!P.cho;if(P.cho&&W.done)$$('#cho button').forEach(b=>{b.disabled=true;b.classList.toggle('right',b.dataset.v==P.ca)});$('#ok').hidden=false;if(SELF()){$('#padb').textContent='看答案';$('#padb').hidden=W.done||SS.tr<2;$('#ok').hidden=!W.done&&!!P.cho;if(W.done&&endR())$('#ok').textContent=SC()?'說說看 →':'看成果 →';dots()}
  $('#prev').hidden=!u.prev;$('#prev').disabled=!W.k;$('#nx').disabled=!P.dot&&P.bl.length<2;$('#nx').dataset.k=P.dot?'.':'n';$('#nx').textContent=P.dot?'.':'下一格';$('#nx').classList.toggle('t',!P.dot);$('#nx').setAttribute('aria-label',P.dot?'小數點':'下一格')}
function draw(){const P=W.P;if(P.np&&!W.done&&W.k<2){if(!P.wk.f3)return scr($('#pic'),P);$('#pic').innerHTML='<div class="pn">'+P.wk.f3()+'</div>';return}W.u.draw(P,W,$('#pic'))}
function ask(own){const u=W.u,old=W.P&&W.P.id;let P,n=0;if(SC()){if(SELF()&&!own){if(endR())newRound();SS.tr=0;if(!SS.ty)pickTy();W.mode=SS.ty}W.lv=SELF()?SS.lv:+store.get('lv-'+W.id)||1}else W.lv=0;if(SELF()&&!own&&!SC()){if(SS.i>=RND5)newRound();SS.tr=0;const M=u.modes?u.modes():[];W.mode=M.length?M[SS.i<M.length?SS.i:rnd(0,M.length-1)][0]:''}do P=u.make(W.mode,own);while(!own&&(P.id==old||W.lv==1&&P.wk&&(P.wk.p||[]).some(x=>x.a!=null&&+x.a%1))&&n++<25);P.ca=P.cho?P.parts[0].a:null;if(W.lv&&P.wk){fade(P,W.lv);if(!SELF()&&P.say)P.more=['說說看',()=>sayShow(P)]}else W.lv=0;
  P.bl=P.parts.filter(x=>x.a!=null);Object.assign(W,{P,v:P.bl.map(()=>''),at:0,done:false,k:P.k0||0,alt:0});if(SELF())W.pad=!P.cho;
  choB();$('#ask').innerHTML=P.ask;$('#bd').className='bd';msg('');draw();eqn();acts()}
function choB(){const P=W.P;$('#cho').innerHTML=P.cho?P.cho.map(x=>`<button data-v="${x}">${KIT.ot?KIT.ot(x):x}</button>`).join(''):'';{const c=P.cho||[],lg=c.some(x=>String(x).replaceAll(V,'').length>8);$('#cho').classList.toggle('lg',lg);$('#cho').style.gridTemplateColumns=`repeat(${lg?1:c.length>4?3:c.length||1},minmax(0,1fr))`;$('#cho').style.setProperty('--cc',lg?1:c.length>4?3:c.length||1);$('#cho').style.setProperty('--cl',Math.max(1,...c.map(x=>emOf(String(x)))).toFixed(2));$('#play').classList.toggle('choice',!!P.cho&&!P.c2);$('#play').classList.toggle('two',!!P.cho&&!!P.c2)}}
function ph2(){const P=W.P;P.cho=P.c2;W.v=P.bl.map(x=>String(x.a));W.at=-1;choB();eqn();acts();msg('填好了！現在看算出來的數，選答案。','yes');if(!wide.matches)$('#play .acts').scrollIntoView({block:'end',behavior:'smooth'})}
function key(k){if(W.done)return;$('#bd').classList.remove('no');
  if(k=='n'){W.at=(W.at+1)%W.P.bl.length}else if(k=='.'){const c=W.v[W.at];if(!c.includes('.'))W.v[W.at]=(c||'0')+'.'}else if(k=='b')W.v[W.at]?W.v[W.at]=W.v[W.at].slice(0,-1):W.at=Math.max(0,W.at-1);else if(W.v[W.at].length<(W.P.max||5))W.v[W.at]=(W.v[W.at]=='0'?'':W.v[W.at])+k;eqn()}
function finish(ok){W.done=true;if(W.P.c2&&!W.P.cho){W.P.cho=W.P.c2;choB()}if(SELF()){const g=ok&&!SS.tr;SS.res.push(g);SS.i++;mark(W.id+'.'+W.mode,g);if(W.lv)climb(g)}W.v=W.P.bl.map(x=>String(x.a));if(W.u.end)W.u.end(W.P,W);$('#bd').classList.toggle('yes',ok);draw();eqn();acts();msg((ok?`${YES()}<br>`:'')+W.P.ok+(SELF()&&W.lv&&SS.note?`<br><b class="nte">${SS.note}</b>`:''),ok?'yes':'')}
function check(){const P=W.P,e=W.v.findIndex(x=>x=='');if(e>=0){W.at=e;eqn();if(W.v.some(x=>x))return;msg(P.bl[e].l?`先寫「${P.bl[e].l}」。`:'先寫答案喔！','no');return}
  const v=W.v.map(Number);if(P.chk?P.chk(v):v.every((x,i)=>x==P.bl[i].a))return P.c2?ph2():finish(true);
  const b=v.findIndex((x,i)=>x!=P.bl[i].a),x=P.wrong&&P.wrong(v)||'再想想看，也可以按「'+(W.u.hint||'提示')+'」。';
  SS.tr++;W.v=W.v.map((s,i)=>v[i]==P.bl[i].a?s:'');W.at=Math.max(0,b);eqn();$('#bd').classList.remove('no');void $('#bd').offsetWidth;$('#bd').classList.add('no');msg(x+(SELF()&&SS.tr==2?'<br>也可以按「看答案」學一學。':''),'no');acts()}
function hint(){if(W.done){if(W.P.more)W.P.more[1](W.P,W);return}const x=W.u.step(W.P,W);if(x)msg(x);draw();acts()}
const setPad=on=>{W.pad=on;eqn();acts()};
$('#keys').onclick=e=>{const b=e.target.closest('button');if(b)key(b.dataset.k||b.textContent)};
$('#eqn').onclick=e=>{const b=e.target.closest('.cell');if(!b||W.done||W.P.cho)return;W.at=+b.dataset.i;if(W.pad)W.v[W.at]='';W.pad=true;eqn();acts()};
$('#cho').onclick=e=>{const b=e.target.closest('button');if(!b||W.done)return;if(b.dataset.v==W.P.ca)return finish(true);b.classList.add('wrong');b.disabled=true;$('#bd').classList.remove('no');void $('#bd').offsetWidth;$('#bd').classList.add('no');msg((W.P.wc||W.P.wrong)(b.dataset.v),'no');SS.tr++;acts()};
const go=()=>{if(SELF()){if(W.done)return endR()?SC()&&W.P.say?sayShow(W.P):sumShow():ask();if(W.P.cho)return;return check()}const e=W.pad?[]:left1();if(e.length>(W.P.c2?0:1)){if(e.length==1)return ph2();W.v[e[0]]=String(W.P.bl[e[0]].a);eqn();return acts()}W.done?ask():W.pad&&!W.P.cho?check():finish(false)};
$('#ok').onclick=go;$('#hint').onclick=hint;$('#padb').onclick=()=>SELF()?finish(false):setPad(!W.pad);$('#prev').onclick=()=>{if(W.k){W.done=false;W.v=W.P.bl.map(()=>'');W.at=0;$('#bd').className='bd';W.k--;msg(W.u.say(W.P,W));draw();eqn();acts()}};
$('#modes').onclick=e=>{const b=e.target.closest('button');if(!b||SELF())return;W.mode=b.dataset.m;store.set('m-'+W.id+GR,W.mode);modes();ask()};
$('#lvs').onclick=e=>{const b=e.target.closest('button');if(!b)return;store.set('lv-'+W.id,b.dataset.l);ask()};
const dots=()=>{if(SC()){$('#modes').hidden=true;return}$('#modes').hidden=false;$('#modes').innerHTML=`<div class="dots" aria-label="第 ${Math.min(RND5,SS.i+(W.done?0:1))} 題，一共 ${RND5} 題">${Array.from({length:RND5},(_,i)=>`<i class="${i<SS.res.length?SS.res[i]?'y':'n':i==SS.i&&!W.done?'c':''}"></i>`).join('')}</div>`};
function modes(){const M=W.u.modes?W.u.modes():[];if(SELF()){$('#own').hidden=true;return}$('#modes').hidden=M.length<2;if(!M.some(x=>x[0]==W.mode))W.mode=M.length?M[0][0]:'';$('#modes').innerHTML=M.map(([v,n])=>`<button data-m="${v}" class="${v==W.mode?'on':''}">${n}</button>`).join('');
  const o=W.u.own&&W.u.own(W.mode);$('#own').hidden=!o;$('#ownm').textContent='';if(o){for(let i=2;i<o.length;i++)if(!$('#ol'+i)){const r=$('#ol0').closest('.orow').cloneNode(true);r.querySelector('#ol0').id='ol'+i;const n=r.querySelector('#oi0');n.id='oi'+i;$('#ownb').before(r)}$$('#own .orow').forEach((r,i)=>r.hidden=i>=o.length);W.on=o.length}if(o)o.forEach(([l,a,b,d],i)=>{$('#ol'+i).textContent=l;const s=$('#oi'+i).parentElement;s.dataset.min=a;s.dataset.max=b;$('#oi'+i).value=d})}
$('#ownb').onclick=()=>{const a=Array.from({length:W.on},(_,i)=>i).map(i=>{clampIn($('#oi'+i));return+$('#oi'+i).value}),er=W.u.ownBad&&W.u.ownBad(...a);if(er){$('#ownm').textContent=er;return}$('#ownm').textContent='';$('#set').open=false;ask(a)};
addEventListener('keydown',e=>{if(!$('#play').classList.contains('on')||e.ctrlKey||e.metaKey||e.altKey||e.target.closest('input'))return;const k=e.key;
  if(W.P.cho&&k!='Enter')return;if(/^[0-9]$/.test(k)){if(!W.pad&&!W.done)setPad(true);key(k)}else if(k=='.'&&W.P.dot){if(!W.pad&&!W.done)setPad(true);key('.')}else if(k=='Backspace'){e.preventDefault();key('b')}else if(k==' '||k=='ArrowRight'){if(W.pad&&!W.done){e.preventDefault();key('n')}}else if(k=='Enter'&&!e.target.closest('button,a,summary'))go()});
/* 闖關 */
const TC=['#cf8b68','#6f98b8','#7ea679','#b18db1','#c9a04e','#8c8172'];
const Q={teams:2,per:3,off:{},score:[],cur:0,n:0,ok:0,miss:[],ph:'set',q:null,done:false,ri:0,tot:0};
const phase=p=>{Q.ph=p;$('#quiz').dataset.ph=p},total=()=>Q.teams*Q.per;
function board(){$('#board').classList.toggle('many',Q.teams>4);$('#board').innerHTML=Q.score.map((s,i)=>`<div class="team${i==Q.cur&&Q.ph=='play'?' cur':''}" style="--tc:${TC[i]}"><i></i><span>${Q.teams==1?'答對':`<u>第 </u>${i+1}<u> 組</u>`}</span>${Q.teams==1?'':`<button data-t="${i}" data-d="-1" aria-label="第 ${i+1} 組減 1 分">−</button>`}<b>${s}</b>${Q.teams==1?'':`<button data-t="${i}" data-d="1" aria-label="第 ${i+1} 組加 1 分">＋</button>`}</div>`).join('')}
$('#board').onclick=e=>{const b=e.target.closest('button');if(!b)return;const i=+b.dataset.t;Q.score[i]=Math.max(0,Q.score[i]+ +b.dataset.d);board()};
const types=()=>KIT.quiz[GR].filter(t=>!Q.off[GR+t[0]]);
function qset(){phase('set');{const s=SELF();$('#tmw').hidden=s;$('#qnl').textContent=s?'要做幾題？':'每組幾題？';const t=s?1:+($('#tmc .on')||{dataset:{n:2}}).dataset.n;Q.teams=t}$('#tyc').innerHTML=KIT.quiz[GR].map(([v,n])=>`<button data-ty="${v}" class="${Q.off[GR+v]?'':'on'}">${n}</button>`).join('')}
$('#tyc').onclick=e=>{const b=e.target.closest('button');if(!b)return;const k=GR+b.dataset.ty;if(!Q.off[k]&&types().length==1)return;Q.off[k]=!Q.off[k];b.classList.toggle('on',!Q.off[k])};
chipOne('#tmc',b=>Q.teams=+b.dataset.n);chipOne('#qnc',b=>Q.per=+b.dataset.n);
$('#qgo').onclick=()=>{Object.assign(Q,{score:Array(Q.teams).fill(0),cur:0,n:0,ok:0,miss:[],q:null,tot:0});phase('play');qnew()};
function qnew(){Q.n++;let q,k=0;do q=KIT.makeQ(pick(types())[0],GR);while(Q.q&&q.tx==Q.q.tx&&k++<9);qshow(q)}
function qshow(q){Q.q=q;Q.done=false;$('#qhd').textContent=Q.ph=='rev'?`再看一次 ${Q.ri+1} ／ ${Q.miss.length}`:`第 ${Q.n} ／ ${total()} 題`+(Q.teams>1?`・輪到第 ${Q.cur+1} 組`:'');
  if(q.show)q.show($('#qpic'));else $('#qpic').innerHTML=`<div class="paper${q.big?' fg':q.tx.replace(/<.*?>/g,'').length<22?' sh':''}">${q.tx}</div>`;$('#qop').style.gridTemplateColumns=q.opts.length==3?'repeat(3,minmax(0,1fr))':'';$('#qop').classList.toggle('lg',q.opts.some(o=>String(o).replaceAll(V,'').length>9));$('#qop').innerHTML=(q.keep?x=>x:shuffle)(q.opts).map(o=>`<button data-v="${o}">${KIT.ot?KIT.ot(o):o}</button>`).join('');setMsg('#qfb','');$('#qnext').hidden=true;$('#qstop').textContent=Q.ph=='rev'?'看完了':'結束';board()}
$('#qop').onclick=e=>{const b=e.target.closest('button');if(!b||Q.done)return;Q.done=true;const q=Q.q,ok=b.dataset.v==q.ans;if(SELF()&&q.ty)mark(q.ty,ok);$$('#qop button').forEach(x=>{x.disabled=true;if(x.dataset.v==q.ans)x.classList.add('right')});if(!ok)b.classList.add('wrong');
  if(Q.ph=='play'){if(ok){Q.score[Q.cur]++;Q.ok++}else Q.miss.push(q)}
  if(q.pic)q.pic($('#qpic'));setMsg('#qfb',(ok?YES():'差一點點！')+'<br>'+q.ex,ok?'yes':'no');
  const last=Q.ph=='rev'?Q.ri+1>=Q.miss.length:Q.n>=total();$('#qnext').hidden=false;$('#qnext').textContent=last?'看成績 →':'下一題 →';board()};
function qend(){phase('end');if(SELF())prog(p=>{const b=p.quiz;if(!b||Q.ok/Q.tot>=b[0]/b[1])p.quiz=[Q.ok,Q.tot]});$('#qeh').textContent=Q.ok&&Q.ok==Q.tot?'全部答對！':'闖關完成！';$('#qep').textContent=`答對 ${Q.ok} 題，一共 ${Q.tot} 題`;$('#qrev').hidden=!Q.miss.length;$('#qrev').textContent=`${SELF()?'再看一次錯':'一起看錯'}的題目（${Q.miss.length} 題）`;board()}
$('#qnext').onclick=()=>{if(Q.ph=='rev')return++Q.ri<Q.miss.length?qshow(Q.miss[Q.ri]):qend();if(Q.n>=total()){Q.tot=Q.n;return qend()}Q.cur=(Q.cur+1)%Q.teams;qnew()};
$('#qstop').onclick=()=>{if(Q.ph=='play')Q.tot=Q.done?Q.n:Q.n-1;Q.tot?qend():qset()};
$('#qrev').onclick=()=>{Q.ri=0;phase('rev');qshow(Q.miss[0])};$('#qreset').onclick=qset;
/* 看一看：一張一張講觀念 */
const E={id:'',i:0,open:false,k:{}},ST=['see','do','go','quiz'],SNM={see:'看一看',do:'動手玩',go:'練習',quiz:'闖關'},topics=()=>KIT.tabs[GR],nmOf=id=>KIT.units[id].nm;
const seeL=()=>KIT.see[E.id];
function seeDraw(){const L=seeL(),s=L[E.i],n=L.length;$('#seed').innerHTML=`<div class="dots">${L.map((_,i)=>`<i class="${i<E.i?'y':i==E.i?'c':''}"></i>`).join('')}</div>`;$('#seea').innerHTML=NB(s.ask);KIT.seeFig(s,E.open,$('#seep'));setMsg('#seem',E.open?NB(s.say):E.no||'',E.open?s.cho?'yes':'':'no');
  $('#seec').hidden=!s.cho;$('#seec').innerHTML=s.cho?s.cho.map(c=>`<button data-v="${c}" class="${E.open&&c==s.ans?'right':''}" ${E.open?'disabled':''}>${KIT.ot?KIT.ot(NB(c)):NB(c)}</button>`).join(''):'';$('#seec').style.gridTemplateColumns=`repeat(${s.cho?s.cho.length:1},minmax(0,1fr))`;
  {const d=$('#seet');d.hidden=SELF()||!s.t;if(s.t){d.querySelector('div').innerHTML=`<p><b>問學生</b>${NB(s.t[0])}</p><p><b>要注意</b>${NB(s.t[1])}</p>`}}$('#seeb').style.visibility=E.i?'':'hidden';$('#seen').hidden=!!s.cho&&!E.open;const T=topics(),nx=T[T.indexOf(E.id)+1];$('#seen').textContent=!E.open?'看重點':E.i<n-1?'下一張 →':SELF()?'去練習 →':nx?`下一個：${nmOf(nx)} →`:'去練習 →'}
KIT.reSee=()=>seeDraw();
$('#seec').onclick=e=>{const b=e.target.closest('button');if(!b)return;const s=seeL()[E.i];if(b.dataset.v==s.ans){E.no='';E.open=true;seeDraw()}else{E.no=s.hint||'再想想看，也可以往回看上一張。';b.disabled=true;b.classList.add('wrong');setMsg('#seem',E.no,'no')}};
$('#seen').onclick=()=>{const L=seeL();if(!E.open){E.open=true;return seeDraw()}if(E.i<L.length-1){E.i++;E.open=false;E.no='';return seeDraw()}if(SELF())prog(p=>p.see[E.id]=1);const T=topics(),nx=T[T.indexOf(E.id)+1];location.hash=SELF()||!nx?'go-'+E.id:'see-'+nx};
$('#seeb').onclick=()=>{if(E.i){E.i--;E.open=true;E.no='';seeDraw()}};
/* 說說看：用句型說出為什麼 */
const Y={P:null,b:[],v:[],bl:[],done:false};const only=id=>{$$('.stage').forEach(x=>x.classList.toggle('on',x.id==id));scrollTo(0,0)};
function sayDraw(){let i=0;$('#syt').innerHTML=Y.P.say.s.map(x=>{if(typeof x=='string')return NB(x);const j=i++,t=Y.v[j]<0?'':Y.b[Y.v[j]];return`<button class="slot${t?' f':''}" data-i="${j}" ${Y.done?'disabled':''} aria-label="${t||'空格'}">${t?NB(t):''}</button>`}).join('').replace(/(<button class="slot[^>]*>[^<]*<\/button>)([，。；、])/g,'<span class="nb">$1$2</span>');$('#syb').hidden=Y.done;$('#syb').innerHTML=Y.b.map((t,j)=>`<button data-b="${j}" ${Y.v.includes(j)?'disabled':''}>${NB(t)}</button>`).join('');
  $('#syc').hidden=Y.done;$('#syc').textContent=SELF()?'清掉':'看答案';$('#syn').textContent=Y.done?SELF()?'看成果 →':'下一題 →':'說好了'}
function sayShow(P){Y.P=P;Y.bl=P.say.s.filter(x=>x.a!=null).map(x=>x.a);Y.b=shuffle([...new Set([...Y.bl,...P.say.x])]);Y.v=Y.bl.map(()=>-1);Y.done=false;$('#syq').innerHTML=P.ask;setMsg('#sym','');sayDraw();only('say');W.u.draw(P,{k:9,done:true,q:1},$('#sayp'));last='say';tabsDraw()}
const sayEnd=t=>{Y.v=Y.bl.map(a=>Y.b.indexOf(a));Y.done=true;setMsg('#sym',t,'yes');sayDraw()};
$('#syb').onclick=e=>{const b=e.target.closest('button'),i=Y.v.indexOf(-1);if(!b||i<0)return;Y.v[i]=+b.dataset.b;setMsg('#sym','');sayDraw()};
$('#syt').onclick=e=>{const b=e.target.closest('.slot');if(!b||Y.done)return;Y.v[b.dataset.i]=-1;sayDraw()};
$('#syc').onclick=()=>{if(!SELF())return sayEnd('請學生完整說一次，也可以換自己的話說。');Y.v=Y.v.map(()=>-1);setMsg('#sym','');sayDraw()};
$('#syn').onclick=()=>{if(Y.done){if(SELF())return sumShow();last='go'+W.id;only('play');return ask()}if(Y.v.includes(-1))return setMsg('#sym','還有空格，把句子說完整。','no');const bad=Y.v.map((j,i)=>Y.b[j]!=Y.bl[i]);if(!bad.some(x=>x))return sayEnd('說得很清楚！再完整說一次給別人聽。');Y.v=Y.v.map((j,i)=>bad[i]?-1:j);setMsg('#sym','有的地方不對。看看圖，再想一想。','no');sayDraw()};
/* 一輪練習的成果 */
const CK='<svg class="ck" viewBox="0 0 20 20" aria-label="會了"><path d="M4 10.5l4 4 8-9"/></svg>';
function sumSc(){const id=W.id,M=W.u.modes(),dn=m=>(lvP()[id+'.'+m[0]]||[])[1],ty=SS.ty,me=M.find(m=>m[0]==ty),T=topics(),nx=T[T.indexOf(id)+1],ok=SS.res.filter(x=>x).length,rest=M.find(m=>m!=me&&!dn(m)),re=t=>()=>{WANT=t;last='';route()};prog(p=>p.go[id]=[M.filter(dn).length,M.length,1]);
  $('#sumh').textContent=SS.end=='ok'?`「${me[1]}」會了！`:'今天先練到這裡，你很努力！';$('#sma').innerHTML=KIT.pals||'';$('#sumd').innerHTML=`<div class="dots big">${SS.res.map(x=>`<i class="${x?'y':'n'}"></i>`).join('')}</div>`;$('#sump').innerHTML=`做了 ${SS.res.length} 題，第一次就答對 ${ok} 題`+(SS.end=='ok'?'':`<br>下次從「${LV3[SS.lv-1]}」開始`)+`<span class="sty">${M.map(m=>`<button data-ty="${m[0]}">${m[1]}${dn(m)?CK:''}</button>`).join('')}</span>`;$$('#sump [data-ty]').forEach(b=>b.onclick=re(b.dataset.ty));
  $('#sumb').textContent='回去看觀念';$('#sumb').onclick=()=>location.hash='see-'+id;$('#suma').onclick=re(ty);$('#sumn').textContent=rest?`下一種：${rest[1]} →`:nx?`下一個：${nmOf(nx)} →`:'去闖關 →';$('#sumn').onclick=rest?re(rest[0]):()=>location.hash=nx?'see-'+nx:'quiz';only('sumr');last='sum';tabsDraw()}
function sumShow(){if(SC())return sumSc();const ok=SS.res.filter(x=>x).length,id=W.id,T=topics(),nx=T[T.indexOf(id)+1];prog(p=>{const b=p.go[id]||[0,RND5];p.go[id]=[Math.max(b[0],ok),RND5]});const w=(W.u.modes?W.u.modes():[]).filter(m=>pg().weak[id+'.'+m[0]]).map(m=>`「${m[1]}」`);
  $('#sumh').textContent=ok==RND5?'全部答對！':ok>=4?'很棒！':'再練一下，會更熟！';$('#sma').innerHTML=KIT.pals||'';$('#sumd').innerHTML=`<div class="dots big">${SS.res.map(x=>`<i class="${x?'y':'n'}"></i>`).join('')}</div>`;$('#sump').innerHTML=`第一次就答對 ${ok} 題，一共 ${RND5} 題`+(w.length?`<br>還要多練：${w.join('、')}`:'');
  $('#sumb').textContent='回去看觀念';$('#sumb').onclick=()=>location.hash='see-'+id;$('#suma').onclick=()=>{newRound();last='';route()};$('#sumn').textContent=nx?`下一個：${nmOf(nx)} →`:'去闖關 →';$('#sumn').onclick=()=>location.hash=nx?'see-'+nx:'quiz';$$('.stage').forEach(x=>x.classList.toggle('on',x.id=='sumr'));last='sum';tabsDraw();scrollTo(0,0)}
/* 唸給我聽 */
const spk=(()=>{try{return'speechSynthesis'in window&&!!window.SpeechSynthesisUtterance}catch(e){return false}})();$$('.spk').forEach(b=>{if(!spk)b.remove();else b.onclick=()=>{try{speechSynthesis.cancel();const c=$('#'+b.dataset.for).cloneNode(true);c.querySelectorAll('.vfr').forEach(f=>f.textContent=f.children[1].textContent+'分之'+f.children[0].textContent);const u=new SpeechSynthesisUtterance(c.textContent.replaceAll(V,'').replace(/(\d)\s:\s(?=\d)/g,'$1比'));u.lang='zh-TW';u.rate=.85;speechSynthesis.speak(u)}catch(e){b.remove()}}});
/* 分頁：四步驟＋單元 */
const tight=()=>{const t=$('#tabs');t.classList.remove('tight');t.classList.toggle('tight',t.scrollWidth>t.clientWidth+2)};addEventListener('resize',tight);if(document.fonts)document.fonts.ready.then(()=>{tight();tabIn()});
const tabIn=()=>{const a=$('#tabs [aria-current=page]');if(a)$('#tabs').scrollLeft=a.offsetLeft-$('#tabs').offsetLeft-60};
let last='',NOW=['see',''];
const parse=()=>{const h=location.hash.slice(1),T=topics();if(T.includes(h))return['go',h];const[a,b]=[h.split('-')[0],h.split('-').slice(1).join('-')];if(a=='quiz')return['quiz',''];const L=a=='do'?KIT.play:T,s=ST.includes(a)?a:SELF()?'see':'see';return[s,(s=='do'?KIT.play:T).includes(b)?b:L[0]]};
function tabsDraw(){const[s,id]=NOW,p=pg(),keep=NOW[2]||topics()[0];$('#steps').innerHTML=ST.map((k,i)=>`<a href="#${k=='quiz'?'quiz':k=='do'?'do-'+KIT.play[0]:k+'-'+keep}" aria-current="${k==s?'page':'false'}"><b>${i+1}</b>${SNM[k]}</a>`).join('');
  const L=s=='quiz'?[]:s=='do'?KIT.play:topics(),dn=k=>SELF()&&(s=='see'?p.see[k]:s=='go'?p.go[k]&&p.go[k][0]>=.8*p.go[k][1]:p.play[k]);$('#tabs').hidden=!L.length;$('#tabs').innerHTML=L.map(k=>`<a href="#${s}-${k}" aria-current="${k==id?'page':'false'}">${nmOf(k)}${dn(k)?'<svg class="ck" viewBox="0 0 20 20" aria-label="完成"><path d="M4 10.5l4 4 8-9"/></svg>':''}</a>`).join('');tight();tabIn();fit()}
function route(){const[s,id]=parse(),key=s+id,u=KIT.units[id];NOW=[s,id,s=='see'||s=='go'?id:NOW[2]];const sec=s=='see'?'see':s=='go'?'play':s=='quiz'?'quiz':id;$$('.stage').forEach(x=>x.classList.toggle('on',x.id==sec));$('#own').hidden=true;
  if(last!=key){if(s=='go'){W.id=id;W.u=u;W.P=null;W.pad=false;W.mode=store.get('m-'+id+GR)||'';newRound();modes();ask()}else if(s=='see'){Object.assign(E,{id,i:0,open:false,no:''});seeDraw()}else if(s=='do'){if(SELF())prog(p=>p.play[id]=1);u.show()}else if(Q.ph=='set')qset()}
  last=key;seen(s=='quiz'?'quiz':s+'-'+id);scrollTo(0,0);tabsDraw()}
function setMode(m){MODE=m;all.set('mode',m);if(IN){window.name='dora:'+m;parent.postMessage({dora:'mode',m},'*')}root.dataset.mode=m;press('#mds button',b=>b.dataset.m==m);$('#mdl').textContent=m=='self'?'學生自學':'老師上課'}
$('#mds').onclick=e=>{const b=e.target.closest('button');if(!b)return;setMode(b.dataset.m);$('#set').open=false;qset();last='';route()};
$('#home').onclick=e=>{if(IN){e.preventDefault();parent.postMessage({dora:'top'},'*')}};
/* 上一頁：先退回單元裡剛才看的那一頁，退完才回年級頁 */
const HS=[];let hv=null;const seen=h=>{if(hv===h)return;if(hv!=null){if(HS[HS.length-1]===h)HS.pop();else HS.push(hv)}hv=h};
$('#back').onclick=()=>{if(last=='sum'||last=='say'){last='';return route()}if(HS.length){location.replace('#'+HS[HS.length-1]);return}if(IN)parent.postMessage({dora:'home'},'*');else location.href='./#g'+GR};
function grade(g){GR=g;store.set('gr',g);press('#gr button',b=>b.dataset.g==g);zyG();setMode(MODE);qset();last='';route()}
$('#gr').onclick=e=>{const b=e.target.closest('button');if(b)grade(+b.dataset.g)};
$('#zyb').addEventListener('click',()=>{tight();requestAnimationFrame(tabIn);if(W.P&&$('#play').classList.contains('on'))eqn()});
addEventListener('hashchange',route);
/* 在成果頁、說說看按同一個主題，也要能回去 */
['#tabs','#steps'].forEach(q=>$(q).addEventListener('click',e=>{const a=e.target.closest('a');if(a&&a.hash==location.hash&&(last=='sum'||last=='say')){e.preventDefault();last='';route()}}));
