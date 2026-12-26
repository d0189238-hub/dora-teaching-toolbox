# 檢查練習三段：升段、退段、填空算式對不對、說說看、版面有沒有超出
import re,sys,os
U=os.environ.get('U','speed')
from playwright.sync_api import sync_playwright as S
s=open(f'/home/claude/proto/{U}.html').read();s=s.replace('const E={id','const E=window.E={id');s=s.replace("const W={id","const W=window.W={id").replace("const SS={i","const SS=window.SS={i").replace("RND5=5,SS={i","RND5=5,SS=window.SS={i").replace("const Y={P","const Y=window.Y={P").replace("KIT.quiz={6","window.KK=KIT;KIT.quiz={6")
open('/home/claude/t_s.html','w').write(s)
def evr(line):
    line=re.sub('[\U000E0100-\U000E01EF]','',line);n=lambda x:[float(y) for y in re.findall(r'\d+(?:\.\d+)?',x)]
    if '=' in line:
        l,r=line.split('=')[:2];l=l.split('：')[-1]
        f=lambda z:eval(re.sub(r'[^\d.+*/()-]','',z.replace('×','*').replace('÷','/').replace('−','-')))
        if ' : ' in l or ' : ' in r:
            a,b=n(l)[-2:];c,d=n(r)[:2];return abs(a*d-b*c)<1e-6
        return abs(f(l)-f(r))<.006
    return True
