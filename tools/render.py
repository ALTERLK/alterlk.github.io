"""Render both editions and validate internal navigation using only the standard library."""
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urljoin
from xml.etree import ElementTree
import json
import sys

from notes import GITHUB, PAGES, PROJECTS, OTHER

ROOT = Path(__file__).resolve().parents[1]
PROFILE = GITHUB.rstrip('/')
LANGS = ('en', 'zh')
FILES = {}
HOME_CARD = (
    'home-{lang}.png',
    'Two frames of the same parked car, marked A and B, under the question “Which camera never pressed the shutter?”',
    '同一辆停在路边的车的两张画面，分别标着 A 和 B，上方写着“哪台相机没按下快门？”')


def lang_path(i):
    return '/zh/' if i else '/'


def note_path(key, i):
    return lang_path(i) + 'notes/' + key + '/'


def canonical(path):
    return urljoin(PAGES, path)


def demo(key, i):
    return PAGES + key + '/' + PROJECTS[key]['demo'].format(lang=LANGS[i])


def preview(card, i):
    return canonical('/assets/cards/' + card[0].format(lang=LANGS[i]))


def changed(p):
    return p.get('updated', p['published'])


def day(stamp, i):
    d = date.fromisoformat(stamp[:10])
    return (f'{d.day} {d:%B} {d.year}', f'{d.year} 年 {d.month} 月 {d.day} 日')[i]


def arrow():
    return '<svg class="out" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 13 13 3M3 3h10v10"/></svg>'


def link(href, label, css='', outside=False):
    icon = arrow() if outside else ''
    return f'<a href="{escape(href)}" class="{css}">{escape(label)}{icon}</a>'


def top(i):
    return f'''<a class="skip" href="#main">{('Skip to content','跳到正文')[i]}</a>
    <header class="mast">
      <a class="brand" href="{lang_path(i)}"><img src="/assets/camera.png" width="40" height="40" alt="">ALTERLK</a>
      <nav aria-label="{('Main','主导航')[i]}">
        {link(lang_path(i)+'#projects', ('Projects','项目')[i])}
        {link(lang_path(i)+'#notes', ('Notes','笔记')[i])}
        {link(PROFILE, 'GitHub', 'github', True)}
        <a class="language" href="__ALT__" lang="{LANGS[1-i]}" hreflang="{LANGS[1-i]}">{('中文','EN')[i]}</a>
      </nav>
    </header>'''


def footer(i):
    return f'''<footer>
      <span>{link(PROFILE, 'ALTERLK', 'user')}<span class="sep">/</span>{link(lang_path(i)+'feed.xml',('Atom feed','订阅笔记')[i])}</span>
      <a href="#top">{('Back to top','回到顶部')[i]} ↑</a>
    </footer>'''


