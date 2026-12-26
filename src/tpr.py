import sys,fr
from playwright.sync_api import sync_playwright as S
B='http://127.0.0.1:8123/'
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in((1280,720),(820,1180),(390,844)):
        c=b.new_context(viewport={'width':w,'height':h});fr.on(c);q=c.new_page();er=[];q.on('pageerror',lambda e:er.append(e.message+(e.stack or '')[:200]));n=[0]
        def ss(t): q.wait_for_timeout(250);q.screenshot(path=f'm_p_{t}_{w}.png');f=q.frames[-1] if len(q.frames)>1 and q.is_visible('#fr') else q;o=f.evaluate("[document.documentElement.scrollHeight-innerHeight,document.documentElement.scrollWidth-innerWidth]");print(w,t,o)
        q.goto(B+'index.html',wait_until='domcontentloaded');q.wait_for_timeout(500);ss('home')
        q.click('#who [data-m=class]');q.click('#grs [data-g="6"]');ss('g6c')
        q.click('[data-open=speed]');q.wait_for_timeout(900);f=q.frame_locator('#fr');ss('see1');f.locator('#seen').click();ss('see2')
        f.locator('#tabs a').nth(2).click();[f.locator('#seen').click() for _ in range(7)];ss('see_cv');f.locator('#seen').click();ss('see_chk')
        f.locator('#steps a').nth(1).click();ss('do');f.locator('#tkb').click();ss('do2');f.locator('#tabs a').nth(1).click();ss('car');f.locator('#crs').click();ss('car2')
        f.locator('#steps a').nth(2).click();ss('goT');f.locator('#steps a').nth(3).click();ss('quizT')
        [f.locator('#back').click() or q.wait_for_timeout(60) for _ in range(40) if q.is_visible('#fr')];q.click('#set summary');q.click('#mds [data-m=self]');ss('g6s');q.click('[data-open=speed]');q.wait_for_timeout(800);f=q.frame_locator('#fr');ss('seeS')
        F=q.frames[-1]
        f.locator('#steps a').nth(2).click();ss('goS')
        for i in range(12):
            while f.locator('#cho button:not(:disabled)').count() and f.locator('#cho').is_visible():
                f.locator('#cho button:not(:disabled)').first.click()
            z=f.locator('#ok').inner_text();f.locator('#ok').click()
            if z.startswith('說說看'):break
        ss('sayS');v=f.locator('#syt').inner_text().replace('\xa0',' ').split('時速 ')[1].split(' 公里')[0]
        for x in('1 小時',v+' 公里'):f.locator('#syb button').filter(has_text=__import__('re').compile('^'+x.replace(' ','\\s')+'$')).click()
        f.locator('#syn').click();ss('sayS2');f.locator('#syn').click()
        ss('sum');f.locator('#sumn').click();ss('nextS');f.locator('#steps a').nth(2).click();ss('goS2');print('題',F.evaluate("location.hash"),F.evaluate("!!document.querySelector('#play.choice')"));f.locator('#tabs a',has_text='公式').click();q.wait_for_timeout(150)
        for i in range(2):
            for j in range(F.evaluate("document.querySelectorAll('#eqn .cell').length")): f.locator('#eqn .cell').nth(j).click();f.locator('#keys button').first.click()
            f.locator('#ok').click()
        ss('goS2w');f.locator('#padb').click();ss('goS2a');f.locator('#steps a').nth(3).click();ss('quizS');f.locator('#qgo').click();ss('quizS2')
        for i in range(3): f.locator('#qop button').first.click();f.locator('#qnext').click()
        ss('quizE');[f.locator('#back').click() or q.wait_for_timeout(60) for _ in range(40) if q.is_visible('#fr')];ss('g6s2');q.click('#home2');q.click('.hr button >> nth=0');ss('me');q.goto(B+'index.html#tools');ss('tools');q.goto(B+'index.html#g1');ss('g1')
        print('ERR',er)
