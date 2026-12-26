import fr,sys
from playwright.sync_api import sync_playwright as S
J="""()=>{const st=document.querySelector('.stage.on'),rp=st.querySelector(':scope>.rp');if(!rp)return null;const v=[...rp.children].filter(e=>e.offsetParent&&e.getBoundingClientRect().height>0);const P=st.getBoundingClientRect().bottom;const o=Math.round(v.at(-1).getBoundingClientRect().bottom-P);let lap=0;for(let i=1;i<v.length;i++)lap=Math.max(lap,v[i-1].getBoundingClientRect().bottom-v[i].getBoundingClientRect().top);const k=document.querySelector('#keys button').getBoundingClientRect().height;const zz=rp.querySelector('.msg span');const wide=rp.scrollWidth-rp.clientWidth;return {o,lap:Math.round(lap),k:Math.round(k),z:+rp.style.getPropertyValue('--z')||1,w:wide}}"""
bad=0;mz=1;mk=99
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in [tuple(map(int,x.split('x'))) for x in sys.argv[1:]]:
        for zy in(0,1):
            c=b.new_context(viewport={'width':w,'height':h});c.add_init_script("localStorage.setItem('dora-mode','self')");fr.on(c);q=c.new_page();er=[];q.on('pageerror',lambda e:er.append(e.message));q.goto('file:///home/claude/t_s.html#go-vdt',wait_until='domcontentloaded');q.wait_for_timeout(350)
            if zy:q.evaluate("document.querySelector('#zyb').click()");q.wait_for_timeout(200)
            R=[]
            def ck(tag):
                global mz,mk
                q.wait_for_timeout(25);v=q.evaluate(J)
                if not v:return
                mz=min(mz,v['z']);mk=min(mk,v['k'] or 99)
                if v['o']>-1 or v['lap']>3 or v['w']>1:R.append((tag,v))
            for t in q.evaluate("Object.keys(KK.units)"):
                if q.evaluate(f"!KK.units.{t}.make"):continue
                q.evaluate(f"location.hash='go-{t}'");q.wait_for_timeout(120)
                for ty in q.evaluate(f"(KK.units.{t}.modes?KK.units.{t}.modes():[['']]).map(x=>x[0])"):
                    for l in((1,2,3) if q.evaluate(f"!!KK.units.{t}.sc") else (0,)):
                        for k in range(1):
                            if l:q.evaluate(f"(()=>{{SS.ty='{ty}';SS.lv={l};SS.st=0;SS.i=0;SS.end='';ask()}})()")
                            else:q.evaluate("ask()")
                            ck((t,ty,l))
                            if q.evaluate("!W.P.cho"):
                                q.evaluate("W.v=W.P.bl.map(()=>'7');check()");ck((t,ty,l,'錯'))
                                q.evaluate("W.v=W.P.bl.map(()=>'7');check()");ck((t,ty,l,'錯2'));q.evaluate("hint()");ck((t,ty,l,'提示'))
                            if l==1 and q.evaluate("!!W.P.c2"):q.evaluate("ph2()");ck((t,ty,l,'選'))
                            q.evaluate("finish(true)");ck((t,ty,l,'對'))
                            if l:
                                q.evaluate("sayShow(W.P)");ck((t,ty,l,'說'));q.evaluate("document.querySelector('#syn').click()");ck((t,ty,l,'說2'));q.evaluate("location.hash='go-%s'"%t);pass
                                q.evaluate("Y.v=Y.bl.map(a=>Y.b.indexOf(a));document.querySelector('#syn').click()");ck((t,ty,l,'說好'));q.evaluate("document.querySelector('.tabs a[aria-current=page]').click()");q.wait_for_timeout(60)
            bad+=len(R);print(w,h,'注' if zy else '－',len(R),R[:5],er[:2]);c.close()
print('BAD',bad,'min zoom',mz,'min key',mk)
