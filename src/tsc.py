# 檢查練習三段：升段、退段、填空算式對不對、說說看、版面有沒有超出
import re,sys
from playwright.sync_api import sync_playwright as S
s=open('/home/claude/proto/speed.html').read();s=s.replace("const W={id","const W=window.W={id").replace("const SS={i","const SS=window.SS={i").replace("RND5=5,SS={i","RND5=5,SS=window.SS={i").replace("const Y={P","const Y=window.Y={P").replace("KIT.quiz={6","window.KK=KIT;KIT.quiz={6")
open('/home/claude/t_s.html','w').write(s)
def ev(line):
    a=line.replace('×','*').replace('÷','/').replace('公尺','').replace('公里','').replace('小時','').replace('分鐘','').replace('秒','')
    if '分鐘 =' in line: return True
    if '：' in a: a=a.split('：')[1]
    l,r=a.split('=');return abs(eval(l)-eval(r))<.006
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def P(mode,w=1280,h=720):
        c=b.new_context(viewport={'width':w,'height':h});c.add_init_script(f"if(!localStorage.getItem('dora-mode'))localStorage.setItem('dora-mode','{mode}')");q=c.new_page();q.er=[];q.on('pageerror',lambda e:q.er.append(e.message));q.goto('file:///home/claude/t_s.html',wait_until='domcontentloaded');q.wait_for_timeout(350);return q
    st=lambda q:q.evaluate("({lv:W.lv,ty:W.mode,st:SS.st,end:SS.end,bl:W.P.bl.map(x=>String(x.a)),np:!!W.P.np,cv:!!document.querySelector('#pic canvas'),hlp:document.querySelector('#hlp').hidden?'':document.querySelector('#hlp').textContent})")
    OV=[]
    def fit(q,t):
        r=q.evaluate("()=>{const H=innerWidth>900&&innerWidth>innerHeight;return [...document.querySelectorAll('.stage.on .rp>*')].filter(e=>e.offsetParent&&(H&&e.getBoundingClientRect().bottom>innerHeight+1||e.scrollWidth>e.clientWidth+3)).map(e=>e.id||e.className)}")
        if r: OV.append((t,r))
    def right(q):
        for i,a in enumerate(st(q)['bl']):
            q.evaluate(f"document.querySelector('#eqn .cell[data-i=\"{i}\"]').click()");q.keyboard.type(a)
        fit(q,'fill');q.click('#ok');assert 'yes' in q.get_attribute('#msg','class'),(q.inner_text('#ask'),st(q),q.inner_text('#msg'))
        t=q.inner_text('#eqn')
        if st(q)['lv']==1:
            for l in q.evaluate("[...(document.querySelectorAll('#eqn .eln').length?document.querySelectorAll('#eqn .eln'):[document.querySelector('#eqn')])].map(x=>x.textContent)"): assert ev(l.replace('\xa0',' ')),l
        fit(q,'done')
    def wrong(q):
        for _ in range(2):
            for i,a in enumerate(st(q)['bl']): q.evaluate(f"document.querySelector('#eqn .cell[data-i=\"{i}\"]').click()");q.keyboard.type('9871')
            q.click('#ok');fit(q,'wrong');assert len(q.inner_text('#msg'))>4
        q.click('#padb');fit(q,'wdone')
    def say(q):
        assert q.is_visible('#say');fit(q,'say');q.click('#syn');assert '空格' in q.inner_text('#sym')
        n=q.evaluate("Y.bl.length")
        # 先全部選錯的順序，再選對
        for _ in range(n):q.evaluate("document.querySelector('#syb button:not(:disabled)').click()")
        q.click('#syn')
        if '很清楚' not in q.inner_text('#sym'):
            assert '不對' in q.inner_text('#sym');fit(q,'sayw')
            for i in range(n):
                q.evaluate("()=>{const i=Y.v.indexOf(-1);if(i<0)return;const j=Y.b.indexOf(Y.bl[i]);const k=Y.v.indexOf(j);if(k>=0){document.querySelectorAll('#syt .slot')[k].click()}document.querySelectorAll('#syb button')[j].click()}")
            for _ in range(6):
                q.evaluate("()=>{for(let i=0;i<Y.bl.length;i++){const j=Y.b.indexOf(Y.bl[i]);if(Y.v[i]!=j){Y.v[i]=j}}document.querySelector('#syn').textContent}")
            q.click('#syn')
        assert '很清楚' in q.inner_text('#sym'),q.inner_text('#sym');fit(q,'sayd')
    if len(sys.argv)<2:
        # 全對的學生：每種 6 題就會了
        q=P('self')
        for t in('vdt','ratio'):
            q.evaluate(f"location.hash='go-{t}'");q.wait_for_timeout(120);T=q.evaluate(f"KK.units.{t}.modes().map(x=>x[0])")
            for r in range(3):
              for m in T:
                lv=[];n=0
                while True:
                    s1=st(q);assert s1['ty']==m or r,(s1,m);lv.append(s1['lv']);assert (s1['lv']==3)==s1['cv'],s1;assert (s1['hlp']!='')==(s1['lv']<3);right(q);n+=1
                    if q.inner_text('#ok').startswith('說說看'):break
                    q.click('#ok')
                q.click('#ok');say(q);q.click('#syn');assert q.is_visible('#sumr');fit(q,'sum');last=q.inner_text('#sumh')+'｜'+q.inner_text('#sumn')
                if r==0:print(t,m,lv,last)
                q.wait_for_timeout(20)
                if r==0 and m!=T[-1]: q.click('#sumn')
                else:
                    x=T[(T.index(m)+1)%len(T)];q.click(f'#sump [data-ty={x}]')
                q.wait_for_timeout(60)
        print('存檔',q.evaluate("localStorage.getItem('dora-prog')"))
        # 一直錯的學生
        q=P('self');q.evaluate("location.hash='go-ratio'");q.wait_for_timeout(150);lv=[]
        right(q);q.click('#ok');right(q);q.click('#ok');lv.append(st(q)['lv'])
        while True:
            wrong(q);n=q.inner_text('#msg').split('\n')[-1]
            if q.inner_text('#ok').startswith('說說看'):break
            q.click('#ok');lv.append(st(q)['lv'])
        q.click('#ok');say(q);q.click('#syn');print('一直錯',lv,n,q.inner_text('#sumh'),q.inner_text('#sump').split('\n')[:3])
        # 第三段用提示不算
        q=P('self');q.evaluate("location.hash='go-vdt'");q.wait_for_timeout(150)
        for _ in range(4): right(q);q.click('#ok')
        assert st(q)['lv']==3;q.click('#hint');a=st(q)['cv'];q.click('#hint');fit(q,'l3h');right(q);print('用提示',a,st(q),q.inner_text('#msg').split('\n')[-1])
        # 老師
        q=P('class')
        for t in('vdt','ratio'):
            q.evaluate(f"location.hash='go-{t}'");q.wait_for_timeout(120)
            for m in q.evaluate(f"KK.units.{t}.modes().map(x=>x[0])"):
                q.click(f'#modes [data-m={m}]')
                for l in(1,2,3):
                    q.click(f'#lvs [data-l="{l}"]')
                    for _ in range(4):
                        fit(q,f'c{t}{m}{l}');k=0
                        while not q.evaluate("W.done"):q.click('#ok');k+=1
                        assert k==(len(st(q)['bl']) if l==1 else 1),(k,l);fit(q,f'c{t}{m}{l}d');q.click('#ok')
                while not q.evaluate("W.done"):q.click('#ok')
                q.click('#hint');assert q.is_visible('#say');fit(q,'csay');q.click('#syc');assert q.evaluate("Y.v.every((j,i)=>Y.b[j]==Y.bl[i])");q.click('#syn');assert q.is_visible('#play')
        q.click('#set summary');q.evaluate("document.querySelector('#set').open=false");q.evaluate("location.hash='go-cmp'");q.wait_for_timeout(100);print('別的主題沒有三段',q.is_hidden('#lvs'),'err',q.er)
        print('超出',OV[:10])
