import re,os
N='/home/claude/look/node_modules/@fontsource/'
def css():
    o=''
    for f,w in(('huninn','400'),('lxgw-wenkai-tc','400'),('lxgw-wenkai-tc','700')):
        o+=re.sub(r'url\(\./files/([^)]+)\)',lambda m:f'url(https://fonts.gstatic.com/{f}/{m[1]})',open(N+f'{f}/{w}.css').read())
    return o
C=css()
def on(c):
    c.route('**://fonts.googleapis.com/**',lambda r:r.fulfill(body=C,content_type='text/css'))
    def g(r):
        f,n=r.request.url.split('/')[-2:]; p=N+f+'/files/'+n
        r.fulfill(path=p,headers={'access-control-allow-origin':'*'}) if os.path.exists(p) else r.abort()
    c.route('**://fonts.gstatic.com/**',g)
