import json
from playwright.sync_api import sync_playwright
import re,sys,math
from fractions import Fraction as Fr
exec(open('/home/claude/tmd.py').read().split('def solve')[0].split('fitq=')[1].join(['fitq=','']))
fitq=fitq.replace(".ask,.eqn,.bd,.paper,.sheet,.msg,.big",".ask,.eqn,.bd,.paper,.sheet,.msg,.qp,.pn,.rd,.plc>div,.chn>div").replace(".paper,.sheet')&&",".paper,.sheet,.pn,.chn>div')&&")
s=open('/home/claude/dora-teaching-toolbox/speed/index.html').read();s=s.replace('const FR={','const FR=window.FR={').replace('return{tx:P.id','window.LP=P;return{tx:P.id').replace('const facesOf=','const facesOf=window.facesOf=').replace('hts=H=>','hts=window.hts=H=>');s=s.replace('const W={id','const W=window.W={id').replace('const Q={teams','const Q=window.Q={teams');open('/home/claude/t_sp.html','w').write(s)
U='file:///home/claude/t_sp.html'
cl=lambda t:t.replace('\U000E01E1','').replace('\n','').replace(' ','')
X="s=>({})"
T=lambda h:cl(re.sub('<[^>]+>','',h))
def st(x): return ('%.4f'%round(float(x),4)).rstrip('0').rstrip('.')
SEC={'秒速':1,'分速':60,'時速':3600}
def solve(a,P):
    a=re.sub(r'\s|&nbsp;','',a)
    n=[float(x) for x in re.findall(r'\d+(?:\.\d+)?',a)]
    W=lambda x,y:'一樣快' if abs(x-y)<1e-9 else '小安' if x>y else '小樂'
    if '誰比較快' in a:
        if '分速' in a: return W(n[0]/60,n[1])
        if '都跑' in a and '花了' in a: return W(n[0]/n[1],n[0]/n[2])
        if '都跑' in a: return W(n[1]/n[0],n[2]/n[0])
        return W(n[1]/n[0],n[3]/n[2])
    if '來回的平均' in a: return st(2*n[2]/(n[2]/n[0]+n[2]/n[1]))
    if '全程的平均' in a: return st((n[1]+n[3])/(n[0]+n[2]))
    if '相遇' in a: return st(n[0]/(n[1]+n[2]))
    if '追上' in a: return st(n[0]/(n[1]-n[2]))
    if '河水' in a: return st((n[0]+n[1] if '順著' in a else n[0]-n[1])*n[2])
    if '分鐘，前進多遠' in a: return st(n[0]*n[1]/60)
    m=re.match(r'(.速)([\d.]+)(公.)，是?(.速)是?多少(公.)',a)
    if m:
        s,v,l,s2,l2=m.groups(); x=float(v)*(1000 if l=='公里' else 1)/SEC[s]; return st(x*SEC[s2]/(1000 if l2=='公里' else 1))
    if '是多少公' in a and len(n)<2: raise Exception(ascii(a)+a)
    if '是多少公' in a: return st(n[1]/n[0])
    if '可以前進多遠' in a: return st(n[0]*n[1])
    if '要花多久' in a: return st(n[1]/n[0])
    raise Exception(a)
