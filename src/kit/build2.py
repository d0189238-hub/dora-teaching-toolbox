import re,base64
from fontTools import subset
from fontTools.ttLib import TTFont
K='/home/claude/kit/'
CN='一二三四五六'
# 破音字：這些詞用字型裡的第二個讀音（輕聲、得、和、因為……）
ZR='(東西|[盒橘袋格桌樣車句杯影竿瓶兔豆例]子|[石枕]頭|(?<=[走跑說看記算變做寫追來花覺懂調])得(?!到)|(?<!總)和(?![平諧])|(?<=因)為|為(?=什麼|了)|(?<=恰)當|當(?=成)|量(?=旗|影|距|一量|角)|空(?=格)|(?<=[先再])教|(?<=部)分|(?<=顛)倒)(?!\U000E01E1)'
def ZY(s): return re.sub(ZR,'\\1\U000E01E1',s)
def build(out,title,short,id,desc,icon,key,grades,css,js,sections,cg,lib=''):
    kit=open(K+'kit.css').read()+open(K+'kit2.css').read()+'@SKIN@'; kjs=open(K+'kit2.js').read()
    gr=''.join(f'<button data-g="{g}" aria-label="{CN[g-1]}年級">{CN[g-1]}</button>' for g in grades)
    st=lambda i:f'<div class="orow"><b id="ol{i}"></b><div class="step"><button data-d="-1" aria-label="減 1">−</button><input id="oi{i}" inputmode="numeric" aria-label="數字"><button data-d="1" aria-label="加 1">＋</button></div></div>'
    s=f'''<!DOCTYPE html>
<html lang="zh-Hant" data-theme="light" data-fs="m">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Huninn&family=LXGW+WenKai+TC:wght@400;700&family=Noto+Sans+TC:wght@400;500;700&display=swap" rel="stylesheet">
<style>
@font-face{{font-family:BpmfH;src:url(data:font/woff2;base64,FONT) format("woff2");font-display:swap}}
{kit}
{css}
</style>
</head>
<body>
<header class="top">
  <h1 class="sr">{title}</h1>
  <div class="wrap bar1">
    <div class="nav2"><button class="home" id="back"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12H5M11 5.5 4.5 12l6.5 6.5"/></svg><span>上一頁</span></button><a class="home" id="home" href="./"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 11.5 12 5l8 6.5M6.5 10v9h11v-9"/></svg><span>首頁</span></a></div>
    <div class="ttl">{icon}<div><b>{short}</b><small id="mdl"></small></div></div>
    <div class="seg gr" id="gr" role="group" aria-label="選年級"{' hidden' if len(grades)<2 else ''}>{gr}<span>年級</span></div>
    <nav class="steps" id="steps" aria-label="學習步驟"></nav>
    <details class="set" id="set"><summary>設定</summary><div class="setp">
      <div><span>模式</span><div class="seg" id="mds" role="group" aria-label="模式"><button data-m="class">老師上課</button><button data-m="self">學生自學</button></div></div>
      <div id="own" hidden><span>自己出題</span>{st(0)}{st(1)}<button class="btn pri" id="ownb">出這一題</button><em id="ownm"></em></div>
      <div><span>字級</span><div class="seg" id="fsz" role="group" aria-label="字級"><button data-fs="s">小</button><button data-fs="m">中</button><button data-fs="l">大</button><button data-fs="xl">特大</button></div></div>
      <div><span>畫面</span><button class="tbtn" id="zyb" aria-pressed="true">注音</button><button class="tbtn" id="thb" aria-pressed="false">深色</button><button class="tbtn" id="prj">大畫面</button></div>
    </div></details>
  </div>
  <div class="wrap"><nav class="tabs" id="tabs" aria-label="單元"></nav></div>
</header>
<button class="tbtn xprj" id="xprj">離開大畫面</button>
<main class="wrap">
<section id="play" class="stage">
  <div class="rc" id="pic"></div>
  <div class="rp">
    <div class="chips" id="modes"></div>
    <div class="lvs" id="lvs" hidden></div>
    <div class="askw"><div class="ask" id="ask"></div>SPK1</div>
    <div class="hlp" id="hlp" hidden></div>
    <div class="bd" id="bd"><div class="eqn" id="eqn"></div></div>
    <div class="msg" id="msg" aria-live="polite"><span></span></div>
    <div class="opts" id="cho" hidden></div>
    <div class="keys" id="keys"><button>1</button><button>2</button><button>3</button><button>4</button><button>5</button><button>6</button><button>7</button><button>8</button><button>9</button><button data-k="b" class="t del">刪</button><button>0</button><button data-k="n" id="nx" class="t del">下一格</button></div>
    <div class="acts"><button class="btn" id="prev">上一步</button><button class="btn" id="hint">提示</button><button class="btn pri" id="ok">看答案</button><button class="btn" id="padb">我來寫</button></div>
  </div>
</section>
<section id="see" class="stage">
  <div class="rc" id="seep"></div>
  <div class="rp"><div id="seed"></div><div class="askw"><div class="ask" id="seea"></div>SPK2</div><div class="opts" id="seec" hidden></div><div class="msg" id="seem" aria-live="polite"><span></span></div><details class="tn" id="seet"><summary>老師提示</summary><div></div></details><div class="acts"><button class="btn" id="seeb">← 上一張</button><button class="btn pri" id="seen"></button></div></div>
</section>
<section id="say" class="stage">
  <div class="rc" id="sayp"></div>
  <div class="rp"><h3 class="syh">說說看，為什麼？</h3><p class="syq" id="syq"></p><div class="askw"><div class="syt" id="syt"></div>SPK3</div><div class="syb" id="syb"></div><div class="msg" id="sym" aria-live="polite"><span></span></div><div class="acts"><button class="btn" id="syc"></button><button class="btn pri" id="syn"></button></div></div>
</section>
<section id="sumr" class="stage"><div class="qend sm"><div class="sma" id="sma"></div><h3 id="sumh"></h3><div id="sumd"></div><p id="sump"></p><div class="acts"><button class="btn" id="sumb"></button><button class="btn" id="suma">再練一輪</button><button class="btn pri" id="sumn"></button></div></div></section>
{sections}
<section id="quiz" class="stage" data-ph="set">
  <div class="qset">
    <div id="tmw"><p>幾組一起玩？</p><div class="chips" id="tmc"><button data-n="1">個人練習</button><button data-n="2" class="on">2 組</button><button data-n="3">3 組</button><button data-n="4">4 組</button><button data-n="5">5 組</button><button data-n="6">6 組</button></div></div>
    <div><p>考什麼？（可以選很多個）</p><div class="chips" id="tyc"></div></div>
    <div><p id="qnl">每組幾題？</p><div class="chips" id="qnc"><button data-n="3" class="on">3 題</button><button data-n="5">5 題</button><button data-n="10">10 題</button></div></div>
    <button class="btn pri" id="qgo">開始闖關</button>
  </div>
  <div class="board" id="board"></div>
  <div class="rc" id="qpic"></div>
  <div class="rp">
    <div class="qhd" id="qhd"></div>
    <div class="ask" id="qask"></div>
    <div class="opts" id="qop"></div>
    <div class="msg" id="qfb" aria-live="polite"><span></span></div>
    <div class="acts"><button class="btn" id="qstop">結束</button><button class="btn pri" id="qnext"></button></div>
  </div>
  <div class="qend"><h3 id="qeh"></h3><p id="qep"></p><button class="btn pri" id="qrev"></button><button class="btn" id="qreset">AGAIN開始</button></div>
</section>
<details class="cg"><summary>108 課綱對照（給老師）</summary><div class="cgl">{cg}</div></details>
</main>
<footer><span style="display:block;font-family:'Noto Sans TC',sans-serif!important;font-size:.875rem;line-height:1.6;letter-spacing:normal;text-wrap:balance">© 2026 Dora 製作｜歡迎教學使用，請勿改作、轉載或商用</span><small>注音字型：注音粉圓 Bpmf Huninn（SIL Open Font License 1.1）</small></footer>
<script>
{lib}</script>
<script>
{{
const KIT={{id:'{id}',key:'{key}',grades:{list(grades)}}};
{kjs}
{js}
grade(GR);
}}
</script>
</body>
</html>
'''
    s=s.replace('Huninn,"Noto Sans TC"','"LXGW WenKai TC",Huninn,"Noto Sans TC"').replace('Huninn,sans-serif','"LXGW WenKai TC",Huninn,sans-serif').replace('1rem/1.7 "Noto Sans TC"','1.06rem/1.6 "LXGW WenKai TC","Noto Sans TC"').replace('BpmfH,"LXGW WenKai TC",','BpmfH,')
    s=s.replace('{css}','').replace('@SKIN@','')
    s=s.replace('</style>\n</head>',open(K+'skinb.css').read()+'</style>\n</head>',1)
    sp=lambda f:f'<button class="spk" data-for="{f}" aria-label="唸題目"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 10v4h3.5L12 18V6L7.5 10zM15.5 9a4 4 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11"/></svg></button>'
    s=s.replace('SPK1',sp('ask')).replace('SPK2',sp('seea')).replace('SPK3',sp('syt'))
    s=s.replace('AGAIN','重\U000E01E1新')
    # 注音變體沿用 clock 的「重新」
    c=open('/home/claude/dora-teaching-toolbox/clock/index.html').read(); s=s.replace('重\U000E01E1新',re.search(r'id="qreset">(重.*?新)開始',c).group(1))
    s=s.replace('重來',re.search(r'id="qreset">(重.*?)新開始',c).group(1)+'來')
    s=s.replace('重新',re.search(r'id="qreset">(重.*?新)開始',c).group(1))
    # 輕聲：東西、盒子、石頭……
    s=ZY(s)
    ch={0xE01E1,0xE01E0}|{ord(x) for x in s if ord(x)>31}
    f=TTFont('/home/claude/fnt/x/package/files/bpmf-huninn-chinese-traditional-400-normal.woff2')
    miss=''.join(chr(x) for x in sorted(ch-set(f.getBestCmap())) if 0x3000<x<0xE0000); print('missing',miss)
    o=subset.Options(); o.flavor='woff2'; o.layout_features=['*']; sb=subset.Subsetter(o); sb.populate(unicodes=ch); sb.subset(f); f.flavor='woff2'; f.save('/tmp/b.woff2')
    s=s.replace('base64,FONT','base64,'+base64.b64encode(open('/tmp/b.woff2','rb').read()).decode())
    open(out,'w',encoding='utf8').write(s); print(out,len(s))
    open('/home/claude/c.js','w').write(re.findall(r'<script>\n(.*?)</script>',s,re.S)[-1])
