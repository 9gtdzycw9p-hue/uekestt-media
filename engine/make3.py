import math,random,base64
from playwright.sync_api import sync_playwright
W,H=1280,960
def doodles(seed):
    random.seed(seed);o=''
    S=['<path d="M0 16C-26-2-16-20-6-18-2-17 0-12 0-10 0-12 2-17 6-18 16-20 26-2 0 16Z"/>','<path d="M0-18L5-6 18-5 8 4 11 17 0 10-11 17-8 4-18-5-5-6Z"/>','<rect x="-17" y="-8" width="34" height="25" rx="4"/><path d="M-20-8H20M0-8V17M0-8C-14-24-16-8 0-8 16-8 14-24 0-8"/>','<path d="M-18-14H18V10H-4L-12 18V10H-18Z"/>','<circle r="16"/><path d="M-7 4Q0 11 7 4M-6-5V-3M6-5V-3"/>','<path d="M-16-6L-8-16H8L16-6 0 16ZM-16-6H16"/>','<path d="M-14 12A12 12 0 1 1-8-8 14 14 0 0 1 16-2 9 9 0 0 1 14 12Z"/>']
    for r in range(9):
        for c in range(12):
            x=c*116+(58 if r%2 else 0)+random.randint(-9,9);y=r*116+20+random.randint(-9,9)
            if (c+r)%3==0:
                o+=f'<text transform="translate({x} {y+8}) rotate({random.randint(-16,16)})" text-anchor="middle" font-family="Inter Display" font-weight="700" font-size="25" fill="#fff" stroke="none">@uekestt</text>';continue
            o+=f'<g transform="translate({x} {y}) rotate({random.randint(-28,28)}) scale(1.35)">{S[(c*3+r*2)%7]}</g>'
    return f'<g fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" opacity=".27">{o}</g>'
def spark(x,y,s,op=1): return f'<path transform="translate({x} {y}) scale({s})" opacity="{op}" fill="#fff" d="M0-20C2-5 5-2 20 0 5 2 2 5 0 20-2 5-5 2-20 0-5-2-2-5 0-20Z"/>'
DEF='''<defs><filter id=sh x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dy="22" stdDeviation="24" flood-color="#12063f" flood-opacity=".42"/></filter>
<filter id=bl x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="16"/></filter><filter id=b2 x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>'''
def gloss(id,d,c1,c2,c3,sw=0):
    st=f'stroke="url(#{id})" stroke-width="{sw}" stroke-linejoin="round"'
    return f'''<defs><linearGradient id={id} gradientUnits="userSpaceOnUse" x1="-140" y1="-170" x2="140" y2="170"><stop stop-color="{c1}"/><stop offset=".5" stop-color="{c2}"/><stop offset=1 stop-color="{c3}"/></linearGradient><mask id="{id}m"><path d="{d}" fill="#fff" stroke="#fff" stroke-width="{sw}" stroke-linejoin="round"/></mask></defs>
<path d="{d}" fill="url(#{id})" {st} filter="url(#sh)"/><g mask="url(#{id}m)"><path d="{d}" fill="none" stroke="#fff" stroke-width="{sw+16}" stroke-linejoin="round" opacity=".0"/><ellipse cx="-50" cy="-110" rx="130" ry="75" fill="#fff" opacity=".42" filter="url(#bl)" transform="rotate(-18)"/><ellipse cx="50" cy="170" rx="150" ry="50" fill="{c1}" opacity=".6" filter="url(#bl)"/></g>'''
def face(k):
    eye={0:'<circle cx="-34" cy="-14" r="13"/><circle cx="34" cy="-14" r="13"/>',1:'<path d="M-50-10Q-34-34-18-10M18-10Q34-34 50-10" fill="none" stroke="#2a1240" stroke-width="11" stroke-linecap="round"/>',2:'<circle cx="-34" cy="-14" r="13"/><path d="M18-12Q34-30 50-12" fill="none" stroke="#2a1240" stroke-width="11" stroke-linecap="round"/>',3:'<rect x="-66" y="-34" width="56" height="36" rx="14"/><rect x="10" y="-34" width="56" height="36" rx="14"/><path d="M-12-22H12" stroke="#2a1240" stroke-width="9"/>'}[k]
    return f'<g fill="#2a1240">{eye}<path d="M-38 18H38Q32 58 0 58T-38 18Z"/><path d="M-20 47Q0 34 20 47 12 58 0 58T-20 47Z" fill="#ff5c7c"/></g>'
