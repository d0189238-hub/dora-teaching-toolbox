# 比與比值：另外寫的解題程式，對答案、選項、空格算式
import re,math
from fractions import Fraction as F
from collections import Counter
from playwright.sync_api import sync_playwright as S
s=open('/home/claude/proto/ratio.html').read();s=s.replace("const W={id","const W=window.W={id").replace("KIT.quiz={6","window.KK=KIT;KIT.quiz={6");open('/home/claude/t_r.html','w').write(s)
cl=lambda a:re.sub('[\U000E0100-\U000E01EF\\s]','',a)
def rt(x,y): x,y=F(str(x)),F(str(y));g=x/y;return f'{g.numerator}:{g.denominator}'
def fr(x): x=F(x).limit_denominator(9999);return f'{x.numerator}/{x.denominator}'
def solve(k,a,cho):
    n=re.findall(r'\d+(?:\.\d+)?',a);f=[F(x) for x in n];nm=re.findall(r'「(.*?)和(.*?)」',a)
    qty=lambda w:F(re.search(w+r'(\d+)',a).group(1))
    if k=='bi.a': X,Y=nm[0];return ('R',qty(X)/qty(Y))
    if k=='bi.b': m=re.match(r'(.*?)和(.*?)的比是(\d+):(\d+)',a);return ('C',f'{m[1]}{m[3]}份，{m[2]}{m[4]}份')
    if k=='val.a': X,Y=nm[0];return ('R',qty(X)/qty(Y))
    if k=='val.b': return ('N',f[0]/f[1])
    if k=='val.c':
        A,B=f[:2];ok=[c for c in cho if (lambda m:m and (A/B if m[1]=='果汁' else B/A)==F(m[2]))(re.match(r'(果汁|水)是(?:水|果汁)的(\d+/\d+)倍',cl(c)))];assert len(ok)==1,(a,cho);return('C',cl(ok[0]))
    if k=='eq.a':
        A,B=f[0],f[1];m=re.search(r'。(.+?)用了(\d+)',a);first=a.split('和')[0];return('N',F(m[2])*B/A if m[1]==first else F(m[2])*A/B)
    if k=='eq.b':
        A,B=f[0],f[1];m=re.search(r'，([^，]+?)只用(\d+)',a);first=re.match(r'\D+',a)[0];return('N',F(m[2])*B/A if m[1]==first else F(m[2])*A/B)
    if k=='eq.c': return('C','相等' if f[0]*f[3]==f[1]*f[2] else '不相等')
    if k in('sim.i','sim.d'): return('X',f[0]/f[1])
    if k=='part.a':
        X=nm[0][0];return('R',qty(X)/(f[0]+f[1]))
    if k=='part.b': return('R',f[0]/(f[1]-f[0]))
    if k=='part.c': m=re.match(r'(.*?)和(.*?)的比是(\d+):(\d+)。(.*?)是',a);x=F(m[3]) if m[5]==m[1] else F(m[4]);return('R',x/(F(m[3])+F(m[4])))
    if k.startswith('share'):
        m=re.match(r'(.*?)和(.*?)的比是(\d+):(\d+)',a);A,B=F(m[3]),F(m[4]);X=re.search(r'([^，。]+?)有幾',a)[1];x=A if X==m[1] else B;t=f[2]
        if k=='share.a':return('N',t/(A+B)*x)
        if k=='share.b':return('N',t/(A+B-x)*x)
        return('N',t/abs(A-B)*x)
    if k.startswith('thick'): x,y=f[0]/f[1],f[2]/f[3];return('C','一樣濃' if x==y else '小安的' if x>y else '小樂的')
    if k=='life.a': return('N',f[1]*f[2]/f[0])
    if k=='life.b': return('N',f[0]/f[1]*f[2])
    if k=='life.c': x,y=f[1]/f[0],f[3]/f[2];return('C','一樣' if x==y else f'{f[0]}枝的' if x<y else f'{f[2]}枝的')
    if k=='life.d': return('C','不會變形' if f[0]*f[3]==f[1]*f[2] else '會變形')
    return None
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);q=b.new_page(viewport={'width':1280,'height':720});er=[];q.on('pageerror',lambda e:er.append(e.message+(e.stack or '')[:300]));q.goto('file:///home/claude/t_r.html',wait_until='domcontentloaded');q.wait_for_timeout(300);print('err',er)
    D=q.evaluate("""()=>{const o=[];for(const u of KK.tabs[6])for(const [m] of KK.units[u].modes())for(let i=0;i<120;i++){W.lv=i%2;const P=KK.units[u].make(m);const d=document.createElement('div');d.innerHTML=P.ask;d.querySelectorAll('.vfr').forEach(f=>f.textContent=f.children[0].textContent+'/'+f.children[1].textContent);o.push([u+'.'+m,d.textContent,P.parts.filter(x=>x.a!=null).map(x=>String(x.a)),P.q||P.cho,P.qa||'',!!P.cho,(P.wk.p||[]).filter(x=>x.a!=null).length,P.wk.w?P.wk.w.length:-1,P.say.s.filter(x=>x.a).map(x=>x.a),P.say.x,P.id,(()=>{for(const [k,z] of [[0,0],[1,0],[2,0],[9,1]]){const f=P.fig(k,!!z,P.sl?1:null);if(/NaN|undefined|null|Infinity/.test(f))return f.match(/.{40}(NaN|undefined|null|Infinity).{30}/)+''}return''})(),JSON.stringify([P.ok,P.st,P.wk,P.say]).match(/NaN|undefined|null|Infinity/)+''])}return o}""")
    ok=Counter();bad=[];few=Counter()
    for k,a,v,Q,qa,ch,np,nw,ss,sx,id,fg,tx in D:
        r=solve(k,cl(a),Q);y=[cl(x) for x in v]
        if k=='sim.f': z=re.findall(r'(\d+)/(\d+)',cl(a));r=('X',F(int(z[0][0]),int(z[0][1]))/F(int(z[1][0]),int(z[1][1])))
        if k=='bi.c': r=('C',y[0])
        if r[0]=='C': g=y[0]==r[1]
        elif r[0]=='N': g=F(y[0])==r[1]
        else: g=F(y[0])/F(y[1])==r[1] and (r[0]!='X' or math.gcd(int(y[0]),int(y[1]))==1)
        ok[k]+=g
        if not g: bad.append((k,a,v,str(r)))
        if ch:
            if v[0] not in Q or len(set(Q))<len(Q): bad.append(('Q',k,a,Q))
        else:
            if qa not in Q or len(set(Q))<len(Q): bad.append(('Q',k,a,Q,qa))
            if len(Q)<4: few[k]+=1
            c=cl(qa)
            for o in Q:
                o2=cl(o)
                if o2!=c and k not in('sim.i','sim.d','sim.f') and ':' in c and F(o2.split(':')[0])*F(c.split(':')[1])==F(o2.split(':')[1])*F(c.split(':')[0]): bad.append(('Q同值',k,a,Q,qa))
        if np!=nw and nw>=0: bad.append(('wk數量',k,np,nw))
        if len(set(ss))<len(ss) or set(ss)&set(sx) : bad.append(('say重複',k,ss,sx))
        if fg: bad.append(('fig',k,a,fg))
        if tx!='null': bad.append(('文字',k,a,tx))
    print(len(D),{k:v for k,v in ok.items() if v<120} or '全部 120/120','種類',len(ok));print('BAD',len(bad),bad[:8]);print('少選項',dict(few));print('err',er)
