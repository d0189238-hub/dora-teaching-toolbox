import fr,subprocess,time
from playwright.sync_api import sync_playwright as S
P=subprocess.Popen(['python3','-m','http.server','8123'],cwd='/home/claude/proto',stderr=-3);time.sleep(1)
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in((1280,720),(390,844)):
        c=b.new_context(viewport={'width':w,'height':h});fr.on(c);q=c.new_page();q.goto('http://127.0.0.1:8123/index.html',wait_until='domcontentloaded');W=lambda:q.wait_for_timeout(350)
        q.click('#grs [data-g="6"]');W();q.click('[data-open=speed]');q.wait_for_timeout(800);f=q.frame_locator('#fr');H=lambda:q.frames[-1].evaluate("location.hash") if q.is_visible('#fr') else 'HUB '+q.evaluate("location.hash")
        L=[];f.locator('#tabs a').nth(2).click();W();f.locator('#steps a').nth(2).click();W();f.locator('#steps a').nth(3).click();W();L.append(H());q.screenshot(path=f'm_b_{w}.png')
        for _ in range(4): f.locator('#back').click();W();L.append(H());
        print(w,L); q.click('#back2');W();print(H(),q.is_visible('#home'));q.click('#grs [data-g="6"]');W();q.screenshot(path=f'm_bg_{w}.png');q.click('[data-open=speed]');q.wait_for_timeout(700);q.frame_locator('#fr').locator('#home').click();W();print('home→',H(),q.is_visible('#home'));q.click('.hr button >> nth=1');W();q.click('#back2');W();print('tools back',H(),q.is_visible('#home'))
P.kill()
exec(open('/home/claude/sh5.py').read().split("\nsh([")[0]);sh(['b_1280','bg_1280','b_390','bg_390'],'/home/claude/tD.png',700,2)
