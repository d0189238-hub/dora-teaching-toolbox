# 比與比值：主頁打開、進度、實驗室任務、配對遊戲、QR 網址
import fr,re,os,subprocess,time
from playwright.sync_api import sync_playwright as S
sv=subprocess.Popen(['python3','-m','http.server','8124'],cwd='/home/claude/proto',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1);B='http://127.0.0.1:8124/'
val=lambda t:(lambda a:a[0]/a[1])([eval(x) for x in t.replace('\xa0','').replace(' ','').split(':')])
try:
  with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in((1280,720),(820,1180),(390,844)):
        c=b.new_context(viewport={'width':w,'height':h});fr.on(c);q=c.new_page();er=[];q.on('pageerror',lambda e:er.append(e.message))
        ss=lambda t:(q.wait_for_timeout(200),q.screenshot(path=f'/home/claude/m_r_{t}_{w}.png'))
        q.goto(B+'index.html',wait_until='domcontentloaded');q.wait_for_timeout(400);q.click('#who [data-m=self]');q.click('#grs [data-g="6"]');ss('g6');print(q.inner_text('#gn2'))
        q.click('[data-open=ratio]');q.wait_for_timeout(700);f=q.frame_locator('#fr');F=q.frames[-1];ss('see')
        # 看完第一個主題
        for i in range(20):
            q.wait_for_timeout(60)
            if f.locator('#play').is_visible():break
            if f.locator('#seen').is_visible():f.locator('#seen').click()
            else:f.locator('#seec button:not(:disabled)').first.click()
        assert f.locator('#play').is_visible()
        for i in range(40):
            if f.locator('#ok').inner_text().startswith('說說看'):break
            if f.locator('#cho').is_visible() and f.locator('#cho button:not(:disabled)').count():f.locator('#cho button:not(:disabled)').first.click();continue
            if f.locator('#keys').is_visible():
                if f.locator('#padb').is_visible():f.locator('#padb').click();continue
                for j in range(f.locator('#eqn .cell').count()):f.locator('#eqn .cell').nth(j).click();f.locator('#keys button').first.click()
            f.locator('#ok').click()
        ss('prac');f.locator('#ok').click();ss('say')
        # 實驗室：七個任務都做得到
        f.locator('#steps a').nth(1).click();q.wait_for_timeout(150);G=[(2,3),(4,6),(3,6),(3,4),(3,9),(4,2),(6,10)]
        for i,(j,k) in enumerate(G):
            m=F.evaluate("document.querySelector('#lbm').textContent");assert '完成' not in m,m;assert f'任務 {i+1}' in m.replace('\xa0',' '),(i,m)
            for n,t in(('j',j),('w',k)):
                for _ in range(t-1):f.locator(f'#lbs [data-k={n}][data-d="1"]').click()
            m=F.evaluate("document.querySelector('#lbm').textContent");assert '任務完成' in m,(i,m)
            if i in(1,4):ss(f'lab{i}')
            f.locator('#lbt').click()
        # 配對：三種難度
        f.locator('#tabs a').nth(1).click();q.wait_for_timeout(100)
        for l in(1,2,3):
            f.locator(f'#prl [data-l="{l}"]').click();N=f.locator('#prg button').count();T={}
            # 先翻開看過，再配對
            i=0
            while f.locator('#prg button:not(:disabled)').count() and i<60:
                i+=1;L=F.evaluate("[...document.querySelectorAll('#prg button')].map(b=>{if(b.disabled)return null;const c=b.cloneNode(true);c.querySelectorAll('.vfr').forEach(f=>f.textContent=f.children[0].textContent+'/'+f.children[1].textContent);return c.textContent})")
                if l==1:
                    V=[None if x is None else round(val(x),6) for x in L];a=next(k for k,x in enumerate(V) if x is not None);d=next(k for k,x in enumerate(V) if k!=a and x==V[a])
                else:
                    un=[k for k,x in enumerate(L) if x is not None and k not in T];kn=[(x,y) for x in T for y in T if x<y and L[x] is not None and L[y] is not None and T[x]==T[y]]
                    if kn:a,d=kn[0]
                    else:a,d=(un+[k for k in T if L[k] is not None])[:2]
                for k in(a,d):
                    f.locator('#prg button').nth(k).click()
                    X=F.evaluate("k=>{const b=document.querySelectorAll('#prg button')[k],c=b.cloneNode(true);c.querySelectorAll('.vfr').forEach(f=>f.textContent=f.children[0].textContent+'/'+f.children[1].textContent);return c.textContent}",k);T[k]=round(val(X),6)
                if l==3 and i==3:ss('pair3')
                if '不相等' in f.locator('#prm').inner_text():f.locator('#prg button:not(:disabled)').first.click()
            m=f.locator('#prm').inner_text();assert '全部配對完成' in m,(l,m);print(w,'配對',l,i,'次',m)
        ss('pair');f.locator('#steps a').nth(3).click();f.locator('#qgo').click()
        for i in range(3):f.locator('#qop button').first.click();f.locator('#qnext').click()
        ss('quiz');f.locator('#home').click();q.wait_for_timeout(200);q.click('.hr button >> nth=0');ss('me');print(w,q.inner_text('#meb').replace('\n','｜')[:260])
        q.goto(B+'index.html#g6');q.wait_for_timeout(200);q.evaluate("document.querySelector('#mds [data-m=class]').click()");q.evaluate("document.querySelector('[data-qr=ratio]').click()");print(q.inner_text('#qru'))
        z=c.new_page();z.goto(B+'ratio.html?m=self#see-bi');z.wait_for_timeout(300);print('掃碼模式',z.inner_text('#mdl'),'ERR',er);c.close()
finally:sv.kill()
