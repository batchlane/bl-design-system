import os, subprocess, sys, shutil
sys.path.insert(0,'/workspace/brand-assets')
from _lib import *

U='batchlane-universal'
P[U]=dict(font='Geist', bg='#F8FAFC', ink='#0F172A', muted='#475569', accent='#2563EB', accent_soft='#EFF6FF',
   on_accent='#FFFFFF', card='#FFFFFF', border='#E2E8F0', bar='#1A2B4A', barh='8px', rcard='16px',
   name='Batchlane', domain='batchlane.com', tagline='batchlane.com')
UD=os.path.join(ROOT,U)
HEAD1='Trade and catalog tools,'; HEAD2='built by Batchlane.'
SUB='Products, catalogs, and regional marketplaces.'
DOM='batchlane.com'
PILLARS=[('catalog','Catalogs','Organize and share products'),
         ('layers','Products','Keep items and sets ready'),
         ('globe','Marketplaces','Connect across regions')]

def write(name, html):
    p=os.path.join(UD,'templates',name+'.html'); open(p,'w').write(html); return p

def foot():
    return f'<div class="foot"><span class="tag">Batchlane</span><span class="dom">{DOM}</span></div>'

def eco_rows(k=1.0):
    rows=[]
    for i,(ic,t,d) in enumerate(PILLARS):
        bd = '' if i==len(PILLARS)-1 else f'border-bottom:1px solid #E2E8F0;'
        rows.append(f'''<div style="display:flex;align-items:center;gap:{20*k}px;padding:{20*k}px {26*k}px;{bd}">
<div style="width:{64*k}px;height:{64*k}px;border-radius:{16*k}px;background:#EFF6FF;color:#2563EB;display:flex;align-items:center;justify-content:center;flex:none">{icon(ic,34*k)}</div>
<div style="display:flex;flex-direction:column;gap:{3*k}px"><span style="font-size:{26*k}px;font-weight:600;color:#0F172A;line-height:1.2">{t}</span><span style="font-size:{20*k}px;color:#475569;line-height:1.3;white-space:nowrap">{d}</span></div></div>''')
    return f'''<div style="width:{470*k}px;background:#fff;border:1px solid #E2E8F0;border-radius:{20*k}px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 {24*k}px {48*k}px rgba(15,23,42,.08)">{''.join(rows)}</div>'''

def eco_cols(k=1.0, w=None):
    cols=[]
    for i,(ic,t,d) in enumerate(PILLARS):
        bd = '' if i==len(PILLARS)-1 else 'border-right:1px solid #E2E8F0;'
        cols.append(f'''<div style="flex:1;display:flex;flex-direction:column;align-items:center;text-align:center;gap:{16*k}px;padding:{36*k}px {22*k}px;{bd}">
<div style="width:{84*k}px;height:{84*k}px;border-radius:{20*k}px;background:#EFF6FF;color:#2563EB;display:flex;align-items:center;justify-content:center">{icon(ic,44*k)}</div>
<div style="display:flex;flex-direction:column;gap:{6*k}px"><span style="font-size:{30*k}px;font-weight:600;color:#0F172A">{t}</span><span style="font-size:{22*k}px;color:#475569;line-height:1.3">{d}</span></div></div>''')
    ww = f'width:{w}px;' if w else 'width:100%;'
    return f'''<div style="{ww}background:#fff;border:1px solid #E2E8F0;border-radius:{22*k}px;overflow:hidden;display:flex;box-shadow:0 {24*k}px {48*k}px rgba(15,23,42,.08)">{''.join(cols)}</div>'''

# ---------- banners ----------
def banner(fmt):
    H={'xh':58,'li':48,'fb':36}[fmt]
    k={'xh':0.92,'li':0.74,'fb':0.50}[fmt]
    body=f'''<div class="banner"><div class="left">{wm(U,'light',H)}<h2>{HEAD1}<br>{HEAD2}</h2><span class="sub">{SUB}</span><span class="dom">{DOM}</span></div><div style="z-index:2">{eco_rows(k)}</div></div>'''
    return page(U, fmt, body, '.banner h2{letter-spacing:-0.015em} .fb .banner{--bpx:44px} .fb .banner .left{gap:14px} .li .banner .left{gap:18px}')

