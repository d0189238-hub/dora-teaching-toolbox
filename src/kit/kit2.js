const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const mod=(a,n)=>((a%n)+n)%n,rnd=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pick=a=>a[Math.floor(Math.random()*a.length)];
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const V='\u{E01E1}',CNT='數'+V,root=document.documentElement,body=document.body;
const store={get(k){try{return localStorage.getItem(KIT.key+k)}catch(e){return null}},set(k,v){try{localStorage.setItem(KIT.key+k,v)}catch(e){}}};
const YES=()=>pick(['答對了！','好厲害！','完全正確！','太棒了！']);
/* 共用：模式、進度（所有頁面同一份） */
const all={get(k){try{return localStorage.getItem('dora-'+k)}catch(e){return null}},set(k,v){try{localStorage.setItem('dora-'+k,v)}catch(e){}}};
const IN=/^dora:/.test(window.name);let MODE=IN?window.name.slice(5):all.get('mode')||'class';if(MODE!='self')MODE='class';const SELF=()=>MODE=='self';
let PG={};try{PG=JSON.parse(all.get('prog')||'{}')||{}}catch(e){}
const prog=f=>{const p=PG[KIT.id]=PG[KIT.id]||{see:{},play:{},go:{},weak:{},quiz:null};f(p);all.set('prog',JSON.stringify(PG));if(IN)parent.postMessage({dora:'prog',id:KIT.id,p},'*')},pg=()=>PG[KIT.id]||{see:{},play:{},go:{},weak:{},quiz:null};
const mark=(ty,ok)=>prog(p=>{const n=Math.max(0,(p.weak[ty]||0)+(ok?-1:1));if(n)p.weak[ty]=n;else delete p.weak[ty]});
const RND5=5,SS={i:0,res:[],tr:0,ty:''},newRound=()=>Object.assign(SS,{i:0,res:[],tr:0});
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
const clampIn=i=>{const s=i.parentElement;i.value=Math.min(+s.dataset.max,Math.max(+s.dataset.min,parseInt(i.value)||0))};
document.addEventListener('click',e=>{const b=e.target.closest('.step button');if(!b)return;const i=b.parentElement.querySelector('input');i.value=(parseInt(i.value)||0)+ +b.dataset.d;clampIn(i)});
document.addEventListener('change',e=>{if(e.target.matches('.step input'))clampIn(e.target)});
const chipOne=(box,fn)=>$(box).addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;$$(box+' button').forEach(x=>x.classList.toggle('on',x==b));fn(b)});
/* 出題與作答 */
const W={id:'',u:null,P:null,pad:false,v:[],at:0,done:false,k:0,mode:''};
const setMsg=(q,x,c='')=>{$(q).className='msg '+c;$(q).innerHTML=`<span>${x}</span>`},msg=(x,c)=>setMsg('#msg',x,c);
const emOf=t=>[...t.replaceAll(V,'')].reduce((n,c)=>n+(c>'\u2e80'?(c=='：'||c=='，'?1:body.classList.contains('nozy')?1.02:1.45):c==' '?.3:.64),0);
function eqn(){const P=W.P,w1=a=>/[^\x00-\x7f]/.test(a)?emOf(String(a))/.62:String(a).length,w=x=>P.cho?Math.max(...P.cho.map(w1)):Math.max(1,String(x.a).length);let n=.4;
  $('#eqn').innerHTML=P.parts.map(x=>{if(typeof x=='string'){n+=emOf(x);return`<span>${x}</span>`}if(x.raw!=null){n+=x.n;return x.raw}n+=w(x)*.62+.6;return x}).map((x,_,A)=>{if(typeof x=='string')return x;const i=P.bl.indexOf(x);return`<span class="bk"><button class="cell ${x.c||''}${i==W.at&&!W.done?' on':''}" style="--w:${w(x)}" data-i="${i}" aria-label="${x.l||'答案'}">${P.cho&&KIT.ot?KIT.ot(W.v[i]||''):W.v[i]||''}</button>${x.l?`<small class="${x.c||''}">${x.l}</small>`:''}</span>`}).join('');
  $('#eqn').style.setProperty('--n',n.toFixed(2))}