def ev(line):
    if U=='ratio': return evr(line)
    line=re.sub('（.*?）','',line);a=line.replace('×','*').replace('÷','/').replace('−','-').replace('倍','').replace(' 時 ','').replace('公尺','').replace('公里','').replace('小時','').replace('分鐘','').replace('秒','').replace('分','')
    if '分鐘 =' in line or '=' not in line: return True
    if '：' in a: a=a.split('：')[1]
    l,r=a.split('=')
    try:return abs(eval(l)-eval(r))<.006
    except SyntaxError:print('EV',repr(line),a);return False
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def P(mode,w=1280,h=720):
        c=b.new_context(viewport={'width':w,'height':h});c.add_init_script(f"if(!localStorage.getItem('dora-mode'))localStorage.setItem('dora-mode','{mode}')");q=c.new_page();q.er=[];q.on('pageerror',lambda e:q.er.append(e.message));q.goto('file:///home/claude/t_s.html',wait_until='domcontentloaded');q.wait_for_timeout(350);return q
    st=lambda q:q.evaluate("({lv:W.lv,ty:W.mode,st:SS.st,end:SS.end,bl:W.P.bl.map(x=>String(x.a)),np:!!W.P.np,cv:!!document.querySelector('#pic canvas'),f3:!!W.P.wk.f3,ca:W.P.ca,c2:!!W.P.c2,ph:!!W.P.c2&&!!W.P.cho,cho:W.P.cho,hlp:document.querySelector('#hlp').hidden?'':document.querySelector('#hlp').textContent})")
    OV=[];nv=lambda x:re.sub('[\U000E0100-\U000E01EF]','',x)
    def fit(q,t):
        r=q.evaluate("()=>{const H=innerWidth>900&&innerWidth>innerHeight;return [...document.querySelectorAll('.stage.on .rp>*')].filter(e=>e.offsetParent&&(H&&e.getBoundingClientRect().bottom>innerHeight+1||e.scrollWidth>e.clientWidth+3)).map(e=>e.id||e.className)}")
        if r: OV.append((t,r))
    pickc=lambda q,a:q.evaluate("a=>[...document.querySelectorAll('#cho button')].find(b=>b.dataset.v==a).click()",a)
    def right(q):
        s0=st(q)
        if s0['cho'] is None:
            for i,a in enumerate(s0['bl']):
                q.evaluate(f"document.querySelector('#eqn .cell[data-i=\"{i}\"]').click()");q.keyboard.type(a)
            fit(q,'fill');q.click('#ok')
            if s0['c2']:assert st(q)['ph'] and q.is_visible('#cho') and q.is_visible('#eqn') and not q.evaluate("W.done");fit(q,'ph2');pickc(q,s0['ca'])
        else: fit(q,'cho');pickc(q,s0['ca'])
        assert 'yes' in q.get_attribute('#msg','class'),(q.inner_text('#ask'),st(q),q.inner_text('#msg'))
        t=q.inner_text('#eqn')
        if st(q)['lv']==1 and (s0['cho'] is None):
            for l in q.evaluate("[...(document.querySelectorAll('#eqn .eln').length?document.querySelectorAll('#eqn .eln'):[document.querySelector('#eqn')])].map(x=>{const c=x.cloneNode(true);c.querySelectorAll('.vf').forEach(f=>f.textContent=f.children[0].textContent+'/'+f.children[2].textContent);return c.textContent})"): assert ev(l.replace('\xa0',' ')),l
        fit(q,'done')
    def wrong(q):
        s0=st(q)
        if s0['cho'] is not None:
            for a in s0['cho']:
                if a!=s0['ca']:pickc(q,a);fit(q,'wcho')
            return pickc(q,s0['ca'])
        for _ in range(2):
            for i,a in enumerate(st(q)['bl']): q.evaluate(f"document.querySelector('#eqn .cell[data-i=\"{i}\"]').click()");q.keyboard.type('9871')
            q.click('#ok');fit(q,'wrong');assert len(q.inner_text('#msg'))>4
        q.click('#padb');fit(q,'wdone')
    def say(q):
        assert q.is_visible('#say');fit(q,'say');q.click('#syn');assert '空格' in nv(q.inner_text('#sym'))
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
        q=P('self');UN=q.evaluate("KK.tabs[6]")
        for t in UN:
            q.evaluate(f"location.hash='go-{t}'");q.wait_for_timeout(120);T=q.evaluate(f"KK.units.{t}.modes().map(x=>x[0])")
            for r in range(3):
              for m in T:
                lv=[];n=0
                while True:
                    s1=st(q);assert s1['ty']==m or r,(s1,m);lv.append(s1['lv']);assert (s1['lv']==3)==(s1['cv'] or s1['f3'] and s1['lv']==3),s1;assert (s1['hlp']!='')==(s1['lv']<3);right(q);n+=1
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
        q=P('self');q.evaluate("location.hash='go-'+KK.tabs[6][4]");q.wait_for_timeout(150);lv=[]
        right(q);q.click('#ok');right(q);q.click('#ok');lv.append(st(q)['lv'])
        while True:
            wrong(q);n=q.inner_text('#msg').split('\n')[-1]
            if q.inner_text('#ok').startswith('說說看'):break
            q.click('#ok');lv.append(st(q)['lv'])
        q.click('#ok');say(q);q.click('#syn');print('一直錯',lv,n,q.inner_text('#sumh'),q.inner_text('#sump').split('\n')[:3])
        # 第三段用提示不算
        q=P('self');q.evaluate("location.hash='go-'+KK.tabs[6][2]");q.wait_for_timeout(150)
        for _ in range(4): right(q);q.click('#ok')
        assert st(q)['lv']==3;q.click('#hint');a=st(q)['cv'];q.click('#hint');fit(q,'l3h');right(q);print('用提示',a,st(q),q.inner_text('#msg').split('\n')[-1])
        # 老師
        q=P('class')
        UN=q.evaluate('KK.tabs[6]')
        for t in UN:
            q.evaluate(f"location.hash='go-{t}'");q.wait_for_timeout(120)
            for m in q.evaluate(f"KK.units.{t}.modes().map(x=>x[0])"):
                q.click(f'#modes [data-m={m}]')
                for l in(1,2,3):
                    q.click(f'#lvs [data-l="{l}"]')
                    for _ in range(4):
                        fit(q,f'c{t}{m}{l}');k=0
                        while not q.evaluate("W.done"):q.click('#ok');k+=1
                        s2=st(q);assert k==((len(s2['bl'])+(1 if s2['c2'] else 0)) if l==1 else 1),(k,l,t,m);fit(q,f'c{t}{m}{l}d');q.click('#ok')
                while not q.evaluate("W.done"):q.click('#ok')
                q.click('#hint');assert q.is_visible('#say');fit(q,'csay');q.click('#syc');assert q.evaluate("Y.v.every((j,i)=>Y.b[j]==Y.bl[i])");q.click('#syn');assert q.is_visible('#play')
        q.click('#set summary');q.evaluate("document.querySelector('#set').open=false");print('err',q.er)
        print('超出',OV[:10])
