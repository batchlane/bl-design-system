import os, re, shutil, subprocess, sys
ROOT='/workspace/brand-assets'
ICON=os.path.join(ROOT,'icons')
BASE=open(os.path.join(ROOT,'shared-base.css')).read()

def icon(name, size=24, color=None, sw=None):
    s=open(os.path.join(ICON,name+'.svg')).read()
    s=re.sub(r'width="24" height="24"','width="%s" height="%s"'%(size,size),s,count=1)
    s=s.replace('<svg ','<svg class="ic" ',1)
    if color: s=s.replace('currentColor',color)
    if sw: s=s.replace('stroke-width="1.8"','stroke-width="%s"'%sw)
    return s

def wm(prod, variant, height):
    return f'<img class="wm" src="../wordmark-{variant}.svg" style="height:{height}px">'

P = {
 'bl-catalog': dict(
   font='Inter', bg='#F6F1EC', ink='#2B2B2B', muted='#6B6259', accent='#C65D3B', accent_soft='#F1E2D9',
   on_accent='#FFFFFF', card='#FFFFFF', border='#E4D8D1', bar='#C65D3B', barh='10px', rcard='20px',
   name='BL Catalog', domain='', tagline='Your catalog, ready to share.'),
 'batchlane-uae': dict(
   font='Geist', bg='#F8FAFC', ink='#0F172A', muted='#475569', accent='#047857', accent_soft='#ECFDF5',
   on_accent='#FFFFFF', card='#FFFFFF', border='#E2E8F0', bar='#047857', barh='8px', rcard='16px',
   name='Batchlane UAE', domain='batchlane.ae', tagline='batchlane.ae'),
 'batchlane-india': dict(
   font='Geist', bg='#F8FAFC', ink='#0F172A', muted='#475569', accent='#2563EB', accent_soft='#EFF6FF',
   on_accent='#FFFFFF', card='#FFFFFF', border='#E2E8F0', bar='#1A2B4A', barh='8px', rcard='16px',
   name='Batchlane India', domain='batchlane.co.in', tagline='batchlane.co.in'),
}

def tokens(prod):
    p=P[prod]
    return ':root{'+''.join(f'--{k.replace("_","-")}:{v};' for k,v in p.items() if k in ('font','bg','ink','muted','accent','accent_soft','on_accent','card','border','bar','barh'))+f'--r-card:{p["rcard"]};'+'}'

def page(prod, cls, body, extra_css=''):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{P[prod]["name"]}</title><style>\n{tokens(prod)}\n{BASE}\n{extra_css}\n</style></head><body class="{cls}"><div class="frame"><div class="topbar"></div>{body}</div></body></html>'

# ---------------- product-specific UI CSS ----------------
CAT_UI = r'''
/* Look B VR-0 tokens for in-app mockups */
.phone{background:#2B2B2B;border-radius:64px;padding:16px;flex:none;box-shadow:0 30px 60px rgba(43,43,43,.14)}
.screen{background:#FAF9F6;border-radius:50px;overflow:hidden;position:relative;display:flex;flex-direction:column;color:#241F19}
.sbar{display:flex;justify-content:space-between;align-items:center;padding:22px 36px 6px;font-size:17px;font-weight:600;color:#241F19}
.sbar .dots{display:flex;gap:6px}.sbar .dots i{width:9px;height:9px;border-radius:9px;background:#241F19;display:block;opacity:.8}
.appbar{display:flex;align-items:center;justify-content:space-between;padding:14px 28px 10px}
.appbar .t{font-size:30px;font-weight:600}
.appbar .sync{display:flex;align-items:center;gap:8px;font-size:16px;font-weight:500;color:#6B6558;background:#F3F0E9;border-radius:999px;padding:7px 14px}
.searchf{margin:8px 28px 14px;height:52px;border:1px solid #B8B2A3;border-radius:12px;background:#fff;display:flex;align-items:center;gap:12px;padding:0 16px;color:#8A8476;font-size:18px}
.filters{display:flex;gap:10px;padding:0 28px 14px}
.filters span{border-radius:999px;padding:8px 16px;font-size:16px;font-weight:500;border:1px solid #DCD6C8;color:#6B6558;background:#fff}
.filters span.on{background:#C2542E;border-color:#C2542E;color:#FDF9F2}
.list{margin:0 28px;background:#fff;border:1px solid #DCD6C8;border-radius:16px;overflow:hidden}
.prow{display:flex;align-items:center;gap:16px;padding:16px 18px;border-bottom:1px solid #DCD6C8}
.prow:last-child{border-bottom:none}
.thumb{width:64px;height:64px;border-radius:10px;background:#E8DDD6;flex:none}
.thumb.a{background:#E8C4B5}
.lines{flex:1;display:flex;flex-direction:column;gap:9px}
.lines b{display:block;height:12px;border-radius:6px;background:#D9CBC3}
.lines u{display:block;height:10px;border-radius:5px;background:#E8DDD6;text-decoration:none}
.pill{border-radius:999px;padding:6px 13px;font-size:15px;font-weight:600;flex:none}
.pill.ready{background:#E4F0E6;color:#2C6138}
.pill.low{background:#FBEEDC;color:#7A5312}
.pill.info{background:#E6ECF3;color:#2E4C6B}
.actions{margin:16px 28px 0;display:flex;gap:12px}
.actions div{flex:1;height:54px;border-radius:12px;display:flex;align-items:center;justify-content:center;gap:10px;font-size:18px;font-weight:600}
.actions .pdf{background:#C2542E;color:#FDF9F2}
.actions .wa{background:#fff;border:1.5px solid #C2542E;color:#C2542E}
.nav{position:absolute;left:24px;right:24px;bottom:22px;height:72px;border-radius:24px;background:rgba(250,249,246,.86);border:1px solid #DCD6C8;display:flex;align-items:center;justify-content:space-around;backdrop-filter:blur(20px)}
.nav div{display:flex;flex-direction:column;align-items:center;gap:4px;font-size:13px;font-weight:500;color:#6B6558}
.nav div.on{color:#C2542E}
.float{position:absolute;background:#fff;border:1px solid #E4D8D1;border-radius:18px;padding:16px 20px;display:flex;align-items:center;gap:14px;box-shadow:0 16px 36px rgba(43,43,43,.10);font-size:22px;font-weight:500;color:#2B2B2B}
.float small{display:block;font-size:17px;font-weight:400;color:#6B6259;margin-top:2px}
.float .fi{width:46px;height:46px;border-radius:12px;background:#F1E2D9;color:#C65D3B;display:flex;align-items:center;justify-content:center}
'''