def layout(i, title, desc, key, body):
    zh = bool(i)
    path = note_path(key, i) if key else lang_path(i)
    counterpart = note_path(key, 1-i) if key else lang_path(1-i)
    root_en, root_zh = (counterpart, path) if zh else (path, counterpart)
    card = PROJECTS[key]['card'] if key else HOME_CARD
    img = preview(card, i)
    width, height = (1600, 900) if key else (1280, 640)
    ld = {
        '@context':'https://schema.org',
        '@type':'Article' if key else 'ProfilePage',
        'url':canonical(path), 'name':title, 'description':desc,
        'inLanguage':'zh-CN' if zh else 'en',
        'image':img
    }
    person = {'@type':'Person','name':'ALTERLK','url':PAGES,'sameAs':[PROFILE]}
    times = ''
    if key:
        p = PROJECTS[key]
        ld.update(headline=p['title'][i], author=person, datePublished=p['published'], dateModified=changed(p),
                  about={'@type':'SoftwareSourceCode','name':p['name'],'codeRepository':GITHUB+key})
        times = f'''
  <meta property="article:published_time" content="{p['published']}">
  <meta property="article:modified_time" content="{changed(p)}">'''
    else:
        ld['mainEntity'] = person
    title, desc = escape(title), escape(desc)
    javascript = '<script src="/assets/replay.js" defer></script>' if not key else ''
    return f'''<!doctype html>
<html lang="{'zh-CN' if zh else 'en'}" id="top">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta name="referrer" content="no-referrer">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self'; media-src 'self'; font-src 'self'; style-src 'self'; script-src 'self'; object-src 'none'; connect-src 'none'; form-action 'none'; base-uri 'none'">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canonical(path)}">
  <link rel="alternate" hreflang="en" href="{canonical(root_en)}">
  <link rel="alternate" hreflang="zh-CN" href="{canonical(root_zh)}">
  <link rel="alternate" hreflang="x-default" href="{canonical(root_en)}">
  <link rel="alternate" type="application/atom+xml" title="ALTERLK" href="{lang_path(i)}feed.xml">
  <link rel="icon" type="image/png" href="/assets/camera.png">
  <link rel="preload" href="/assets/fonts/InterVariable.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/site.css">
  <meta property="og:site_name" content="ALTERLK">
  <meta property="og:type" content="{'article' if key else 'website'}">{times}
  <meta property="og:title" content="{title}">
  <meta property="og:url" content="{canonical(path)}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{img}">
  <meta property="og:image:width" content="{width}">
  <meta property="og:image:height" content="{height}">
  <meta property="og:image:alt" content="{escape(card[1+i])}">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',',':'))}</script>
  {javascript}
</head>
<body>
  <div class="sheet">
    {top(i).replace('__ALT__',counterpart)}
    <main id="main">
      {body}
    </main>
    {footer(i)}
  </div>
</body>
</html>
'''


def camera(i):
    title = ('Which camera never pressed the shutter?', '哪台相机没按下快门？')[i]
    lead = ('I gave each camera four moves to photograph a parked car. Turning costs a move. So does pressing the shutter. These are their last views.',
            '我给两台相机各四次机会，拍一辆停在路边的车。转向算一次，按快门也算一次。下面是各自最后看到的画面。')[i]
    shots = []
    for tag, frame in [('A','a4'),('B','b2')]:
        alt = (('A grey car slightly left of centre.' if tag=='A' else 'The same car close to the centre of the shot.'),
               ('灰色轿车在画面中央稍偏左。' if tag=='A' else '同一辆车位于画面中间。'))[i]
        shots.append(f'''<figure>
            <img id="frame-{tag}" src="/assets/viewtrace/{frame}.jpg" alt="{alt}" width="768" height="448" fetchpriority="high">
            <figcaption><b>{tag}</b><span id="info-{tag}"></span></figcaption>
          </figure>''')
    a = ('Camera A. After three 10° turns, it had one move left. The engine counted the car as centred. A’s controller still wanted to turn. B turned 26.6° to the right and took the photo on move two.',
         '是 A。它连转三次，每次 10°。最后一步，引擎判定车已居中，控制器却还想再转一次。B 一次向右转了 26.6°，第二步就拍了。')[i]
    b = ('So how do I have a picture from A? I saved the view before each decision.',
         '那我怎么会有 A 的照片？每次做决定之前，程序都会把相机看到的画面保存下来。')[i]
    return f'''<section class="camera" aria-labelledby="puzzle">
        <div class="strip"><span>ViewTrace <span class="slash">/</span> t066-0</span><span>AirSimNH · UE 4.27</span></div>
        <h2 id="puzzle">{title}</h2>
        <p class="instruction">{lead}</p>
        <div class="pair">{''.join(shots)}</div>
        <div class="transport" hidden>
          <button type="button" id="play" aria-controls="status frame-A frame-B">
            <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 3 16 10 5 17Z"/></svg>
            <span>{('Replay','回放')[i]}</span>
          </button>
          <div class="scrub" role="group" aria-label="{('Choose a move','选择步数')[i]}">
            {''.join(f'<button type="button" data-frame="{k}" aria-label="{("Move ","第 ")[i]}{k}{(""," 步")[i]}" aria-pressed="false">{k}</button>' for k in range(1,5))}
          </div>
          <span id="status" role="status">{('Final views','最终画面')[i]}</span>
        </div>
        <details class="solution" id="answer">
          <summary><i aria-hidden="true"></i>{('Show the answer','查看答案')[i]}</summary>
          <div><p>{a}</p><p>{b}</p>
          <p>{link(demo('viewtrace',i),('Inspect the camera logs','查看两台相机的记录')[i],'',True)}</p></div>
        </details>
      </section>'''


