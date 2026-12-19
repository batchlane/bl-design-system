# C1 Interlocking Trade Mark (approved by the Founder, 19 Dec 2026) as the official Batchlane UAE / India mark.
# Source geometry: logo-concepts/round2/finalists.py (c1), flattened pure paths on a 64x64 grid, no clipPaths.
import sys
sys.path.insert(0, '/workspace/brand-assets/logo-concepts/round2')
from finalists import c1
from geo import to_d

# (block A colour, block B colour)
COLORS = {
 'batchlane-uae':   dict(avatar=('#6EE7B7', '#FFFFFF'), light=('#34D399', '#047857'), dark=('#6EE7B7', '#FFFFFF'), bg='#047857'),
 'batchlane-india': dict(avatar=('#3B82F6', '#FFFFFF'), light=('#2563EB', '#1A2B4A'), dark=('#3B82F6', '#FFFFFF'), bg='#1A2B4A'),
}

PATHS = [(to_d(g), i) for i, (g, _) in enumerate(c1(('#000000', '#000000', '#000000')))]

def mark_inner(prod, variant):
    cols = COLORS[prod][variant]
    return ''.join('<path fill="%s" fill-rule="evenodd" d="%s"/>' % (cols[s], d) for d, s in PATHS)

def mark_svg(prod, variant):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">' + mark_inner(prod, variant) + '</svg>\n'
