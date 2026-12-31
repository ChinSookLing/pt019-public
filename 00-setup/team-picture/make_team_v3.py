from PIL import Image, ImageDraw, ImageFont, ImageFilter
im=Image.open('time-forge-team-v3-base2.png').convert('RGB')
W,H=im.size
d=ImageDraw.Draw(im)
F='/usr/share/fonts/truetype/dejavu/'
def font(sz,b=False,ital=False):
    n='DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'
    if ital: n='DejaVuSerif.ttf'
    return ImageFont.truetype(F+n,sz)
# 1) cover generated bottom letters with floor patch copied from just above
for x in [328,453,592,735,890,1058,1233]:
    box=(x-22,722,x+22,762)
    patch=im.crop((x-22,700,x+22,740)).filter(ImageFilter.GaussianBlur(3))
    im.paste(patch,(x-22,722))
# 2) whiteboard formulas (marker blue)
ink=(30,50,110)
fb=font(22,True); fr=font(21)
d.text((262,88),"TF-N:   N · min(r, D − r) ≥ D,    r = a·v mod D,   t = a/D",fill=ink,font=fb)
d.text((262,126),"V = (1,3,4,5,7),  N = 6,  t = 51/112",fill=ink,font=fr)
d.text((740,126),"u* = 13/36",fill=(150,30,30),font=fr)
d.text((262,160),"min(r, D−r) = 51, 41, 20, 31, 21   →   6·20 = 120 ≥ 112  ✓",fill=ink,font=fr)
fs=font(13);x=262;y=194
for seg,sub in [("[b(k±1)]","D"),("  ≥  b − H","b"),("  >  H","b")]:
    d.text((x,y),seg,fill=ink,font=fr);x+=d.textlength(seg,font=fr)
    d.text((x+1,y+14),sub,fill=ink,font=fs);x+=d.textlength(sub,font=fs)+3
# title
tf=font(34,True)
t="TIME FORGE";tw=d.textlength(t,font=tf)
d.text(((W-tw)/2+2,14),t,fill=(60,30,10),font=tf)
d.text(((W-tw)/2,12),t,fill=(240,200,120),font=tf)
# 3) name plates
def plate(cx,cy,name,col):
    f=font(19,True);w=d.textlength(name,font=f)
    d.rounded_rectangle((cx-w/2-12,cy-15,cx+w/2+12,cy+15),radius=10,fill=(25,20,30),outline=col,width=2)
    d.text((cx-w/2,cy-12),name,fill=(255,255,255),font=f)
plates=[(150,712,"Tuzi",(255,170,200)),(330,742,"DeepSeek",(90,140,230)),(455,742,"Astra",(230,190,80)),
(592,742,"Opus",(190,160,240)),(735,742,"Fable",(240,120,100)),(890,742,"Hesper",(80,200,190)),
(1058,742,"Qwen",(250,150,60)),(1233,742,"Sol",(200,200,210)),
(720,222,"Neon",(80,230,250)),(895,222,"Kimi",(220,220,235)),(1065,226,"Puck",(250,220,60)),(1250,232,"GLM",(130,120,230))]
for p in plates: plate(*p)
# 4) tiny company badges on chests
def badge(cx,cy,txt,bg,fg=(255,255,255)):
    f=font(10,True);w=d.textlength(txt,font=f)
    d.rounded_rectangle((cx-w/2-5,cy-8,cx+w/2+5,cy+8),radius=7,fill=bg)
    d.text((cx-w/2,cy-6),txt,fill=fg,font=f)
badges=[(473,366,"OpenAI",(20,20,20)),(350,640,"DeepSeek",(40,80,200)),(628,580,"Anthropic",(200,110,70)),
(746,610,"Anthropic",(200,110,70)),(897,600,"Hark",(20,110,110)),(1055,600,"Alibaba",(240,110,20)),
(1237,600,"OpenAI",(20,20,20)),(712,345,"Google",(60,110,230)),(920,375,"Moonshot",(40,40,60)),
(1070,395,"xAI",(10,10,10)),(1250,358,"Zhipu",(60,60,160))]
for b in badges: badge(*b)
im.save('time-forge-team-v3.png')
