const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const mod=(a,n)=>((a%n)+n)%n,rnd=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pick=a=>a[Math.floor(Math.random()*a.length)];
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const V='\u{E01E1}',CNT='數'+V,root=document.documentElement,body=document.body;
const store={get(k){try{return localStorage.getItem(KIT.key+k)}catch(e){return null}},set(k,v){try{localStorage.setItem(KIT.key+k,v)}catch(e){}}};
const YES=()=>pick(['答對了！','好厲害！','完全正確！','太棒了！']);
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
function acts(){const u=W.u,P=W.P;const pd=W.pad&&!P.cho;$('#play').classList.toggle('pad',pd);$('#ok').textContent=W.done?'下一題 →':pd?'寫好了':'看答案';
  const more=W.done&&P.more;$('#hint').hidden=W.done&&!P.more;$('#hint').textContent=more?P.more[0]:P.hint||u.hint||'提示';$('#padb').textContent=W.pad?'收起來':'我來寫';$('#padb').hidden=!!more||!!P.cho;$('#cho').hidden=!P.cho||W.done;
  $('#prev').hidden=!u.prev;$('#prev').disabled=!W.k;$('#nx').disabled=!P.dot&&P.bl.length<2;$('#nx').dataset.k=P.dot?'.':'n';$('#nx').textContent=P.dot?'.':'下一格';$('#nx').classList.toggle('t',!P.dot);$('#nx').setAttribute('aria-label',P.dot?'小數點':'下一格')}
function draw(){W.u.draw(W.P,W,$('#pic'))}
function ask(own){const u=W.u,old=W.P&&W.P.id;let P,n=0;do P=u.make(W.mode,own);while(!own&&P.id==old&&n++<9);
  P.bl=P.parts.filter(x=>x.a!=null);Object.assign(W,{P,v:P.bl.map(()=>''),at:0,done:false,k:0,alt:0});
  $('#cho').innerHTML=P.cho?P.cho.map(x=>`<button data-v="${x}">${KIT.ot?KIT.ot(x):x}</button>`).join(''):'';{const c=P.cho||[],lg=c.some(x=>String(x).length>8);$('#cho').classList.toggle('lg',lg);$('#cho').style.gridTemplateColumns=`repeat(${lg?1:c.length>4?3:c.length||1},minmax(0,1fr))`;$('#cho').style.setProperty('--cc',lg?1:c.length>4?3:c.length||1);$('#cho').style.setProperty('--cl',Math.max(1,...c.map(x=>emOf(String(x)))).toFixed(2));$('#play').classList.toggle('choice',!!P.cho)}$('#ask').innerHTML=P.ask;$('#bd').className='bd';msg('');draw();eqn();acts()}
function key(k){if(W.done)return;$('#bd').classList.remove('no');
  if(k=='n'){W.at=(W.at+1)%W.P.bl.length}else if(k=='.'){const c=W.v[W.at];if(!c.includes('.'))W.v[W.at]=(c||'0')+'.'}else if(k=='b')W.v[W.at]?W.v[W.at]=W.v[W.at].slice(0,-1):W.at=Math.max(0,W.at-1);else if(W.v[W.at].length<(W.P.max||5))W.v[W.at]=(W.v[W.at]=='0'?'':W.v[W.at])+k;eqn()}
function finish(ok){W.done=true;W.v=W.P.bl.map(x=>String(x.a));if(W.u.end)W.u.end(W.P,W);$('#bd').classList.toggle('yes',ok);draw();eqn();acts();msg((ok?`${YES()}<br>`:'')+W.P.ok,ok?'yes':'')}
function check(){const P=W.P,e=W.v.findIndex(x=>x=='');if(e>=0){W.at=e;eqn();if(W.v.some(x=>x))return;msg(P.bl[e].l?`先寫「${P.bl[e].l}」。`:'先寫答案喔！','no');return}
  const v=W.v.map(Number);if(P.chk?P.chk(v):v.every((x,i)=>x==P.bl[i].a))return finish(true);
  const b=v.findIndex((x,i)=>x!=P.bl[i].a),x=P.wrong&&P.wrong(v)||'再想想看，也可以按「'+(W.u.hint||'提示')+'」。';
  W.v=W.v.map((s,i)=>v[i]==P.bl[i].a?s:'');W.at=Math.max(0,b);eqn();$('#bd').classList.remove('no');void $('#bd').offsetWidth;$('#bd').classList.add('no');msg(x,'no')}
