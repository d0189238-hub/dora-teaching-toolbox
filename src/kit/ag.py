import sys,re; sys.path.insert(0,'/home/claude/kit')
from build import build
D='/home/claude/dora-teaching-toolbox'
css='''
:root{--pr:#8fb3cf55;--prl:#4d6f8c}:root[data-theme=dark]{--pr:#7ea6c640;--prl:#b9d3e8}
.rc{grid-template-rows:minmax(0,1fr);grid-template-columns:minmax(0,1fr)}
.pn{width:100%;height:100%;background:var(--card);border-radius:36px;padding:clamp(6px,1.6cqh,16px);display:flex;flex-direction:column;gap:1.2cqh;align-items:center;justify-content:center;overflow:hidden;position:relative}.pn>svg{flex:1 1 0;min-height:0;width:100%;display:block}.pn p{margin:0;text-align:center;font-size:clamp(1rem,min(4.6cqh,4.6cqw),1.9rem);line-height:1.5}
.pn svg{user-select:none;-webkit-user-select:none}.dr svg{touch-action:none}
.pn>svg.lens{flex:0 0 38%;background:var(--bg);border-radius:26px}
.lens .ray{stroke-width:1.6}.lens .rg{opacity:.15}.ray{stroke:var(--ink);stroke-width:5;stroke-linecap:round}.vx{fill:var(--ink)}
.rt{fill:var(--ye);fill-opacity:.28;stroke:var(--ye);stroke-width:2.5;stroke-dasharray:8 6}
.pn text{text-anchor:middle;dominant-baseline:central;fill:var(--ink)}.pn .mu{fill:var(--mute)}.pn .hh{fill:var(--hh)}.pn .ol{stroke:var(--card);stroke-width:7;paint-order:stroke;stroke-linejoin:round}
.pf{fill:var(--pr);stroke:var(--prl);stroke-width:1.5}.pl{fill:none;stroke:var(--prl);stroke-width:1;opacity:.6}.pt{stroke:var(--prl);stroke-width:1.1}
.pn .lo,.pn .li{font-size:14.5px;fill:var(--prl)}.pn .li{font-size:13px}.ri .li,.ro .lo{fill:var(--hh)!important}.ro .li,.ri .lo{opacity:.3}
.rg{fill:none;stroke:var(--hh);stroke-width:18;stroke-linecap:round;opacity:.26}
.halo{fill:var(--hh);opacity:.2}.hdl{fill:var(--hh);stroke:var(--card);stroke-width:5}.hdl,.halo,.pg{cursor:grab}
.tgt{stroke:var(--hh);stroke-width:4;stroke-linecap:round;stroke-dasharray:10 9}.gy{stroke:var(--mute);stroke-width:2.5;stroke-dasharray:7 7;opacity:.8}
.sq1{fill:var(--mh);fill-opacity:.32;stroke:var(--mh);stroke-width:3;stroke-linejoin:round}.sq2{fill:var(--hh);fill-opacity:.32;stroke:var(--hh);stroke-width:3;stroke-linejoin:round}
.cf{fill:var(--bg);stroke:var(--boxl);stroke-width:5}
.ct{justify-content:center}.rd{font:clamp(1.8rem,7.4vh,4.4rem)/1.25 Huninn,"Noto Sans TC",sans-serif;text-align:center;white-space:nowrap}
.rot4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;width:100%;flex:none}.rot4 .btn{min-height:46px;padding:0 4px;font-size:1.02rem}
.stp{display:grid;gap:8px}.stp div{background:var(--card);border-radius:18px;padding:8px 14px;display:flex;gap:12px;align-items:center;font-size:clamp(1.05rem,2.6vh,1.6rem);line-height:1.4;opacity:.5}.stp i{font:1.1em Huninn,sans-serif;flex:none;width:1.9em;height:1.9em;border-radius:50%;display:grid;place-items:center;background:var(--soft)}.stp .on{opacity:1}.stp .on i{background:var(--mh);color:#fff}
.pkr{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 12px;align-items:center}.pkr .chips{flex-wrap:nowrap}.pkr .chips button{flex:1 1 0;padding:4px 2px}.pkr>span{display:flex;align-items:center;gap:6px}.pkr>span i{width:18px;height:18px;border-radius:5px}
input[type=range]{width:100%;height:44px;accent-color:var(--hh);margin:0}
.qp{width:100%;height:100%;display:grid;grid-template-rows:auto minmax(0,1fr);gap:8px;place-items:stretch}.qp>p{margin:0;text-align:center;font-size:clamp(1.15rem,3.6vh,2.2rem);line-height:1.5;text-wrap:balance}.qp>div{container-type:size;min-height:0;display:grid;grid-template:minmax(0,1fr)/minmax(0,1fr);place-items:center}
#qop.lg{grid-template-columns:repeat(2,minmax(0,1fr))!important}
@media(max-width:800px),(orientation:portrait){.pn{border-radius:24px}#quiz .rc.rc{min-height:17rem}#play:has(.dr) .rc,#drw .rc{min-height:min(100vw,26rem)}#use .rc,#rot .rc,#op .rc{min-height:17rem}}
@media(max-width:560px){.pn{padding:5px}.stp{gap:5px}.stp div{padding:4px 10px}.pkr .chips{gap:4px}}
'''
js=r'''const R=180,P=(r,d)=>{const t=d*Math.PI/180;return[+(r*Math.cos(t)).toFixed(2),+(-r*Math.sin(t)).toFixed(2)]},J=p=>p.join(' '),n360=x=>mod(x,360);
const sector=(r,s,a)=>a<=0?'':a>=360?`M${r} 0A${r} ${r} 0 1 0 ${-r} 0A${r} ${r} 0 1 0 ${r} 0Z`:`M0 0L${J(P(r,s))}A${r} ${r} 0 ${a>180?1:0} 0 ${J(P(r,s+a))}Z`;
const arc=(r,s,a)=>a>=360?sector(r,0,360):`M${J(P(r,s))}A${r} ${r} 0 ${a>180?1:0} 0 ${J(P(r,s+a))}`;
const rmk=(b,z=24)=>`M${J(P(z,b))}L${J(P(z*Math.SQRT2,b+45))}L${J(P(z,b+90))}`,rtp=(b,z=110)=>`<path class="rt" d="M0 0L${J(P(z,b))}L${J(P(z*Math.SQRT2,b+45))}L${J(P(z,b+90))}Z"/>`;
const ray=(d,L,c='ray')=>`<line class="${c}" x1="0" y1="0" x2="${P(L,d)[0]}" y2="${P(L,d)[1]}"/>`,rays=(s,a,L)=>ray(s,L)+ray(s+a,L)+'<circle class="vx" r="6.5"/>';
const tx=(r,d,t,f,c='')=>`<text class="${c}" x="${P(r,d)[0]}" y="${P(r,d)[1]}" font-size="${f}">${t}</text>`;
const mk=(s,a,c='--ye',r=46,q)=>q&&a==90?`<path d="${rmk(s,28)}" fill="none" stroke="var(${c})" stroke-width="5"/>`:`<path d="${sector(r,s,a)}" fill="var(${c})" opacity=".28"/><path d="${arc(r,s,a)}" fill="none" stroke="var(${c})" stroke-width="5"/>`;
const svg=(vb,x,c='',l='角')=>`<svg viewBox="${vb}" class="${c}" role="img" aria-label="${l}">${x}</svg>`,pn=(...x)=>`<div class="pn">${x.join('')}</div>`;
const deg='°',vary=(v,L,lo=1,hi=360)=>shuffle([v,...shuffle([...new Set(L)].filter(x=>x!=v&&x>=lo&&x<=hi)).slice(0,3)]).map(x=>x+deg);
/* 量角器 */
const PRO=(()=>{let s=`<path class="pf" d="M${-R} 14V0A${R} ${R} 0 0 1 ${R} 0V14Z"/><path class="pl" d="M${36-R} 0A${R-36} ${R-36} 0 0 1 ${R-36} 0"/>`;for(let t=0;t<=180;t++){const l=t%10?(t%5?7:11):17,[a,b]=P(R,t),[c,d]=P(R-l,t);s+=`<line class="pt" x1="${a}" y1="${b}" x2="${c}" y2="${d}"/>`}
  for(let t=0;t<=180;t+=10){const o=P(R-27,t),i=P(R-49,t);s+=`<text class="lo" x="${o[0]}" y="${o[1]}">${180-t}</text><text class="li" x="${i[0]}" y="${i[1]}">${t}</text>`}
  return s+`<path d="M${-R} 0H${R}M0 0v-16" stroke="var(--prl)" stroke-width="2"/><circle r="5" fill="none" stroke="var(--hh)" stroke-width="2.5"/>`})();
const KNB=`<path d="M0 ${-R}v-16" stroke="var(--prl)" stroke-width="3"/><g class="kn"><circle class="halo" cy="${-R-28}" r="27"/><circle class="hdl" cy="${-R-28}" r="16"/></g>`;
const ringD=(o,s,a)=>`<path class="rg" d="${arc(o?R-27:R-49,s,a)}"/>`;
const ptIn=(sv,e)=>new DOMPoint(e.clientX,e.clientY).matrixTransform(sv.getScreenCTM().inverse());
function dragSv(sv,start,move){let on=null;sv.addEventListener('pointerdown',e=>{const p=ptIn(sv,e);on=start(p,e.target);if(!on)return;e.preventDefault();try{sv.setPointerCapture(e.pointerId)}catch(_){}if(on===1)move(p,on)});sv.addEventListener('pointermove',e=>{if(on)move(ptIn(sv,e),on)});['pointerup','pointercancel'].forEach(t=>sv.addEventListener(t,()=>on=null))}
const ROT4='<div class="rot4"><button class="btn" data-r="-10">↺ 10°</button><button class="btn" data-r="-1">↺ 1°</button><button class="btn" data-r="1">1° ↻</button><button class="btn" data-r="10">10° ↻</button></div>';
/* 可以拖、可以轉的量角器：S={x,y,r} */
function proTool(el,S,lock){const g=el.querySelector('.pg'),sv=el.querySelector('svg'),up=()=>g.setAttribute('transform',`translate(${S.x} ${S.y}) rotate(${S.r})`);up();if(lock)return up;const lim=v=>Math.max(-225,Math.min(225,v));
  dragSv(sv,(p,t)=>t.closest('.ryh')?null:t.closest('.kn')?{k:1}:t.closest('.pg')?{dx:p.x-S.x,dy:p.y-S.y}:null,(p,o)=>{if(o.k)S.r=Math.round(Math.atan2(p.y-S.y,p.x-S.x)*180/Math.PI+90);else{S.x=lim(p.x-o.dx);S.y=lim(p.y-o.dy);if(Math.hypot(S.x,S.y)<7)S.x=S.y=0}up()});
  el.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>{S.r+= +b.dataset.r;up()});return up}
/* 對好的位置：一邊在 b、角 a（逆時針），量小的那個角 */
const fitS=(b,a)=>{const s=a<=180?b:n360(b+a);return{x:0,y:0,r:mod(-s+180,360)-180}};
const T3=()=>GR==3,KN3=['比直角小','直角','比直角大'],KN=a=>a==0?'':a<90?'銳角':a==90?'直角':a<180?'鈍角':a==180?'平角':a<360?'大於 180° 的角':'周角',KC=a=>a<90?'--mh':a==90?'--ye':a<180?'--hh':a==180?'--ac':a<360?'--boxl':'--ok';
/* ---------- 圖形上的角 ---------- */
const NOT=[['curve','有一條邊是彎的，不是直直的邊，所以不是角。'],['open','兩條邊沒有碰在一起，沒有頂點，所以不是角。'],['round','尖尖的地方變成圓圓的，沒有頂點，所以不是角。']];
const polyOK=(pts)=>pts.map((p,i)=>{const n=pts.length,a=pts[(i+n-1)%n],b=pts[(i+1)%n],u=[a[0]-p[0],a[1]-p[1]],v=[b[0]-p[0],b[1]-p[1]];return Math.acos((u[0]*v[0]+u[1]*v[1])/Math.hypot(...u)/Math.hypot(...v))*180/Math.PI});
const rotP=(pts,d)=>pts.map(([x,y])=>{const t=d*Math.PI/180;return[x*Math.cos(t)-y*Math.sin(t),x*Math.sin(t)+y*Math.cos(t)]});
const SH=[[[-150,-90],[150,-90],[150,90],[-150,90]],[[-115,-115],[115,-115],[115,115],[-115,115]],[[-130,110],[130,110],[-130,-100]],[[-150,100],[150,100],[60,-90],[-150,-90]],[[-160,90],[90,90],[160,-90],[-90,-90]],[[-140,110],[140,110],[0,-132]],[[-120,140],[120,140],[120,-20],[0,-140],[-120,-20]],[[-170,80],[170,80],[90,-90],[-90,-90]],[[-70,-140],[70,-140],[150,0],[70,140],[-70,140],[-150,0]],[[-150,120],[130,120],[-40,-120]]];
const polyS=(pts,x='')=>`<path d="M${pts.map(p=>p.map(z=>z.toFixed(1)).join(' ')).join('L')}Z" fill="var(--ye)" fill-opacity=".22" stroke="var(--ink)" stroke-width="5" stroke-linejoin="round"/>${x}`;
const inA=(pts,i)=>{const n=pts.length,p=pts[i],an=q=>Math.atan2(-(q[1]-p[1]),q[0]-p[0])*180/Math.PI,a=an(pts[(i+n-1)%n]),b=an(pts[(i+1)%n]);let s=a,w=n360(b-a);if(w>180){s=b;w=360-w}return[s,w]};
const at=(p,x)=>`<g transform="translate(${p[0].toFixed(1)} ${p[1].toFixed(1)})">${x}</g>`;
/* ---------- 鐘面 ---------- */
const CP=(r,c)=>P(r,90-c),num=h=>mod(h,12)||12;
function clock(o){let g='<circle class="cf" r="172"/>';for(let i=0;i<60;i++){const a=CP(166,i*6),b=CP(i%5?159:150,i*6);g+=`<path d="M${J(a)}L${J(b)}" stroke="var(--mute)" stroke-width="${i%5?1.5:3.5}"/>`}
  for(let h=0;h<12;h++){const p=CP(130,h*30);g+=`<text x="${p[0]}" y="${p[1]}" font-size="${(o.hi||[]).includes(h)?31:25}" class="${(o.hi||[]).includes(h)?'hh':''}">${num(h)}</text>`}
  if(o.sp)for(let i=0;i<=o.c/30;i++)g+=`<path d="M0 0L${J(CP(100,(o.s+(o.cw?i:-i))*30))}" class="gy"/>`;
  const e=o.s*30+(o.cw?o.c:-o.c);if(o.arc&&o.c>0){const s=90-o.s*30,st=o.cw?s-o.c:s,E=CP(66,e),u=(e+(o.cw?0:180))*Math.PI/180,t=[Math.cos(u),Math.sin(u)],n=[Math.sin(e*Math.PI/180),-Math.cos(e*Math.PI/180)];
    g+=`<path d="${sector(66,st,o.c)}" fill="var(--ye)" opacity=".25"/><path d="${arc(66,st,o.c)}" fill="none" stroke="var(--ye)" stroke-width="7"/><path d="M${E[0]+t[0]*15} ${E[1]+t[1]*15}L${E[0]-t[0]*6+n[0]*12} ${E[1]-t[1]*6+n[1]*12}L${E[0]-t[0]*6-n[0]*12} ${E[1]-t[1]*6-n[1]*12}Z" fill="var(--ye)"/>`}
  const S=CP(92,o.s*30),H=CP(95,e);g+=`<path d="M0 0L${J(S)}" stroke="var(--mute)" stroke-width="8" stroke-linecap="round" stroke-dasharray="1 14"/>`+(o.nh?'':`<path d="M0 0L${J(H)}" stroke="var(--hh)" stroke-width="9" stroke-linecap="round"/>`)+'<circle r="9" fill="var(--ink)"/>';
  if(o.dg&&o.c){const m=CP(38,o.s*30+(o.cw?o.c:-o.c)/2);g+=`<text class="ol" x="${m[0]}" y="${m[1]}" font-size="24">${o.c}°</text>`}
  if(o.h)g+=`<g class="kn"><circle class="halo" cx="${H[0]}" cy="${H[1]}" r="26"/><circle class="hdl" cx="${H[0]}" cy="${H[1]}" r="15"/></g>`;return svg('-180 -180 360 360',g,'','鐘面')}
/* ---------- 單元 ---------- */
const readPr=(P,z,lz)=>{const s=P.s,a=P.a,o=P.o,cls=z>0?(o?'ro':'ri'):'',an=rays(s,a,212)+(z>0?ringD(o,P.m=='b'?s:o?s:0,a):''),bd=`<g class="${cls}">${PRO}${an}${z>8?tx(84,s+a/2,a+deg,30,'ol hh'):`<path d="${arc(34,s,a)}" fill="none" stroke="var(--ye)" stroke-width="6"/>`}</g>`,e=o?s:s+a,c=lz?P0(R-30,e):[0,0];
  return pn(svg('-222 -200 444 226',bd,'','量角器'),lz?svg(`${c[0]-58} ${c[1]-28} 116 56`,bd,'lens','放大的刻度'):'')},P0=P;
KIT.units={
op:{nm:()=>T3()?'張開角':'角的種類',show(){opNew()}},use:{nm:'量角器怎麼用',show(){usNew()}},drw:{nm:'畫一畫',show(){dwNew()}},tri:{nm:'三角板拼角',show(){trNew()}},rot:{nm:'轉指針',show(){roNew()}},
part:{nm:'找找角',modes:()=>[['w','是不是角'],['n','有幾個角'],['r','有幾個直角']],
  make(m){if(m=='w'){const y=Math.random()<.45,k=y?null:pick(NOT),a=5*rnd(5,28),b=15*rnd(0,23),L=[rnd(120,185),rnd(120,185)];return{id:m+y+a+b+(k?k[0]:''),m,y,k,a,b,L,ask:'這是不是一個角？',cho:['是角','不是角'],parts:[{a:y?'是角':'不是角'}],ok:y?'有一個頂點，和兩條直直的邊<br>邊的長短不一樣，也是角':k[1],wrong:()=>'角有一個頂點，和兩條直直的邊。再看看！'}}
    if(m=='n'){const n=rnd(3,6);let pts;do{const o=rnd(0,359);pts=Array.from({length:n},(_,i)=>P0(rnd(105,180),o+i*360/n+rnd(-14,14)))}while(polyOK(pts).some(x=>x>150||x<25));return{id:m+n+pts[0],m,pts,n,ask:'這個圖形有幾個角？',max:2,parts:[{a:n},' 個角'],q:shuffle([n,n+1,n-1,n+2]).map(x=>x+' 個'),qa:n+' 個',ok:`${n} 個頂點，${n} 個角，也有 ${n} 條邊`,wrong:()=>'一個尖尖的地方是一個角，每個都點一下。'}}
    const i=rnd(0,SH.length-1),pts=rotP(SH[i],pick([0,0,15,30,-20,45])),A=polyOK(pts),n=A.filter(x=>Math.abs(x-90)<.6).length;return{id:m+i+pts[0],m,pts,n,A,ask:'這個圖形有幾個直角？',max:2,parts:[{a:n},' 個直角'],q:shuffle([n,...[0,1,2,3,4].filter(x=>x!=n).slice(0,3)]).map(x=>x+' 個'),qa:n+' 個',ok:n?`有 ${n} 個角，和三角板的直角一樣大`:'沒有一個角，和三角板的直角一樣大',wrong:()=>'拿三角板的直角，每個角都比比看。'}},
  step(P,W){W.k++;return P.m=='w'?W.k==1?'先找頂點：兩條邊有沒有碰在一起？':'再看邊：兩條邊是不是都直直的？':P.m=='n'?W.k==1?P.wrong():'每一個塗色的地方，都是一個角。':W.k==1?P.wrong():'黃色虛線是三角板的直角，有沒有剛好疊合？'},
  draw(P,W,el){const z=W.done?9:W.k;if(P.m=='w'){const s=P.b,a=P.a,[p,q]=P.L,A=P0(p,s),B=P0(q,s+a),k=P.k&&P.k[0];let g;if(!k)g=(z>8?mk(s,a,'--mh',50):'')+ray(s,p)+ray(s+a,q);else if(k=='curve'){const c=P0(q*.75,s+a+(P.a>70?-34:34));g=ray(s,p)+`<path class="ray" fill="none" d="M0 0Q${J(c)} ${J(B)}"/>`}else if(k=='open'){const A1=P0(48,s),B1=P0(48,s+a);g=`<path class="ray" d="M${J(A1)}L${J(A)}M${J(B1)}L${J(B)}"/>`}else{const A1=P0(80,s),B1=P0(80,s+a);g=`<path class="ray" fill="none" d="M${J(A)}L${J(A1)}Q0 0 ${J(B1)}L${J(B)}"/>`}
      if(z&&k!='open'&&k!='round')g+='<circle r="9" fill="var(--hh)"/>';if(z&&(k=='open'||k=='round'))g+='<circle r="30" fill="none" stroke="var(--hh)" stroke-width="4" stroke-dasharray="8 7"/>';const C=[(A[0]+B[0])/2,(A[1]+B[1])/2];el.innerHTML=pn(svg('-200 -200 400 400',`<g transform="translate(${-C[0]*.7} ${-C[1]*.7})">${g}</g>`));return}
    let x='';P.pts.forEach((p,i)=>{const[s,w]=inA(P.pts,i);if(P.m=='n'){if(z>1)x+=at(p,mk(s,w,'--hh',34)+(z>8?tx(-30,s+w/2,i+1,30,'ol hh'):''))}else{if(z>8&&Math.abs(w-90)<.6)x+=at(p,`<path d="${rmk(s,26)}" fill="none" stroke="var(--hh)" stroke-width="6"/>`);else if(z>1&&z<9)x+=at(p,rtp(s,46))}});el.innerHTML=pn(svg('-215 -215 430 430',polyS(P.pts,x),'','圖形'))}},
cmp:{nm:'比大小',make(){const a=5*rnd(5,29),b=Math.random()<.22?a:Math.max(20,Math.min(150,a+pick([-1,1])*5*rnd(2,5))),lb=b<a||(b==a&&Math.random()<.5),A=a==b?'一樣大':a>b?'綠色角':'紅色角';return{id:a+'-'+b,a,b,LA:lb?115:200,LB:lb?200:112,t:pick([0,15,-10,30]),ask:'哪一個角比較大？',cho:['綠色角','紅色角','一樣大'],parts:[{a:A},a==b?'':' 比較大'].filter(x=>x),ok:a==b?'頂點對齊、一條邊疊好，另一條邊也疊在一起<br>兩個角一樣大':`疊起來，${A}的邊張開比較多<br>角的大小，和邊的長短沒有關係`,wrong:()=>'邊比較長，角不一定比較大。要看兩條邊張開多少。'}},
  step(P,W){W.k++;return W.k==1?'把兩個角疊起來：頂點對齊，一條邊疊好。':'另一條邊，哪一個張開比較多？'},
  draw(P,W,el){const f=(a,L,c)=>`<path d="${sector(40,0,a)}" fill="var(${c})" opacity=".3"/><path d="${arc(40,0,a)}M${J(P0(L,0))}L0 0L${J(P0(L,a))}" fill="none" stroke="var(${c})" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><circle class="vx" r="6"/>`,g=f(P.a,P.LA,'--mh'),r=f(P.b,P.LB,'--hh');
    el.innerHTML=W.k||W.done?pn(svg('-205 -215 420 250',P.LA>P.LB?g+r:r+g)):pn(svg('-205 -205 420 235',g),svg('-205 -205 420 235',`<g transform="rotate(${-Math.min(P.t,Math.max(0,170-P.b))})">${r}</g>`))}},
cls:{nm:'分分看',make(){const g4=GR==4,k=rnd(0,g4?3:2),a=k==0?5*rnd(4,15):k==1?90:k==2?5*rnd(21,33):180,nm=g4?['銳角','直角','鈍角','平角'][k]:KN3[k];return{id:k+'-'+a+(k==1?rnd(0,999):''),a,b:15*rnd(0,23),ask:g4?'這是什麼角？':'和直角比，這個角怎麼樣？',cho:g4?['銳角','直角','鈍角','平角']:['比直角小','和直角一樣大','比直角大'],parts:[{a:g4?nm:k==1?'和直角一樣大':nm}],ok:g4?`這個角是 ${a}°，${['比 90° 小，是銳角','剛好 90°，是直角','比 90° 大、比 180° 小，是鈍角','兩條邊成一直線，是平角'][k]}`:['比直角小的角，叫做銳角','和三角板的直角剛好疊合，是直角','比直角大的角，叫做鈍角'][k],wrong:()=>'拿三角板的直角疊上去，比比看。'}},
  step(P,W){W.k++;return W.k==1?'黃色虛線是三角板的直角。':P.a==180?'兩條邊變成一直線了。':'另一條邊在直角的裡面，還是外面？'},
  draw(P,W,el){const z=W.k||W.done;el.innerHTML=pn(svg('-215 -215 430 430',(z?rtp(P.b,130):'')+mk(P.b,P.a,W.done?KC(P.a):'--ac',54,W.done)+rays(P.b,P.a,200)+(W.done&&GR==4?tx(92,P.b+P.a/2,P.a+deg,34,'ol'):'')))}},
read:{nm:'讀刻度',modes:()=>[['a','邊對到 0'],['b','邊沒對到 0']],make(m){let a,s,o=Math.random()<.5?1:0;const f=()=>Math.random()<.6?5:1;if(m=='a'){do{const u=f();a=u*rnd(Math.ceil(15/u),Math.floor(165/u))}while(Math.abs(a-90)<3);s=o?180-a:0;return{id:m+a+o,m,a,s,o,ask:'這個角是幾度？',max:3,parts:[{a},deg],q:vary(a,[180-a,a+10,a-10,180-a+10],5,175),qa:a+deg,ok:`${o?'左':'右'}邊的邊對到${o?'外':'內'}圈的 0<br>沿著${o?'外':'內'}圈讀，是 ${a}°`,wrong:v=>v[0]==180-a?`${v[0]} 是另一圈的數字。先找 0 在哪一邊，再沿著那一圈讀。`:Math.abs(v[0]-a)<10?'很接近了，再看清楚小格：一小格是 1°。':'先找 0 在哪一邊，再沿著那一圈讀。'}}
    a=5*rnd(5,24);s=5*rnd(3,Math.floor((165-a)/5));const lo=o?180-s-a:s,hi=lo+a,rg=o?'外':'內';return{id:m+a+s+o,m,a,s,o,ask:'這個角是幾度？',max:3,parts:[{a},deg],q:vary(a,[hi,lo,180-a,a+10,a-10],5,175),qa:a+deg,ok:`都看${rg}圈，兩條邊對到 ${lo} 和 ${hi}<br>${hi} − ${lo} = ${a}`,wrong:v=>v[0]==hi||v[0]==lo||v[0]==180-hi||v[0]==180-lo?'兩條邊都沒對到 0。同一圈的兩個數字，要相減。':'兩條邊都看同一圈，再把兩個數字相減。'}},
  step(P,W){W.k++;const r=P.o?'外':'內';return P.m=='a'?W.k==1?`先找 0：${P.o?'左':'右'}邊的邊，對到${r}圈的 0。`:`沿著${r}圈讀，看下面放大的刻度。`:W.k==1?`兩條邊都看${r}圈。`:`一條邊對到 ${P.o?180-P.s-P.a:P.s}，另一條邊是多少？兩個數字相減。`},
  draw(P,W,el){const z=W.done?9:W.k;el.innerHTML=readPr(P,z,z>1)}},
mea:{nm:'量一量',modes:()=>[['s','180° 以內'],['b','大於 180°'],['e','估一估']],make(m){const a=m=='b'?5*rnd(38,68):m=='e'?5*rnd(3,34):5*rnd(4,33),b=5*rnd(0,71),tol=m=='e'?10:2;return{id:m+a+b,m,a,b,S:{x:0,y:150,r:0},ask:m=='e'?'不用量角器，估估看大約幾度？':m=='b'?'黃色的角是幾度？':'用量角器量量看，是幾度？',max:3,parts:[...(m=='e'?['大約 ']:[]),{a},deg],chk:v=>Math.abs(v[0]-a)<=tol,q:m=='e'?vary(a,[a+30,a-30,a+50,a-50,180-a].filter(x=>Math.abs(x-a)>=25&&x<=175),5,175):vary(a,[360-a,180-a,a+10,a-10],5,350),qa:a+deg,
      ok:m=='e'?`量量看，是 ${a}°。差 10° 以內就很厲害`:m=='b'?`先量小的角，是 ${360-a}°<br>360° − ${360-a}° = ${a}°`:`對好了再讀，是 ${a}°（差 2° 以內都算對）`,
      wrong:v=>m=='e'?v[0]>a?`估太大了。先看它比直角${a>90?'大':'小'}多少。`:`估太小了。先看它比直角${a>90?'大':'小'}多少。`:m=='b'?Math.abs(v[0]-(360-a))<=2?`這是小的那個角。黃色的角，要用 360° 減 ${v[0]}°。`:'先量小的那個角，再用 360° 去減。':Math.abs(v[0]-(180-a))<=2?'這是另一圈的數字，讀反了。先找 0 在哪一邊。':'檢查看看：中心點對準頂點了嗎？0 度線貼著邊了嗎？'}},
  step(P,W){W.k++;if(P.m=='e')return W.k==1?'灰色虛線是 90° 和 180° 的位置。':'再加上 45° 和 135°，比較靠近哪一條？';if(W.k>1)P.S=fitS(P.b,P.a);return W.k==1?P.m=='b'?'大於 180° 的角，先量小的那個角。':'中心點對準頂點，0 度線貼著一條邊。':P.m=='b'?'量角器對好了。讀出小的角，再用 360° 去減。':'量角器對好了，從 0 那一圈開始讀。'},
  end(P,W){P.S=fitS(P.b,P.a)},
  draw(P,W,el){const z=W.done?9:W.k,e=P.m=='e',m=P.a<=180?P.a:360-P.a,tool=!W.q&&(!e||z>8)||z>8,g=mk(P.b,P.a,'--ye',42)+(e&&z&&z<9?[...(z>1?[45,135]:[]),90,180].map(k=>ray(P.b+k,200,'gy')+tx(218,P.b+k,k+deg,17,'mu')).join(''):'')+rays(P.b,P.a,205)+(z>8?tx(P.a>180?74:78,P.b+P.a/2,P.a+deg,30,'ol hh'):'');
    el.innerHTML=`<div class="pn${tool?' dr':''}">${svg('-240 -240 480 480',g+(tool?`<g class="pg${z>8?' ri':''}">${PRO}${z>8?ringD(0,0,m):KNB}</g>`:''),'','量角')}${tool&&z<9?ROT4:''}</div>`;if(tool)proTool(el,P.S,z>8)}},
calc:{nm:'算角度',modes:()=>[['s','合起來是平角'],['r','直角和周角'],['a','加和減']],make(m){let x,y=0,w,pt,ask,eq;if(m=='s'){x=5*rnd(4,32);w=180;ask='平角分成兩個角，？是幾度？'}else if(m=='r'){if(Math.random()<.5){x=5*rnd(3,15);w=90;ask='直角分成兩個角，？是幾度？'}else{do{x=5*rnd(8,30);y=5*rnd(8,30)}while(360-x-y<40);w=360;ask='三個角合成周角，？是幾度？'}}
    else if(Math.random()<.5){x=5*rnd(4,17);y=5*rnd(4,17);w=0;ask='兩個角合起來是幾度？'}else{w=5*rnd(14,34);x=5*rnd(4,w/5-4);ask=`整個角是 ${w}°，？是幾度？`}
    const add=!w,a=add?x+y:w-x-y,eqs=add?`${x} + ${y} = ${a}`:y?`${w} − ${x} − ${y} = ${a}`:`${w} − ${x} = ${a}`;return{id:m+x+'-'+y+'-'+w,m,x,y,w,a,add,ask,max:3,parts:[{a},deg],q:vary(a,add?[Math.abs(x-y),a+10,a-10,180-a]:[a+10,a-10,x+y,x,Math.abs(180-x-y)||a+20,a+5],5,355),qa:a+deg,ok:(w==180?'平角是 180°<br>':w==90?'直角是 90°<br>':w==360?'周角是 360°<br>':'')+eqs,wrong:v=>w==180?'平角是 180°，減掉知道的角。':w==90?'直角是 90°，減掉知道的角。':w==360?v[0]==x+y?'這是兩個角合起來。還要用 360° 去減。':'周角是 360°，減掉知道的兩個角。':add?'合起來，用加法。':'從整個角，減掉知道的角。'}},
  step(P,W){W.k++;return W.k==1?P.w==180?'平角是幾度？':P.w==90?'直角是幾度？':P.w==360?'周角是幾度？':P.wrong([0]):P.w==180||P.w==90||P.w==360?`是 ${P.w}°。${P.wrong([0])}`:P.ok.replace(/ = .*/,' = ？')},
  draw(P,W,el){const{x,y,w,a,add}=P,d=W.done,L=add?[[x,x+deg,'--mh'],[y,y+deg,'--ac']]:y?[[x,x+deg,'--mh'],[y,y+deg,'--ac'],[a,d?a+deg:'？','--hh']]:[[x,x+deg,'--mh'],[a,d?a+deg:'？','--hh']],t=add?a:w;let s=0,g=ray(0,200);L.forEach(([v,l,c],i)=>{const r=44+i*12;g+=mk(s,v,c,r)+ray(s+v,200)+tx(r+(v<30?70:46),s+v/2,l,v<30?25:31,'ol');s+=v});if(add&&d||(!add&&![90,180,360].includes(w)))g+=`<path d="${arc(158,0,t)}" fill="none" stroke="var(--ye)" stroke-width="5" stroke-dasharray="3 10" stroke-linecap="round"/>`+tx(182,t/2,t+deg,28,'ol');if(w==90)g+=`<path d="${rmk(0,30)}" fill="none" stroke="var(--ink)" stroke-width="3"/>`;
    el.innerHTML=pn(svg(w==360?'-215 -215 430 430':t<=90?'-40 -215 265 255':'-215 -215 430 255',g+'<circle class="vx" r="6.5"/>'))}},
turn:{nm:'旋轉角',modes:()=>[['d','轉了幾度'],['h','轉到哪裡']],make(m){const s=rnd(0,11),cw=Math.random()<.65,k=rnd(1,m=='h'?9:11),a=k*30,e=num(cw?s+k:s-k),d=cw?'順時針':'逆時針';return m=='d'?{id:m+s+cw+k,m,s,cw,c:a,ask:`指針從 ${num(s)} ${d}轉到 ${e}，轉了幾度？`,max:3,parts:[{a},deg],q:vary(a,[360-a,a+30,a-30,a+60],30,330),qa:a+deg,ok:`${d}走了 ${k} 大格<br>${k} × 30 = ${a}`,wrong:v=>v[0]==360-a&&k!=6?`這是${cw?'逆':'順'}時針轉的角度。要看${d}。`:`一大格是 30°。${d}走了幾大格？`}
      :{id:m+s+cw+k,m,s,cw,c:a,ask:`指針從 ${num(s)} ${d}轉 ${a}°，會指向幾？`,max:2,parts:['指向 ',{a:e}],q:shuffle([e,...[...new Set([num(cw?s-k:s+k),num(e+1),num(e-1),num(e+2)])].filter(x=>x!=e).slice(0,3)]).map(String),qa:String(e),ok:`${a} ÷ 30 = ${k}，走 ${k} 大格<br>從 ${num(s)} ${d}走到 ${e}`,wrong:()=>`一大格是 30°，${a}° 是幾大格？${cw?'順時針和時鐘轉的方向一樣。':'逆時針和時鐘轉的方向相反。'}`}},
  step(P,W){W.k++;return W.k==1?`鐘面一圈 360°，有 12 大格。${P.cw?'順時針和時鐘轉的方向一樣。':'逆時針和時鐘轉的方向相反。'}`:'一大格是 30°。'},
  draw(P,W,el){const z=W.done?9:W.k,h=P.m=='h',e=mod(P.cw?P.s+P.c/30:P.s-P.c/30,12);el.innerHTML=pn(clock({s:P.s,cw:P.cw,c:P.c,nh:h&&z<9,hi:h&&z<9?[P.s]:[P.s,e],arc:h?z>8:z>0,sp:z>1&&(!h||z>8),dg:z>8}))}},
quiz:{}};
/* ---------- 張開角／角的種類 ---------- */
const OP={a:60,m:'k',see:0,rt:0};
const opSnap=n=>{for(const s of T3()?[90]:[90,180,360])if(Math.abs(n-s)<3)return s;return n};
function opNew(){OP.see=0;OP.rt=0;let a;do a=T3()?pick([5*rnd(4,15),90,5*rnd(21,32)]):pick([5*rnd(4,15),90,5*rnd(21,33),180,5*rnd(40,66),360]);while(a==OP.a);OP.a=a;opUp()}
function opUp(){const a=OP.a,d=!T3()&&OP.m=='d',c=OP.see||d?KC(a):'--ac',h=P0(172,a);$('#opm').hidden=T3();$$('#opm button').forEach(b=>b.classList.toggle('on',b.dataset.m==OP.m));let g='';
  if(d){for(let i=0;i<360;i++){const l=i%10?(i%5?6:10):16;g+=`<path d="M${J(P0(190,i))}L${J(P0(190-l,i))}" stroke="var(--mute)" stroke-width="${i%10?1:2}"/>`}g+=`<path d="${sector(172,0,a)}" fill="var(--ye)" opacity=".4"/>`}
  g+=(OP.rt?rtp(0,120):'')+(a?d?'':mk(0,a,c,56,OP.see):'')+rays(0,a,172)+(d?'':`<text class="mu" x="-16" y="30" font-size="21">頂點</text><text class="mu" x="120" y="26" font-size="21">邊</text>`)+`<g class="kn"><circle class="halo" cx="${h[0]}" cy="${h[1]}" r="31"/><circle class="hdl" cx="${h[0]}" cy="${h[1]}" r="18"/></g>`;
  const o=$('#opp svg');if(o)o.innerHTML=g;else{$('#opp').innerHTML=svg('-212 -212 424 424',g);let q=0;dragSv($('#opp svg'),()=>1,p=>{if(Math.hypot(p.x,p.y)<12)return;const r=n360(Math.atan2(-p.y,p.x)*180/Math.PI);let n=OP.a+mod(r-OP.a+180,360)-180;n=opSnap(Math.round(Math.max(d&&0||1,Math.min(T3()?175:360,n))));if(n!=OP.a){OP.a=n;opUp()}})}
  $('#opr').textContent=T3()?OP.see?a==90?'直角':a<90?'銳角':'鈍角':'？':d?a+deg:OP.see?`${a}°　${KN(a)}`:a+deg;
  $('#opq').textContent=T3()?'拖動圓點。這個角比直角大，還是小？':d?'一圈平分成 360 份，1 份是 1 度':'拖動圓點。這個角叫什麼角？';
  setMsg('#opg',d?a==360?'360 個 1 度合起來，是周角。':`${a} 個 1 度合起來，是 ${a}°。`:!OP.see?T3()?'角有一個頂點、兩條邊。邊張開越多，角越大。':'先猜猜看，再按「看答案」。':T3()?a==90?'和三角板的直角一樣大。':a<90?'比直角小，叫做銳角。':'比直角大，叫做鈍角。':a<90?'比 90° 小，是銳角。':a==90?'剛好 90°，是直角。':a<180?'比 90° 大、比 180° 小，是鈍角。':a==180?'兩條邊成一直線，是平角，180°。':a<360?`比平角大、比周角小。另一邊的角是 ${360-a}°。`:'轉了一整圈，是周角，360°。');
  $('#opt').hidden=d;$('#opt').textContent=OP.rt?'收起直角':'放上直角';$('#ops').textContent=OP.see?'遮住答案':'看答案';$('#ops').hidden=$('#opn').hidden=d;$('#opd').hidden=!d;$('#opv').value=a}
$('#opm').onclick=e=>{const b=e.target.closest('button');if(!b)return;OP.m=b.dataset.m;OP.rt=0;$('#opp').innerHTML='';if(OP.m=='d')OP.a=1;opUp()};$('#opt').onclick=()=>{OP.rt=!OP.rt;opUp()};$('#ops').onclick=()=>{OP.see=!OP.see;if(T3())OP.rt=OP.see;opUp()};$('#opn').onclick=opNew;
$('#opv').oninput=e=>{OP.a=+e.target.value;opUp()};$('#opk').onclick=e=>{const b=e.target.closest('button');if(b){OP.a=+b.dataset.v;opUp()}};
/* ---------- 量角器怎麼用 ---------- */
const US={a:50,o:0,k:0};
function usNew(){let a;do a=5*rnd(5,31);while(a==US.a||a==90);US.a=a;US.o=1-US.o;US.k=0;usUp()}
function usUp(){const{a,o,k}=US,s=o?180-a:0,S=k==0?{x:70,y:-96,r:-28}:k==1?{x:0,y:0,r:-28}:{x:0,y:0,r:0};
  $('#usp').innerHTML=svg('-222 -222 444 250',mk(s,a,'--ye',34)+rays(s,a,212)+`<g class="${k>2?o?'ro':'ri':''}" style="transition:transform .8s" transform="translate(${S.x} ${S.y}) rotate(${S.r})">${PRO}</g>`+(k>2?ringD(o,o?s:0,a):'')+(k==1?'<circle r="16" fill="none" stroke="var(--hh)" stroke-width="5"/>':'')+(k==2?`<path d="M0 0H${o?-200:200}" stroke="var(--hh)" stroke-width="9" opacity=".6"/>`:'')+(k>3?tx(88,s+a/2,a+deg,34,'ol hh'):''),'','量角器');
  $$('#uss div').forEach((x,i)=>x.classList.toggle('on',i<k));const r=o?'外':'內',f=o?'左':'右';
  setMsg('#usm',['量角器要怎麼放，才能量這個角？','量角器中間的小圈，對準角的頂點。',`轉一轉，讓 0 度線貼著${f}邊的邊。`,`${f}邊的邊對到${r}圈的 0，沿著${r}圈讀。是幾度？`,`是 ${a}°。另一圈的 ${180-a} 不要讀喔！`][k]);$('#usb').disabled=!k;$('#usn').textContent=k<3?'下一步 →':k<4?'看答案':'換一個角 →'}
$('#usb').onclick=()=>{US.k--;usUp()};$('#usn').onclick=()=>{if(US.k>3)return usNew();US.k++;usUp()};
/* ---------- 畫一畫 ---------- */
const DW={a:60,b:0,c:30,S:null,k:0,done:0,m:'s'};
function dwNew(){let a;do a=DW.m=='b'?5*rnd(38,68):5*rnd(4,33);while(a==DW.a);const b=5*rnd(0,71);let c;do c=10*rnd(2,34);while(Math.abs(Math.min(c,360-c)-Math.min(a,360-a))<20||c==180);Object.assign(DW,{a,b,c,S:{x:0,y:150,r:0},k:0,done:0});setMsg('#dwg','拖動量角器對好，再拖圓點，把邊轉到正確的位置。');dwUp()}
const dwV=()=>DW.m=='b'?Math.max(DW.c,360-DW.c):Math.min(DW.c,360-DW.c);
function dwUp(){const{a,b,c,done:z}=DW,v=dwV(),st=v==c?b:n360(b+c),h=P0(205,b+c);$$('#dwm button').forEach(x=>x.classList.toggle('on',x.dataset.m==DW.m));$('#dwt').textContent=a+deg;
  $('#dwp').innerHTML=svg('-240 -240 480 480',`<g class="dwa">${mk(st,v,'--ye',42)}</g>`+rays(b,c,205)+(z?tx(v>180?74:78,st+v/2,v+deg,30,'ol hh'):'')+`<g class="pg">${PRO}${z?'':KNB}</g>`+(z?'':`<g class="ryh"><circle class="halo" cx="${h[0]}" cy="${h[1]}" r="30"/><circle class="hdl" cx="${h[0]}" cy="${h[1]}" r="17"/></g>`),'','畫角')+(z?'':ROT4);
  proTool($('#dwp'),DW.S,z);const sv=$('#dwp svg');if(!z)dragSv(sv,(p,t)=>t.closest('.ryh')?{r:1}:null,p=>{if(Math.hypot(p.x,p.y)<14)return;const c=n360(Math.round(Math.atan2(-p.y,p.x)*180/Math.PI)-DW.b);if(c==DW.c||c<2||c>358)return;DW.c=c;const v=dwV(),s=v==c?DW.b:n360(DW.b+c),h=P0(205,DW.b+c);sv.querySelector('.dwa').innerHTML=mk(s,v,'--ye',42);const L=sv.querySelectorAll('.ray')[1];L.setAttribute('x2',h[0]);L.setAttribute('y2',h[1]);sv.querySelectorAll('.ryh circle').forEach(q=>{q.setAttribute('cx',h[0]);q.setAttribute('cy',h[1])})});
  $('#dwo').textContent=z?'下一題 →':'畫好了';$('#dwh').hidden=!!z;$('#dwh').textContent=DW.k?'看答案':'提示'}
const dwFit=()=>{const t=Math.min(DW.a,360-DW.a);DW.S=DW.c<=180?{x:0,y:0,r:mod(-DW.b+180,360)-180}:{x:0,y:0,r:mod(180-DW.b+180,360)-180};return t};
$('#dwm').onclick=e=>{const b=e.target.closest('button');if(b){DW.m=b.dataset.m;dwNew()}};
$('#dwh').onclick=()=>{const t=dwFit();if(DW.k){DW.c=DW.c<=180?t:360-t;DW.done=1;setMsg('#dwg',`從 0 那一圈讀到 ${t}，${DW.m=='b'?`另一邊就是 360° − ${t}° = ${DW.a}°`:'把邊畫在這裡'}。`)}else{DW.k=1;setMsg('#dwg',DW.m=='b'?`量角器對好了。${DW.a}° 比 180° 大，先算 360° − ${DW.a}° = ${t}°，再畫 ${t}°。`:`量角器對好了。從 0 那一圈開始，找到 ${t}。`)}dwUp()};
$('#dwo').onclick=()=>{if(DW.done)return dwNew();const v=dwV(),a=DW.a;if(Math.abs(v-a)<=2){DW.done=1;dwFit();dwUp();setMsg('#dwg',`${YES()}<br>你畫的是 ${v}°`,'yes')}else setMsg('#dwg',Math.abs(v-(180-a))<=2?`你畫成 ${v}° 了，讀到另一圈了。`:`現在是 ${v}°，要再${v>a?'小':'大'}一點。`,'no')};
/* ---------- 三角板 ---------- */
const TR={a:45,b:60,op:'+',t:105,z:0};const PCS=[30,45,60,90];
function trNew(){let t;do t=pick([15,75,105,120,135,150,180,30,45,60]);while(t==TR.t);Object.assign(TR,{t,z:0});do{TR.a=pick(PCS);TR.b=pick(PCS);TR.op=pick(['+','-'])}while(trR()==t||!trR());setMsg('#trm','選兩片三角板，再選合起來或疊起來。');trUp()}
const trR=()=>TR.op=='+'?TR.a+TR.b:Math.abs(TR.a-TR.b);
const piece=(d,t,c)=>{const L=t==90?140:t==30?160:t==45?142:100,A=P0(L,d),B=P0(t==90?140:L/Math.cos(t*Math.PI/180),d+t);return`<path class="${c}" d="M0 0L${J(A)}L${J(B)}Z"/>${mk(d,t,c=='sq1'?'--mh':'--hh',30)}${tx(t<40?72:58,d+t/2,t+deg,23,'ol')}`};
function trUp(){const{a,b,op,t,z}=TR,r=trR();$('#trt').textContent=t+deg;[['#tra',a],['#trb',b],['#tro',op]].forEach(([q,v])=>$$(q+' button').forEach(x=>x.classList.toggle('on',x.dataset.v==v)));
  let g='<path d="M-205 0H205" stroke="var(--line)" stroke-width="3"/>';g+=op=='+'?piece(0,a,'sq1')+piece(a,b,'sq2'):a>=b?piece(0,a,'sq1')+piece(0,b,'sq2'):piece(0,b,'sq2')+piece(0,a,'sq1');const s=op=='+'?0:Math.min(a,b);if(r)g+=`<path d="${arc(172,s,r)}" fill="none" stroke="var(--ye)" stroke-width="7" stroke-linecap="round"/>`+tx(196,s+r/2,z?r+deg:'？',30,'ol');$('#trp').innerHTML=pn(svg('-222 -226 444 262',g+'<circle class="vx" r="6.5"/>','','三角板')).replace('<div class="pn">','').replace(/<\/div>$/,'');$('#tro2').textContent=z?'換一題 →':'檢查';$('#trh').hidden=!!z}
['a','b','o'].forEach(k=>$('#tr'+k).onclick=e=>{const b=e.target.closest('button');if(!b)return;if(k=='o')TR.op=b.dataset.v;else TR[k]=+b.dataset.v;TR.z=0;setMsg('#trm','');trUp()});
const trS=()=>TR.op=='+'?`${TR.a} + ${TR.b} = ${trR()}`:`${Math.max(TR.a,TR.b)} − ${Math.min(TR.a,TR.b)} = ${trR()}`;
$('#tro2').onclick=()=>{if(TR.z)return trNew();if(trR()==TR.t){TR.z=1;trUp();setMsg('#trm',`${YES()}<br>${trS()}`,'yes')}else setMsg('#trm',`${trS()}，還不是 ${TR.t}°。`,'no')};
$('#trh').onclick=()=>{const L=[];PCS.forEach(a=>PCS.forEach(b=>['+','-'].forEach(o=>{const v=o=='+'?a+b:a-b;if(v==TR.t)L.push([a,b,o])})));[TR.a,TR.b,TR.op]=pick(L);TR.z=1;trUp();setMsg('#trm',`${trS()}${L.length>1?'<br>還有別的拼法喔！':''}`)};
/* ---------- 轉指針 ---------- */
const RO={s:0,cw:true,c:0,t:90,z:0,k:0};
function roNew(){let t;do t=30*rnd(1,12);while(t==RO.t);Object.assign(RO,{s:rnd(0,11),cw:Math.random()<.6,c:0,t,z:0,k:0});setMsg('#rom','拖動指針轉轉看。');roUp()}
function roUp(){const o=RO,d=o.cw?'順時針':'逆時針',e=mod(o.cw?o.s+o.c/30:o.s-o.c/30,12);$('#roq').textContent=`從 ${num(o.s)} 開始，${d}轉`;$('#rot1').textContent=o.t+deg;$('#rop').innerHTML=clock({s:o.s,cw:o.cw,c:o.c,arc:1,h:!o.z,dg:o.z,sp:o.k,hi:[o.s,e]});$('#roo').textContent=o.z?'下一題 →':'轉好了';$('#roh').hidden=!!o.z;$('#roh').textContent=o.k?'看答案':'提示'}
{const b=$('#rop');let on=0;const mv=e=>{const p=ptIn(b.querySelector('svg'),e);if(Math.hypot(p.x,p.y)<16)return;const o=RO,r=Math.round(n360(Math.atan2(p.x,-p.y)*180/Math.PI)/30)*30,cur=n360(o.s*30+(o.cw?o.c:-o.c));let d=mod(r-cur+180,360)-180;if(!o.cw)d=-d;if(d==-180)d=180;const n=Math.max(0,Math.min(360,o.c+d));if(n!=o.c){o.c=n;setMsg('#rom','');roUp()}};
  b.addEventListener('pointerdown',e=>{if(RO.z)return;e.preventDefault();on=1;try{b.setPointerCapture(e.pointerId)}catch(_){}mv(e)});b.addEventListener('pointermove',e=>{if(on)mv(e)});['pointerup','pointercancel'].forEach(t=>b.addEventListener(t,()=>on=0))}
$$('[data-ro]').forEach(b=>b.onclick=()=>{if(RO.z)return;RO.c=Math.max(0,Math.min(360,RO.c+ +b.dataset.ro));setMsg('#rom','');roUp()});
const roEnd=y=>{RO.c=RO.t;RO.z=1;roUp();setMsg('#rom',(y?YES()+'<br>':'')+(RO.t==360?'轉一整圈，是周角 360°，回到原來的地方':`走 ${RO.t/30} 大格，${RO.t/30} × 30 = ${RO.t}${RO.t==180?'，是平角':''}`),y?'yes':'')};
$('#roh').onclick=()=>{if(RO.k)return roEnd(0);RO.k=1;roUp();setMsg('#rom',`一大格是 30°。${RO.t}° 是幾大格？`)};$('#roo').onclick=()=>{if(RO.z)return roNew();if(RO.c==RO.t)return roEnd(1);setMsg('#rom',RO.c?`你轉了 ${RO.c/30} 大格，是 ${RO.c}°。`:'先轉轉看指針。','no')};
/* ---------- 闖關 ---------- */
KIT.tabs={3:['op','part','cmp','cls','quiz'],4:['op','use','read','mea','drw','cls','tri','calc','rot','turn','quiz']};
KIT.quiz={3:[['part.w','是不是角'],['part.n','有幾個角'],['part.r','有幾個直角'],['cmp.','比大小'],['cls.','和直角比']],4:[['cls.','角的種類'],['read.a','讀刻度'],['read.b','邊沒對到 0'],['mea.e','估一估'],['calc.s.r.a','算角度'],['turn.d.h','旋轉角']]};
KIT.makeQ=t=>{const[u,...m]=t.split('.'),U=KIT.units[u];let p;do p=U.make(pick(m));while(p.q&&p.q.length<3);const lay=(el,w)=>{el.innerHTML=`<div class="qp"><p>${p.ask}</p><div></div></div>`;const X={k:w?3:0,done:w,q:1};if(w&&U.end)U.end(p,X);U.draw(p,X,el.querySelector('.qp>div'))};
  return{tx:p.id+p.ask,opts:p.q||p.cho,ans:p.qa||p.parts.find(x=>x.a!=null).a,keep:!!p.cho,ex:p.ok,show:el=>lay(el,false),pic:el=>lay(el,true)}};
'''
A=lambda *b:'<div class="acts">'+''.join(f'<button class="btn{" pri" if p else ""}" id="{i}">{t}</button>' for i,t,p in b)+'</div>'
M=lambda i:f'<div class="msg" id="{i}"><span></span></div>'
PC=lambda i:f'<div class="chips" id="{i}">'+''.join(f'<button data-v="{v}">{v}°</button>' for v in(30,45,60,90))+'</div>'
sec=f'''
<section id="op" class="stage"><div class="rc"><div class="pn dr" id="opp"></div></div><div class="rp"><div class="chips ct" id="opm"><button data-m="k">角的種類</button><button data-m="d">1 度有多大</button></div><div class="ask" id="opq"></div><div class="rd" id="opr"></div>{M('opg')}<div id="opd"><input type="range" id="opv" min="0" max="360" aria-label="幾度"><div class="chips ct" id="opk"><button data-v="1">1°</button><button data-v="10">10°</button><button data-v="90">90°</button><button data-v="180">180°</button><button data-v="360">360°</button></div></div>{A(('opt','放上直角',0),('ops','看答案',1),('opn','換一個',0))}</div></section>
<section id="use" class="stage"><div class="rc"><div class="pn" id="usp"></div></div><div class="rp"><div class="stp" id="uss"><div><i>1</i>中心點對準頂點</div><div><i>2</i>0 度線貼著一條邊</div><div><i>3</i>從 0 那一圈開始讀</div><div><i>4</i>讀出角度</div></div>{M('usm')}{A(('usb','← 上一步',0),('usn','下一步 →',1))}</div></section>
<section id="drw" class="stage"><div class="rc"><div class="pn dr" id="dwp"></div></div><div class="rp"><div class="chips ct" id="dwm"><button data-m="s">180° 以內</button><button data-m="b">大於 180°</button></div><div class="ask">畫出這個角</div><div class="rd" id="dwt"></div>{M('dwg')}{A(('dwh','提示',0),('dwo','畫好了',1))}</div></section>
<section id="tri" class="stage"><div class="rc"><div class="pn" id="trp"></div></div><div class="rp"><div class="ask">用兩片三角板拼出</div><div class="rd" id="trt"></div><div class="pkr"><span><i style="background:var(--mh)"></i>綠色</span>{PC('tra')}<span><i style="background:var(--hh)"></i>紅色</span>{PC('trb')}<span>怎麼拼</span><div class="chips" id="tro"><button data-v="+">合起來</button><button data-v="-">疊起來</button></div></div>{M('trm')}{A(('trh','看答案',0),('tro2','檢查',1))}</div></section>
<section id="rot" class="stage"><div class="rc"><div class="pn dr" id="rop"></div></div><div class="rp"><div class="ask" id="roq"></div><div class="rd" id="rot1"></div>{M('rom')}<div class="acts"><button class="btn" data-ro="-30">退一大格</button><button class="btn" data-ro="30">轉一大格</button></div>{A(('roh','提示',0),('roo','轉好了',1))}</div></section>'''
C=lambda a,b,c:f'<div><b>{a}</b><p>{b}</p><small>對應：{c}</small></div>'
cg=C('三年級 S-3-1（同 N-3-13）','角與角度：以具體操作為主。初步認識角和角度。角度的直接比較與間接比較。認識直角。','張開角、找找角、比大小、分分看')+C('四年級 S-4-1（同 N-4-10）','角度：「度」。量角器的操作。實測、估測與計算。以角的合成認識 180 度到 360 度之間的角度。「平角」、「周角」。指定角度作圖。','角的種類、量角器怎麼用、讀刻度、量一量、畫一畫、三角板拼角、算角度')+C('四年級 S-4-2','解題：旋轉角：以具體操作為主，並結合計算。以鐘面為模型。「順時針」、「逆時針」。','轉指針、旋轉角')+'<div><b>學習表現</b><p>n-Ⅱ-9、s-Ⅱ-4</p></div>'
icon='<svg class="ic" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="26" fill="var(--soft)"/><path d="M14 39h29M14 39 35 17" stroke="var(--mh)" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M28 39a14 14 0 0 0-4.3-10" stroke="var(--hh)" stroke-width="4" fill="none"/></svg>'
liang=lambda s:s.replace('量','量\U000E01E1')
if __name__=='__main__':
    build(D+'/angles/index.html','角度與量角器','國小三、四年級數學互動教學網頁「角度與量角器」。三年級認識角和直角、比大小；四年級量角器、讀刻度、量角、畫角、三角板拼角、角度計算與旋轉角，還有分組闖關，適合投影與平板。',icon,'ag2-',[3,4],css,liang(js),liang(sec),liang(cg))
