import sys
sys.path.insert(0,'/workspace/brand-assets/logos')
from outline import text_paths
from c1_marks import mark_inner, COLORS

def svg(w,h,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.1f} {h:.1f}">\n{body}\n</svg>\n'

# BL Catalog wordmark: live text style, Inter SemiBold 600
def bl(color):
    size=100; pad=8
    d,w=text_paths('BL Catalog','Inter',600,size,x=pad,y=pad+76)
    h=pad+100+pad
    return svg(w+2*pad,h,f'  <path fill="{color}" d="{d}"/>')
open('/workspace/brand-assets/bl-catalog/wordmark-light.svg','w').write(bl('#C65D3B'))
open('/workspace/brand-assets/bl-catalog/wordmark-dark.svg','w').write(bl('#F6F1EC'))

# Batchlane lockup: C1 Interlocking Trade Mark (64 grid, artwork spans 8..56) + Geist Bold "Batchlane"
def lock(prod, variant, text_color, path):
    H=120.0
    art=48.0                      # visible mark artwork height
    scale=art/48.0*64/64          # grid units -> px (artwork is 48 of 64)
    box=H                         # mark box 120px, artwork 90px centred
    scale=box/64.0
    off=(box-48*scale)/2 - 8*scale
    size=78; gap=22
    x0=box+gap - off*0  # gap measured from mark box edge
    # artwork right edge is at box - (8*scale) ; keep gap from artwork
    x0 = box - 8*scale + gap
    base=H/2+size*0.36
    d,w=text_paths('Batchlane','Geist',700,size,x=x0,y=base,tracking=-0.02)
    W=x0+w+4
    body=f'  <g transform="translate({off:.2f} {off:.2f}) scale({scale:.4f})">{mark_inner(prod, variant)}</g>\n  <path fill="{text_color}" d="{d}"/>'
    open(path,'w').write(svg(W,H,body))
for prod in ['batchlane-uae','batchlane-india']:
    lock(prod,'light','#1A2B4A',f'/workspace/brand-assets/{prod}/wordmark-light.svg')
    lock(prod,'dark','#F8FAFC',f'/workspace/brand-assets/{prod}/wordmark-dark.svg')
print('ok')