function hint(){if(W.done){if(W.P.more)W.P.more[1](W.P,W);return}const x=W.u.step(W.P,W);if(x)msg(x);draw();acts()}
const setPad=on=>{W.pad=on;eqn();acts()};
$('#keys').onclick=e=>{const b=e.target.closest('button');if(b)key(b.dataset.k||b.textContent)};
$('#eqn').onclick=e=>{const b=e.target.closest('.cell');if(!b||W.done)return;W.at=+b.dataset.i;if(W.pad)W.v[W.at]='';W.pad=true;eqn();acts()};
$('#cho').onclick=e=>{const b=e.target.closest('button');if(!b||W.done)return;if(b.dataset.v==W.P.bl[0].a)return finish(true);b.classList.add('wrong');b.disabled=true;$('#bd').classList.remove('no');void $('#bd').offsetWidth;$('#bd').classList.add('no');msg(W.P.wrong(b.dataset.v),'no')};
const go=()=>W.done?ask():W.pad&&!W.P.cho?check():finish(false);
$('#ok').onclick=go;$('#hint').onclick=hint;$('#padb').onclick=()=>setPad(!W.pad);$('#prev').onclick=()=>{if(W.k){W.done=false;W.v=W.P.bl.map(()=>'');W.at=0;$('#bd').className='bd';W.k--;msg(W.u.say(W.P,W));draw();eqn();acts()}};
$('#modes').onclick=e=>{const b=e.target.closest('button');if(!b)return;W.mode=b.dataset.m;store.set('m-'+W.id+GR,W.mode);modes();ask()};
function modes(){const M=W.u.modes?W.u.modes():[];$('#modes').hidden=M.length<2;if(!M.some(x=>x[0]==W.mode))W.mode=M.length?M[0][0]:'';$('#modes').innerHTML=M.map(([v,n])=>`<button data-m="${v}" class="${v==W.mode?'on':''}">${n}</button>`).join('');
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
function qset(){phase('set');$('#tyc').innerHTML=KIT.quiz[GR].map(([v,n])=>`<button data-ty="${v}" class="${Q.off[GR+v]?'':'on'}">${n}</button>`).join('')}
$('#tyc').onclick=e=>{const b=e.target.closest('button');if(!b)return;const k=GR+b.dataset.ty;if(!Q.off[k]&&types().length==1)return;Q.off[k]=!Q.off[k];b.classList.toggle('on',!Q.off[k])};
chipOne('#tmc',b=>Q.teams=+b.dataset.n);chipOne('#qnc',b=>Q.per=+b.dataset.n);
$('#qgo').onclick=()=>{Object.assign(Q,{score:Array(Q.teams).fill(0),cur:0,n:0,ok:0,miss:[],q:null,tot:0});phase('play');qnew()};
function qnew(){Q.n++;let q,k=0;do q=KIT.makeQ(pick(types())[0],GR);while(Q.q&&q.tx==Q.q.tx&&k++<9);qshow(q)}
function qshow(q){Q.q=q;Q.done=false;$('#qhd').textContent=Q.ph=='rev'?`再看一次 ${Q.ri+1} ／ ${Q.miss.length}`:`第 ${Q.n} ／ ${total()} 題`+(Q.teams>1?`・輪到第 ${Q.cur+1} 組`:'');
  if(q.show)q.show($('#qpic'));else $('#qpic').innerHTML=`<div class="paper${q.big?' fg':q.tx.replace(/<.*?>/g,'').length<22?' sh':''}">${q.tx}</div>`;$('#qop').style.gridTemplateColumns=q.opts.length==3?'repeat(3,minmax(0,1fr))':'';$('#qop').classList.toggle('lg',q.opts.some(o=>String(o).length>9));$('#qop').innerHTML=(q.keep?x=>x:shuffle)(q.opts).map(o=>`<button data-v="${o}">${KIT.ot?KIT.ot(o):o}</button>`).join('');setMsg('#qfb','');$('#qnext').hidden=true;$('#qstop').textContent=Q.ph=='rev'?'看完了':'結束';board()}
$('#qop').onclick=e=>{const b=e.target.closest('button');if(!b||Q.done)return;Q.done=true;const q=Q.q,ok=b.dataset.v==q.ans;$$('#qop button').forEach(x=>{x.disabled=true;if(x.dataset.v==q.ans)x.classList.add('right')});if(!ok)b.classList.add('wrong');
  if(Q.ph=='play'){if(ok){Q.score[Q.cur]++;Q.ok++}else Q.miss.push(q)}
  if(q.pic)q.pic($('#qpic'));setMsg('#qfb',(ok?YES():'差一點點！')+'<br>'+q.ex,ok?'yes':'no');
  const last=Q.ph=='rev'?Q.ri+1>=Q.miss.length:Q.n>=total();$('#qnext').hidden=false;$('#qnext').textContent=last?'看成績 →':'下一題 →';board()};
function qend(){phase('end');$('#qeh').textContent=Q.ok&&Q.ok==Q.tot?'全部答對！':'闖關完成！';$('#qep').textContent=`答對 ${Q.ok} 題，一共 ${Q.tot} 題`;$('#qrev').hidden=!Q.miss.length;$('#qrev').textContent=`一起看錯的題目（${Q.miss.length} 題）`;board()}
$('#qnext').onclick=()=>{if(Q.ph=='rev')return++Q.ri<Q.miss.length?qshow(Q.miss[Q.ri]):qend();if(Q.n>=total()){Q.tot=Q.n;return qend()}Q.cur=(Q.cur+1)%Q.teams;qnew()};
$('#qstop').onclick=()=>{if(Q.ph=='play')Q.tot=Q.done?Q.n:Q.n-1;Q.tot?qend():qset()};
$('#qrev').onclick=()=>{Q.ri=0;phase('rev');qshow(Q.miss[0])};$('#qreset').onclick=qset;
/* 分頁 */
const tight=()=>{const t=$('#tabs');t.classList.remove('tight');t.classList.toggle('tight',t.scrollWidth>t.clientWidth+2)};addEventListener('resize',tight);if(document.fonts)document.fonts.ready.then(tight);
let last='';
function route(){const h=location.hash.slice(1),L=KIT.tabs[GR],id=L.includes(h)?h:L[0],u=KIT.units[id],sec=u&&u.make?'play':id;
  $('#tabs').innerHTML=L.map(k=>`<a href="#${k}" aria-current="${k==id?'page':'false'}">${k=='quiz'?'闖關':typeof KIT.units[k].nm=='function'?KIT.units[k].nm():KIT.units[k].nm}</a>`).join('');
  $$('.stage').forEach(x=>x.classList.toggle('on',x.id==sec));$('#own').hidden=true;
  if(last!=id){if(sec=='play'){W.id=id;W.u=u;W.P=null;W.mode=store.get('m-'+id+GR)||'';modes();ask()}else if(u&&u.show)u.show()}
  last=id;scrollTo(0,0);tight();const a=$('#tabs [aria-current=page]');if(a)$('#tabs').scrollLeft=a.offsetLeft-$('#tabs').offsetLeft-60;fit()}
function grade(g){GR=g;store.set('gr',g);press('#gr button',b=>b.dataset.g==g);zyG();qset();last='';route()}
$('#gr').onclick=e=>{const b=e.target.closest('button');if(b)grade(+b.dataset.g)};
$('#zyb').addEventListener('click',()=>{if(W.P)eqn()});
addEventListener('hashchange',route);
