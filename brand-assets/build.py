import os, subprocess, sys
sys.path.insert(0,'/workspace/brand-assets')
from _lib import *

def write(prod, name, html):
    p=os.path.join(ROOT,prod,'templates',name+'.html')
    open(p,'w').write(html); return p

# ======================= BL CATALOG =======================
C='bl-catalog'
def cat_foot():
    return f'<div class="foot"><span class="tag">Your catalog, ready to share.</span></div>'

def cat_spotlight(fmt):
    if fmt=='sq':
        body=f'''<div class="post"><div class="head">{wm(C,'light',38)}<span class="meta">Android app</span></div>
<div class="body" style="align-items:center;gap:40px;padding-top:20px">
 <div style="flex:1;display:flex;flex-direction:column;gap:28px">
  <h1>Your whole catalog, on one screen</h1>
  <p class="lead">Add, check and share products from your phone.</p>
  <div style="display:flex;flex-direction:column;gap:14px;margin-top:8px">
   <span class="chip" style="width:max-content">{icon('offline',24,'#C65D3B')}Works offline</span>
   <span class="chip" style="width:max-content">{icon('sync',24,'#C65D3B')}Syncs with your team</span>
   <span class="chip" style="width:max-content">{icon('share',24,'#C65D3B')}Share as PDF or WhatsApp</span>
  </div>
 </div>
 <div style="position:relative">{phone_catalog(440,800,3)}</div>
</div>{cat_foot()}</div>'''
    else:
        body=f'''<div class="post"><div class="head">{wm(C,'light',42)}<span class="meta">Android app</span></div>
<div class="body" style="flex-direction:column;align-items:center;gap:44px;padding-top:56px">
 <div style="text-align:center;display:flex;flex-direction:column;gap:22px;align-items:center"><h1>Your whole catalog,<br>on one screen</h1><p class="lead">Add, check and share products from your phone.</p></div>
 <div style="position:relative">{phone_catalog(500,820,4)}</div>
 <div style="display:flex;gap:18px;margin-bottom:34px"><span class="chip">{icon('offline',24,'#C65D3B')}Saved offline</span><span class="chip">{icon('sync',24,'#C65D3B')}Synced with your team</span><span class="chip">{icon('share',24,'#C65D3B')}PDF or WhatsApp</span></div>
</div>{cat_foot()}</div>'''
    return page(C, fmt, body, CAT_UI)

def step_card(n, ic, title, desc, mini_html, horiz):
    mini=f'<div class="mini">{mini_html}</div>'
    if horiz:
        return f'<div class="step"><div class="num">{n}</div><div class="ico">{icon(ic,36)}</div><div class="txt"><h3>{title}</h3><p>{desc}</p></div>{mini}</div>'
    return f'<div class="step"><div style="display:flex;justify-content:space-between;align-items:center"><div class="ico">{icon(ic,36)}</div><div class="num">{n}</div></div><div class="txt"><h3>{title}</h3><p>{desc}</p></div>{mini}</div>'

CAT_STEPS=[
 ('offline','Add offline','Add or edit products with no connection.','<span style="width:34px;height:34px;border-radius:8px;background:#E8C4B5;display:block"></span><span style="display:flex;flex-direction:column;gap:6px;flex:1"><b style="display:block;height:9px;width:70%;border-radius:5px;background:#D9CBC3"></b><b style="display:block;height:8px;width:45%;border-radius:4px;background:#E8DDD6"></b></span><span class="pill" style="background:#FBEEDC;color:#7A5312;font-size:15px;border-radius:999px;padding:5px 11px;font-weight:600">Saved</span>'),
 ('sync','Sync with team','Changes sync once you are back online.','<span style="color:#2C6138;display:flex">'+icon('check-circle',26,'#2C6138')+'</span><span style="color:#2B2B2B;font-weight:500">Synced</span><span style="margin-left:auto">Up to date</span>'),
 ('share','Share one set','Send one catalog as PDF or on WhatsApp.','<span style="display:flex;align-items:center;gap:8px;border:1px solid #E4D8D1;border-radius:999px;padding:6px 12px;background:#fff;color:#2B2B2B;font-weight:500">'+icon('pdf',20,'#C65D3B')+'PDF</span><span style="display:flex;align-items:center;gap:8px;border:1px solid #E4D8D1;border-radius:999px;padding:6px 12px;background:#fff;color:#2B2B2B;font-weight:500">'+icon('whatsapp',20,'#C65D3B')+'WhatsApp</span>'),
]