function acts(){const u=W.u,P=W.P;const pd=W.pad&&!P.cho&&!(SELF()&&W.done);$('#play').classList.toggle('pad',pd);$('#ok').textContent=W.done?'下一題 →':pd?'寫好了':'看答案';
  const more=W.done&&P.more;$('#hint').hidden=W.done&&!P.more;$('#hint').textContent=more?P.more[0]:P.hint||u.hint||'提示';$('#padb').textContent=W.pad?'收起來':'我來寫';$('#padb').hidden=!!more||!!P.cho;$('#cho').hidden=!P.cho;if(P.cho&&W.done)$$('#cho button').forEach(b=>{b.disabled=true;b.classList.toggle('right',b.dataset.v==P.bl[0].a)});$('#ok').hidden=false;if(SELF()){$('#padb').textContent='看答案';$('#padb').hidden=W.done||SS.tr<2;$('#ok').hidden=!W.done&&!!P.cho;if(W.done&&SS.i>=RND5)$('#ok').textContent='看成果 →';dots()}
  $('#prev').hidden=!u.prev;$('#prev').disabled=!W.k;$('#nx').disabled=!P.dot&&P.bl.length<2;$('#nx').dataset.k=P.dot?'.':'n';$('#nx').textContent=P.dot?'.':'下一格';$('#nx').classList.toggle('t',!P.dot);$('#nx').setAttribute('aria-label',P.dot?'小數點':'下一格')}
function draw(){W.u.draw(W.P,W,$('#pic'))}
function ask(own){const u=W.u,old=W.P&&W.P.id;let P,n=0;if(SELF()&&!own){if(SS.i>=RND5)newRound();SS.tr=0;const M=u.modes?u.modes():[];W.mode=M.length?M[SS.i<M.length?SS.i:rnd(0,M.length-1)][0]:''}do P=u.make(W.mode,own);while(!own&&P.id==old&&n++<9);
  P.bl=P.parts.filter(x=>x.a!=null);Object.assign(W,{P,v:P.bl.map(()=>''),at:0,done:false,k:0,alt:0});if(SELF())W.pad=!P.cho;
  $('#cho').innerHTML=P.cho?P.cho.map(x=>`<button data-v="${x}">${KIT.ot?KIT.ot(x):x}</button>`).join(''):'';{const c=P.cho||[],lg=c.some(x=>String(x).length>8);$('#cho').classList.toggle('lg',lg);$('#cho').style.gridTemplateColumns=`repeat(${lg?1:c.length>4?3:c.length||1},minmax(0,1fr))`;$('#cho').style.setProperty('--cc',lg?1:c.length>4?3:c.length||1);$('#cho').style.setProperty('--cl',Math.max(1,...c.map(x=>emOf(String(x)))).toFixed(2));$('#play').classList.toggle('choice',!!P.cho)}$('#ask').innerHTML=P.ask;$('#bd').className='bd';msg('');draw();eqn();acts()}
function key(k){if(W.done)return;$('#bd').classList.remove('no');
  if(k=='n'){W.at=(W.at+1)%W.P.bl.length}else if(k=='.'){const c=W.v[W.at];if(!c.includes('.'))W.v[W.at]=(c||'0')+'.'}else if(k=='b')W.v[W.at]?W.v[W.at]=W.v[W.at].slice(0,-1):W.at=Math.max(0,W.at-1);else if(W.v[W.at].length<(W.P.max||5))W.v[W.at]=(W.v[W.at]=='0'?'':W.v[W.at])+k;eqn()}
