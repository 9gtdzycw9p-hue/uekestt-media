def star_bg(t): return tw(120,150,2.2,t,0)+tw(1160,180,2.4,t,.35)+tw(1150,600,1.9,t,.7)+tw(130,600,1.9,t,.5)
def tick(s=1,c='#fff'): return f'<path d="M-26 2L-7 21 29-19" fill="none" stroke="{c}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" transform="scale({s})"/>'
def pop(t,a,b,d=.06):
    k=hold(t,a,b,d); return k*(1+.18*S(PI*cl((t-a)/(d*2))))
def mixc(a,b,m): return '#%02x%02x%02x'%tuple(round(p*(1-m)+q*m) for p,q in zip(a,b))
def grad(i,c1,c2): return f'<defs><linearGradient id="{i}" x2="1" y2="1"><stop stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def a20(t):
    f=((t+.1)%1)*3;a=int(f);m=ease(cl((f-a-.55)/.2));n=ease(cl((f-a-.75)/.2))
    c=lambda j,q:mixc(C[a%3][j],C[(a+1)%3][j],q)
    o=grad('na',c(0,m),c(1,m))+grad('nb',c(0,n),c(1,n))
    o+=at(330,345+8*w(t),G_(rr(-190,-225,380,450,50,'url(#na)'))+'<g fill="#fff" opacity=".22">'+''.join(at(-130+(k%3)*130,-160+(k//3)*105,'<path d="M0-20L5-6 20-5 9 5 12 19 0 11-12 19-9 5-20-5-5-6Z"/>',k*20) for k in range(12))+'</g>'+txt(0,30,'@',190)+txt(0,180,'NFT',52),-4)
    for i in range(3): o+=f'<circle cx="{575+i*50}" cy="345" r="{11+7*max(0,w(t,3,-i*.12))}" fill="#fff"/>'
    return o+at(930,345,G_(rr(-240,-80,480,160,80,'url(#nb)'))+rr(-236,-76,472,152,76,'none','stroke="#fff" stroke-opacity=".5" stroke-width="5"')+txt(0,23,'@username',68),3*w(t),1+.06*S(PI*n))+star_bg(t)
def a21(t):
    k=pop(t,.25,.88);o=at(400,400-18*abs(w(t,2)),gift('#8b5cff','#5a2bd6'),3*w(t),1.35)
    o+=at(400,620,G_(rr(-185,-38,370,76,38,'#fff'))+txt(0,15,'не продаётся',42,'#5b2bd6'))
    o+=at(890,300,G_(rr(-230,-120,460,240,56,'#fff')+'<path d="M-170 80L-250 180-70 115Z" fill="#fff"/>')+txt(0,-25,'а если',54,'#8a97b8')+txt(0,55,'1 000 GRAM?',66,'#12a06e'),-2+2*w(t),max(.001,k))
    return o+(at(890,300,''.join(f'<circle cx="{-60+i*60}" r="{16+8*w(t,6,-i*.15)}" fill="#fff"/>' for i in range(3))) if k<.05 else '')+star_bg(t)
def a22(t):
    h=hold(t,.18,.9,.1);o=G_(rr(290,55,700,600,56,'#fff'))
    rows=[('#2f9bff','Аккаунт'),('#8b5cff','Чаты'),('#ff8a2e','Язык')]
    ys=[95,245+130*h,375+130*h]
    for (c,s),y in zip(rows,ys): o+=rr(330,y,92,92,28,c)+at(376,y+46,'<circle r="17" fill="#fff"/>')+txt(455,y+62,s,50,'#22345c','start',700)
    if h>.02: o+=f'<g opacity="{h}">'+at(640,290,rr(-325,-58,650,116,34,'#fff0f6')+rr(-310,-46,92,92,28,'#ff4f8b')+at(-264,2,gift('#fff','#ffe3ee'),0,.26)+txt(-185,18,'Маркет подарков',50,'#d81b7a','start'),0,1+.05*w(t,4)*h)+'</g>'
    return o+star_bg(t)
def a23(t):
    u=(t+.15)%1;k=ease(cl((u-.25)/.3));z=hold(u,.56,.93,.05);o=''
    for i,(c,d) in enumerate([('#ff4f8b','#d81b7a'),('#2f9bff','#2b5cf0'),('#2fcf7c','#0c9a86'),('#ff9a2e','#e0562e')]):
        a=i*PI/2+PI/4+4*k+2*PI*u*.25;r=255*(1-k)
        if z<.9: o+=f'<g opacity="{1-z}">'+at(640+r*1.35*math.cos(a),360+r*.8*S(a),gift(c,d),0,.62*(1-.4*k))+'</g>'
    if z>0: o+=f'<circle cx="640" cy="350" r="{250*z}" fill="#fff" opacity="{.22*z}"/>'+at(640,355,gg,6*w(t,2),1.25*z)+''.join(at(640+300*z*math.cos(j*PI/4),355+230*z*S(j*PI/4),spark(0,0,1.6*z)) for j in range(8))
    return o+at(1060,120,G_(rr(-120,-46,240,92,46,'#ffd24a'))+txt(0,20,'DEMO',56,'#7a3a08'),6+2*w(t,2))
def a24(t):
    o=at(640,350,gs+'<g transform="translate(0 8)"><circle cy="-32" r="38" fill="none" stroke="#fff" stroke-width="24"/><path d="M0 8V92M0 58H36M0 88H28" stroke="#fff" stroke-width="24" stroke-linecap="round"/></g>',3*w(t),1.45)
    for j in range(3):
        a=2*PI*(t+j/3);r=j*60
        o=f'<ellipse cx="640" cy="350" rx="400" ry="125" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="7" transform="rotate({r} 640 350)"/>'+o
        x,y=400*math.cos(a),125*S(a);q=r*PI/180
        o+=f'<circle cx="{640+x*math.cos(q)-y*S(q)}" cy="{350+x*S(q)+y*math.cos(q)}" r="24" fill="#ffe27a" filter="url(#sh)"/>'
    return o+star_bg(t)
def a25(t):
    b=abs(w(t,2));o=G_(rr(250,60,780,590,60,'#dff3d8'))+'<defs><clipPath id="mp"><rect x="250" y="60" width="780" height="590" rx="60"/></clipPath></defs><g clip-path="url(#mp)">'
    o+=f'<g transform="translate({26*w(t)} {16*w(t,1,.25)})"><path d="M180 520C420 430 520 640 760 540S1000 430 1120 470V760H180Z" fill="#9fdcff"/><g stroke="#fff" stroke-linecap="round" fill="none"><path d="M180 230L1100 330M470 0L560 720M820 0L760 720" stroke-width="40"/><path d="M180 400L1100 180" stroke-width="26"/></g><path d="M470 0L560 720" stroke="#ffd24a" stroke-width="16"/>'+''.join(rr(x,y,q,v,16,c) for x,y,q,v,c in[(300,110,120,80,'#f7c9b8'),(610,110,130,110,'#f7e0a8'),(870,120,120,90,'#c9d6f7'),(310,310,130,80,'#f7e0a8'),(610,390,110,90,'#c9d6f7'),(860,350,130,70,'#f7c9b8')])+'</g></g>'
    o+=f'<ellipse cx="640" cy="455" rx="{70-30*b}" ry="{20-8*b}" fill="#1a3050" opacity=".3"/>'+at(640,455-70*b,G_('<path d="M0 0C-30-60-105-110-105-190A105 105 0 0 1 105-190C105-110 30-60 0 0Z" fill="#ff3b5e"/>')+'<circle cy="-188" r="44" fill="#fff"/>')
    return o+star_bg(t)
def a26(t):
    u=hold(t,.12,.92,.4 if t<.6 else .06);n=round(1000*u)
    o=G_(rr(330,60,620,590,60,'#fff'))+grad('pf','#7a5cff','#2fa8ff')+'<path d="M330 260V120Q330 60 390 60H890Q950 60 950 120V260Z" fill="url(#pf)"/><circle cx="640" cy="255" r="112" fill="#fff"/><circle cx="640" cy="255" r="98" fill="#ff8a5c"/>'+at(640,268,user(),0,1.05)+txt(640,435,'ваш профиль',54,'#22345c')
    o+=rr(385,480,510,120,40,'#fff6dc')+at(460,540,gc,360*t,.36)+txt(535,530,'в стейкинге',34,'#a87a1e','start',600)+txt(535,580,f'{n:,} GRAM'.replace(',',' '),50,'#7a4a08','start')
    return o+star_bg(t)
def a27(t):
    o=at(430,350+10*w(t),G_(rr(-240,-170,480,310,64,'#fff')+'<path d="M-170 110L-240 220-50 135Z" fill="#fff"/>')+txt(0,-35,'поддержка',66,'#22345c')+''.join(f'<circle cx="{-70+i*70}" cy="50" r="{18+9*w(t,4,-i*.14)}" fill="#2f9bff"/>' for i in range(3)),-3)
    o+=at(430,140+8*w(t),'<path d="M-95 40L-115-55-50-10 0-80 50-10 115-55 95 40Z" fill="#ffd24a" stroke="#ffd24a" stroke-width="16" stroke-linejoin="round" filter="url(#sh)"/>',-5+3*w(t,2))
    k=abs(math.cos(2*PI*t));return o+at(920,310,gc+txt(0,32,'10',92,'#8a4a08'),0,1.35*max(.08,k),1.35)+at(920,550,G_(rr(-150,-48,300,96,48,'#fff'))+txt(0,20,'10 GRAM',54,'#c05a08'),0,1+.04*w(t,3))+star_bg(t)
def a28(t):
    o=G_(rr(230,70,560,570,56,'#fff'))+rr(290,125,300,30,15,'#22345c')
    for i in range(4):
        k=hold(t,.1+i*.15,.93,.05);y=235+i*100
        o+=f'<rect x="290" y="{y-33}" width="66" height="66" rx="20" fill="{mixc((226,232,244),(47,207,124),k)}"/>'+(at(323,y,tick(.85*k)) if k>.05 else '')+rr(390,y-13,[320,260,340,220][i],26,13,'#c3cce0')
    h=hold(t,.62,.93)
    return o+at(960,365+8*w(t),f'<path d="M-72-20V-80a72 72 0 0 1 144 0V{-20-60*h}" fill="none" stroke="#fff" stroke-width="34" stroke-linecap="round"/>'+gl+'<circle cy="42" r="24" fill="#7a3a08"/><rect x="-10" y="48" width="20" height="52" rx="10" fill="#7a3a08"/>',4*w(t,2),1.15)+star_bg(t)
def a29(t):
    u=(t+.3)%1;k=hold(u,.35,.93,.18);o=''
    o+=at(640,345,f'<g filter="url(#sh)"><circle r="165" fill="#ff8a5c"/></g>'+at(0,22,user(),0,1.55)+f'<g opacity="{1-k}"><path d="{cube}" fill="#bfe9ff" opacity=".72" stroke="#fff" stroke-width="10"/><path d="M-130-145L-60-145M-145-125V-40" stroke="#fff" stroke-width="18" stroke-linecap="round"/></g>',2*w(t),1.12)
    for i in range(8):
        d=(u*1.5+i*.13)%1
        if .3<u<.75: o+=f'<circle cx="{480+i*46}" cy="{540+130*d}" r="{13*(1-d)}" fill="#dff5ff"/>'
    return o+at(800,480,G_('<circle r="72" fill="#2fcf7c"/>')+tick(1.35),0,max(.001,k*1.05))+star_bg(t)
def a30(t):
    o='<defs><clipPath id="fd"><rect x="440" y="50" width="400" height="600" rx="54"/></clipPath></defs>'+G_(rr(424,34,432,632,66,'#141b3c'))+rr(440,50,400,600,54,'#eaf1fb')+'<g clip-path="url(#fd)">'
    for i in range(5):
        y=60+i*250-500*(t%1);y=(y+500)%1250-250
        c=['#ff8a5c','#2fa8ff','#8b5cff','#2fcf7c','#ff4f8b'][i]
        o+=rr(462,y,356,230,34,'#fff')+rr(462,y,356,130,34,c)+f'<circle cx="640" cy="{y+65}" r="30" fill="#fff" opacity=".85"/>'+rr(486,y+152,290,18,9,'#3a4668')+rr(486,y+184,200,18,9,'#c3cce0')
    o+='</g>'
    n=round(95*ease(cl(t/.3))*(1-ease(cl((t-.94)/.06))))
    return o+at(1040,330,G_(rr(-140,-95,280,190,56,'#fff'))+txt(0,40,'95%',110,'#5b2bd6'),4+2*w(t,2))+at(230,330+12*w(t),G_('<ellipse rx="130" ry="82" fill="#fff"/>')+f'<circle cx="{30*w(t,2)}" r="48" fill="#2f9bff"/><circle cx="{30*w(t,2)}" r="22" fill="#12214a"/>')+star_bg(t)
def a31(t):
    g=60*(1-hold(t,.25,.88,.1));s=1-g/60
    o=at(260,350,G_(rr(-170,-150,340,270,60,'#fff')+'<path d="M-110 100L-180 190-20 115Z" fill="#fff"/>')+''.join(rr(-115,-85+i*52,q,26,13,c) for i,(q,c) in enumerate([(220,'#2f9bff'),(170,'#c3cce0'),(200,'#c3cce0')])),0,1)
    o+=at(1030,340+8*w(t),G_(rr(-165,-130,330,280,80,'#8b5cff')+rr(-12,-200,24,80,12,'#8b5cff')+f'<circle cy="-205" r="26" fill="{mixc((255,255,255),(255,210,74),s)}"/>')+rr(-115,-70,230,130,60,'#1d1247')+f'<circle cx="-50" cy="-5" r="22" fill="{mixc((120,120,160),(110,240,190),s)}"/><circle cx="50" cy="-5" r="22" fill="{mixc((120,120,160),(110,240,190),s)}"/>'+rr(-50,90,100,18,9,'#fff'))
    o+=f'<path d="M430 350H{590-g}M{700+g} 350H865" stroke="#fff" stroke-width="22" stroke-linecap="round"/>'+G_(rr(560-g,300,80,100,22,'#ffd24a')+rr(650+g,300,80,100,22,'#ffd24a'))+f'<path d="M{640-g} 328h26M{640-g} 372h26" stroke="#7a3a08" stroke-width="13" stroke-linecap="round"/>'
    return o+(at(645,235,spark(0,0,2.6*s)) if s>.1 else '')+star_bg(t)
def a32(t):
    k=hold(t,.3,.9,.1);o=at(400,350,G_(rr(-215,-210,430,440,50,'#fff'))+'<path d="M-215-90V-160Q-215-210-165-210H165Q215-210 215-160V-90Z" fill="#ff3b5e"/>'+rr(-120,-250,28,80,14,'#fff')+rr(92,-250,28,80,14,'#fff')+txt(0,-125,'ФЕВРАЛЬ 2027',44)+txt(0,120,'21',230,'#22345c'),-3+1.5*w(t))
    o+=at(890,250,f'<path d="M-72-20V-80a72 72 0 0 1 144 0V{-20-62*k}" fill="none" stroke="#fff" stroke-width="34" stroke-linecap="round"/>'+gl+'<circle cy="42" r="24" fill="#7a3a08"/><rect x="-10" y="48" width="20" height="52" rx="10" fill="#7a3a08"/>',3*w(t,2),1.05)
    for i in range(7):
        u=cl((t-.38-i*.05)/.22)
        if 0<u and k>0: o+=f'<g opacity="{k}">'+at(890+(i-3)*72,400+170*u+(10 if i%2 else 0),gc,200*u,.42)+'</g>'
    return o+star_bg(t)
def a33(t):
    k=hold(t,.35,.9,.07);x=8*w(t,6)*(1-k)
    o=at(470,350,G_(rr(-165,-305,330,610,62,'#141b3c'))+rr(-146,-286,292,572,46,'#2f9bff')+rr(-50,-268,100,26,13,'#141b3c')+''.join(rr(-108+(i%3)*78,-190+(i//3)*84,58,58,17,['#ff8a5c','#fff','#ffd24a','#8ff0dc','#ff9ec4','#c9b6ff'][i%6]) for i in range(12)),-4)
    o+=at(640+x,430,G_('<ellipse rx="92" ry="110" fill="#ff3b5e"/>')+'<g stroke="#7a0d2a" stroke-width="16" stroke-linecap="round"><path d="M-85-50L-140-85M-92 5H-155M-85 60L-140 100M85-50L140-85M92 5H155M85 60L140 100M0-100V105"/></g><circle cy="-112" r="50" fill="#7a0d2a"/><circle cx="-18" cy="-120" r="10" fill="#fff"/><circle cx="18" cy="-120" r="10" fill="#fff"/>',-8+4*w(t,3),.95)
    return o+at(960,340,gs+tick(2.1),4*w(t,2),.85+.4*k)+star_bg(t)
def add(num,bg,cs,title,fn): table[num]=(bg,[(10,8,cs[0]),(92,10,cs[1]),(90,92,cs[2]),(8,94,cs[3])],title,fn,int(num))
add('20','#5a3cf0',['#2fa8ff','#8b5cff','#e0409f','#3a3cf0'],'Фон юзера<br>теперь из NFT',a20)
add('21','#12a08c',['#4fe08a','#17a8c8','#2a5ce0','#0f9a78'],'Не продаётся?<br>Кинь оффер',a21)
add('22','#e0407f',['#ff8a5c','#e0409f','#8b3cf0','#ff5f7d'],'Маркет подарков<br>прямо в настройках',a22)
add('23','#4a2ad0',['#6a5cff','#c03cf0','#ff4f8b','#2a3cd8'],'Крафты<br>без риска',a23)
add('24','#0f5fc0',['#18c8d8','#3a5cff','#6a3cf0','#0f80d8'],'TON готовится<br>к квантовым',a24)
add('25','#1f9ae0',['#30d0c0','#3a8cff','#5a5cf0','#1ab0d8'],'У Telegram будут<br>свои карты',a25)
add('26','#f08a2e',['#ffc83c','#ff6a5c','#d8409f','#ffa02e'],'Стейкинг видно<br>в профиле',a26)
add('27','#d8408f',['#ff7a5c','#c03ce0','#6a3cf0','#f0508f'],'Поддержка<br>без очереди',a27)
add('28','#2a6ae0',['#2fc8e8','#5a5cff','#8b3cf0','#2a90f0'],'Украли аккаунт?<br>Есть анкета',a28)
add('29','#2a90e0',['#7adcff','#4a8cff','#4a4ce0','#30b8f0'],'Дыру с заморозкой,<br>похоже, закрыли',a29)
add('30','#7a3ce0',['#ff5f9f','#8b5cff','#2f7cff','#b03cf0'],'Как попасть<br>в ленту Telegram',a30)
add('31','#2a3cc8',['#2fa8ff','#8b3cf0','#d040b8','#2a5cf0'],'ИИ подключили<br>к Telegram',a31)
add('32','#c03c5a',['#ff9a4c','#e0407f','#6a2ac8','#f0603c'],'Откроют кошельки<br>ранних майнеров',a32)
add('33','#2a2a90',['#4a5cff','#a03cf0','#e0405f','#2a3cb0'],'Дыра в iPhone:<br>что делать',a33)
add('34','#2a7de8',['#18b8e8','#6a5cff','#e0409f','#1a7af0'],'Кружок теперь<br>сердечком',v2)
add('35','#1f7ae0',['#18b8e8','#3a6cff','#5a3cf0','#1a8af0'],'Код входа<br>не подсмотрят',s1)
add('36','#e0562e',['#ffb02e','#ff5f6d','#d8327a','#f0702e'],'Пузыри<br>можно выключить',s2)
add('37','#12a06e',['#8fe04a','#17b8a0','#0a7fc8','#1aa860'],'Комиссия 2%<br>вместо 10%',s6)
add('38','#3a50d0',['#18a8f0','#7a5cff','#c03cb8','#2a4ce0'],'TON Core<br>без основателей',s8)
add('39','#f07a2e',['#ffc83c','#ff6a5c','#e0408f','#ff9a2e'],'Фонд собрал<br>8 118 GRAM',s10)
add('40','#5a4af0',['#2fa8ff','#8b5cff','#c44dff','#3a4cf0'],'Голосовые<br>учат татарский',s3)
add('41','#b03ad0',['#ff6a8a','#a04cff','#5a3cf0','#e0409f'],'Почти 700 млн GRAM<br>в стейкинге',s9)
T_='https://t.me/%s?embed=1&mode=tme'
PROOF.update({'24':(T_%'toncore/141','.tgme_widget_message_bubble',290,'t.me/toncore'),
'28':('https://telegram.org/restore?setln=ru','window',(60,470),'telegram.org/restore'),
'32':(T_%'tonblockchain/178','.tgme_widget_message_bubble',285,'t.me/tonblockchain'),
'37':(T_%'durov/574','.tgme_widget_message_bubble',0,'t.me/durov'),
'38':(T_%'anatolii_makosov/173','.tgme_widget_message_bubble',345,'t.me/anatolii_makosov'),
'39':(T_%'gram/2390','.tgme_widget_message_bubble',345,'t.me/gram'),
'40':(T_%'TAndroidBeta/383','.tgme_widget_message_bubble',0,'t.me/TAndroidBeta'),
'41':('https://tonstat.com/','role=heading[name="Validators"][level=3] >> xpath=..',0,'tonstat.com')})
