import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FONTS={'Inter':'/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf','Geist':'/usr/share/fonts/truetype/sand-box/google/Geist/Geist-VariableFont_wght.ttf'}
_cache={}
def _inst(fam,wght):
    k=(fam,wght)
    if k not in _cache:
        f=TTFont(FONTS[fam])
        axes={a.axisTag for a in f['fvar'].axes}
        loc={'wght':wght}
        if 'opsz' in axes: loc['opsz']=32
        f=instancer.instantiateVariableFont(f,loc)
        import io; b=io.BytesIO(); f.save(b); _cache[k]=(f,b.getvalue())
    return _cache[k]
def text_paths(text,fam,wght,size,x=0,y=0,tracking=0):
    f,data=_inst(fam,wght)
    face=hb.Face(data); font=hb.Font(face); upm=face.upem
    buf=hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font,buf,{'kern':True})
    gs=f.getGlyphSet(); order=f.getGlyphOrder()
    s=size/upm; cx=x; paths=[]
    for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
        pen=SVGPathPen(gs)
        tp=TransformPen(pen,(s,0,0,-s,cx+pos.x_offset*s,y-pos.y_offset*s))
        gs[order[info.codepoint]].draw(tp)
        d=pen.getCommands()
        if d: paths.append(d)
        cx+=pos.x_advance*s+tracking*size
    return ' '.join(paths), cx-x
def text_width(text,fam,wght,size,tracking=0):
    return text_paths(text,fam,wght,size,tracking=tracking)[1]
if __name__=='__main__':
    print(text_width('BL Catalog','Inter',600,100), text_width('Batchlane','Geist',700,100))