def workflow(prod, fmt, steps, headline, foot, label, ui_css):
    horiz = fmt in ('sq','story')
    parts=[]
    for i,(ic,t,d,m) in enumerate(steps):
        parts.append(step_card(i+1, ic, t, d, m, horiz))
        if not horiz and i<len(steps)-1:
            parts.append(f'<div class="conn">{icon("arrow-right",34)}</div>')
    if fmt=='wide':
        body=f'''<div class="post"><div class="head">{wm(prod,'light',40)}<span class="meta">{label}</span></div>
<div class="body" style="flex-direction:column;justify-content:center;gap:44px"><h1>{headline}</h1><div class="wf" style="align-items:stretch">{''.join(parts)}</div></div>{foot}</div>'''
    elif fmt=='sq':
        body=f'''<div class="post"><div class="head">{wm(prod,'light',38)}<span class="meta">{label}</span></div>
<div class="body" style="flex-direction:column;justify-content:center;gap:40px"><h1>{headline}</h1><div class="wf">{''.join(parts)}</div></div>{foot}</div>'''
    else:
        body=f'''<div class="post"><div class="head">{wm(prod,'light',42)}<span class="meta">{label}</span></div>
<div class="body" style="flex-direction:column;justify-content:center;gap:52px"><h1>{headline}</h1><div class="wf">{''.join(parts)}</div></div>{foot}</div>'''
    return page(prod, fmt, body, ui_css + WORK_CSS)

WORK_CSS=r'''
.step .txt{flex:1;min-width:0}
.sq .step .mini,.story .step .mini{min-width:0;flex:none;white-space:nowrap}
.story .step .mini{font-size:20px}
.wide .step{min-height:440px}
.wide .step .mini{min-height:76px}
'''

def cat_workflow(fmt):
    return workflow(C, fmt, CAT_STEPS, 'Add offline. Sync with team.<br>Share one set.', cat_foot(), 'How it works', CAT_UI)

def carousel(prod, fmt, badge_n, badge_label, headline, lead, detail, foot, ui_css, dots_on=1, dots_n=4):
    dots=''.join(f'<i class="{"on" if i==dots_on else ""}"></i>' for i in range(dots_n))
    body=f'''<div class="post"><div class="head">{wm(prod,'light',38)}<span class="badge"><b>{badge_n}</b>{badge_label}</span></div>
<div class="body" style="flex-direction:column;justify-content:center;gap:36px">
 <div style="display:flex;flex-direction:column;gap:18px"><h1>{headline}</h1><p class="lead">{lead}</p></div>
 {detail}
</div>
<div class="foot"><span class="tag">{foot}</span><div class="dots">{dots}</div></div></div>'''
    return page(prod, fmt, body, ui_css)

