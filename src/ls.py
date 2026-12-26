# 找出從標點開頭的行、被拆開的數字和比
import os,fr,sys
from playwright.sync_api import sync_playwright as S
J="""()=>{const out=[];for(const id of ['#seea','#seem','#ask','#msg','#hlp','#syt','#syq','#sym','#qask','#qfb','#seec','#cho']){const e=document.querySelector(id);if(!e||!e.offsetParent)continue;const w=document.createTreeWalker(e,5);let pr=null,s='';while(w.nextNode()){const n=w.currentNode;if(n.nodeType==1){if(n.tagName=='BR'||n.tagName=='BUTTON'&&!n.matches('.slot')){pr=null;s=''}else if(n.matches('.slot,.vfr')){pr={b:n.getBoundingClientRect()};pr.b={top:pr.b.bottom-24,height:24};s+='□'}continue}if(n.parentElement.closest('.vfr,.slot'))continue;for(let i=0;i<n.length;i++){const c=n.data[i];if(c.charCodeAt(0)>=0xD800&&c.charCodeAt(0)<0xE000)continue;const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+1);const b=r.getBoundingClientRect();if(!b.width)continue;if(pr&&b.top>pr.b.top+b.height*.7){if('，。？！、；：」）'.includes(c)||/[\\d:]/.test(c)&&/[\\d:×÷=]/.test(s.trim().slice(-1)))out.push([id,s.slice(-10)+'|'+n.data.slice(i,i+6)])}pr={b};s+=c}}}return out}"""
U=os.environ.get('U','speed');bad={}
s=open(f'/home/claude/t_s.html').read()
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in((1280,720),(1180,820),(820,1180),(390,844)):
        c=b.new_context(viewport={'width':w,'height':h});c.add_init_script("localStorage.setItem('dora-mode','self')");fr.on(c);q=c.new_page();q.goto('file:///home/claude/t_s.html',wait_until='domcontentloaded');q.wait_for_timeout(400);R=[]
        for t in q.evaluate("KK.tabs[6]"):
            q.evaluate(f"location.hash='see-{t}'");q.wait_for_timeout(80)
            for i in range(q.evaluate(f"KK.see.{t}.length")):
                for o in('false','true'):
                    q.evaluate(f"E.i={i};E.open={o};seeDraw()");R+=[(f'see {t}{i}',x) for x in q.evaluate(J)]
            q.evaluate(f"location.hash='go-{t}'");q.wait_for_timeout(80)
            for ty in q.evaluate(f"KK.units.{t}.modes().map(x=>x[0])"):
                for l in(1,2,3):
                    for k in range(3):
                        q.evaluate(f"(()=>{{SS.ty='{ty}';SS.lv={l};SS.st=0;SS.i=0;SS.end='';ask()}})()");R+=[(f'go {t}.{ty}{l}',x) for x in q.evaluate(J)]
                        q.evaluate("finish(true)");R+=[(f'ok {t}.{ty}{l}',x) for x in q.evaluate(J)]
                q.evaluate("sayShow(W.P)");R+=[(f'say {t}.{ty}',x) for x in q.evaluate(J)];q.evaluate("Y.v=Y.bl.map(a=>Y.b.indexOf(a));document.querySelector('#syn').click()");R+=[(f'say2 {t}.{ty}',x) for x in q.evaluate(J)];q.evaluate("document.querySelector('.tabs a[aria-current=page]').click()");q.wait_for_timeout(40)
        print(w,len(R));seen=set()
        for x in R:
            if x[0] not in seen and len(seen)<int(sys.argv[1] if len(sys.argv)>1 else 14):seen.add(x[0]);print('  ',x)
        c.close()
