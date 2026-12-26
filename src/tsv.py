import re
from playwright.sync_api import sync_playwright as S
src=open('/home/claude/tsp.py').read(); a=src.index("SEC={"); b=src.index("def cm("); st=None
def st(x): return ('%.4f'%round(float(x),4)).rstrip('0').rstrip('.')
exec(src[src.index("def st(x)"):b])
FL={'走路':5,'慢跑':9,'騎腳踏車':15,'市區開車':50,'高速公路開車':100,'高鐵':300,'客機':900}
def new(k,a):
    a=re.sub(r'\s','',a);n=[float(x) for x in re.findall(r'\d+(?:\.\d+)?',a)]
    w=[x for x in FL if x in a]
    if k=='feel.a': return str(FL[w[0]])+'公里'
    if k=='feel.b': return max(w,key=FL.get)
    if k=='feel.c': return '合理' if FL[w[0]]==n[0] else '不合理'
    if k in('ratio.a','ratio.b'): return st(n[1]/n[0]*n[2])
    if k=='ratio.c': return st(n[2]/(n[1]/n[0]))
    if k=='life.a': t=n[0]*60+n[1]+n[2]/n[3]; return f'{int(t//60)}|{int(t%60)}'
    if k=='life.b': assert n[0]==7 and n[2]==8; return '來得及' if n[1]+n[3]/n[4]<=60 else '來不及'
    if k=='life.c': return st(n[0]/n[1]-n[0]/n[2])
    if k=='life.d': return '超速了' if n[2]/n[1]*60>n[0] else '沒有超速'
    if k=='life.e': return st(n[0]*n[1]+n[2]*n[3])
    return solve(a,{})
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);q=b.new_page(viewport={'width':1280,'height':720});er=[];q.on('pageerror',lambda e:er.append(e.message));q.goto('file:///home/claude/t_p.html',wait_until='domcontentloaded');q.wait_for_timeout(300)
    D=q.evaluate("""()=>{const o=[];for(const u of KK.tabs[6])for(const [m] of KK.units[u].modes())for(let i=0;i<60;i++){const P=KK.units[u].make(m);const d=document.createElement('div');d.innerHTML=P.ask;o.push([u+'.'+m,d.textContent,P.parts.filter(x=>x.a!=null).map(x=>String(x.a)),P.q||P.cho,P.qa||'',!!P.cho])}return o}""")
    from collections import Counter;ok=Counter();bad=[];dup=Counter()
    for k,a,v,Q,qa,ch in D:
        x=new(k,re.sub('[\U000E0100-\U000E01EF]','',a));y=re.sub('[\U000E0100-\U000E01EF\\s]','','|'.join(v))
        if ch: ok[k]+=x==y; bad+= [] if x==y else [(k,a,x,y)]; assert v[0] in Q
        else:
            g=x==y or ('|' not in x and abs(float(x)-float(y))<.006); ok[k]+=g; bad+=[] if g else [(k,a,x,y)]
            if qa not in Q or len(set(Q))<len(Q): bad.append(('Q',k,a,Q,qa))
            if len(Q)<4: dup[k]+=1
    print(dict(ok));print('BAD',bad[:6]);print('少選項',dict(dup));
    q.evaluate("location.hash='quiz'");q.wait_for_timeout(200);q.evaluate("document.querySelector('#qnc [data-n=\"10\"]').click();document.querySelector('#tmc [data-n=\"6\"]').click()");q.click('#qgo')
    n=0
    for i in range(60):
        r=q.evaluate("(()=>{const e=[...document.querySelectorAll('#qop button')];const m=Math.max(...[...document.querySelectorAll('#quiz .rp>*')].filter(x=>x.offsetParent).map(x=>x.getBoundingClientRect().bottom));return [e.length,m]})()");n+=r[1]>721
        q.locator('#qop button').first.click();n+=q.evaluate("document.querySelector('#qnext').getBoundingClientRect().bottom>721");q.click('#qnext');q.wait_for_timeout(15)
    print('quiz end',q.inner_text('#qep'),'overflow',n,'err',er)
