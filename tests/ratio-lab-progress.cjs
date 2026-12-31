const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const inputs=['src/kit/rt2.py','new/ratio.html'];
for(const name of inputs){
 const file=fs.readFileSync(path.join(__dirname,'..',name),'utf8');
 const block=file.slice(file.indexOf('/* ---------- 果汁實驗室 ---------- */'),file.indexOf('/* ---------- 比的配對 ---------- */'));
 assert.ok(block.includes('const LB='));
 const fields={},$=key=>fields[key]??=( {innerHTML:'',textContent:'',disabled:false} );
 let self=true,msg='';
 const scope=vm.createContext({$,SELF:()=>self,setMsg:(_,v)=>{msg=v},setTL(){},sv:()=>'',tx:()=>'',cup:()=>'',jug:()=>'',Sm:(j,w)=>[j,w],rs:(j,w)=>j+':'+w,gc:()=>1,NB:x=>x,fq:(a,b)=>a+'/'+b,KIT:{ot:x=>x}});
 const run=code=>vm.runInContext(code,scope);run(block);const next=()=>$('#lbt').onclick();
 const set=(j,w)=>run('LB.j='+j+';LB.w='+w+';lab()');
 run('lab()');assert.equal(run('LB.t'),0);assert.equal($('#lbt').disabled,true);
 next();assert.equal(run('LB.t'),0);
 const solutions=[[2,3],[4,6],[3,6],[3,4],[3,9],[2,1],[6,10]];
 for(let i=0;i<solutions.length;i++){
   assert.equal(run('LB.t'),i);assert.equal($('#lbt').disabled,true);
   next();assert.equal(run('LB.t'),i);
   set(...solutions[i]);assert.equal($('#lbt').disabled,false);assert.equal(run('LB.done.size'),i+1);
   assert.ok(msg.includes('已完成 '+(i+1)+' / 7'));
   if(i===0){$('#lbz').onclick();assert.equal(run('LB.done.size'),1);assert.equal($('#lbt').disabled,false);}
   next();
 }
 assert.equal(run('LB.done.size'),0);assert.equal(run('LB.t'),0);
 self=false;run('lab()');assert.equal($('#lbt').disabled,false);
 next();assert.equal(run('LB.t'),1);assert.equal(run('LB.done.size'),0);
 console.log('PASS:',name,'7 student tasks, completion/restart, reset and teacher skip');
}
