# PT-019 進度圖: puzzle tree (top) + gantt (bottom) -> PT019-progress-YYYY-MM-DD.png
import sys,datetime,zoneinfo,glob,os
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__))
day=datetime.datetime.now(zoneinfo.ZoneInfo('Asia/Singapore')).strftime('%Y-%m-%d')
def newest(p): return max(glob.glob(os.path.join(here,p)),key=os.path.getmtime)
a=Image.open(newest('PT019-puzzle-p3-*.png')).convert('RGB'); b=Image.open(newest('PT019-gantt-*.png')).convert('RGB')
w=max(a.width,b.width)
def fit(im): return im.resize((w,round(im.height*w/im.width))) if im.width!=w else im
a,b=fit(a),fit(b); out=Image.new('RGB',(w,a.height+b.height+40),(232,232,234))
out.paste(a,(0,0)); out.paste(b,(0,a.height+40)); p=os.path.join(here,f'PT019-progress-{day}.png'); out.save(p); print(p)
