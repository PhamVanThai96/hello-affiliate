"""Vẽ tranh đầu phần từ các mảnh ghép dùng chung."""
from pathlib import Path
from math import cos,sin,pi
R=Path(__file__).parent
g=lambda b,x=0,y=0,s=1,r=0:f'<g transform="translate({x} {y}) scale({s}) rotate({r})">{b}</g>'
r=lambda x,y,w,h,c,rx=3,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{c}" {e}/>'
c=lambda x,y,q,k:f'<circle cx="{x}" cy="{y}" r="{q}" class="{k}"/>'
p=lambda d,k:f'<path d="{d}" class="{k}"/>'
def cup(x,y,s=1,k='s2'):return g(r(-13,-20,26,20,'fp st',4)+p('M13-15q10 0 8 7q-2 6-9 5','no')+r(-13,-20,26,6,k,2)+p('M-5-26q-4-5 0-10M4-26q-4-5 0-10','no th'),x,y,s)
def man(x,y,shirt='s1',hair='short',arm='down',s=1,flip=0,apron=False):
    # y là mặt đất
    b=r(-11,-34,9,34,'fi',3)+r(2,-34,9,34,'fi',3)+p('M-17-34v-32q0-14 17-14q17 0 17 14v32z',shirt)
    if apron:b+=p('M-10-34v-34h20v34z','fp')
    b+=r(-4,-86,8,10,'sk',2)
    if hair=='long':b+=p('M-16-98q0-19 16-19q16 0 16 19v18q0 5-5 5h-22q-5 0-5-5z','ha')
    if hair=='bun':b+=c(0,-119,7,'ha')
    b+=c(0,-97,13,'sk')
    b+={'long':p('M-14-98q0-17 14-17q14 0 14 17q-10-2-15-9q-4 7-13 9z','ha'),'bun':p('M-14-99q0-15 14-15q14 0 14 15q-12-4-28 0z','ha'),'short':p('M-14-99q-1-16 14-16q15 0 14 16q-4-8-14-8q-10 0-14 8z','ha'),'old':p('M-14-97q-2-6 1-11q3 4 2 11zM14-97q2-6-1-11q-3 4-2 11z','sm')+p('M-9-97h7M2-97h7','no th'),'hat':p('M-25-102l25-20l25 20z','s2')}[hair]
    A={'down':p('M15-68q6 14 4 30','no '+'ar'),'up':p('M14-70q16-6 20-26','no ar'),'out':p('M14-68q14 8 30 2','no ar'),'hold':p('M14-68q8 16 -6 22','no ar')}[arm]
    A=A.replace('no ar','no ar '+shirt.replace('s','l')+' ')
    e={'down':(19,-36),'up':(34,-97),'out':(45,-66),'hold':(7,-45)}[arm]
    b+=A+c(e[0],e[1],4.5,'sk')
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
def table(x,y,w=90):return r(x-w/2,y-46,w,7,'s2')+r(x-3,y-40,6,40,'fi')+r(x-18,y-4,36,4,'fi')
def shop(x,y,s=1,sign=''):
    b=r(0,-120,150,120,'fp st')+r(12,-74,62,58,'fc st')+r(92,-78,42,78,'fb st')+c(126,-38,2.5,'fi')
    b+=''.join(p(f'M{-8+i*18.45:.1f}-104h18.45l{0}-0v16q-9.2 10-18.45 0z','s1' if i%2==0 else 'fp st') for i in range(9))
    b+=r(20,-142,110,30,'s2',5)+f'<text x="75" y="-122" text-anchor="middle" class="sg">{sign}</text>'
    return g(b,x,y,s)