# ---------- avatar ----------
def avatar():
    svg=open(os.path.join(UD,'mark.svg')).read().replace('<svg ','<svg style="width:680px;height:680px;display:block" ',1)
    body=f'<div style="position:absolute;inset:0;background:#1A2B4A;display:flex;align-items:center;justify-content:center">{svg}</div>'
    return page(U,'av',body,'.topbar{display:none}')

# ---------- ecosystem spotlight ----------
def spotlight(fmt):
    if fmt=='sq':
        body=f'''<div class="post"><div class="head">{wm(U,'light',46)}<span class="meta">Batchlane ecosystem</span></div>
<div class="body" style="flex-direction:column;align-items:center;gap:44px;padding-top:40px">
 <div style="text-align:center;display:flex;flex-direction:column;gap:16px;align-items:center"><h1 style="font-size:60px">{HEAD1}<br>{HEAD2}</h1><p class="lead">{SUB}</p></div>
 <div style="flex:none">{eco_rows(1.25)}</div>
</div>{foot()}</div>'''
    else:
        body=f'''<div class="post"><div class="head">{wm(U,'light',52)}<span class="meta">Batchlane ecosystem</span></div>
<div class="body" style="flex-direction:column;align-items:center;justify-content:center;gap:90px">
 <div style="text-align:center;display:flex;flex-direction:column;gap:24px;align-items:center"><h1>{HEAD1}<br>{HEAD2}</h1><p class="lead">{SUB}</p></div>
 <div style="flex:none">{eco_rows(1.55)}</div>
</div>{foot()}</div>'''
    return page(U, fmt, body)

# ---------- workflow ----------
STEPS=[('layers','Organize products','Keep items and sets ready.','Items and sets'),
       ('share','Share catalogs','Send one catalog instead of many files.','One catalog'),
       ('globe','Connect across markets','Reach people across regions.','Across regions')]
WORK_CSS=r'''
.step .txt{flex:1;min-width:0}
.sq .step .mini,.story .step .mini{min-width:0;flex:none;white-space:nowrap}
.story .step .mini{font-size:20px}
.wide .step{min-height:400px}
.wide .step .mini{min-height:76px}
'''
def step_card(n, ic, title, desc, mini, horiz):
    m=f'<div class="mini">{mini}</div>'
    if horiz:
        return f'<div class="step"><div class="num">{n}</div><div class="ico">{icon(ic,36)}</div><div class="txt"><h3>{title}</h3><p>{desc}</p></div>{m}</div>'
    return f'<div class="step"><div style="display:flex;justify-content:space-between;align-items:center"><div class="ico">{icon(ic,36)}</div><div class="num">{n}</div></div><div class="txt"><h3>{title}</h3><p>{desc}</p></div>{m}</div>'

def workflow(fmt):
    horiz = fmt in ('sq','story')
    parts=[]
    for i,(ic,t,d,mt) in enumerate(STEPS):
        mic = ['layers','catalog','globe'][i]
        mini=f'<span style="color:var(--accent);display:flex">{icon(mic,24)}</span><span style="color:var(--ink);font-weight:500">{mt}</span>'
        parts.append(step_card(i+1, ic, t, d, mini, horiz))
        if not horiz and i<2: parts.append(f'<div class="conn">{icon("arrow-right",34)}</div>')
    hh={'wide':40,'sq':38,'story':42}[fmt]
    gap={'wide':44,'sq':40,'story':52}[fmt]
    body=f'''<div class="post"><div class="head">{wm(U,'light',hh)}<span class="meta">How it fits together</span></div>
<div class="body" style="flex-direction:column;justify-content:center;gap:{gap}px"><h1>Organize products.<br>Share catalogs. Connect.</h1><div class="wf" {'style="align-items:stretch"' if fmt=='wide' else ''}>{''.join(parts)}</div></div>{foot()}</div>'''
    return page(U, fmt, body, WORK_CSS)

# ---------- carousel ----------
def carousel():
    dots=''.join(f'<i class="{"on" if i==0 else ""}"></i>' for i in range(4))
    body=f'''<div class="post"><div class="head">{wm(U,'light',38)}<span class="badge"><b>01</b>Overview</span></div>
<div class="body" style="flex-direction:column;justify-content:center;gap:44px">
 <div style="display:flex;flex-direction:column;gap:18px"><h1>{HEAD1}<br>{HEAD2}</h1><p class="lead">{SUB}</p></div>
 {eco_cols(1.0)}
</div>
<div class="foot"><span class="tag">{DOM}</span><div class="dots">{dots}</div></div></div>'''
    return page(U,'sq',body)