def cm(eq): x,y=re.findall(r'[\d.]+',eq)[:2]; x,y=Fr(x),Fr(y); return '＞' if x>y else '＜' if x<y else '＝'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); er=[]
    def page(w,h):
        c=b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce'); q=c.new_page(); q.set_default_timeout(4000); q.on('pageerror',lambda e:er.append(e.message)); q.goto(U,wait_until='domcontentloaded'); q.wait_for_timeout(500); return q
    def go(q,gr,h): q.evaluate("scrollTo(0,0)"); q.click(f'#gr [data-g="{gr}"]'); q.evaluate(f"location.hash='{h}'"); q.wait_for_timeout(100)
    tabs=lambda q,gr:(q.click(f'#gr [data-g="{gr}"]'),q.evaluate("[...document.querySelectorAll('#tabs a')].map(a=>a.hash.slice(1))"))[1]
    modes=lambda q:q.evaluate("[...document.querySelectorAll('#modes button')].filter(e=>!e.parentElement.hidden).map(e=>e.dataset.m)") or ['']
    sm=lambda q,m:q.evaluate("m=>[...document.querySelectorAll('#modes button')].find(b=>b.dataset.m==m).click()",m) if m else 0
    if 'fit' in sys.argv:
     for w,h in ((1280,720),(1920,1080),(1180,820),(820,1180),(390,844)):
        q=page(w,h); R={}
        def ck(n):
            q.wait_for_timeout(20); f=q.evaluate(fitq)
            if f[0]>h+8 or f[1]>0 or f[2]:
                if n not in R or f[0]>R[n][0]: R[n]=f
            q.evaluate("scrollTo(0,0)"); q.screenshot(path=f'/home/claude/m_{n}_{w}.png')
        for gr in (6,):
            for t in tabs(q,gr):
                if t in('quiz','race'):
                    if t=='race':
                        go(q,gr,t); q.wait_for_timeout(150); ck('race'); q.evaluate("(()=>{const i=document.querySelector('#rcp input');i.value=i.max;i.oninput()})()"); ck('racev')
                    continue
                go(q,gr,t); ck(f'{t}{gr}')
                if t=='bx': q.click('#bxs'); ck(f'bxa{gr}')
                elif t=='pt': q.click('#pth'); q.click('#pth'); ck(f'pth{gr}'); q.click('#pth'); ck(f'pta{gr}'); q.click('#pto')
                elif t=='ln': q.click('#lno'); q.click('#lnh'); ck(f'lnh{gr}'); q.click('#lnh'); ck(f'lna{gr}')
                elif t=='pc':
                    for k in 'pbs': q.click(f'#pck [data-k={k}]'); ck(f'pc{k}{gr}')
                    q.click('#pck [data-k=g]')
                else:
                    for m in modes(q):
                        sm(q,m); M={'+':'p','-':'m'}.get(m,m)
                        for i in range(3):
                            ck(f'{t}{gr}{M}'); q.click('#hint'); ck(f'{t}{gr}{M}g'); q.click('#hint'); ck(f'{t}{gr}{M}h')
                            if q.is_visible('#padb'):
                                if q.inner_text('#padb')[0]=='我': q.click('#padb')
                                q.keyboard.type('98765'); q.click('#ok'); ck(f'{t}{gr}{M}q'); q.click('#padb')
                            q.click('#ok'); ck(f'{t}{gr}{M}a'); q.click('#ok')
            go(q,gr,'quiz'); ck(f'qs{gr}'); q.click('#tmc [data-n="4"]'); q.click('#qgo')
            for i in range(12): ck(f'q{gr}{i%4}'); q.click('#qop button >> nth=0'); ck(f'qa{gr}{i%4}'); q.click('#qnext')
        print(w,h); [print('   ',k,*v) for k,v in R.items()]; q.context.close()
    if 'ans' in sys.argv:
     q=page(1280,720); N=25
     DN=lambda P:[p['a'] if isinstance(p,dict) and 'a' in p else None for p in P['parts']]
     def big(vs): return max(vs,key=F_)
     for gr in (6,):
        for t in tabs(q,gr):
            if t in('quiz','race'): continue
            go(q,gr,t)
            for m in modes(q):
                sm(q,m); ok=0; seen=set()
                for i in range(N):
                    q.wait_for_timeout(8); P=q.evaluate("JSON.parse(JSON.stringify(W.P))"); a=T(P['ask']); x=solve(a,P); seen.add(P['id'])
                    if i%3==1: q.click('#hint'); q.click('#hint')
                    if q.is_visible('#cho'): q.evaluate("x=>[...document.querySelectorAll('#cho button')].find(b=>b.dataset.v==x).click()",x)
                    else: q.keyboard.type(x); q.click('#ok')
                    good='yes' in q.get_attribute('#msg','class'); ok+=good
                    if not good: print('FAIL',m,a,x,q.inner_text('#msg')); q.evaluate("W.pad=false"); q.click('#ok') if not q.inner_text('#ok').startswith('下') else 0
                    q.click('#ok')
                print(gr,t,m,ok,'/',N,len(seen))
        go(q,gr,'quiz'); q.click('#tmc [data-n="4"]'); q.click('#qnc [data-n="10"]'); c=0; sk=0
        for rn in range(2):
            q.click('#qgo')
            for i in range(40):
                q.wait_for_timeout(8); G=q.evaluate(X,'#qpic'); a=T(q.inner_html('#qpic .qp>p')); vs=[o.get_attribute('data-v') for o in q.locator('#qop button').all()]; assert len(set(vs))==len(vs) and len(vs)>1,(a,vs)
                ans=q.evaluate("Q.q.ans"); assert ans in vs; P=q.evaluate("JSON.parse(JSON.stringify(LP))"); x=solve(a,P)
                h=[v for v in vs if v==x or re.match(r'[\d.]+',v) and re.match(r'[\d.]+$',x) and float(re.match(r'[\d.]+',v)[0])==float(x)]
                if h!=[ans]: print('QBAD',a,x,ans,vs)
                else: c+=1
                q.evaluate("x=>[...document.querySelectorAll('#qop button')].find(b=>b.dataset.v==x).click()",ans); q.click('#qnext')
            q.click('#qreset')
        print('quiz 獨立驗算',gr,c,'/80 略過',sk)
     for m,a,bb in (('v',100,8),('v',100,7),('d',6,50),('t',90,4),('t',100,3)):
        go(q,6,'vdt'); sm(q,m); q.click('#set summary'); q.fill('#oi0',str(a)); q.fill('#oi1',str(bb)); q.click('#ownb'); print('own',m,a,bb,T(q.evaluate("W.P.ask")),q.evaluate("W.P.qa"),q.inner_text('#ownm')); q.evaluate("document.querySelector('#set').open=false"); q.click('#hint');q.click('#hint')
     go(q,6,'cmp'); sm(q,'c'); q.click('#hint'); q.click('#pic [data-p]'); q.wait_for_timeout(900); a=q.inner_text('#pic .slr b'); q.click('#pic [data-p]'); q.wait_for_timeout(300); print('play',a,q.inner_text('#pic .slr b')); q.click('#pic [data-s="1"]'); print('step',q.inner_text('#pic .slr b')); q.click('#pic [data-p]'); q.wait_for_timeout(8000); print('end',q.inner_text('#pic .slr b'),q.inner_text('#pic [data-p]'))
     go(q,6,'race'); q.click('#rcs [data-i="0"][data-d=".5"]'); q.locator('#rcd button').nth(0).click(); q.click('#rcp [data-p]'); q.wait_for_timeout(7500); print(q.inner_text('#rcs').replace('\n',' '),q.inner_text('#rcm'))
     q.click('#rcp [data-s="-1"]'); q.click('#rcp [data-p]'); go(q,6,'meet'); q.wait_for_timeout(300)
    print('errors',set(er))