def home(i):
    text = ('I’m a student at NUS. I build <a href="#keelson">coding tools</a> and <a href="#cortex">search systems</a>. Most of my projects end up with a replay button.',
            '我在 NUS 读书，平时做<a href="#keelson">编程工具</a>和<a href="#cortex">检索系统</a>。写着写着，我总会给它们加一个回放按钮。')[i]
    projects,notes=[],[]
    for n,q in PROJECTS.items():
        projects.append(f'''<li id="{n}">
          <div><h3>{link(GITHUB+n,q['name'],'',True)}</h3><small>{q['stack']}</small></div>
          <div class="synopsis"><p>{q['summary'][i]}</p>
          {link(demo(n,i),q['label'][i],'action',True)}</div>
        </li>''')
        notes.append(f'''<li><a href="{note_path(n,i)}"><span class="category">{q['name']}</span><span>{q['title'][i]}</span><span aria-hidden="true">→</span></a></li>''')
    others=[]
    for n,name,en,zh,url in OTHER:
        url = url.format(lang=LANGS[i])
        extra=link(url, ('Report' if n=='rotation-check' else 'Results','交互报告' if n=='rotation-check' else '实验结果')[i],'small-ref',True) if url!=GITHUB+n else ''
        others.append(f'<li><h3>{link(GITHUB+n,name,"",True)}</h3><div>{(en,zh)[i]} {extra}</div></li>')
    body=f'''<div class="intro"><h1>{('Hi, I’m ALTERLK.','你好，我是 ALTERLK。')[i]}</h1><p>{text}</p></div>
      {camera(i)}
      <section class="index" id="projects">
        <h2>{('Selected projects','主要项目')[i]}</h2>
        <ol class="projects">{"".join(projects)}</ol>
        <details id="archive">
          <summary><i aria-hidden="true"></i>{('Six more projects','另外六个项目')[i]}</summary>
          <ul class="others">{"".join(others)}</ul>
        </details>
      </section>
      <section class="index" id="notes">
        <h2>{('Project notes','开发笔记')[i]}</h2>
        <ul class="notes">{''.join(notes)}</ul>
      </section>'''
    return layout(i,('ALTERLK · Projects and notes','ALTERLK · 个人项目与开发笔记')[i],
                  ('I’m a student at NUS. Explore eleven projects, replay a coding session and compare two cameras in Unreal Engine.',
                   '我在 NUS 读书。这里有十一个个人项目，可以回放一次代码修改，也可以看两台相机在同一个场景里做不同的决定。')[i],None,body)


def block(b,i):
    kind,txt=b[0],b[1+i]
    if kind=='table':
        rows=[]
        for j,row in enumerate(txt):
            cells=[]
            for k,c in enumerate(row):
                if j==0:cells.append(f'<th scope="col">{escape(c)}</th>')
                elif k==0:cells.append(f'<th scope="row">{escape(c)}</th>')
                else:cells.append(f'<td>{escape(c)}</td>')
            rows.append('<tr>'+''.join(cells)+'</tr>')
        label=('Results','结果')[i]
        return f'<div class="data" role="region" aria-label="{label}" tabindex="0"><table><thead>{rows[0]}</thead><tbody>{"".join(rows[1:])}</tbody></table></div>'
    if kind=='link':
        return '<p>'+link(b[3],txt,'',True)+'</p>'
    if kind=='h':return '<h2>'+escape(txt)+'</h2>'
    if kind=='caption':return '<p class="caption">'+escape(txt)+'</p>'
    return '<p>'+escape(txt)+'</p>'