star='M0-170L48-62 166-50 78 30 102 146 0 86-102 146-78 30-166-50-48-62Z'
circ='M0-118A118 118 0 1 1 0 118 118 118 0 1 1 0-118Z'
heart='M0 122C-190-10-124-128-54-116-22-110 0-88 0-72 0-88 22-110 54-116 124-128 190-10 0 122Z'
hexa='M0-118L102-59V59L0 118-102 59V-59Z';sq='M-50-106H50Q106-106 106-50V50Q106 106 50 106H-50Q-106 106-106 50V-50Q-106-106-50-106Z'
def T(x,y,r,s,b): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{b}</g>'
def pill(x,y,w,h,t,fs=42,fill='#fff',col='#5b2bd6'): return f'<g filter="url(#sh)"><rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}"/></g><text x="{x}" y="{y+fs*.36}" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="{fs}" fill="{col}">{t}</text>'
a1=T(640,310,8,1.2,gloss('s','%s'%star,'#6fb7ff','#a05cff','#ff5fa8',50))+spark(330,200,2.4)+spark(960,170,1.8)+spark(1010,480,2.6)+spark(290,500,1.5,.8)+T(255,350,-18,.42,gloss('s2',star,'#ffe27a','#ffb02e','#ff7a2e',50))+T(1060,310,20,.5,gloss('s3',star,'#ffe27a','#ffb02e','#ff7a2e',50))+pill(640,618,330,88,'299 ₽ → ?',46)
a2=T(390,215,-7,1.1,gloss('p',circ,'#7fe0ff','#2f9bff','#2b5cf0',14)+face(0))+T(860,220,8,1.15,gloss('q',heart,'#ff9ec4','#ff4f8b','#d81b7a',14)+face(1))+T(420,525,6,1.1,gloss('r',hexa,'#ffe680','#ffb52e','#ff7a2e',18)+face(2))+T(850,525,-6,1.1,gloss('t',sq,'#a6f7b0','#2fd07e','#0fa58c',14)+face(3))+spark(635,180,2.2)+spark(635,540,1.7)+spark(170,390,2)+spark(1110,390,2.3)
def uname(x,y,r,c,n,k,i):
    S=['<path d="M0-18L5-6 18-5 8 4 11 17 0 10-11 17-8 4-18-5-5-6Z"/>','<path d="M0 16C-26-2-16-20-6-18-2-17 0-12 0-10 0-12 2-17 6-18 16-20 26-2 0 16Z"/>','<path d="M-16-6L-8-16H8L16-6 0 16Z"/>'][k]
    pat=''.join(T(-320+j*64,-42 if j%2 else 42,j*17,1,S) for j in range(11))
    return f'<g transform="translate({x} {y}) rotate({r})"><defs><linearGradient id=u{i} x2=1 y2=1><stop stop-color="{c[0]}"/><stop offset=1 stop-color="{c[1]}"/></linearGradient><clipPath id=k{i}><rect x="-350" y="-78" width="700" height="156" rx="78"/></clipPath></defs><rect x="-350" y="-78" width="700" height="156" rx="78" fill="url(#u{i})" filter="url(#sh)"/><g clip-path="url(#k{i})"><g fill="#fff" opacity=".28">{pat}</g><ellipse cx="-40" cy="-84" rx="330" ry="34" fill="#fff" opacity=".45" filter="url(#bl)"/></g><rect x="-346" y="-74" width="692" height="148" rx="74" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="4"/><text y="25" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="74" fill="#fff">{n}</text></g>'
a3=uname(600,165,-4,('#ff8a5c','#f0307a'),'@username',0,1)+uname(690,370,3,('#3cc8ff','#4a5cff'),'@nickname',2,2)+uname(600,575,-3,('#ffc93c','#ff6a2e'),'@yourname',1,3)+spark(1080,190,2.6)+spark(220,380,2.4)+spark(1060,570,2)
def page(base,bl,title,art,seed):
    b=''.join(f'radial-gradient(circle at {x}% {y}%,{c} 0,transparent 52%),' for x,y,c in bl)
    return f'''<style>*{{margin:0}}body{{width:{W}px;height:{H}px;overflow:hidden;background:{b}{base};position:relative}}svg{{position:absolute;inset:0}}h1{{position:absolute;left:60px;right:60px;top:696px;text-align:center;font:800 82px/1.04 "Inter Display";letter-spacing:-.025em;color:#fff;text-shadow:0 5px 24px #1a0a5066}}p{{position:absolute;width:100%;bottom:32px;text-align:center;font:600 28px Inter;color:#fff}}</style><svg width={W} height={H}>{DEF}</defs>{doodles(seed)}{art}</svg><h1>{title}</h1><p>@uekestt</p>'''
P=[('wm_1_premium','#6a3df0',[(10,10,'#2fa8ff'),(92,12,'#c44dff'),(88,92,'#f0408f'),(8,95,'#4a3cf0')],'Premium скоро<br>станет дороже',a1),
('wm_2_kruzhki','#2a7de8',[(10,8,'#18b8e8'),(92,10,'#6a5cff'),(90,92,'#9a3cf0'),(8,92,'#1a7af0')],'Кружки больше<br>не круглые',a2),
('wm_3_usernames','#0fa08c',[(8,8,'#30c85c'),(92,10,'#0a9fc8'),(90,92,'#2a5ce0'),(8,94,'#0c9a70')],'Юзернеймы<br>получили свой фон',a3)]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':W,'height':H})
    for i,(n,c,bl,t,a) in enumerate(P): g.set_content(page(c,bl,t,a,i));g.wait_for_timeout(300);g.screenshot(path=n+'.png')
    g.set_viewport_size({'width':900,'height':2000});g.set_content(''.join(f'<img width=860 src="data:image/png;base64,{base64.b64encode(open(n[0]+".png","rb").read()).decode()}">' for n in P));g.screenshot(path='sheet3.png')
