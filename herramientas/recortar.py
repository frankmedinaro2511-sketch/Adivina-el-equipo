import json
from PIL import Image, ImageDraw, ImageFilter
import statistics as st
import os, sys
src=(sys.argv[1] if len(sys.argv)>1 else 'originales')+'/'
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')+'/'
# each crest: (box, years, covers) ; cover: ('r',x0,y0,x1,y1) or ('o',cx,cy,R,r)  [source px]
C={
'chelsea':('1.png',[
 ((12,52,98,152),'1905',[]),
 ((208,52,294,152),'1953',[('o',251,103,45,28)]),
 ((108,203,194,292),'1997',[('r',114,210,147,249),('r',118,252,156,290)]),
 ((208,333,294,422),'2006',[])]),
'city':('4.webp',[
 ((290,20,670,360),'1945',[('r',345,300,612,350)]),
 ((795,20,1135,360),'1964',[('o',965,190,165,112)]),
 ((1280,485,1570,820),'1997',[('r',1362,676,1482,710),('r',1330,745,1520,800)]),
 ((745,935,1185,1365),'2016',[])]),
'united':('5.png',[
 ((12,57,122,165),'1878–1902',[('r',28,60,108,96)]),
 ((272,57,382,165),'1909',[]),
 ((12,207,122,317),'1960–1970',[('r',18,224,116,257),('r',26,276,110,306)]),
 ((12,357,122,467),'1998–hoy',[])]),
'arsenal':('6.png',[
 ((32,32,228,148),'1888',[('r',55,100,210,140)]),
 ((258,58,412,132),'1922',[('r',262,66,315,100)]),
 ((198,192,332,348),'1949',[('r',206,198,324,234),('r',208,314,322,346)]),
 ((532,192,668,352),'2002',[])]),
'liverpool':('7.png',[
 ((102,32,203,148),'1950',[]),
 ((376,32,454,150),'1968–1987',[('r',380,126,444,150)]),
 ((22,228,153,392),'1987–1992',[('r',26,306,150,390)]),
 ((452,228,573,398),'1999–hoy',[])]),
'tottenham':('8.webp',[
 ((62,28,183,162),'1921',[]),
 ((48,222,192,358),'1973',[]),
 ((242,228,358,358),'1983',[('r',284,288,316,322),('r',252,314,352,352)]),
 ((505,612,585,752),'2013',[])]),
'madrid':('9.webp',[
 ((10,0,165,192),'1902',[]),
 ((203,0,402,192),'1908',[]),
 ((2,242,178,452),'1935',[]),
 ((1088,502,1248,712),'Actual',[])]),
'barcelona':('10.png',[
 ((78,288,198,420),'1899',[]),
 ((228,292,348,418),'1910s',[('r',244,342,336,371)]),
 ((378,298,508,418),'1941',[('r',398,344,492,373)]),
 ((990,292,1118,420),'2002',[])]),
'atletico':('11.png',[
 ((200,190,300,295),'1903',[]),
 ((330,182,415,290),'',[]),
 ((655,190,855,285),'',[]),
 ((655,318,733,416),'2017',[])]),
'bayern':('12.png',[
 ((50,85,125,165),'1901',[]),
 ((155,85,235,165),'1906',[]),
 ((383,218,455,296),'1970',[('r',396,226,444,250)]),
 ((185,484,310,606),'Actual',[])]),
'leverkusen':('13.webp',[
 ((125,40,485,405),'1904–1907',[('o',305,222,175,126),('r',185,200,240,245),('r',370,200,432,245)]),
 ((700,35,1060,410),'1928–1938',[('o',882,232,84,0),('r',760,70,1000,150),('r',835,322,930,378,(255,255,255))]),
 ((705,550,1055,900),'1970–1976',[('o',882,668,84,0),('r',805,738,962,826,(0,0,0))]),
 ((625,1495,1135,1900),'2005–hoy',[])]),
'dortmund':('14.webp',[
 ((325,20,430,190),'1909–1919',[]),
 ((562,26,724,190),'1919–1945',[('r',586,56,702,162)]),
 ((830,240,995,405),'1976–1978',[('o',912,322,80,54)]),
 ((842,458,988,622),'2012–hoy',[])]),
}
meta={}
for club,(f,items) in C.items():
    im=Image.open(src+f)
    if im.mode=='RGBA':
        bg=Image.new('RGB',im.size,(255,255,255)); bg.paste(im,mask=im.split()[3]); im=bg
    im=im.convert('RGB'); meta[club]=[]
    for i,(box,yrs,covers) in enumerate(items):
        base=im.copy(); d=ImageDraw.Draw(base)
        for c in covers:
            m=Image.new('L',im.size,0); md=ImageDraw.Draw(m)
            fixed=c[-1] if isinstance(c[-1],tuple) else None
            if fixed: c=c[:-1]
            if c[0]=='r': md.rectangle(c[1:],fill=255)
            else:
                _,cx,cy,R,r=c; md.ellipse((cx-R,cy-R,cx+R,cy+R),fill=255)
                if r: md.ellipse((cx-r,cy-r,cx+r,cy+r),fill=0)
            px=[p for p,k in zip(im.getdata(),m.getdata()) if k]
            col=fixed or tuple(int(st.median(ch)) for ch in zip(*px))
            base.paste(Image.new('RGB',im.size,col),mask=m)
        cr=base.crop(box); w,h=cr.size; s=max(w,h)
        bgc=im.getpixel((box[0],box[1]))
        sq=Image.new('RGB',(s,s),bgc); sq.paste(cr,((s-w)//2,(s-h)//2))
        sq=sq.resize((400,400),Image.LANCZOS)
        name=f'{club}-{i}.webp'; sq.save(out+name,quality=86)
        meta[club].append([name,yrs])
json.dump(meta,open('meta.json','w'),ensure_ascii=False)
# contact sheet
names=[n for v in meta.values() for n,_ in v]
sheet=Image.new('RGB',(4*200,len(meta)*200),'white')
for j,(club,v) in enumerate(meta.items()):
    for i,(n,_) in enumerate(v):
        sheet.paste(Image.open(out+n).resize((200,200)),(i*200,j*200))
sheet.save('hoja.png')
