from PIL import Image, ImageDraw, ImageFont
import os, subprocess
os.chdir('/workspace/brand-assets')
def font(size,w=600):
    p=subprocess.run(['fc-match','-f','%{file}','Geist'],capture_output=True,text=True).stdout
    f=ImageFont.truetype(p,size)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
c=dict(bg='#F8FAFC',ink='#0F172A',muted='#475569',accent='#1A2B4A')
W,H=1600,1460
sheet=Image.new('RGB',(W,H),c['bg']); d=ImageDraw.Draw(sheet)
d.rectangle([0,0,W,8],fill=c['accent'])
d.text((40,30),'Batchlane Universal brand asset library',font=font(36,700),fill=c['ink'])
d.text((W-40,44),'DRAFT for Founder approval',font=font(20,500),fill=c['muted'],anchor='ra')
U='batchlane-universal'; R=U+'/renders'; B=U+'/banners'; E='exports/universal'
def tile(path,label,x,y,w,h):
    im=Image.open(path).convert('RGB')
    s=min(w/im.width,(h-34)/im.height)
    im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS)
    px=int(x+(w-im.width)/2); py=int(y+(h-34-im.height)/2)
    d.rectangle([px-1,py-1,px+im.width,py+im.height],outline='#CBD5E1')
    sheet.paste(im,(px,py))
    d.text((x+w/2,y+h-26),label,font=font(17,500),fill=c['muted'],anchor='ma')
tile(U+'/avatar-1024.png','Avatar 1024',40,100,250,290)
tile(B+'/x-header-1500x500.png','X header 1500x500',310,100,870,290)
tile(R+'/ecosystem-spotlight-1080x1080.png','Ecosystem spotlight 1080x1080',1200,100,360,290)
tile(B+'/linkedin-banner-1584x396.png','LinkedIn banner 1584x396',40,410,560,300)
tile(B+'/facebook-cover-820x312.png','Facebook cover 820x312',620,410,420,300)
tile(R+'/workflow-1080x1080.png','3-step workflow 1080x1080',1060,410,250,300)
tile(R+'/carousel-slide-1080x1080.png','Carousel slide 1080x1080',1330,410,230,300)
bot=[(R+'/workflow-1600x900.png','Workflow wide 1600x900'),(R+'/ecosystem-spotlight-1080x1920.png','Spotlight story 1080x1920'),(R+'/workflow-1080x1920.png','Workflow story 1080x1920')]
widths=[Image.open(p).width/Image.open(p).height for p,_ in bot]
gap=40; avail=1520-gap*(len(bot)-1); tot=sum(widths); x=40
for (p,l),wt in zip(bot,widths):
    w=avail*wt/tot; tile(p,l,x,730,w,350); x+=w+gap
row=[(E+'/og-1200x630.png','OG image 1200x630'),(E+'/avatar-512x512.png','Avatar 512'),(E+'/avatar-512x512-light.png','Avatar 512 light'),(E+'/apple-touch-icon-180x180.png','Apple touch 180'),(E+'/favicon-32x32.png','Favicon 32')]
gap=40; n=len(row); cw=(1520-gap*(n-1))/n; x=40
for p,l in row:
    tile(p,l,x,1100,cw,320); x+=cw+gap
sheet.save('previews/batchlane-universal-sheet.png')
print(sheet.size)