def article(key,i):
    p=PROJECTS[key]
    heading=p['title'][i]
    info=p['evidence']
    material=link(GITHUB+key+'/blob/main/'+info[2],info[i],'',True)
    forum, language, thread = p['discussion']
    message = (f'{forum} discussion', f'{forum} 社区讨论')[i]
    if language != LANGS[i]:
        message += (' (中文)', '（英文）')[i]
    idx=list(PROJECTS)
    more=idx[(idx.index(key)+1)%len(idx)]
    clip=''
    if 'video' in p:
        clip=f'''<details class="film">
          <summary><i aria-hidden="true"></i>{('Watch the 32-second replay','看 32 秒回放')[i]}</summary>
          <video aria-label="{p['video'][i]}" preload="none" playsinline controls poster="/assets/replays/{key}-{LANGS[i]}.jpg" src="/assets/replays/{key}-{LANGS[i]}.mp4"></video>
          <p class="caption">{p['video'][i]}</p>
        </details>'''
    content='\n          '.join(block(q,i) for q in p['blocks'])
    body=f'''<article class="note">
        <p class="crumb">{link(lang_path(i)+'#notes',('← Notes','← 开发笔记')[i])} <span>/</span> {p['name']}</p>
        <h1>{escape(heading)}</h1>
        <p class="date"><time datetime="{p['published'][:10]}">{day(p['published'],i)}</time></p>
        <p class="lead">{escape(p['lead'][i])}</p>
        <div class="refs">{link(demo(key,i),p['label'][i],'',True)}{material}</div>
        <div class="copy">
          {content}
          {clip}
        </div>
        <div class="source">{link(GITHUB+key,('Source on GitHub','GitHub 源码')[i],'',True)}{link(thread,message,'',True)}</div>
        <div class="next"><span>{('Next','下一篇')[i]}</span>{link(note_path(more,i),PROJECTS[more]['title'][i]+' →')}</div>
      </article>'''
    return layout(i,heading+' · '+p['name']+' · ALTERLK',p['summary'][i],key,body)


def feed(i):
    url=canonical(lang_path(i))
    entries=[]
    for k,v in PROJECTS.items():
        linkto=canonical(note_path(k,i))
        entries.append(f'''  <entry>
    <id>{linkto}</id><title>{escape(v["title"][i])}</title>
    <published>{v["published"]}</published><updated>{changed(v)}</updated><link href="{linkto}"/>
    <link rel="replies" type="text/html" hreflang="{v['discussion'][1]}" href="{v['discussion'][2]}"/>
    <summary>{escape(v["lead"][i])}</summary>
  </entry>''')
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="{LANGS[i]}">
  <id>{url}feed.xml</id><title>ALTERLK · {('Notes','开发笔记')[i]}</title>
  <updated>{max(map(changed,PROJECTS.values()))}</updated><author><name>ALTERLK</name></author>
  <link href="{url}feed.xml" rel="self"/><link href="{url}"/>
{chr(10).join(entries)}
</feed>
'''


def build():
    for i in range(2):
        path=lang_path(i)
        FILES[path+'index.html']=home(i)
        FILES[path+'feed.xml']=feed(i)
        for k in PROJECTS:
            FILES[note_path(k,i)+'index.html']=article(k,i)
    urls=[canonical(p[:-10]) for p in FILES if p.endswith('index.html')]
    FILES['/sitemap.xml']='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+url+'</loc></url>\n' for url in urls)+'</urlset>\n'
    FILES['/robots.txt']='User-agent: *\nAllow: /\nSitemap: '+PAGES+'sitemap.xml\n'
    for path,text in FILES.items():
        text='\n'.join(line.rstrip() for line in text.splitlines())+'\n'
        f=ROOT/path[1:]
        if path.endswith('.xml'):ElementTree.fromstring(text)
        if '--check' in sys.argv:
            assert f.read_text(encoding='utf8')==text,path
        else:
            f.parent.mkdir(exist_ok=True,parents=True)
            f.write_text(text,encoding='utf8',newline='\n')
    print(f'{len(urls)} pages, two feeds and a sitemap.')


if __name__=='__main__':
    build()