function finish(ok){W.done=true;if(SELF()){const g=ok&&!SS.tr;SS.res.push(g);SS.i++;mark(W.id+'.'+W.mode,g)}W.v=W.P.bl.map(x=>String(x.a));if(W.u.end)W.u.end(W.P,W);$('#bd').classList.toggle('yes',ok);draw();eqn();acts();msg((ok?`${YES()}<br>`:'')+W.P.ok,ok?'yes':'')}
function check(){const P=W.P,e=W.v.findIndex(x=>x=='');if(e>=0){W.at=e;eqn();if(W.v.some(x=>x))return;msg(P.bl[e].l?`先寫「${P.bl[e].l}」。`:'先寫答案喔！','no');return}
  const v=W.v.map(Number);if(P.chk?P.chk(v):v.every((x,i)=>x==P.bl[i].a))return finish(true);
  const b=v.findIndex((x,i)=>x!=P.bl[i].a),x=P.wrong&&P.wrong(v)||'再想想看，也可以按「'+(W.u.hint||'提示')+'」。';
  SS.tr++;W.v=W.v.map((s,i)=>v[i]==P.bl[i].a?s:'');W.at=Math.max(0,b);eqn();$('#bd').classList.remove('no');void $('#bd').offsetWidth;$('#bd').classList.add('no');msg(x+(SELF()&&SS.tr==2?'<br>也可以按「看答案」學一學。':''),'no');acts()}
function hint(){if(W.done){if(W.P.more)W.P.more[1](W.P,W);return}const x=W.u.step(W.P,W);if(x)msg(x);draw();acts()}
const setPad=on=>{W.pad=on;eqn();acts()};
$('#keys').onclick=e=>{const b=e.target.closest('button');if(b)key(b.dataset.k||b.textContent)};
$('#eqn').onclick=e=>{const b=e.target.closest('.cell');if(!b||W.done)return;W.at=+b.dataset.i;if(W.pad)W.v[W.at]='';W.pad=true;eqn();acts()};
$('#cho').onclick=e=>{const b=e.target.closest('button');if(!b||W.done)return;if(b.dataset.v==W.P.bl[0].a)return finish(true);b.classList.add('wrong');b.disabled=true;$('#bd').classList.remove('no');void $('#bd').offsetWidth;$('#bd').classList.add('no');msg(W.P.wrong(b.dataset.v),'no');SS.tr++;acts()};
const go=()=>{if(SELF()){if(W.done)return SS.i>=RND5?sumShow():ask();if(W.P.cho)return;return check()}W.done?ask():W.pad&&!W.P.cho?check():finish(false)};
$('#ok').onclick=go;$('#hint').onclick=hint;$('#padb').onclick=()=>SELF()?finish(false):setPad(!W.pad);$('#prev').onclick=()=>{if(W.k){W.done=false;W.v=W.P.bl.map(()=>'');W.at=0;$('#bd').className='bd';W.k--;msg(W.u.say(W.P,W));draw();eqn();acts()}};
$('#modes').onclick=e=>{const b=e.target.closest('button');if(!b||SELF())return;W.mode=b.dataset.m;store.set('m-'+W.id+GR,W.mode);modes();ask()};
const dots=()=>{$('#modes').hidden=false;$('#modes').innerHTML=`<div class="dots" aria-label="第 ${Math.min(RND5,SS.i+(W.done?0:1))} 題，一共 ${RND5} 題">${Array.from({length:RND5},(_,i)=>`<i class="${i<SS.res.length?SS.res[i]?'y':'n':i==SS.i&&!W.done?'c':''}"></i>`).join('')}</div>`};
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
  if(q.show)q.show($('#qpic'));else $('#qpic').innerHTML=`<div class="paper${q.big?' fg':q.tx.replace(/<.*?>/g,'').length<22?' sh':''}">${q.tx}</div>`;$('#qop').style.gridTemplateColumns=q.opts.length==3?'repeat(3,minmax(0,1fr))':'';$('#qop').classList.toggle('lg',q.opts.some(o=>String(o).length>9));$('#qop').innerHTML=(q.keep?x=>x:shuffle)(q.opts).map(o=>`<button data-v="${o}">${KIT.ot?KIT.ot(o):o}</button>`).join('');setMsg('#qfb','');$('#qnext').hidden=true;$('#qstop').textContent=Q.ph=='rev'?'看完了':'結束';board()}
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
  $('#seec').hidden=!s.cho;$('#seec').innerHTML=s.cho?s.cho.map(c=>`<button data-v="${c}" class="${E.open&&c==s.ans?'right':''}" ${E.open?'disabled':''}>${NB(c)}</button>`).join(''):'';$('#seec').style.gridTemplateColumns=`repeat(${s.cho?s.cho.length:1},minmax(0,1fr))`;
  {const d=$('#seet');d.hidden=SELF()||!s.t;if(s.t){d.querySelector('div').innerHTML=`<p><b>問學生</b>${NB(s.t[0])}</p><p><b>要注意</b>${NB(s.t[1])}</p>`}}$('#seeb').style.visibility=E.i?'':'hidden';$('#seen').hidden=!!s.cho&&!E.open;const T=topics(),nx=T[T.indexOf(E.id)+1];$('#seen').textContent=!E.open?'看重點':E.i<n-1?'下一張 →':SELF()?'去練習 →':nx?`下一個：${nmOf(nx)} →`:'去練習 →'}
