import sys,math,subprocess,os,time
src=open('make3.py').read().split("with sync_playwright()")[0]
exec(src)
S=math.sin;PI=math.pi;N=150
def win(t,a,d):
    u=((t-a)%1)/d
    return u if u<1 else None
def ease(u): return u*u*(3-2*u)
def face2(k,t,ph):
    u=win(t,ph,.05);e=1 if u is None else max(.08,abs(1-2*u))
    f=face(k);i=f.index('<path d="M-38 18');h=f.index('>')+1
    eyes=f[h:i];mouth=f[i:-4]
    if k!=3: eyes=f'<g transform="translate(0 -14) scale(1 {e}) translate(0 14)">{eyes}</g>'
    m=1+.16*S(2*PI*(3*t+ph))
    return f[:h]+eyes+f'<g transform="translate(0 18) scale(1 {m}) translate(0 -18)">{mouth}</g></g>'
def tw(x,y,s,t,ph): 
    k=.55+.45*S(2*PI*(2*t+ph)); return f'<g transform="translate({x} {y}) rotate({40*S(2*PI*(t+ph))})">{spark(0,0,s*(.45+.65*k),.35+.65*k)}</g>'
G=dict(b=gloss('s',star,'#6fb7ff','#a05cff','#ff5fa8',50),y=gloss('s2',star,'#ffe27a','#ffb02e','#ff7a2e',50),y2=gloss('s3',star,'#ffe27a','#ffb02e','#ff7a2e',50),
 p=gloss('p',circ,'#7fe0ff','#2f9bff','#2b5cf0',14),q=gloss('q',heart,'#ff9ec4','#ff4f8b','#d81b7a',14),r=gloss('r',hexa,'#ffe680','#ffb52e','#ff7a2e',18),t=gloss('t',sq,'#a6f7b0','#2fd07e','#0fa58c',14))
def v1(t):
    u=win(t,.3,.26);sx=1 if u is None else math.cos(2*PI*ease(u));sx=sx if abs(sx)>.04 else .04
    k=1 if u is None else 1+.1*S(PI*u)
    o=''
    b=win(t,.42,.34)
    if b is not None:
        r=230+330*(1-(1-b)**3)
        for i in range(12):
            a=i*PI/6+.2; o+=f'<g transform="translate({640+r*1.25*math.cos(a)} {310+r*.8*S(a)}) rotate({b*240+i*30}) scale({.17*(1-b)**.6})"><path d="{star}" fill="#ffd24a" stroke="#ffd24a" stroke-width="50" stroke-linejoin="round"/></g>'
    o+=f'<g transform="translate(640 {310+12*S(2*PI*t)}) scale({1.2*k*abs(sx)} {1.2*k}) rotate({8+4*S(2*PI*t)})">{G["b"]}</g>'
    o+=T(255,350+20*S(2*PI*(t+.3)),-18+360*ease(t),.42,G['y'])+T(1060,310+20*S(2*PI*(t+.7)),20-360*ease(t),.5,G['y2'])
    o+=tw(330,200,2.4,t,0)+tw(960,170,1.8,t,.3)+tw(1010,480,2.6,t,.6)+tw(290,500,1.6,t,.8)
    w=1 if (z:=win(t,.5,.3)) is None else 1+.55*S(PI*z)
    rot=0 if z is None else 22*S(6*PI*z)*(1-z)
    tx=lambda x,s:f'<text x="{x}" y="17" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="46" fill="#5b2bd6">{s}</text>'
    return o+f'<g filter="url(#sh)"><rect x="475" y="574" width="330" height="88" rx="44" fill="#fff"/></g><g transform="translate(640 618)">{tx(-24,"299 ₽ →")}<g transform="translate(101 0) scale({w}) rotate({rot})">{tx(0,"?")}</g></g>'
def v2(t):
    o=''
    for i,(x,y,r,s,g,k) in enumerate([(390,235,-7,1.1,'p',0),(860,240,8,1.12,'q',1),(850,530,-6,1.08,'t',3),(420,530,6,1.08,'r',2)]):
        u=win(t,.06+i*.22,.2);dy=6*S(2*PI*(2*t+i*.25));sx=sy=1;dr=4*S(2*PI*(t+i*.25))
        if u is not None:
            h=S(PI*u);dy-=(62 if y<400 else 26)*h;q=S(2*PI*u*1.5)*.1*(1-h*.5);sx=1+q*(1-u);sy=1-q*(1-u);dr+=14*S(2*PI*u)
        o+=f'<g transform="translate({x} {y+dy}) rotate({r+dr}) scale({s*sx} {s*sy})">{G[g]}{face2(k,t,.12+i*.23)}</g>'
    return o+tw(635,180,2.2,t,0)+tw(635,560,1.7,t,.4)+tw(170,390,2,t,.7)+tw(1110,390,2.3,t,.2)
C=[((255,138,92),(240,48,122)),((60,200,255),(74,92,255)),((255,201,60),(255,106,46))]
def v3(t):
    o=''
    for i,(x,y,r,n) in enumerate([(600,165,-4,'@username'),(690,370,3,'@nickname'),(600,575,-3,'@yourname')]):
        f=((t+.12-.05*i)%1)*3;a=int(f);m=ease(min(1,max(0,(f-a-.84)/.16)))
        mix=lambda j:'#%02x%02x%02x'%tuple(round(p*(1-m)+q*m) for p,q in zip(C[(i+a)%3][j],C[(i+a+1)%3][j]))
        s=uname(0,0,0,(mix(0),mix(1)),n,[0,2,1][i],i+1)
        sw=win(f/3*3%1,.55,.45);sh='' if sw is None else f'<g clip-path="url(#k{i+1})"><rect x="{-520+sw*960}" y="-90" width="90" height="180" fill="#fff" opacity=".5" transform="skewX(-20)" filter="url(#bl)"/></g>'
        p=1+.05*S(PI*m)
        o+=f'<g transform="translate({x+16*S(2*PI*(t+i/3))} {y+5*S(2*PI*(2*t+i/3))}) rotate({r*.6+1*S(2*PI*(t+i/3))}) scale({p})">{s}{sh}</g>'
    return o+tw(1080,190,2.6,t,0)+tw(220,380,2.4,t,.4)+tw(1060,570,2,t,.7)
V=[v1,v2,v3];test='test' in sys.argv
with sync_playwright() as p:
    b=p.chromium.launch()
    for i,(n,c,bl,ti,_) in enumerate(P):
        g=b.new_page(viewport={'width':W,'height':H})
        h=page(c,bl,ti,'<g id=A></g>',i).replace('<g fill="none" stroke="#fff" stroke-width="2.2"','<g id=D fill="none" stroke="#fff" stroke-width="2.2"')
        g.set_content(h);g.evaluate("document.fonts.ready")
        def fr(t):
            g.evaluate("([a,d])=>{document.getElementById('A').innerHTML=a;document.getElementById('D').setAttribute('transform',d)}",[V[i](t),f'translate({640+22*S(2*PI*t)} {480+16*math.cos(2*PI*t)}) scale(1.07) translate(-640 -480)'])
            return g.screenshot(type='jpeg',quality=92)
        if test:
            for j,t in enumerate([0,.2,.36,.5,.62]): open(f'f{i}{j}.jpg','wb').write(fr(t))
            continue
        out=n.replace('wm_','video_')
        q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(N): q.stdin.write(fr(f/N))
        q.stdin.close()
        if q.wait()==0: os.rename(out+'.tmp.mp4',out+'.mp4')