def cat_carousel():
    detail=f'''<div style="display:flex;gap:28px;align-items:stretch">
  <div style="flex:1.25;background:#FAF9F6;border:1px solid #E4D8D1;border-radius:20px;padding:24px;display:flex;flex-direction:column;gap:16px">
    <div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:26px;font-weight:600;color:#241F19">Catalog</span><span class="sync" style="display:flex;align-items:center;gap:8px;font-size:17px;font-weight:500;color:#6B6558;background:#F3F0E9;border-radius:999px;padding:7px 14px">{icon('offline',18,'#6B6558')}Offline</span></div>
    <div class="list" style="margin:0">
      <div class="prow"><div class="thumb a"></div><div class="lines"><b style="width:70%"></b><u style="width:42%"></u></div><span class="pill ready">Ready</span></div>
      <div class="prow"><div class="thumb"></div><div class="lines"><b style="width:58%"></b><u style="width:36%"></u></div><span class="pill" style="background:#F5E4DC;color:#A34424">Edited</span></div>
      <div class="prow"><div class="thumb"></div><div class="lines"><b style="width:66%"></b><u style="width:40%"></u></div><span class="pill low">Low stock</span></div>
    </div>
  </div>
  <div style="flex:.75;display:flex;flex-direction:column;gap:20px">
    <div style="flex:1;background:#fff;border:1px solid #E4D8D1;border-radius:20px;padding:26px;display:flex;flex-direction:column;gap:14px;justify-content:center"><div style="color:#C65D3B">{icon('phone',40)}</div><div style="font-size:26px;font-weight:600">Saved on your phone</div><div style="font-size:21px;color:#6B6259;line-height:1.35">Edits stay on the device until you reconnect.</div></div>
    <div style="flex:1;background:#fff;border:1px solid #E4D8D1;border-radius:20px;padding:26px;display:flex;flex-direction:column;gap:14px;justify-content:center"><div style="color:#C65D3B">{icon('sync',40)}</div><div style="font-size:26px;font-weight:600">Syncs later</div><div style="font-size:21px;color:#6B6259;line-height:1.35">Your team sees the update once it syncs.</div></div>
  </div>
</div>'''
    return carousel(C,'sq','02','Tip','Edit products<br>without signal', 'Changes are saved on your phone and sync when you are back online.', detail, 'Your catalog, ready to share.', CAT_UI, 1, 4)

# ======================= MARKETPLACE (UAE / India) =======================
def market_browser(prod, w, h, mobile=False):
    uae = prod=='batchlane-uae'
    dom = 'batchlane.ae' if uae else 'batchlane.co.in'
    cur = 'AED' if uae else '₹'
    def m(v): return f'AED {v}' if uae else f'₹{v}'
    rows = [('Lot A','12', m('250.00' if uae else '1,250.00'), m('3,000.00' if uae else '15,000.00')), ('Lot B','24', m('180.00' if uae else '860.00'), m('4,320.00' if uae else '20,640.00')), ('Lot C','10', m('320.00' if uae else '1,490.00'), m('3,200.00' if uae else '14,900.00'))]
    total = m('10,520.00' if uae else '50,540.00')
    nav = '<span class="on">Orders</span><span>Payments</span>'
    status_title = 'Payment recorded' if uae else 'Quote received'
    status_msg = 'Your payment is recorded for this order.' if uae else 'A supplier replied to your requirement.'
    title = 'Order details' if uae else 'Requirement details'
    sub = 'Illustrative example' 
    trs=''.join(f'<div class="tr"><span class="item"><i></i>{a}</span><span>{q}</span><span>{p}</span><span>{amt}</span></div>' for a,q,p,amt in rows)
    price_h = 'Unit price' 
    return f'''<div class="browser" style="width:{w}px;height:{h}px">
<div class="chrome"><div class="tl"><i></i><i></i><i></i></div><div class="url">{icon('shield',15,'#64748B')}{dom}</div></div>
<div class="bnav"><img class="wm" src="../wordmark-light.svg" style="height:34px"><div class="links">{nav}</div></div>
<div class="bcontent">
 <div><div class="ptitle">{title}</div><div class="psub">{sub}</div></div>
 <div class="status">{icon('check-circle',26)}<div><b>{status_title}</b><small>{status_msg}</small></div></div>
 <div class="tbl"><div class="tr h"><span>Item</span><span>Qty</span><span>{price_h}</span><span>Amount</span></div>{trs}<div class="tr total"><span>Total</span><span></span><span></span><span>{total}</span></div></div>
 <div class="example">Sample figures for illustration only</div>
</div></div>'''

def mkt_foot(prod):
    return f'<div class="foot"><span class="tag">{P[prod]["name"]}</span><span class="dom">{P[prod]["domain"]}</span></div>'

