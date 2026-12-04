"""Builds assets/example-dark.svg and assets/example-light.svg: a reference implementation of the
master prompt in README.md (pure SVG + SMIL, no JavaScript, placeholder identity).
Run from the repo root:  python tools/generate_example.py"""
import math, random
W,H=1180,610
THEMES={
 'dark':dict(bg='#030712',panel='#0F172A',border='rgba(255,255,255,.08)',text='#F8FAFC',muted='#94A3B8',
             g=['#7C3AED','#22D3EE','#10B981'],ascii=['#22D3EE','#7C3AED','#22D3EE'],glow=['#3B82F6','#8B5CF6','#10B981'],
             glowop=.22,panelop=.72,pill='#111c33',noise=.06,refl=.06,scan=.35),
 'light':dict(bg='#FFFFFF',panel='#F8FAFC',border='rgba(15,23,42,.08)',text='#0F172A',muted='#475569',
             g=['#2563EB','#06B6D4','#10B981'],ascii=['#2563EB','#06B6D4','#2563EB'],glow=['#93C5FD','#C4B5FD','#6EE7B7'],
             glowop=.35,panelop=.85,pill='#EEF2F7',noise=.03,refl=.35,scan=.14),
}
MONO='ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'
SANS='-apple-system, BlinkMacSystemFont, Segoe UI, Inter, Helvetica, Arial, sans-serif'
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

def ascii_portrait(rows=27, cols=44):
    ramp=" .:-=+*#%@"
    out=[]
    for r in range(rows):
        line=''
        for c in range(cols):
            x=(c-cols/2)/(cols/2); y=(r-rows*0.40)/(rows/2)
            v=0
            # head
            d=math.hypot(x*1.15,y*1.0+0.05)
            if d<0.55: v=max(v,1-d/0.55*0.55)
            # neck
            if abs(x)<0.18 and 0.45<y<0.75: v=max(v,0.55)
            # shoulders
            sy=y-0.95; d2=math.hypot(x*0.62, sy*1.6)
            if d2<0.75 and y>0.62: v=max(v,0.85-d2*0.6)
            # face shading: eyes / light from left
            if d<0.55:
                v*=0.75+0.35*(-x)
                if abs(y+0.12)<0.06 and 0.12<abs(x)<0.3: v*=0.35
            v=max(0,min(.999,v))
            line+=ramp[int(v*len(ramp))]
        out.append(line)
    return out