KIT.reSee=()=>seeDraw();
$('#seec').onclick=e=>{const b=e.target.closest('button');if(!b)return;const s=seeL()[E.i];if(b.dataset.v==s.ans){E.no='';E.open=true;seeDraw()}else{E.no=s.hint||'再想想看，也可以往回看上一張。';b.disabled=true;b.classList.add('wrong');setMsg('#seem',E.no,'no')}};
$('#seen').onclick=()=>{const L=seeL();if(!E.open){E.open=true;return seeDraw()}if(E.i<L.length-1){E.i++;E.open=false;E.no='';return seeDraw()}if(SELF())prog(p=>p.see[E.id]=1);const T=topics(),nx=T[T.indexOf(E.id)+1];location.hash=SELF()||!nx?'go-'+E.id:'see-'+nx};
$('#seeb').onclick=()=>{if(E.i){E.i--;E.open=true;E.no='';seeDraw()}};
/* 一輪練習的成果 */
function sumShow(){const ok=SS.res.filter(x=>x).length,id=W.id,T=topics(),nx=T[T.indexOf(id)+1];prog(p=>{const b=p.go[id]||[0,RND5];p.go[id]=[Math.max(b[0],ok),RND5]});const w=(W.u.modes?W.u.modes():[]).filter(m=>pg().weak[id+'.'+m[0]]).map(m=>`「${m[1]}」`);
  $('#sumh').textContent=ok==RND5?'全部答對！':ok>=4?'很棒！':'再練一下，會更熟！';$('#sma').innerHTML=KIT.pals||'';$('#sumd').innerHTML=`<div class="dots big">${SS.res.map(x=>`<i class="${x?'y':'n'}"></i>`).join('')}</div>`;$('#sump').innerHTML=`第一次就答對 ${ok} 題，一共 ${RND5} 題`+(w.length?`<br>還要多練：${w.join('、')}`:'');
  $('#sumb').textContent='回去看觀念';$('#sumb').onclick=()=>location.hash='see-'+id;$('#suma').onclick=()=>{newRound();last='';route()};$('#sumn').textContent=nx?`下一個：${nmOf(nx)} →`:'去闖關 →';$('#sumn').onclick=()=>location.hash=nx?'see-'+nx:'quiz';$$('.stage').forEach(x=>x.classList.toggle('on',x.id=='sumr'));last='sum';tabsDraw();scrollTo(0,0)}