def mkt_spotlight(prod, fmt):
    uae = prod=='batchlane-uae'
    label = 'UAE marketplace' if uae else 'India marketplace'
    head = 'Orders and payments,<br>in one place' if uae else 'Requirements and quotes,<br>in one place'
    lead = 'Follow each order from payment to delivery.' if uae else 'Post what you need and compare supplier replies.'
    chips = [('shield','Verified suppliers'),('invoice','Clear payment status'),('truck','Delivery tracking')] if uae else [('search','Browse manufacturers and wholesalers'),('invoice','Negotiate MOQ and pricing'),('check-circle','Track enquiries and deals')]
    ch=''.join(f'<span class="chip" style="width:max-content">{icon(i,24,"var(--accent)")}{t}</span>' for i,t in chips)
    if fmt=='sq':
        chrow=ch.replace('flex-direction:column','flex-direction:row')
        body=f'''<div class="post"><div class="head">{wm(prod,'light',46)}<span class="meta">{label}</span></div>
<div class="body" style="flex-direction:column;align-items:center;gap:30px;padding-top:26px">
 <div style="text-align:center;display:flex;flex-direction:column;gap:14px;align-items:center"><h1 style="font-size:58px">{head}</h1><p class="lead">{lead}</p></div>
 <div style="flex:none">{market_browser(prod,760,560)}</div>
</div>{mkt_foot(prod)}</div>'''
    else:
        body=f'''<div class="post"><div class="head">{wm(prod,'light',52)}<span class="meta">{label}</span></div>
<div class="body" style="flex-direction:column;align-items:center;gap:56px;padding-top:60px">
 <div style="text-align:center;display:flex;flex-direction:column;gap:22px;align-items:center"><h1>{head}</h1><p class="lead">{lead}</p></div>
 <div>{market_browser(prod,840,760)}</div>
</div>{mkt_foot(prod)}</div>'''
    css = MKT_UI + ('' if uae else ':root{--ok-bd:#BFDBFE;--ok-bg:#EFF6FF;--ok-fg:#1D4ED8}')
    return page(prod, fmt, body, css)

def mini_lines(txt, ic=None):
    i = f'<span style="color:var(--accent);display:flex">{icon(ic,24)}</span>' if ic else ''
    return f'{i}<span style="color:var(--ink);font-weight:500">{txt}</span>'

def mkt_steps(prod):
    if prod=='batchlane-uae':
        return [
          ('search','Browse the catalog','Find products from suppliers on Batchlane UAE.',mini_lines('Products and suppliers','catalog')),
          ('invoice','Place an order or ask for a quote','Send your order or request pricing.',mini_lines('Order or quote','tag')),
          ('truck','Track payment and delivery','Follow AED payment status and delivery.',mini_lines('AED payment status','check-circle')),
        ]
    return [
      ('search','Browse or post a requirement','Find products, or post what you need.','<span style="color:var(--accent);display:flex">'+icon('tag',24)+'</span><span style="color:var(--ink);font-weight:500">Target price</span><span style="margin-left:auto">₹120/pc</span>'),
      ('invoice','Negotiate MOQ and pricing','Connect with suppliers and agree terms.',mini_lines('MOQ and pricing','team')),
      ('check-circle','Track enquiries and deals','Follow replies and deals in your dashboard.',mini_lines('Enquiries and deals','layers')),
    ]

def mkt_workflow(prod, fmt):
    head = 'Browse. Order.<br>Track payment and delivery.' if prod=='batchlane-uae' else 'Browse or post a requirement.<br>Negotiate. Track deals.'
    return workflow(prod, fmt, mkt_steps(prod), head, mkt_foot(prod), 'How it works', MKT_UI)