MKT_UI = r'''
.browser{background:#fff;border:1px solid var(--border);border-radius:18px;overflow:hidden;box-shadow:0 30px 60px rgba(15,23,42,.10);display:flex;flex-direction:column;flex:none}
.chrome{height:54px;background:#F1F5F9;border-bottom:1px solid var(--border);display:flex;align-items:center;gap:14px;padding:0 18px}
.chrome .tl{display:flex;gap:8px}.chrome .tl i{width:12px;height:12px;border-radius:12px;background:#CBD5E1;display:block}
.chrome .url{flex:1;height:32px;border-radius:8px;background:#fff;border:1px solid var(--border);display:flex;align-items:center;gap:8px;padding:0 12px;font-size:15px;color:#64748B}
.bnav{height:68px;background:#fff;border-bottom:1px solid var(--border);display:flex;align-items:center;justify-content:space-between;padding:0 28px}
.bnav .links{display:flex;gap:28px;font-size:17px;font-weight:500;color:#475569}
.bnav .links span.on{color:var(--nav-active,var(--accent));font-weight:600}
.bcontent{padding:26px 28px 28px;display:flex;flex-direction:column;gap:18px;background:#F8FAFC;flex:1}
.ptitle{font-size:26px;font-weight:700;color:#0F172A}
.psub{font-size:16px;color:#64748B;margin-top:4px}
.status{display:flex;align-items:center;gap:14px;border-radius:12px;padding:16px 18px;border:1px solid var(--ok-bd,#A7F3D0);background:var(--ok-bg,#ECFDF5);color:var(--ok-fg,#065F46)}
.status b{display:block;font-size:18px;font-weight:600}
.status small{display:block;font-size:15px;margin-top:2px;opacity:.9}
.tbl.m3 .tr{grid-template-columns:1fr 44px 120px}
.tbl.m3 .tr span{white-space:nowrap}
.tbl{background:#fff;border:1px solid var(--border);border-radius:12px;overflow:hidden}
.tbl .tr{display:grid;grid-template-columns:var(--c,1fr 80px 150px 160px);padding:14px 18px;font-size:16px;color:#475569;border-bottom:1px solid var(--border);align-items:center}
.tbl .tr:last-child{border-bottom:none}
.tbl .tr.h{background:#F1F5F9;font-weight:600;color:#0F172A;font-size:15px}
.tbl .tr span:nth-child(n+2){text-align:right;font-variant-numeric:tabular-nums}
.tbl .tr.total{font-weight:700;color:#0F172A;background:#fff}
.item{display:flex;align-items:center;gap:12px}
.item i{width:36px;height:36px;border-radius:8px;background:#F1F5F9;border:1px solid var(--border);display:block;flex:none}
.example{font-size:14px;color:#64748B;text-align:right}
.mcard{background:#fff;border:1px solid var(--border);border-radius:12px;padding:16px 18px;display:flex;flex-direction:column;gap:10px}
'''

def phone_catalog(w=470, h=900, rows=5):
    prow=lambda th,a,b,pill,pl: f'<div class="prow"><div class="thumb {th}"></div><div class="lines"><b style="width:{a}%"></b><u style="width:{b}%"></u></div><span class="pill {pl}">{pill}</span></div>'
    data=[('a',72,44,'Ready','ready'),('',60,38,'Synced','info'),('',68,46,'Low stock','low'),('a',56,34,'Ready','ready'),('',64,40,'Ready','ready'),('',58,36,'Synced','info')][:rows]
    return f'''<div class="phone" style="width:{w}px;height:{h}px"><div class="screen" style="width:{w-32}px;height:{h-32}px">
<div class="sbar"><span>9:41</span><div class="dots"><i></i><i></i><i></i></div></div>
<div class="appbar"><span class="t">Catalog</span><span class="sync">{icon('check-circle',18,'#2C6138')}Synced</span></div>
<div class="searchf">{icon('search',20,'#8A8476')}Search products</div>
<div class="filters"><span class="on">All</span><span>Ready</span><span>Low stock</span></div>
<div class="list">{''.join(prow(*d) for d in data)}</div>
<div class="actions" style="margin-bottom:112px"><div class="pdf">{icon('pdf',22,'#FDF9F2')}Share PDF</div><div class="wa">{icon('whatsapp',22,'#C2542E')}WhatsApp</div></div>
<div class="nav"><div class="on">{icon('catalog',24,'#C2542E')}Catalog</div><div>{icon('search',24,'#6B6558')}Search</div><div>{icon('team',24,'#6B6558')}Team</div><div>{icon('share',24,'#6B6558')}Share</div></div>
</div></div>'''

