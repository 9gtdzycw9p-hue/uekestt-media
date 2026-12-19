import sys
src=open('vid.py').read().split("V=[v1,v2,v3]")[0]
sys.argv=[sys.argv[0]]+sys.argv[1:]
exec(src)
def G_(b): return f'<g filter="url(#sh)">{b}</g>'
def txt(x,y,s,fs,fill='#fff',a='middle',w=800): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Inter Display" font-weight="{w}" font-size="{fs}" fill="{fill}">{s}</text>'
def rr(x,y,w,h,r,f,extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def cl(x): return max(0,min(1,x))
def hold(t,a,b,d=.08): return ease(cl((t-a)/d))*(1-ease(cl((t-b)/d)))
def w(t,n=1,p=0): return S(2*PI*(n*t+p))
def at(x,y,b,r=0,sx=1,sy=None): return f'<g transform="translate({x} {y}) rotate({r}) scale({sx} {sx if sy is None else sy})">{b}</g>'
def sp(t): return tw(150,170,2.2,t,0)+tw(1130,200,2.5,t,.35)+tw(1110,560,1.8,t,.7)+tw(170,560,1.9,t,.55)
def user(c='#fff'): return f'<circle cy="-26" r="36" fill="{c}"/><path d="M-66 66a66 60 0 0 1 132 0z" fill="{c}"/>'
shield='M0-150L125-105V10C125 85 65 130 0 160-65 130-125 85-125 10V-105Z'
gs=gloss('sd',shield,'#9df5b0','#2fcf7c','#0c9a86',20)
lock='M-110-30H110Q130-30 130-10V120Q130 140 110 140H-110Q-130 140-130 120V-10Q-130-30-110-30Z'
gl=gloss('lk',lock,'#ffe27a','#ffb02e','#ff7a2e',10)
gem='M-90-110H90L160-20 0 150-160-20Z'
gg=gloss('gm',gem,'#8fe4ff','#2f9bff','#3a4cf0',20)
gc=gloss('cn',circ,'#ffeb9a','#ffbe3a','#f08a1e',8)
cube='M-150-190H150Q190-190 190-150V150Q190 190 150 190H-150Q-190 190-190 150V-150Q-190-190-150-190Z'
gi=gloss('ic',cube,'#f2fdff','#9fdcff','#58a8f5',4)
ph=gloss('pc',circ,'#a6f7b0','#2fd07e','#0fa58c',8)
handset='M-58-62C-70-50-62-12-26 24 10 60 50 68 62 56L70 42Q74 32 64 26L38 12Q30 8 22 16L12 26Q-6 18-28-10L-18-20Q-10-28-14-36L-28-62Q-34-72-44-68Z'
def gift(c='#ff4f8b',c2='#d81b7a'): return G_(rr(-130,-40,260,180,22,c)+rr(-150,-90,300,70,20,c2))+rr(-24,-90,48,230,0,'#ffd86b')+'<path d="M0-92C-70-190-130-110 0-92 130-110 70-190 0-92Z" fill="none" stroke="#ffd86b" stroke-width="24" stroke-linejoin="round"/>'
def s1(t):
    h=hold(t,.22,.82);d=''
    for i,c in enumerate('48213'):
        k=cl(h*1.6-i*.12);x=300+i*92
        d+=f'<g opacity="{1-k}">{txt(x,405,c,104,"#22345c")}</g><circle cx="{x}" cy="370" r="{26*k}" fill="#8a97b8"/>'
    return G_(rr(210,200,600,290,46,'#fff')+'<path d="M240 440L190 530 330 480Z" fill="#fff"/>')+txt(256,272,'Код входа',40,'#2f9bff','start')+d+at(930,350+8*w(t),gs+f'<path d="M-52 2L-14 42 58-38" fill="none" stroke="#fff" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/>',4*w(t,1,.2),.92+.22*h)+sp(t)
def s2(t):
    h=hold(t,.3,.8);o=''
    def lines(x,y,ws,c): return ''.join(rr(x,y+i*44,q,20,10,c) for i,q in enumerate(ws))
    mix='#%02x%02x%02x'%tuple(round(a*(1-h)+255*h) for a in(60,86,140))
    o+=f'<g opacity="{1-h}">'+G_(rr(170,90,560,190,44,'#fff'))+'</g>'+lines(216,134,[440,390,250],mix)
    o+=at(0,6*w(t),G_(rr(590,318,500,146,44,'#4fd08a'))+lines(636,362,[400,260],'#fff'))
    o+=f'<g opacity="{1-h}">'+G_(rr(170,500,460,146,44,'#fff'))+'</g>'+lines(216,544,[360,220],mix)
    return o+sp(t)
def s3(t):
    b=''
    for i in range(25):
        a=26+74*abs(S(i*1.7)*.6+.4*S(2*PI*(2*t+i*.13)))
        b+=rr(440+i*24,250-a/2,13,a,6.5,'#2f9bff' if i/25<((t*1.0)%1) else '#b9cdf0')
    o=G_(rr(200,130,880,240,60,'#fff'))+G_('<circle cx="320" cy="250" r="74" fill="#2f9bff"/>')+'<path d="M300 212L362 250 300 288Z" fill="#fff" stroke="#fff" stroke-width="10" stroke-linejoin="round"/>'+b
    for i,(s,c) in enumerate([('Сәлам!','#ff4f8b'),('Сәләм!','#ff8a2e'),('Salam!','#17b890')]):
        u=win(t,.1+i*.28,.3);k=1+(0 if u is None else .22*S(PI*u))
        o+=at(310+i*330,520-(0 if u is None else 24*S(PI*u)),G_(rr(-145,-62,290,124,62,c))+txt(0,22,s,62),0,k)
    return o+tw(120,200,2,t,0)+tw(1170,420,2.2,t,.4)
def s4(t):
    h=hold(t,.25,.8);o=G_(rr(180,90,600,560,50,'#fff'))
    ys=[0,1,2,3]
    for i,c in enumerate(['#ff8a5c','#8b5cff','#2fc98f','#2f9bff']):
        y=150+i*134-(134*h if i>1 else 0);op=1-h if i==1 else 1
        o+=f'<g opacity="{op}" transform="translate({60*h if i==1 else 0} 0)"><circle cx="270" cy="{y+22}" r="46" fill="{c}"/>'+rr(345,y-8,[300,240,330,210][i],24,12,'#3a4668')+rr(345,y+32,[360,330,270,350][i],18,9,'#c3cce0')+'</g>'
    lift=-34*(1-h)
    return o+at(920,370+8*w(t),f'<path d="M-72-20V{-80+lift}a72 72 0 0 1 144 0V{-20 if h>.5 else -60+lift}" fill="none" stroke="#fff" stroke-width="34" stroke-linecap="round"/>'+gl+'<circle cy="42" r="24" fill="#7a3a08"/><rect x="-10" y="48" width="20" height="52" rx="10" fill="#7a3a08"/>',3*w(t,1,.2),1.1)+tw(1120,150,2.4,t,0)+tw(1120,600,2,t,.5)+tw(110,360,2,t,.3)
def s5(t):
    o=''
    for i in range(3):
        u=(2*t+i/3)%1; o+=f'<circle cx="480" cy="350" r="{150+210*u}" fill="none" stroke="#fff" stroke-width="12" opacity="{.55*(1-u)}"/>'
    sh=0 if (u:=win(2*t%1,.1,.4)) is None else 12*S(8*PI*u)*(1-u)
    o+=at(480,350,ph+f'<path d="{handset}" fill="#fff" stroke="#fff" stroke-width="10" stroke-linejoin="round" transform="rotate({sh}) scale(.95)"/>',0,1.35)
    s=int(t*5)%5+1
    o+=G_(rr(720,200,400,140,70,'#fff'))+f'<circle cx="794" cy="270" r="{27+6*w(t,5)}" fill="#ff3b4e"/>'+txt(842,290,f'00:0{s}',60,'#22345c','start')
    for i in range(13): a=24+90*abs(S(2*PI*(3*t+i*.17))*.7+.3*S(i*2.1)); o+=rr(735+i*29,450-a/2,16,a,8,'#fff')
    return o+tw(150,150,2.2,t,0)+tw(1140,560,2.2,t,.5)+tw(170,580,1.8,t,.3)
def s6(t):
    u=hold(t,.3,.86);o=at(330,400-30*abs(w(t,2)),gift(),4*w(t),1.25)
    o+=f'<g opacity="{1-.45*u}">'+at(820,230,txt(0,50,'10%',150),0,1-.15*u)+'</g>'+f'<path d="M670 {240}L{670+300*u} {240-40*u}" stroke="#ff3b6b" stroke-width="22" stroke-linecap="round" opacity="{1 if u>.02 else 0}"/>'
    o+=at(820,480,G_(rr(-190,-115,380,230,70,'#fff'))+txt(0,66,'2%',180,'#12a06e'),-4+3*w(t,2),.88+.24*u)
    return o+tw(120,170,2.2,t,0)+tw(1150,330,2.6,t,.4)+tw(560,600,1.8,t,.7)
def s7(t):
    sh=5*S(2*PI*20*t)*(hold(t,.25,.7,.05));o=''
    fl='<g stroke="#fff" stroke-width="7" stroke-linecap="round">'+''.join(f'<g transform="rotate({k*60})"><path d="M0 0V-38M0-24L-11-35M0-24L11-35"/></g>' for k in range(6))+'</g>'
    for i in range(14):
        y=((i*.37+t*(1 if i%2 else 2))%1)*760-40; o+=at(60+i*90+18*w(t,1,i*.2),y,fl,360*t*(1 if i%2 else -1)+i*20,.6+.3*(i%3))
    o+=at(640+sh,340,f'<g opacity=".97">{gi}</g><circle cy="5" r="122" fill="#ff8a5c"/>{at(0,18,user(),0,1.15)}<path d="{cube}" fill="#bfe9ff" opacity=".38"/><path d="M-120-140L-60-140M-140-120V-40" stroke="#fff" stroke-width="18" stroke-linecap="round" opacity=".9"/>',2*w(t),1.12)
    return o+at(640,622,G_(rr(-190,-48,380,96,48,'#fff'))+txt(0,19,'/start',54,'#ff3b4e'),0,1+.04*w(t,3))
def s8(t):
    h=hold(t,.2,.8,.16);o=at(640,340+10*w(t),gg+'<path d="M-160-20H160M-60-20L0 150 60-20 0-110Z" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="9" stroke-linejoin="round"/>',0,1.35)
    for s,c,n in((-1,'#ff8a5c',0),(1,'#8b5cff',.3)):
        y=360-26*abs(w(t,3,n))*(1 if .05<h<.95 else 0)
        o+=f'<g opacity="{1-.35*h}">'+at(640+s*(330+130*h),y,G_(f'<circle r="112" fill="{c}"/>')+at(0,14,user()),s*8*h,1)+'</g>'
    return o+tw(400,130,2,t,0)+tw(900,130,2.2,t,.5)+tw(640,610,1.8,t,.3)
def s9(t):
    t=(t+.5)%1
    k=ease(cl(t/.35))*(1-ease(cl((t-.9)/.1)));L=2*PI*200;p=.06+.18*k
    o=f'<circle cx="410" cy="350" r="200" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="64"/><circle cx="410" cy="350" r="200" fill="none" stroke="#ffd24a" stroke-width="64" stroke-linecap="round" stroke-dasharray="{L*p} {L}" transform="rotate(-90 410 350)"/>'+txt(410,392,f'{round(p*100)}%',120)
    n=1+4*k
    for c,(x,m) in enumerate([(780,3),(980,5)]):
        for i in range(m):
            a=cl(n*m/5-i+.2)
            if a>0: o+=f'<g opacity="{a}" transform="translate({x} {560-i*74-60*(1-a)})">'+G_('<ellipse cy="26" rx="92" ry="36" fill="#d9781a"/><rect x="-92" y="-8" width="184" height="34" fill="#d9781a"/>')+'<ellipse cy="-8" rx="92" ry="36" fill="#ffcf4a"/><ellipse cy="-8" rx="62" ry="22" fill="none" stroke="#f0a024" stroke-width="8"/></g>'
    return o+tw(120,150,2.2,t,0)+tw(780,160,2.4,t,.4)+tw(1150,330,2,t,.7)
def s10(t):
    o=''
    for i in range(6):
        u=(t*2+i/6)%1; o+=f'<g opacity="{cl(u*8)*cl((1-u)*10)}">'+at(640+(i%3-1)*95,-20+400*u**1.6,gc+'<circle r="78" fill="none" stroke="#e08a1a" stroke-width="12"/>',i*30+200*u,.42)+'</g>'
    b=1+.04*w(t,6)
    o+=at(640,490,gloss('bx','M-210-110H210Q230-110 230-90V110Q230 140 200 140H-200Q-230 140-230 110V-90Q-230-110-210-110Z','#ff9ec4','#ff4f8b','#c8186e',8)+rr(-130,-104,260,28,14,'#7a0d42')+at(0,38,f'<path d="{heart}" fill="#fff"/>',0,.52*b),0,1.05)
    return o+at(240,360,gc+'<circle r="78" fill="none" stroke="#e08a1a" stroke-width="12"/>',12*w(t),.8)+at(1040,320+14*w(t),gc+'<circle r="78" fill="none" stroke="#e08a1a" stroke-width="12"/>',-12*w(t),.65)+sp(t)
Q=[('04_kody','#1f7ae0',['#18b8e8','#3a6cff','#5a3cf0','#1a8af0'],'Коды входа<br>теперь под защитой',s1),
('05_styles','#e0562e',['#ffb02e','#ff5f6d','#d8327a','#f0702e'],'Сообщения<br>без пузырей',s2),
('06_golos','#5a4af0',['#2fa8ff','#8b5cff','#c44dff','#3a4cf0'],'Голосовые<br>на татарском',s3),
('07_skrytye','#4a2aa8',['#6a5cff','#a03cf0','#e0408f','#2a2a98'],'Чаты, которых<br>не видно',s4),
('08_zvonki','#0f8fa0',['#30c8a0','#1a9fe0','#2a5ce0','#0c9a90'],'Запись звонков<br>в Telegram',s5),
('09_komissiya','#12a06e',['#8fe04a','#17b8a0','#0a7fc8','#1aa860'],'Комиссия с 10%<br>упала до 2%',s6),
('10_zamorozka','#2a70d8',['#5ad0ff','#4a8cff','#3a3cd0','#1a90e0'],'Не жмите «Старт»<br>у чужих ботов',s7),
('11_toncore','#3a50d0',['#18a8f0','#7a5cff','#c03cb8','#2a4ce0'],'Сооснователи TON Core<br>уходят',s8),
('12_staking','#b03ad0',['#ff6a8a','#a04cff','#5a3cf0','#e0408f'],'24% GRAM в обороте<br>ушло в стейкинг',s9),
('13_donaty','#f07a2e',['#ffc83c','#ff6a5c','#e0408f','#ff9a2e'],'Gram Foundation<br>просит донаты',s10)]
test='test' in sys.argv;only=[a for a in sys.argv[1:] if a!='test']
with sync_playwright() as p:
    b=p.chromium.launch()
    for i,(n,c,cs,ti,fn) in enumerate(Q):
        if only and n[:2] not in only: continue
        bl=[(10,8,cs[0]),(92,10,cs[1]),(90,92,cs[2]),(8,94,cs[3])]
        g=b.new_page(viewport={'width':W,'height':H})
        g.set_content(page(c,bl,ti,'<g id=A></g>',i+5).replace('<g fill="none" stroke="#fff" stroke-width="2.2"','<g id=D fill="none" stroke="#fff" stroke-width="2.2"'));g.evaluate("document.fonts.ready")
        def fr(t):
            g.evaluate("([a,d])=>{document.getElementById('A').innerHTML=a;document.getElementById('D').setAttribute('transform',d)}",[fn(t),f'translate({640+22*S(2*PI*t)} {480+16*math.cos(2*PI*t)}) scale(1.07) translate(-640 -480)'])
            return g.screenshot(type='jpeg',quality=92)
        if test:
            for j,t in enumerate([0,.5]): open(f'q{i:02d}{j}.jpg','wb').write(fr(t))
            continue
        out='video_'+n
        q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(N): q.stdin.write(fr(f/N))
        q.stdin.close()
        if q.wait()==0: os.rename(out+'.tmp.mp4',out+'.mp4');print(out,flush=True)
        g.close()