def mkt_carousel(prod):
    uae = prod=='batchlane-uae'
    if uae:
        headline='See payment status<br>at a glance'; lead='Each order shows whether its payment is recorded, cancelled or failed.'
        detail=f'''<div style="display:flex;flex-direction:column;gap:18px">
  <div class="status" style="padding:24px 26px">{icon('check-circle',34)}<div><b style="font-size:26px">Payment recorded</b><small style="font-size:20px">Your payment is recorded for this order.</small></div></div>
  <div class="status" style="padding:24px 26px;--ok-bd:#FDE68A;--ok-bg:#FFFBEB;--ok-fg:#78350F">{icon('tag',34)}<div><b style="font-size:26px">Order cancelled</b><small style="font-size:20px">This order was cancelled.</small></div></div>
  <div class="status" style="padding:24px 26px;--ok-bd:#FECACA;--ok-bg:#FEF2F2;--ok-fg:#B91C1C">{icon('shield',34)}<div><b style="font-size:26px">Payment failed</b><small style="font-size:20px">This payment did not go through.</small></div></div>
  <div class="example" style="font-size:18px">Illustrative status examples</div>
</div>'''
    else:
        headline='Post a requirement,<br>get supplier quotes'; lead='Tell suppliers what you need, including your target price.'
        detail=f'''<div style="display:flex;gap:24px;align-items:stretch">
 <div class="mcard" style="flex:1;padding:26px;gap:16px"><div style="font-size:20px;font-weight:600;color:#64748B">Your requirement</div>
   <div style="display:flex;gap:14px;align-items:center"><i style="width:64px;height:64px;border-radius:10px;background:#F1F5F9;border:1px solid #E2E8F0;display:block"></i><div style="display:flex;flex-direction:column;gap:8px;flex:1"><b style="display:block;height:14px;width:75%;border-radius:7px;background:#CBD5E1"></b><b style="display:block;height:12px;width:50%;border-radius:6px;background:#E2E8F0"></b></div></div>
   <div style="display:flex;justify-content:space-between;font-size:22px;color:#475569;border-top:1px solid #E2E8F0;padding-top:14px"><span>Target price</span><b style="color:#0F172A">₹120/pc</b></div>
   <div style="display:flex;justify-content:space-between;font-size:22px;color:#475569"><span>Quantity</span><b style="color:#0F172A">500 pcs</b></div></div>
 <div style="display:flex;align-items:center;color:var(--accent)">{icon('arrow-right',40)}</div>
 <div class="mcard" style="flex:1;padding:26px;gap:16px"><div style="font-size:20px;font-weight:600;color:#64748B">Supplier quote</div>
   <div style="display:flex;gap:14px;align-items:center"><i style="width:64px;height:64px;border-radius:10px;background:#EFF6FF;border:1px solid #BFDBFE;display:block"></i><div style="display:flex;flex-direction:column;gap:8px;flex:1"><b style="display:block;height:14px;width:70%;border-radius:7px;background:#CBD5E1"></b><b style="display:block;height:12px;width:45%;border-radius:6px;background:#E2E8F0"></b></div></div>
   <div style="display:flex;justify-content:space-between;font-size:22px;color:#475569;border-top:1px solid #E2E8F0;padding-top:14px"><span>Quoted price</span><b style="color:#0F172A">₹118/pc</b></div>
   <div style="display:flex;justify-content:space-between;font-size:22px;color:#475569"><span>MOQ</span><b style="color:#0F172A">100 pcs</b></div></div>
</div><div class="example" style="font-size:18px">Illustrative example</div>'''
    return carousel(prod,'sq','02','How it works' if not uae else 'Feature', headline, lead, detail, P[prod]['domain'], MKT_UI, 1, 4)

