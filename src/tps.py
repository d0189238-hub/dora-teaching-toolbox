import fr
from playwright.sync_api import sync_playwright as S
s=open('/home/claude/proto/'+__import__('os').environ.get('U','speed')+'.html').read();s=s.replace("const W={id","const W=window.W={id").replace("const E={id","const E=window.E={id");s=s.replace("KIT.quiz={6","window.KK=KIT;KIT.quiz={6");open('/home/claude/t_p.html','w').write(s)
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for mode in('class','self'):
        c=b.new_context(viewport={'width':1280,'height':720});c.add_init_script(f"localStorage.setItem('dora-mode','{mode}')");fr.on(c);q=c.new_page();er=[];q.on('pageerror',lambda e:er.append(e.message));q.goto('file:///home/claude/t_p.html',wait_until='domcontentloaded');q.wait_for_timeout(400);n=0;ov=[]
        def fit(t):
            r=q.evaluate("()=>{const s=document.querySelector('.stage.on').getBoundingClientRect();return [...document.querySelectorAll('.stage.on .rp>*')].filter(e=>e.offsetParent&&(e.getBoundingClientRect().bottom>innerHeight+1||e.scrollWidth>e.clientWidth+3)).map(e=>e.id||e.className)}")
            if r: ov.append((t,r))
        for t in q.evaluate("KK.tabs[6]"):
            q.evaluate(f"location.hash='see-{t}'");q.wait_for_timeout(120)
            for i in range(len(q.evaluate(f"KK.see.{t}"))):
                fit(f'see{t}{i}');sl=q.evaluate(f"(()=>{{const s=KK.see.{t}[E.i];return [s.cho,s.ans]}})()")
                if sl[0]: q.evaluate("a=>[...document.querySelectorAll('#seec button')].find(b=>b.dataset.v==a).click()",sl[1])
                else: q.click('#seen')
                fit(f'see{t}{i}o');n+=1;h=q.inner_text('#seen');q.click('#seen');q.wait_for_timeout(40)
            print(mode,t,'last btn',h,q.evaluate("location.hash"))
            for m in ([] if q.evaluate(f"!!KK.units.{t}.sc") else q.evaluate(f"KK.units.{t}.modes().map(x=>x[0])") if mode=='class' else ['']):
                q.evaluate(f"location.hash='see-{t}'");q.evaluate(f"location.hash='go-{t}'");q.wait_for_timeout(80)
                if m:q.click(f'#modes [data-m={m}]')
                for i in range(5):
                    a=q.evaluate("String(W.P.parts.find(z=>z.a!=null).a)");fit(f'go{t}{m}{i}')
                    if q.evaluate("!!W.P.cho"): q.evaluate("a=>[...document.querySelectorAll('#cho button')].find(b=>b.dataset.v==a).click()",a)
                    else:
                        L=q.evaluate("W.P.bl.map(x=>String(x.a))")
                        for z,y in enumerate(L):
                            if z: q.keyboard.press(' ')
                            q.keyboard.type(y)
                        q.click('#ok')
                    if 'yes' not in q.get_attribute('#msg','class'): print('BAD',t,m,a,q.inner_text('#msg'))
                    fit(f'go{t}{m}{i}d');q.click('#ok')
            if mode=='self' and q.is_visible('#sumr'): print(q.inner_text('#sumh'),q.evaluate("localStorage.getItem('dora-prog')")[:200])
        print(mode,'slides',n,'err',er,'ov',ov[:8])
        # race tasks
        q.evaluate("location.hash='do-race'");q.wait_for_timeout(200)
        if mode=='class': q.click('#tkb')
        for _ in range(2): q.click('#rcs [data-i="0"][data-d=".5"]')
        print(q.inner_text('#rcm').replace('\n','/'))
