#!/usr/bin/env python3
"""Generate print.png/demo.gif (PIL) reflecting the dark copper slider UI."""
import pathlib
from PIL import Image, ImageDraw, ImageFont
ROOT=pathlib.Path(__file__).resolve().parents[1]; A=ROOT/"assets"; A.mkdir(exist_ok=True)
def font(n):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        try: return ImageFont.truetype(p,n)
        except Exception: pass
    return ImageFont.load_default()
def frame(t=1.0):
    im=Image.new("RGB",(1200,750),(20,16,14)); d=ImageDraw.Draw(im,"RGBA")
    d.ellipse([-200,-260,520,260],fill=(92,52,32,120))
    d.text((48,36),"ARA 1294",font=font(30),fill=(240,178,133))
    d.text((48,78),"Local Marketing Simulator",font=font(42),fill=(247,236,227))
    d.text((48,132),"Sliders left · scenario cards right · 127.0.0.1 only",font=font(20),fill=(205,178,161))
    for i,l in enumerate(["EN","PT","ES"]):
        x=1010+i*58; d.rounded_rectangle([x,44,x+48,80],18,fill=(232,168,124) if i==0 else (42,30,24),outline=(122,82,60))
        d.text((x+11,52),l,font=font(16),fill=(36,22,17) if i==0 else (247,236,227))
    d.rounded_rectangle([48,180,430,700],22,fill=(255,235,220,18),outline=(240,178,133,120),width=2)
    rows=[("Budget",1500*t/1500,"1500"),("CPC",.31,"2.5"),("Conversion",.27,"8%"),("Close",.35,"35%"),("Ticket",.28,"220"),("Margin",.45,"45%"),("Months",.25,"3")]
    for i,(label,p,val) in enumerate(rows):
        y=215+i*66; d.text((76,y),label,font=font(19),fill=(232,207,188)); d.text((360,y),val,font=font(19),fill=(240,178,133))
        d.rounded_rectangle([76,y+30,402,y+38],4,fill=(80,58,46))
        d.rounded_rectangle([76,y+30,76+326*min(1,p*(0.4+0.6*t)),y+38],4,fill=(232,168,124))
        cx=76+326*min(1,p*(0.4+0.6*t)); d.ellipse([cx-10,y+20,cx+10,y+48],fill=(246,195,154))
    cards=[("Base","163.20","ROI 10.9%"),("Efficient","2200.00","ROI 220.0%"),("Aggressive","-1650.00","ROI -55.0%")]
    for i,(name,net,roi) in enumerate(cards):
        x=462+i*238; d.rounded_rectangle([x,180,x+222,470],22,fill=(255,235,220,18),outline=(240,178,133,120),width=2)
        d.text((x+22,205),name,font=font(22),fill=(247,236,227))
        d.text((x+22,250),net,font=font(36),fill=(240,178,133)); d.text((x+22,300),roi,font=font(18),fill=(205,178,161))
        for j,(k,v) in enumerate([("Clicks","600"),("Leads","48"),("Sales","16.8"),("CAC","89.29")]):
            y=345+j*30; d.text((x+22,y),k,font=font(16),fill=(205,178,161)); d.text((x+150,y),v,font=font(16),fill=(247,236,227))
    d.rounded_rectangle([462,495,1152,700],22,fill=(255,235,220,18),outline=(240,178,133,120),width=2)
    d.text((490,520),"Ranking by ROI",font=font(22),fill=(247,236,227))
    d.text((490,560),"Efficient > Base > Aggressive",font=font(26),fill=(240,178,133))
    d.text((490,625),"Simulation only — not financial advice.",font=font(18),fill=(242,201,76))
    return im
frame(1.0).save(A/"print.png")
frames=[frame(0.25+0.15*i) for i in range(6)]
frames[0].save(A/"demo.gif",save_all=True,append_images=frames[1:],duration=450,loop=0)
print("assets written")