# ======================= BANNERS + AVATARS =======================
def banner(prod, fmt):
    p=P[prod]
    H={'xh':40,'li':34,'fb':26}[fmt] if prod=='bl-catalog' else {'xh':58,'li':48,'fb':36}[fmt]
    if prod=='bl-catalog':
        h2='Your catalog,<br>ready to share.'; sub='Add, sync and share your products'
        right = mini_catalog_card({'xh':1.0,'li':0.8,'fb':0.56}[fmt])
    elif prod=='batchlane-uae':
        h2='Wholesale marketplace<br>for the Middle East'; sub='Products, orders and AED payments'; right=mini_market_card(prod, {'xh':1.0,'li':0.8,'fb':0.62}[fmt])
    else:
        h2='Find manufacturers<br>and wholesalers in India'; sub='Source, negotiate and track deals'; right=mini_market_card(prod, {'xh':1.0,'li':0.8,'fb':0.62}[fmt])
    dom = f'<span class="dom">{p["domain"]}</span>' if p['domain'] else ''
    body=f'''<div class="banner"><div class="left">{wm(prod,'light',H)}<h2>{h2}</h2><span class="sub">{sub}</span>{dom}</div><div style="z-index:2">{right}</div></div>'''
    return page(prod, fmt, body, CAT_UI + MKT_UI + '.banner h2{letter-spacing:-0.015em} .fb .banner{--bpx:44px} .fb .banner .left{gap:14px}')

def mini_catalog_card(k):
    rows=''.join(f'<div class="prow" style="padding:{12*k}px {14*k}px;gap:{12*k}px"><div class="thumb {th}" style="width:{46*k}px;height:{46*k}px"></div><div class="lines"><b style="width:{a}%;height:{9*k}px"></b><u style="width:{b}%;height:{8*k}px"></u></div><span class="pill {pl}" style="font-size:{13*k}px;padding:{4*k}px {10*k}px">{t}</span></div>' for th,a,b,t,pl in [('a',70,44,'Ready','ready'),('',58,36,'Synced','info'),('',66,40,'Low stock','low')])
    return f'''<div style="display:flex;gap:{18*k}px;align-items:center">
<div style="width:{420*k}px;background:#FAF9F6;border:1px solid #E4D8D1;border-radius:{20*k}px;padding:{18*k}px;display:flex;flex-direction:column;gap:{12*k}px">
<div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:{22*k}px;font-weight:600;color:#241F19">Catalog</span><span style="display:flex;align-items:center;gap:6px;font-size:{14*k}px;font-weight:500;color:#2C6138;background:#E4F0E6;border-radius:999px;padding:{4*k}px {10*k}px">{icon('check-circle',14*k,'#2C6138')}Synced</span></div>
<div class="list" style="margin:0">{rows}</div></div>
<div style="display:flex;flex-direction:column;gap:{12*k}px"><span class="pill" style="display:flex;align-items:center;gap:8px;background:#fff;border:1px solid #E4D8D1;color:#2B2B2B;font-size:{18*k}px;padding:{10*k}px {18*k}px">{icon('pdf',20*k,'#C65D3B')}PDF</span><span class="pill" style="display:flex;align-items:center;gap:8px;background:#fff;border:1px solid #E4D8D1;color:#2B2B2B;font-size:{18*k}px;padding:{10*k}px {18*k}px">{icon('whatsapp',20*k,'#C65D3B')}WhatsApp</span></div></div>'''

def mini_market_card(prod,k):
    uae = prod=='batchlane-uae'
    st = ('Payment recorded','Your payment is recorded for this order.') if uae else ('Quote received','A supplier replied to your requirement.')
    amt = 'AED 250.00' if uae else '₹1,250.00'
    ok = '' if uae else '--ok-bd:#BFDBFE;--ok-bg:#EFF6FF;--ok-fg:#1D4ED8;'
    nav = 'Orders' if uae else 'Requirements'
    return f'''<div class="browser" style="width:{500*k}px;{ok}">
<div class="bnav" style="height:{56*k}px;padding:0 {20*k}px"><img class="wm" src="../wordmark-light.svg" style="height:{28*k}px"><div class="links" style="font-size:{15*k}px"><span class="on">{nav}</span><span>Payments</span></div></div>
<div class="bcontent" style="padding:{18*k}px;gap:{12*k}px">
<div class="status" style="padding:{12*k}px {14*k}px;gap:{10*k}px">{icon('check-circle',24*k)}<div><b style="font-size:{16*k}px">{st[0]}</b><small style="font-size:{13*k}px">{st[1]}</small></div></div>
<div class="tbl m3"><div class="tr" style="font-size:{14*k}px;padding:{10*k}px {14*k}px"><span class="item" style="white-space:nowrap"><i style="width:{26*k}px;height:{26*k}px"></i>Lot A</span><span>12</span><span>{amt}</span></div><div class="tr" style="font-size:{14*k}px;padding:{10*k}px {14*k}px"><span class="item" style="white-space:nowrap"><i style="width:{26*k}px;height:{26*k}px"></i>Lot B</span><span>24</span><span>{'AED 180.00' if uae else '₹860.00'}</span></div></div>
<div class="example" style="font-size:{12*k}px">Illustrative example</div>
</div></div>'''