# ---------- OG ----------
def og():
    mark=open(os.path.join(UD,'mark-light.svg')).read().replace('<svg ','<svg style="width:150px;height:150px;display:block" ',1)
    html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Batchlane</title><style>
{tokens(U)}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1200px;height:630px;overflow:hidden;background:#F8FAFC;font-family:Geist,sans-serif;-webkit-font-smoothing:antialiased}}
.og{{position:relative;width:1200px;height:630px;background:#F8FAFC}}
.bar{{position:absolute;left:0;right:0;top:0;height:10px;background:#1A2B4A}}
.top{{position:absolute;left:72px;right:72px;top:52px;display:flex;align-items:center;justify-content:space-between}}
.pill{{font-size:17px;font-weight:600;letter-spacing:.14em;color:#2563EB;border:1px solid #DBEAFE;background:#fff;border-radius:999px;padding:10px 20px}}
.txt{{position:absolute;left:72px;top:196px;width:720px;display:flex;flex-direction:column;gap:22px}}
h1{{font-size:62px;font-weight:700;line-height:1.1;letter-spacing:-0.015em;color:#0F172A}}
.sub{{font-size:27px;color:#475569;line-height:1.35}}
.card{{position:absolute;right:72px;top:206px;width:250px;height:250px;border-radius:40px;background:#fff;border:1px solid #E2E8F0;display:flex;align-items:center;justify-content:center;box-shadow:0 24px 48px rgba(15,23,42,.08)}}
.line{{position:absolute;left:72px;right:72px;bottom:92px;height:1px;background:#E2E8F0}}
.fl{{position:absolute;left:72px;bottom:38px;display:flex;align-items:center;gap:12px;font-size:24px;font-weight:500;color:#334155}}
.fl i{{width:12px;height:12px;border-radius:999px;background:#2563EB;display:block}}
.fr{{position:absolute;right:72px;bottom:38px;font-size:22px;font-weight:600;letter-spacing:.14em;color:#475569}}
</style></head><body><div class="og"><div class="bar"></div>
<div class="top">{wm(U,'light',52)}<span class="pill">BATCHLANE</span></div>
<div class="txt"><h1>{HEAD1}<br>{HEAD2}</h1><div class="sub">{SUB}</div></div>
<div class="card">{mark}</div>
<div class="line"></div><div class="fl"><i></i>{DOM}</div><div class="fr">BATCHLANE</div>
</div></body></html>'''
    return html

jobs=[]
def add(name, html, out, w, h):
    jobs.append((write(name,html), out, w, h))

add('banner-x-header',banner('xh'),os.path.join(UD,'banners/x-header-1500x500.png'),1500,500)
add('banner-linkedin',banner('li'),os.path.join(UD,'banners/linkedin-banner-1584x396.png'),1584,396)
add('banner-facebook-cover',banner('fb'),os.path.join(UD,'banners/facebook-cover-820x312.png'),820,312)
add('avatar',avatar(),os.path.join(UD,'avatar-1024.png'),1024,1024)
add('ecosystem-spotlight-square',spotlight('sq'),os.path.join(UD,'renders/ecosystem-spotlight-1080x1080.png'),1080,1080)
add('ecosystem-spotlight-story',spotlight('story'),os.path.join(UD,'renders/ecosystem-spotlight-1080x1920.png'),1080,1920)
add('workflow-square',workflow('sq'),os.path.join(UD,'renders/workflow-1080x1080.png'),1080,1080)
add('workflow-wide',workflow('wide'),os.path.join(UD,'renders/workflow-1600x900.png'),1600,900)
add('workflow-story',workflow('story'),os.path.join(UD,'renders/workflow-1080x1920.png'),1080,1920)
add('carousel-slide-square',carousel(),os.path.join(UD,'renders/carousel-slide-1080x1080.png'),1080,1080)
add('og-1200x630',og(),os.path.join(ROOT,'exports/universal/og-1200x630.png'),1200,630)

for hp,png,w,h in jobs:
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{h}','--virtual-time-budget=4000',f'--screenshot={png}',f'file://{hp}'],capture_output=True)
    print(png)