def build(theme):
    t=THEMES[theme]; random.seed(7)
    o=[]
    a=o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Example profile hero banner generated from the master prompt">')
    a('<title>Example output of the SVG hero master prompt</title>')
    a('<defs>')
    a(f'<clipPath id="card"><rect width="{W}" height="{H}" rx="24"/></clipPath>')
    g=t['g']
    a(f'<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{g[0]}"/><stop offset=".5" stop-color="{g[1]}"/><stop offset="1" stop-color="{g[2]}"/>'
      f'<animate attributeName="x1" values="0;-.6;0" dur="8s" repeatCount="indefinite"/><animate attributeName="x2" values="1;.4;1" dur="8s" repeatCount="indefinite"/></linearGradient>')
    ac=t['ascii']
    a(f'<linearGradient id="asciiG" gradientUnits="userSpaceOnUse" x1="60" y1="60" x2="420" y2="560"><stop offset="0" stop-color="{ac[0]}"/><stop offset=".5" stop-color="{ac[1]}"/><stop offset="1" stop-color="{ac[2]}"/>'
      f'<animateTransform attributeName="gradientTransform" type="translate" values="0 -200;0 200;0 -200" dur="7s" repeatCount="indefinite"/></linearGradient>')
    a(f'<linearGradient id="shimmer" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{g[1]}" stop-opacity="0"/><stop offset=".5" stop-color="{g[1]}" stop-opacity=".9"/><stop offset="1" stop-color="{g[0]}" stop-opacity="0"/></linearGradient>')
    a(f'<linearGradient id="refl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="{t["refl"]}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    a(f'<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{g[1]}" stop-opacity="0"/><stop offset=".5" stop-color="{g[1]}" stop-opacity="{t['scan']}"/><stop offset="1" stop-color="{g[1]}" stop-opacity="0"/></linearGradient>')
    for i,c in enumerate(t['glow']):
        a(f'<radialGradient id="glow{i}"><stop offset="0" stop-color="{c}" stop-opacity="{t["glowop"]}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
    a('<filter id="noise"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>')
    a('<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>')
    a('<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="12" stdDeviation="18" flood-color="#000" flood-opacity=".25"/></filter>')
    a('<clipPath id="lp"><rect x="40" y="40" width="410" height="530" rx="18"/></clipPath>')
    a('<clipPath id="rp"><rect x="480" y="40" width="660" height="530" rx="18"/></clipPath>')
    a('</defs>')
    a('<g clip-path="url(#card)">')
    a(f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>')
    for i,(cx,cy,r,dx,dy,d) in enumerate([(180,120,360,60,40,14),(900,520,420,-70,-30,17),(1050,90,300,-40,50,12)]):
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#glow{i})"><animateTransform attributeName="transform" type="translate" values="0 0;{dx} {dy};0 0" dur="{d}s" repeatCount="indefinite"/></circle>')
    a(f'<rect width="{W}" height="{H}" filter="url(#noise)" opacity="{t["noise"]}"/>')
    # particles
    for i in range(16):
        x=random.randint(20,W-20); y=random.randint(20,H-20); r=round(random.uniform(1,2.2),1); d=round(random.uniform(9,18),1)
        a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{g[i%3]}" opacity=".45"><animateMotion path="M0 0 q {random.randint(-40,40)} {random.randint(-60,-20)} {random.randint(-30,30)} {random.randint(-90,-40)} T 0 0" dur="{d}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".1;.6;.1" dur="{d/2}s" repeatCount="indefinite"/></circle>')
    # panels
    for (x,w,cid) in [(40,410,'lp'),(480,660,'rp')]:
        a(f'<rect x="{x}" y="40" width="{w}" height="530" rx="18" fill="{t["panel"]}" fill-opacity="{t["panelop"]}" stroke="{t["border"]}" filter="url(#shadow)"/>')
        per=2*(w+530)
        a(f'<rect x="{x}" y="40" width="{w}" height="530" rx="18" fill="none" stroke="url(#shimmer)" stroke-width="1.5" stroke-dasharray="220 {per}" ><animate attributeName="stroke-dashoffset" values="0;-{per+220}" dur="6s" repeatCount="indefinite"/></rect>')
    # ASCII left
    rows=ascii_portrait()
    a('<g clip-path="url(#lp)">')
    a('<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="6s" repeatCount="indefinite"/>')
    for i,l in enumerate(rows):
        y=82+i*16
        a(f'<text x="245" y="{y:.1f}" text-anchor="middle" font-family="{MONO}" font-size="13" textLength="352" lengthAdjust="spacingAndGlyphs" fill="url(#asciiG)" xml:space="preserve" opacity="0">{esc(l)}<animate attributeName="opacity" from="0" to="1" begin="{0.15+i*0.07:.2f}s" dur=".25s" fill="freeze"/></text>')
    a('</g>')
    a(f'<rect x="40" y="0" width="410" height="60" fill="url(#scan)"><animateTransform attributeName="transform" type="translate" values="0 20;0 560" dur="4.5s" repeatCount="indefinite"/></rect>')
    a(f'<text x="70" y="548" font-family="{MONO}" font-size="13" fill="{t["muted"]}">ascii.portrait<tspan fill="{g[1]}">_</tspan><tspan><animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/>▍</tspan></text>')
    a('</g>')
    # terminal right
    a('<g clip-path="url(#rp)">')
    a(f'<line x1="480" y1="84" x2="1140" y2="84" stroke="{t["border"]}"/>')
    for i,c in enumerate(['#FF5F57','#FEBC2E','#28C840']):
        a(f'<circle cx="{510+i*22}" cy="62" r="6.5" fill="{c}"/>')
    a(f'<text x="810" y="67" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t["muted"]}">~/profile — zsh</text>')
    X=520
    a(f'<text x="{X}" y="134" font-family="{SANS}" font-size="22" fill="{t["muted"]}" opacity="0">Hi 👋<animate attributeName="opacity" to="1" begin=".3s" dur=".4s" fill="freeze"/></text>')
    a(f'<text x="{X}" y="186" font-family="{SANS}" font-size="44" font-weight="700" fill="url(#accent)" opacity="0">I\'m Your Name<animate attributeName="opacity" to="1" begin=".6s" dur=".5s" fill="freeze"/></text>')
    # typing roles (char by char, cycling)
    roles=['Full Stack Developer','Open Source Contributor','AI Enthusiast']
    cyc=9.0; slot=cyc/len(roles); cw=10.2
    for i,rl in enumerate(roles):
        n=len(rl); kt=[0.0]; vals=['0']
        s0=i/len(roles); s1=(i+1)/len(roles)
        type_end=s0+(s1-s0)*0.55
        for k in range(1,n+1):
            kt.append(s0+(type_end-s0)*k/n); vals.append(f'{k*cw:.1f}')
        kt.append(s1-0.002); vals.append(f'{n*cw:.1f}')
        kt.append(s1); vals.append('0')
        if s0>0: kt.insert(1,s0); vals.insert(1,'0')
        kt=[min(1,max(0,round(k,4))) for k in kt]
        if kt[-1]!=1: kt.append(1); vals.append('0')
        a(f'<clipPath id="ty{i}"><rect x="{X+22}" y="205" width="0" height="34"><animate attributeName="width" values="{";".join(vals)}" keyTimes="{";".join(str(k) for k in kt)}" calcMode="discrete" dur="{cyc}s" begin="1.2s" repeatCount="indefinite"/></rect></clipPath>')
        a(f'<text x="{X+22}" y="229" font-family="{MONO}" font-size="17" textLength="{n*cw:.1f}" lengthAdjust="spacingAndGlyphs" fill="{t["text"]}" clip-path="url(#ty{i})">{esc(rl)}</text>')
        xv=[f'{X+24+float(v):.1f}' for v in vals]
        vis=['1' if s0<=float(k)<s1 else '0' for k in kt]
        a(f'<g opacity="0"><animate attributeName="opacity" values="{";".join(vis)}" keyTimes="{";".join(str(k) for k in kt)}" calcMode="discrete" dur="{cyc}s" begin="1.2s" repeatCount="indefinite"/>'
          f'<rect y="213" width="9" height="20" fill="{g[1]}"><animate attributeName="x" values="{";".join(xv)}" keyTimes="{";".join(str(k) for k in kt)}" calcMode="discrete" dur="{cyc}s" begin="1.2s" repeatCount="indefinite"/>'
          f'<animate attributeName="opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect></g>')
    a(f'<text x="{X}" y="229" font-family="{MONO}" font-size="17" fill="{g[2]}">❯</text>')

    # info rows
    info=[('📍','location','Earth'),('🎓','education','<your school>'),('🎯','focus','<current focus>'),('🌐','portfolio','yourname.dev'),('✉️','email','you@example.com')]
    for i,(ic,k,v) in enumerate(info):
        y=282+i*30; b=1.6+i*0.25
        a(f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{b:.2f}s" dur=".35s" fill="freeze"/><animateTransform attributeName="transform" type="translate" from="-8 0" to="0 0" begin="{b:.2f}s" dur=".35s" fill="freeze"/>'
          f'<text x="{X}" y="{y}" font-family="{SANS}" font-size="15">{ic}</text>'
          f'<text x="{X+30}" y="{y}" font-family="{MONO}" font-size="15" fill="{t["muted"]}">{k}<tspan fill="{t["muted"]}" opacity=".5"> ·</tspan> <tspan fill="{t["text"]}">{esc(v)}</tspan></text></g>')
    # skills pills
    skills=['React','Next.js','Node.js','TypeScript','Tailwind','Python','Docker','Postgres','AWS','Git']
    px=X; py=448; b0=3.0
    for i,s in enumerate(skills):
        w=len(s)*8.6+26
        if px+w>1110: px=X; py+=40
        b=b0+i*0.12
        a(f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{b:.2f}s" dur=".3s" fill="freeze"/>'
          f'<rect x="{px}" y="{py}" width="{w:.0f}" height="28" rx="14" fill="{g[i%3]}" opacity=".35" filter="url(#soft)"><animate attributeName="opacity" values=".15;.45;.15" dur="{3+i%3}s" begin="{b:.2f}s" repeatCount="indefinite"/></rect>'
          f'<rect x="{px}" y="{py}" width="{w:.0f}" height="28" rx="14" fill="{t["pill"]}" stroke="{g[i%3]}" stroke-opacity=".55"/>'
          f'<text x="{px+w/2:.0f}" y="{py+19}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t["text"]}">{s}</text></g>')
        px+=w+10
    # socials
    socials=['github','linkedin','x','website']; sx=X; sy=538
    for i,s in enumerate(socials):
        w=len(s)*8+30; b=4.4+i*0.15
        a(f'<g opacity="0"><animate attributeName="opacity" to="1" begin="{b:.2f}s" dur=".3s" fill="freeze"/>'
          f'<circle cx="{sx+10}" cy="{sy-4}" r="4" fill="{g[i%3]}"><animate attributeName="opacity" values="1;.35;1" dur="2.4s" repeatCount="indefinite"/></circle>'
          f'<text x="{sx+20}" y="{sy}" font-family="{MONO}" font-size="13" fill="{t["muted"]}">{s}</text></g>')
        sx+=w+14
    # glass reflection sweep
    a(f'<rect x="480" y="40" width="160" height="530" fill="url(#refl)" transform="skewX(-18)"><animateTransform attributeName="transform" type="translate" values="-400 0;900 0" dur="7s" begin="2s" repeatCount="indefinite" additive="sum"/></rect>')
    a('</g>')
    a('</g>')
    a(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="24" fill="none" stroke="{t["border"]}"/>')
    a('</svg>')
    return '\n'.join(o)

for th in THEMES:
    s=build(th); p=f'assets/example-{th}.svg'
    open(p,'w').write(s); print(p,len(s.encode()))