def tree(x,y,s=1):return g(r(-3,-34,6,34,'s2')+c(0,-50,22,'s1')+c(-13,-38,14,'s1')+c(13,-38,14,'s1'),x,y,s)
def plant(x,y,s=1):return g(p('M0 0v-44','no l1')+''.join(p(f'M0-{h}q{d*16}-16 {d*26}-2q-{0} 10 {-d*26} 2','s1') for h,d in((12,1),(18,-1),(30,1),(36,-1)))+''.join(c(a,b,3.2,'s4') for a,b in((5,-14),(-6,-20),(5,-32),(-5,-37))),x,y,s)
def board(x,y,w,h,inner=''):return r(x,y,w,h,'fp st',5)+g(inner,x,y)+p(f'M{x+w*.25} {y+h}l-8 {260-22-y-h}M{x+w*.75} {y+h}l8 {260-22-y-h}','no')
def truck(x,y,s=1):return g(r(0,-58,92,48,'s1')+p('M94-44h26l14 18v16h-40z','s2')+r(100,-39,17,13,'fc')+''.join(c(a,-8,10,'fi')+c(a,-8,4,'fp') for a in(22,72,114)),x,y,s)
def box(x,y,k='s2',w=34,h=28):return r(x,y-h,w,h,k,2)+r(x+w/2-3,y-h,6,10,'fp',0)
def bldg(x,y,w,h,k='fc'):
    return r(x,y-h,w,h,k+' st',2)+''.join(r(x+8+i*16,y-h+10+j*20,8,10,'fp',1) for i in range(int((w-8)//16)) for j in range(int((h-14)//20)))
def coin(x,y,q=10):return c(x,y,q,'s2')+c(x,y,q*.68,'fb')
def bubble(x,y,w,h,inner,d=1):return r(x,y,w,h,'fp st',12)+p(f'M{x+w/2-6} {y+h-1}l{6*d} 14l10-14','fp st')+r(x+w/2-6,y+h-4,14,4,'fp',0)+g(inner,x,y)
def gear(x,y,q,k):
    return ''.join(g(r(-4,-q-5,8,10,k,1),x,y,1,a) for a in range(0,360,45))+c(x,y,q,k)+c(x,y,q*.4,'fp')
Y=238
def scene(name,alt,b,bg='fa'):
    base=f'<path d="M20 {Y}Q20 40 180 46Q330 6 470 38Q700 30 700 {Y}z" class="{bg}"/>'
    (R/f'{name}.svg').write_text(f'<svg viewBox="0 0 720 262" role="img" aria-label="{alt}">{base}{b}<path d="M8 {Y}h704" class="no"/></svg>',encoding='utf-8')
bars=''.join(r(16+i*22,70-h,14,h,k,2) for i,(h,k) in enumerate(((18,'s1'),(30,'s1'),(24,'s2'),(46,'s1'))))
line=p('M14 62L38 46L60 52L84 26L104 14','no l1')
scene('bia','Một cửa hàng nhỏ, phía sau là phố cao tầng',bldg(430,Y,56,120)+bldg(492,Y,72,172,'fb')+bldg(572,Y,56,140)+tree(672,Y,1.1)+tree(70,Y,1.2)+shop(130,Y,1.25,'MỞ CỬA')+man(355,Y,'s4','long','up')+man(422,Y,'s3','short','hold',1,0,True)+table(560,Y,70)+cup(548,Y-46)+cup(578,Y-46,.9,'s1')+man(618,Y,'s2','old','down'))
scene('p00','Hai người ngồi bàn chuyện, một người hỏi lời bao nhiêu',tree(90,Y,1.4)+table(330,Y,130)+cup(305,Y-46,1.1)+cup(352,Y-46,1.1,'s1')+man(240,Y,'s4','long','out')+man(425,Y,'s3','short','out',1,1)+bubble(180,34,100,48,f'<text x="50" y="31" text-anchor="middle" class="bt">Lời bao nhiêu?</text>')+bldg(560,Y,60,130,'fb')+bldg(626,Y,44,90))
scene('p01','Người quan sát khu chợ với đường cung và đường cầu trên bảng',board(60,60,170,110,p('M22 92V16M22 92H150','no')+p('M32 24L140 84','no l1')+p('M32 84L140 24','no l2')+c(86,54,5,'fi'))+man(285,Y,'s4','long','up',1,1)+''.join(p(f'M{x}{" "}{Y-86}h110l-12-26h-86z',k)+r(x+6,Y-86,4,86,'fi')+r(x+100,Y-86,4,86,'fi')+r(x,Y-44,110,44,'fp st')+''.join(c(x+18+i*19,Y-50,8,m) for i in range(5)) for x,k,m in((380,'s1','s2'),(530,'s2','s1')))+man(436,Y-6,'s3','hat','down',.86)+man(585,Y-6,'s1','bun','down',.86),'fb')
scene('p02','Người đứng trước bàn cờ và ngã ba đường',''.join(r(70+i*26,Y-150+j*26,26,26,'fp st' if (i+j)%2 else 's1',0) for i in range(5) for j in range(5))+c(109,Y-85,9,'s2')+c(161,Y-111,9,'s4')+c(187,Y-59,9,'s2')+man(270,Y,'s4','long','out',1,1)+man(330,Y,'s2','old','hold')+p(f'M520 {Y}V80','no')+p('M524 88h92l16 14l-16 14h-92z','s2')+p('M516 128h-92l-16 14l16 14h92z','s1')+p('M524 168h70l14 12l-14 12h-70z','s3')+tree(660,Y,1.1),'fc')
scene('p03','Người bán cầm loa trước cửa hàng, khách đứng nghe',shop(70,Y,1,'MỞ CỬA')+man(275,Y,'s2','short','up')+p('M308 138l26-16v34z','s4')+p('M342 122q10 16 0 32M352 114q16 24 0 48','no')+''.join(man(x,Y,k,h,'down',.95,1) for x,k,h in((440,'s1','long'),(500,'s3','short'),(560,'s4','bun'),(620,'s2','old')))+bubble(410,46,54,38,p('M27 29q-15-10-9-17q6-5 9 2q3-7 9-2q6 7-9 17','s4'))+bubble(530,40,64,42,cup(30,34,.8)),'fd')
scene('p04','Kế toán ngồi giữa sổ sách và máy tính tiền',r(180,Y-60,300,9,'s2')+r(196,Y-52,8,52,'fi')+r(456,Y-52,8,52,'fi')+man(330,Y-22,'s1','bun','hold')+r(180,Y-60,300,9,'s2')+''.join(r(200+(i%2)*4,Y-72-i*11,64,10,k,1) for i,k in enumerate(('s3','fp st','s4','fp st','s1')))+r(385,Y-104,58,42,'fp st')+r(391,Y-98,46,12,'fc')+''.join(r(392+i*15,Y-82+j*9,10,6,'s2',1) for i in range(3) for j in range(2))+board(530,52,130,100,bars+p('M10 76h112','no'))+''.join(coin(120,Y-8-i*9,14) for i in range(6))+''.join(coin(82,Y-8-i*9,14) for i in range(3)),'fb')
scene('p05','Cây tiền lớn dần theo năm',''.join(g(r(-16,-16,32,16,'s2')+p(f'M0-16v-{h}','no l1')+''.join(p(f'M0-{16+h*q:.0f}q{d*14}-14 {d*24}-2q-4 12 {-d*24} 2','s1') for q,d in((.35,1),(.6,-1),(.95,1)))+''.join(coin(a*h/70,-16-h*b,7) for a,b in((-14,.95),(20,.7),(-22,.4))[:n]),x,Y) for x,h,n in((90,30,0),(170,54,1),(262,84,2),(366,116,3)))+man(455,Y,'s4','long','up',1,1)+man(520,Y,'s1','bun','hold')+board(565,64,110,92,line+p('M10 74h92','no')),'fa')
scene('p06','Công nhân trong xưởng với máy và băng chuyền',gear(110,92,26,'s1')+gear(156,120,17,'s2')+r(80,Y-22,260,12,'fi',6)+''.join(c(94+i*38,Y-16,5,'fp') for i in range(7))+''.join(box(100+i*70,Y-22,k) for i,k in enumerate(('s2','s3','s2')))+man(385,Y,'s3','short','out',1,1,True)+r(470,Y-96,96,60,'s1',30)+c(500,Y-66,18,'fp')+c(500,Y-66,10,'s2')+p(f'M520 {Y-96}l-14-30h54l-14 30z','s2')+r(484,Y-38,8,38,'fi')+r(544,Y-38,8,38,'fi')+p(f'M566 {Y-80}h30V60','no')+p('M590 52q-6-10 2-16q8-8 0-16','no th')+man(640,Y,'s4','long','hold'),'fc')
scene('p07','Từ nơi trồng, xe tải, kho rồi đến cửa hàng',p(f'M30 {Y}Q110 100 230 {Y}z','s1')+''.join(plant(x,y,.7) for x,y in((70,Y-30),(110,Y-62),(150,Y-55),(186,Y-24)))+man(232,Y,'s2','hat','down',.95)+truck(280,Y)+p(f'M470 {Y-84}l52-30l52 30z','s2')+r(474,Y-84,96,84,'fp st')+box(484,Y,'s2')+box(522,Y,'s3')+box(503,Y-28,'s2')+shop(596,Y,.66,'MỞ CỬA'),'fa')
scene('p08','Một nhóm ngồi lại nói chuyện',''.join(man(x,Y,k,h,a,1,f,ap) for x,k,h,a,f,ap in((120,'s3','short','out',0,True),(210,'s4','long','up',0,False),(500,'s1','bun','out',1,False),(590,'s2','short','up',1,False),(655,'s3','long','down',0,True)))+table(355,Y,170)+cup(310,Y-46)+cup(355,Y-46,1,'s1')+cup(400,Y-46,1,'s4')+bubble(80,40,76,42,c(20,21,4,'fi')+c(38,21,4,'fi')+c(56,21,4,'fi'))+bubble(470,34,60,46,p('M30 34q-17-11-10-19q6-6 10 2q4-8 10-2q7 8-10 19','s4')),'fd')
scene('p09','Người đi trước hướng dẫn nhân viên mới bên thang nghề nghiệp',''.join(r(90+i*64,Y-26*(i+1),64,26*(i+1),k,2) for i,k in enumerate(('sm','s3','s2','s1')))+man(122,Y-26,'s3','short','down',.85,0,True)+man(186,Y-52,'s4','bun','down',.85,0,True)+man(314,Y-104,'s1','long','up',.85)+table(520,Y,110)+cup(500,Y-46)+man(440,Y,'s4','long','out',1,0,True)+man(605,Y,'s2','short','hold',1,1)+r(530,Y-72,24,26,'fp st',1)+p(f'M535 {Y-64}h14M535 {Y-58}h14M535 {Y-52}h9','no th'),'fb')
scene('p10','Hai người đọc bảng điều khiển bán hàng',r(150,44,250,140,'fp st',8)+g(g(bars,0,0,1.15),165,58)+g(line+p('M10 74h100','no'),278,60)+r(166,152,60,18,'fa')+r(236,152,60,18,'fb')+r(306,152,60,18,'fc')+r(268,184,14,Y-184,'fi')+man(110,Y,'s1','bun','up')+man(460,Y,'s2','short','up',1,1)+c(590,120,44,'fp st')+c(590,120,30,'fc')+p('M622 152l34 38','no l2 big')+''.join(r(574+i*12,136-h,8,h,'s1',1) for i,h in enumerate((12,22,32))),'fc')
scene('p11','Điện thoại, đám mây và các thiết bị trong cửa hàng',p('M250 96q-30 0-30-26q0-24 28-24q10-26 42-22q26-2 34 24q30-2 30 24q0 24-28 24z','fp st')+p('M270 100V150M300 100V170M330 100V150','no dl2')+r(130,Y-120,66,120,'fp st',10)+r(138,Y-108,50,88,'fa')+cup(163,Y-56,.9)+r(145,Y-44,36,12,'s1')+r(260,Y-66,84,50,'fp st')+r(266,Y-60,72,38,'fc')+r(292,Y-16,20,16,'fi')+man(420,Y,'s3','short','out',1,1)+r(500,Y-130,70,130,'fp st',6)+p(f'M500 {Y-80}h70','no')+r(560,Y-116,4,22,'fi')+r(560,Y-66,4,30,'fi')+c(535,Y-105,8,'s4')+p(f'M524 {Y-140}q11-12 22 0M517 {Y-149}q18-18 36 0','no')+man(640,Y,'s4','long','down'),'fa')
scene('p12','Bóng đèn ý tưởng và các mẫu thử nghiệm',c(150,96,40,'fb st')+r(136,134,28,18,'s1')+p('M136 96l8-12l6 12l6-12l8 12','no l2')+''.join(p(f'M{150+54*cos(a):.0f} {96+54*sin(a):.0f}L{150+66*cos(a):.0f} {96+66*sin(a):.0f}','no') for a in(-pi*.95,-pi*.75,-pi*.5,-pi*.25,-pi*.05))+man(225,Y,'s4','long','up',1,1)+table(370,Y,170)+''.join(r(x-11,Y-46-h,22,h,k,4)+r(x-11,Y-46-h*.7,22,h*.3,'fp',0) for x,h,k in((315,32,'sm'),(352,36,'s3'),(390,40,'s2'),(428,46,'s1')))+man(505,Y,'s3','short','out',1,1,True)+man(580,Y,'s2','short','hold')+tree(650,Y,1),'fb')
scene('p13','Hai bên bắt tay qua bàn đàm phán',table(360,Y,190)+man(230,Y,'s4','long','out')+man(160,Y,'s1','bun','hold')+man(490,Y,'s3','short','out',1,1)+man(560,Y,'s2','old','hold',1,1)+r(330,Y-52,26,4,'fp st',0)+r(366,Y-52,26,4,'fp st',0)+bubble(180,30,110,50,r(14,14,40,20,'s1')+r(58,14,38,20,'sm'))+bubble(430,30,110,50,r(14,14,26,20,'sm')+r(44,14,52,20,'s2')),'fd')
scene('p14','Tàu chở hàng rời Việt Nam',c(610,86,30,'s4')+p('M470 200L560 96L650 200z','s3')+p('M538 121L560 96L582 121l-10 6l-12-8l-12 8z','fp')+p(f'M200 {Y-34}h230l-26 34h-180z','fi')+''.join(r(222+i*42,Y-34-26*(j+1),40,24,k,1) for i,j,k in((0,0,'s1'),(1,0,'s2'),(2,0,'s3'),(0,1,'s4'),(1,1,'s1')))+r(372,Y-92,36,58,'fp st')+r(379,Y-84,22,10,'fc')+plant(70,Y,1)+plant(110,Y,1.2)+man(160,Y,'s4','long','up')+''.join(p(f'M{x} {Y+10}q12-8 24 0t24 0','no th') for x in(210,320,430,540)),'fc')
scene('p15','Cán cân công lý, bộ luật và người đọc hợp đồng',p(f'M210 {Y-10}V62M130 84Q210 56 290 84','no l2 big')+r(180,Y-12,60,12,'s2')+c(210,60,8,'s2')+p('M130 84l-26 56h52zM290 84l-26 56h52z','no')+p('M100 140q30 26 60 0zM260 140q30 26 60 0z','s1')+man(400,Y,'s4','long','hold')+r(392,Y-76,30,36,'fp st',1)+p(f'M398 {Y-68}h18M398 {Y-61}h18M398 {Y-54}h11','no th')+man(465,Y,'s1','bun','down')+''.join(r(540+i*4*(i%2),Y-22*(i+1),110,20,k,2) for i,k in enumerate(('s3','s2','s4','s1')))+c(604,Y-112,18,'s2')+c(604,Y-112,11,'fb'),'fb')
scene('p16','Hai người nhìn lại các cửa hàng từ trên cao',''.join(shop(x,Y,s,'') for x,s in((40,.62),(150,.62),(520,.62),(618,.5)))+p(f'M250 {Y}Q360 70 500 {Y}z','s1')+p(f'M320 {Y}q30-40 20-60q-10-20 24-36','no wh')+man(352,146,'s4','long','up',.8,1)+man(398,150,'s3','short','down',.8)+tree(296,Y,.7)+tree(450,Y,.8)+c(600,76,24,'s2'),'fd')
print(len(list(R.glob('*.svg'))))
