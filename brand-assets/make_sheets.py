from PIL import Image, ImageDraw, ImageFont
import os
os.chdir('/workspace/brand-assets')
FONTS={'bl-catalog':'Inter','batchlane-uae':'Geist','batchlane-india':'Geist'}
def font(fam,size,w=600):
    f=ImageFont.truetype({'Inter':'/usr/share/fonts/truetype/inter/Inter-Variable.ttf'}.get(fam,'/dev/null'),size) if fam=='Inter' and os.path.exists('/usr/share/fonts/truetype/inter/Inter-Variable.ttf') else None
    if f is None:
        import subprocess
        p=subprocess.run(['fc-match','-f','%{file}',fam],capture_output=True,text=True).stdout
        f=ImageFont.truetype(p,size)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
CFG={
 'bl-catalog':dict(title='BL Catalog brand asset library',spot='ui-spotlight',bg='#F6F1EC',ink='#2B2B2B',muted='#6E665E',accent='#C65D3B',card='#FFFFFF'),
 'batchlane-uae':dict(title='Batchlane UAE brand asset library',spot='marketplace-spotlight',bg='#F8FAFC',ink='#0F172A',muted='#475569',accent='#047857',card='#FFFFFF'),
 'batchlane-india':dict(title='Batchlane India brand asset library',spot='marketplace-spotlight',bg='#F8FAFC',ink='#0F172A',muted='#475569',accent='#2563EB',card='#FFFFFF'),
}
W,H=1600,1100
for prod,c in CFG.items():
    fam=FONTS[prod]
    sheet=Image.new('RGB',(W,H),c['bg']); d=ImageDraw.Draw(sheet)
    d.rectangle([0,0,W,8],fill=c['accent'])
    d.text((40,30),c['title'],font=font(fam,36,700),fill=c['ink'])
    d.text((W-40,44),'DRAFT for Founder approval',font=font(fam,20,500),fill=c['muted'],anchor='ra')
    R=f'{prod}/renders'; B=f'{prod}/banners'
    spot=c['spot']
    items=[
      (f'{prod}/avatar-1024.png','Avatar 1024'),
      (f'{B}/x-header-1500x500.png','X header 1500x500'),
      (f'{B}/linkedin-banner-1584x396.png','LinkedIn banner 1584x396'),
      (f'{B}/facebook-cover-820x312.png','Facebook cover 820x312'),
      (f'{R}/{spot}-1080x1080.png','UI spotlight 1080x1080'),
      (f'{R}/workflow-1080x1080.png','3-step workflow 1080x1080'),
      (f'{R}/carousel-slide-1080x1080.png','Carousel slide 1080x1080'),
      (f'{R}/{spot}-1080x1920.png','Spotlight story 1080x1920'),
    ]
    if os.path.exists(f'{R}/workflow-1080x1920.png'):
        items.append((f'{R}/workflow-1080x1920.png','Workflow story 1080x1920'))
    else:
        items.append((f'{R}/workflow-1600x900.png','Workflow wide 1600x900'))
    # layout: left column avatar+banners, right area tiles
    def paste_fit(path,box,label):
        x,y,w,h=box
        im=Image.open(path).convert('RGB')
        s=min(w/im.width,(h-30)/im.height)
        im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS)
        px=x+(w-im.width)//2; py=y+(h-30-im.height)//2
        d.rectangle([px-1,py-1,px+im.width,py+im.height],outline='#CBD5E1' if prod!='bl-catalog' else '#E3D9CF')
        sheet.paste(im,(px,py))
        d.text((x+w//2,y+h-22),label,font=font(fam,17,500),fill=c['muted'],anchor='ma')


    def tile(path,label,x,y,w,h):
        im=Image.open(path).convert('RGB')
        s=min(w/im.width,(h-34)/im.height)
        im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS)
        px=int(x+(w-im.width)/2); py=int(y+(h-34-im.height)/2)
        d.rectangle([px-1,py-1,px+im.width,py+im.height],outline='#CBD5E1' if prod!='bl-catalog' else '#E3D9CF')
        sheet.paste(im,(px,py))
        d.text((x+w/2,y+h-26),label,font=font(fam,17,500),fill=c['muted'],anchor='ma')
    iscat = prod=='bl-catalog'
    # row 1: avatar | X header | spotlight square
    tile(items[0][0],items[0][1],40,100,250,290)
    tile(items[1][0],items[1][1],310,100,870,290)
    tile(items[4][0],items[4][1],1200,100,360,290)
    # row 2: linkedin | facebook | workflow square | carousel
    tile(items[2][0],items[2][1],40,410,560,300)
    tile(items[3][0],items[3][1],620,410,420,300)
    tile(items[5][0],items[5][1],1060,410,250,300)
    tile(items[6][0],items[6][1],1330,410,230,300)
    # row 3: workflow wide | stories
    bot=[(f'{R}/workflow-1600x900.png','Workflow wide 1600x900'), items[7]]
    if not iscat: bot.append(items[8])
    n=len(bot); gap=40; cw=(1520-gap*(n-1))/n
    # use natural widths: allocate proportionally
    widths=[]
    for pth,_ in bot:
        im=Image.open(pth); widths.append(im.width/im.height)
    tot=sum(widths); avail=1520-gap*(n-1)
    x=40
    for (pth,lab),wt in zip(bot,widths):
        w=avail*wt/tot
        tile(pth,lab,x,730,w,350); x+=w+gap
    sheet.save(f'previews/{prod}-sheet.png')
    print(prod, sheet.size)