/* 唸給我聽 */
const spk=(()=>{try{return'speechSynthesis'in window&&!!window.SpeechSynthesisUtterance}catch(e){return false}})();$$('.spk').forEach(b=>{if(!spk)b.remove();else b.onclick=()=>{try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance($('#'+b.dataset.for).textContent.replaceAll(V,''));u.lang='zh-TW';u.rate=.85;speechSynthesis.speak(u)}catch(e){b.remove()}}});
/* 分頁：四步驟＋單元 */
const tight=()=>{const t=$('#tabs');t.classList.remove('tight');t.classList.toggle('tight',t.scrollWidth>t.clientWidth+2)};addEventListener('resize',tight);if(document.fonts)document.fonts.ready.then(tight);
let last='',NOW=['see',''];
const parse=()=>{const h=location.hash.slice(1),T=topics();if(T.includes(h))return['go',h];const[a,b]=[h.split('-')[0],h.split('-').slice(1).join('-')];if(a=='quiz')return['quiz',''];const L=a=='do'?KIT.play:T,s=ST.includes(a)?a:SELF()?'see':'see';return[s,(s=='do'?KIT.play:T).includes(b)?b:L[0]]};
function tabsDraw(){const[s,id]=NOW,p=pg(),keep=NOW[2]||topics()[0];$('#steps').innerHTML=ST.map((k,i)=>`<a href="#${k=='quiz'?'quiz':k=='do'?'do-'+KIT.play[0]:k+'-'+keep}" aria-current="${k==s?'page':'false'}"><b>${i+1}</b>${SNM[k]}</a>`).join('');
  const L=s=='quiz'?[]:s=='do'?KIT.play:topics(),dn=k=>SELF()&&(s=='see'?p.see[k]:s=='go'?p.go[k]&&p.go[k][0]>=4:p.play[k]);$('#tabs').hidden=!L.length;$('#tabs').innerHTML=L.map(k=>`<a href="#${s}-${k}" aria-current="${k==id?'page':'false'}">${nmOf(k)}${dn(k)?'<svg class="ck" viewBox="0 0 20 20" aria-label="完成"><path d="M4 10.5l4 4 8-9"/></svg>':''}</a>`).join('');tight();const a=$('#tabs [aria-current=page]');if(a)$('#tabs').scrollLeft=a.offsetLeft-$('#tabs').offsetLeft-60;fit()}
function route(){const[s,id]=parse(),key=s+id,u=KIT.units[id];NOW=[s,id,s=='see'||s=='go'?id:NOW[2]];const sec=s=='see'?'see':s=='go'?'play':s=='quiz'?'quiz':id;$$('.stage').forEach(x=>x.classList.toggle('on',x.id==sec));$('#own').hidden=true;
  if(last!=key){if(s=='go'){W.id=id;W.u=u;W.P=null;W.pad=false;W.mode=store.get('m-'+id+GR)||'';newRound();modes();ask()}else if(s=='see'){Object.assign(E,{id,i:0,open:false,no:''});seeDraw()}else if(s=='do'){if(SELF())prog(p=>p.play[id]=1);u.show()}else if(Q.ph=='set')qset()}
  last=key;seen(s=='quiz'?'quiz':s+'-'+id);scrollTo(0,0);tabsDraw()}
function setMode(m){MODE=m;all.set('mode',m);if(IN){window.name='dora:'+m;parent.postMessage({dora:'mode',m},'*')}root.dataset.mode=m;press('#mds button',b=>b.dataset.m==m);$('#mdl').textContent=m=='self'?'學生自學':'老師上課'}
$('#mds').onclick=e=>{const b=e.target.closest('button');if(!b)return;setMode(b.dataset.m);$('#set').open=false;qset();last='';route()};
$('#home').onclick=e=>{if(IN){e.preventDefault();parent.postMessage({dora:'top'},'*')}};
/* 上一頁：先退回單元裡剛才看的那一頁，退完才回年級頁 */
const HS=[];let hv=null;const seen=h=>{if(hv===h)return;if(hv!=null){if(HS[HS.length-1]===h)HS.pop();else HS.push(hv)}hv=h};
$('#back').onclick=()=>{if(last=='sum'){last='';return route()}if(HS.length){location.replace('#'+HS[HS.length-1]);return}if(IN)parent.postMessage({dora:'home'},'*');else location.href='./#g'+GR};
function grade(g){GR=g;store.set('gr',g);press('#gr button',b=>b.dataset.g==g);zyG();setMode(MODE);qset();last='';route()}
$('#gr').onclick=e=>{const b=e.target.closest('button');if(b)grade(+b.dataset.g)};
$('#zyb').addEventListener('click',()=>{if(W.P&&$('#play').classList.contains('on'))eqn()});
addEventListener('hashchange',route);