def avatar(prod):
    if prod=='bl-catalog':
        body='<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><img src="../../logos/bl-catalog-app-icon.svg" style="width:600px;height:600px"></div>'
        html=page(prod,'av',body,'.topbar{display:none}')
    else:
        bg = '#047857' if prod=='batchlane-uae' else '#1A2B4A'
        svg = open(os.path.join(ROOT, prod, "mark.svg")).read().replace("<svg ", '<svg style="width:680px;height:680px;display:block" ', 1)
        body=f'<div style="position:absolute;inset:0;background:{bg};display:flex;align-items:center;justify-content:center">{svg}</div>'
        html=page(prod,'av',body,'.topbar{display:none}')
    return html

# ======================= BUILD =======================
jobs=[]  # (html_path, png_path, w, h)
def add(prod, name, html, out, w, h):
    hp=write(prod,name,html); jobs.append((hp, os.path.join(ROOT,prod,out), w, h))

add(C,'ui-spotlight-square',cat_spotlight('sq'),'renders/ui-spotlight-1080x1080.png',1080,1080)
add(C,'ui-spotlight-story',cat_spotlight('story'),'renders/ui-spotlight-1080x1920.png',1080,1920)
add(C,'workflow-square',cat_workflow('sq'),'renders/workflow-1080x1080.png',1080,1080)
add(C,'workflow-wide',cat_workflow('wide'),'renders/workflow-1600x900.png',1600,900)
add(C,'carousel-slide-square',cat_carousel(),'renders/carousel-slide-1080x1080.png',1080,1080)
for prod in ['batchlane-uae','batchlane-india']:
    add(prod,'marketplace-spotlight-square',mkt_spotlight(prod,'sq'),'renders/marketplace-spotlight-1080x1080.png',1080,1080)
    add(prod,'marketplace-spotlight-story',mkt_spotlight(prod,'story'),'renders/marketplace-spotlight-1080x1920.png',1080,1920)
    add(prod,'workflow-square',mkt_workflow(prod,'sq'),'renders/workflow-1080x1080.png',1080,1080)
    add(prod,'workflow-wide',mkt_workflow(prod,'wide'),'renders/workflow-1600x900.png',1600,900)
    add(prod,'carousel-slide-square',mkt_carousel(prod),'renders/carousel-slide-1080x1080.png',1080,1080)
    add(prod,'workflow-story',mkt_workflow(prod,'story'),'renders/workflow-1080x1920.png',1080,1920)
for prod in P:
    add(prod,'banner-x-header',banner(prod,'xh'),'banners/x-header-1500x500.png',1500,500)
    add(prod,'banner-linkedin',banner(prod,'li'),'banners/linkedin-banner-1584x396.png',1584,396)
    add(prod,'banner-facebook-cover',banner(prod,'fb'),'banners/facebook-cover-820x312.png',820,312)
    add(prod,'avatar',avatar(prod),'avatar-1024.png',1024,1024)

only = sys.argv[1:] 
for hp,png,w,h in jobs:
    if only and not any(o in png for o in only): continue
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{h}','--virtual-time-budget=4000',f'--screenshot={png}',f'file://{hp}'],capture_output=True)
    print(png)
