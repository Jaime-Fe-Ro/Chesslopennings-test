import os,sys,random
OUT=sys.argv[1]
def poly(pts):return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+'Z'
def save(set_,name,body,k):
  os.makedirs(f'{OUT}/{set_}',exist_ok=True)
  open(f'{OUT}/{set_}/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 45 45">{body}</svg>')

# ================= BAUHAUS: pure circle / triangle / square, primaries =================
R,Y,B='#d63a2a','#f1bd2c','#2756a6'
def bauhaus(c,k,m):
  # c = main colour, k = outline, m = second tone
  s=f'stroke="{k}" stroke-width="1.4" stroke-linejoin="miter"'
  base=f'<rect x="9.5" y="35" width="26" height="5" fill="{m}" {s}/><rect x="9.5" y="35" width="6" height="5" fill="{R}" {s}/>'
  d={}
  d['P']=base+f'<path d="{poly([(14,35),(31,35),(22.5,18)])}" fill="{c}" {s}/><circle cx="22.5" cy="13.5" r="6" fill="{Y}" {s}/><path d="M22.5,7.5 A6,6 0 0 1 22.5,19.5Z" fill="{R}" {s}/>'
  d['R']=base+f'<rect x="13" y="15" width="19" height="20" fill="{c}" {s}/><rect x="11" y="7" width="6" height="8" fill="{B}" {s}/><rect x="19.5" y="7" width="6" height="8" fill="{c}" {s}/><rect x="28" y="7" width="6" height="8" fill="{Y}" {s}/><rect x="13" y="22" width="9.5" height="13" fill="{m}" {s}/><circle cx="27" cy="22" r="2.6" fill="{R}" {s}/>'
  d['B']=base+f'<path d="M14,35 L31,35 L27,25 L18,25Z" fill="{c}" {s}/><path d="M17,25 A9,11 0 0 1 22.5,5 A9,11 0 0 1 28,25Z" fill="{c}" {s}/><path d="M22.5,5 A9,11 0 0 1 28,25 L22.5,25Z" fill="{B}" {s}/><path d="{poly([(19,22),(27.5,12),(28.4,14.5),(20.5,23.5)])}" fill="{m}" {s}/><circle cx="22.5" cy="30" r="2.5" fill="{Y}" {s}/>'
  d['N']=base+f'<path d="M14,35 L32,35 L32,15 A10,10 0 0 0 22,5 L11,15 L11,22 L19,22 Z" fill="{c}" {s}/><path d="M32,15 A10,10 0 0 0 22,5 L22,15Z" fill="{B}" {s}/><path d="{poly([(24,5.5),(30,1.5),(29.5,9)])}" fill="{Y}" {s}/><circle cx="19" cy="13" r="2.4" fill="{R}" {s}/><rect x="11" y="18" width="5" height="4" fill="{m}" {s}/><path d="{poly([(19,22),(25,22),(21,35),(14,35)])}" fill="{m}" {s}/>'
  d['Q']=base+f'<path d="{poly([(13,35),(32,35),(26,17),(19,17)])}" fill="{c}" {s}/><path d="M13,17 L32,17 L34,9 L28,13 L22.5,6 L17,13 L11,9Z" fill="{Y}" {s}/><circle cx="11" cy="8.5" r="2.2" fill="{B}" {s}/><circle cx="22.5" cy="5" r="2.4" fill="{R}" {s}/><circle cx="34" cy="8.5" r="2.2" fill="{B}" {s}/><path d="{poly([(22.5,17),(26,17),(32,35),(22.5,35)])}" fill="{m}" {s}/><circle cx="22.5" cy="26" r="3" fill="{R}" {s}/>'
  d['K']=base+f'<path d="{poly([(13,35),(32,35),(29,16),(16,16)])}" fill="{c}" {s}/><path d="M13.5,17 L31.5,17 A9,7 0 0 0 13.5,17Z" fill="{B}" {s}/><rect x="20.5" y="1.5" width="4" height="10" fill="{R}" {s}/><rect x="17" y="4" width="11" height="3.5" fill="{R}" {s}/><path d="{poly([(16,16),(22.5,16),(22.5,35),(13,35)])}" fill="{m}" {s}/><rect x="24" y="24" width="5" height="5" fill="{Y}" {s}/>'
  return d
for side,(c,k,m) in {'w':('#f3ecdc','#151515','#d9cfb8'),'b':('#262626','#0a0a0a','#3d3d3d')}.items():
  for n,b in bauhaus(c,k,m).items():save('bauhaus',side+n,b,k)

# ================= ART DECO: stepped, fluted, gold inlay =================
def deco(c,k,g,m):
  s=f'stroke="{k}" stroke-width="1.1" stroke-linejoin="miter"'
  gl=lambda pts,w=0.9:f'<path d="M{" L".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{g}" stroke-width="{w}"/>'
  base=f'<path d="{poly([(9,40),(36,40),(36,37.5),(33,37.5),(33,35),(12,35),(12,37.5),(9,37.5)])}" fill="{c}" {s}/>'+gl([(10.5,38.8),(34.5,38.8)],0.8)
  d={}
  d['P']=base+f'<path d="{poly([(15,35),(30,35),(26,24),(19,24)])}" fill="{c}" {s}/><rect x="17.5" y="21.5" width="10" height="2.5" fill="{m}" {s}/><circle cx="22.5" cy="15.5" r="6" fill="{c}" {s}/>'+gl([(22.5,26),(22.5,34)])+gl([(20,27),(18.8,34)])+gl([(25,27),(26.2,34)])+f'<path d="M16.5,15.5 A6,6 0 0 1 28.5,15.5" fill="none" stroke="{g}" stroke-width="1.4"/>'
  d['R']=base+f'<path d="{poly([(13,35),(32,35),(30,18),(15,18)])}" fill="{c}" {s}/><path d="{poly([(12,18),(33,18),(33,13),(29,13),(29,9),(25.5,9),(25.5,5),(19.5,5),(19.5,9),(16,9),(16,13),(12,13)])}" fill="{c}" {s}/>'+''.join(gl([(x,21),(x+(x-22.5)*0.12,33)]) for x in (17,20,22.5,25,28))+gl([(13.5,15.5),(31.5,15.5)])+gl([(17.5,11),(27.5,11)])+gl([(21,7),(24,7)])
  d['B']=base+f'<path d="{poly([(14.5,35),(30.5,35),(27,27),(18,27)])}" fill="{c}" {s}/><rect x="16.5" y="25" width="12" height="2.5" fill="{m}" {s}/><path d="M17,25 L22.5,4 L28,25Z" fill="{c}" {s}/>'+''.join(gl([(22.5,24),(22.5+dx,9+abs(dx)*1.6)]) for dx in (-3.5,-1.7,0,1.7,3.5))+gl([(16,31),(29,31)])+f'<circle cx="22.5" cy="3.5" r="1.6" fill="{g}" {s}/>'
  d['N']=base+f'<path d="{poly([(13,35),(32,35),(31,22),(29,11),(24,6),(20,6),(10,17),(10,22),(14,24),(19,20.5),(14,35)])}" fill="{c}" {s}/><path d="{poly([(22,7),(23.5,1.5),(26,7.5)])}" fill="{c}" {s}/>'+''.join(gl([(26+i*1.5,8+i*1),(29+i*1.2,35)],0.8) for i in range(4))+gl([(11,19.5),(18,12)])+f'<path d="{poly([(17.5,12.5),(21,10.5),(21.5,13)])}" fill="{g}" {s}/>'+gl([(15,33),(20,21.5)])
  d['Q']=base+f'<path d="{poly([(13,35),(32,35),(27,21),(18,21)])}" fill="{c}" {s}/><rect x="16" y="18.5" width="13" height="2.5" fill="{m}" {s}/><path d="M14,18.5 L31,18.5 L34,7 A13,13 0 0 0 11,7Z" fill="{c}" {s}/>'+''.join(gl([(22.5,18),(22.5+11.5*__import__('math').cos(a),18-11.5*__import__('math').sin(a)*1.0)]) for a in [0.45+i*0.37 for i in range(7)])+f'<circle cx="22.5" cy="18" r="3" fill="{g}" {s}/>'+gl([(16.5,26),(28.5,26)])+gl([(15.5,30),(29.5,30)])
  d['K']=base+f'<path d="{poly([(13,35),(32,35),(29,20),(16,20)])}" fill="{c}" {s}/><path d="{poly([(15,20),(30,20),(30,16),(27.5,16),(27.5,12),(25,12),(25,9),(20,9),(20,12),(17.5,12),(17.5,16),(15,16)])}" fill="{c}" {s}/><path d="{poly([(21.3,9),(23.7,9),(23.7,6),(26,6),(26,4),(23.7,4),(23.7,1),(21.3,1),(21.3,4),(19,4),(19,6),(21.3,6)])}" fill="{g}" {s}/>'+''.join(gl([(17+i*2.75,33),(22.5,23),(28-i*2.75,33)][0:1]+[(22.5,23-i*2.5+5)]) for i in range(0))+gl([(17,33),(22.5,23),(28,33)])+gl([(19.5,33),(22.5,27.5),(25.5,33)])+gl([(16.5,18),(28.5,18)])+gl([(19,14),(26,14)])
  return d
for side,(c,k,g,m) in {'w':('#f4eee0','#2a2218','#b8892f','#e2d6bd'),'b':('#1d1d22','#050506','#d4a640','#34343c')}.items():
  for n,b in deco(c,k,g,m).items():save('deco',side+n,b,k)

# ================= STAINED GLASS: silhouette clipped over a leaded triangle mosaic =================
SIL={
 'P':'M22.5,8 A5.5,5.5 0 0 0 18.8,17.6 C16.8,19 15.5,21 15.5,23.5 L18.8,23.5 C17.5,27.5 14.8,31 13,35 L32,35 C30.2,31 27.5,27.5 26.2,23.5 L29.5,23.5 C29.5,21 28.2,19 26.2,17.6 A5.5,5.5 0 0 0 22.5,8Z',
 'R':'M12,8 L16.5,8 L16.5,11 L20.2,11 L20.2,8 L24.8,8 L24.8,11 L28.5,11 L28.5,8 L33,8 L33,15 L30,17.5 L31,31 L33,35 L12,35 L14,31 L15,17.5 L12,15Z',
 'B':'M22.5,4 C29,9 30.5,16 27.5,22 L29,24 L26.5,26 C28,29 30,32 31,35 L14,35 C15,32 17,29 18.5,26 L16,24 L17.5,22 C14.5,16 16,9 22.5,4Z',
 'N':'M13,35 L33,35 C33,24 32,14 26,9 L25,4 L22,8.5 L20,5 L18.5,10 C14,13 10,18 9,22 L11,25.5 L15.5,24 L19.5,21 C15,26 13,30 13,35Z',
 'Q':'M10,9.5 L14.5,22 L13,35 L32,35 L30.5,22 L35,9.5 L28.5,17 L27.5,6.5 L22.5,16 L17.5,6.5 L16.5,17Z',
 'K':'M21,2 L24,2 L24,5 L27,5 L27,8 L24,8 L24,11 C29,10.5 33,13 32,17.5 L29,22 L31,35 L14,35 L16,22 L13,17.5 C12,13 16,10.5 21,11 L21,8 L18,8 L18,5 L21,5Z'}
random.seed(7)
# leaded mosaic: jittered grid of triangles
pts={}
for i in range(0,8):
  for j in range(0,8):
    x=i*6.4;y=j*6.4
    if 0<i<7 and 0<j<7:x+=random.uniform(-2,2);y+=random.uniform(-2,2)
    pts[i,j]=(round(x,1),round(y,1))
tris=[]
for i in range(7):
  for j in range(7):
    a,b,c_,d_=pts[i,j],pts[i+1,j],pts[i,j+1],pts[i+1,j+1]
    if (i+j)%2:tris+= [(a,b,d_),(a,d_,c_)]
    else:tris+=[(a,b,c_),(b,d_,c_)]
def glass(pal,lead,hi):
  d={}
  for n,sil in SIL.items():
    random.seed(hash(n)%1000)
    cells=''.join(f'<path d="{poly(t)}" fill="{random.choice(pal)}"/>' for t in tris)
    lines=''.join(f'<path d="{poly(t)}" fill="none"/>' for t in tris)
    base=f'<path d="M9.5,40 L35.5,40 L34,35 L11,35Z" fill="{pal[0]}" stroke="{lead}" stroke-width="1.6" stroke-linejoin="round"/>'
    body=(f'<defs><clipPath id="c"><path d="{sil}"/></clipPath></defs>'+base+
      f'<g clip-path="url(#c)">{cells}<g stroke="{lead}" stroke-width="1.1" stroke-linejoin="round">{lines}</g>'
      f'<path d="{sil}" fill="none" stroke="{hi}" stroke-opacity=".35" stroke-width="3" transform="translate(-.6,-.6)"/></g>'
      f'<path d="{sil}" fill="none" stroke="{lead}" stroke-width="1.8" stroke-linejoin="round"/>')
    G='#e3b448'
    halo=lambda cx,cy,r:f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{lead}" stroke-width="3.2"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{G}" stroke-width="1.8"/>'
    cross=lambda x,y,h:f'<path d="M{x-.9},{y} h1.8 v{h*.3} h{h*.28} v1.8 h-{h*.28} v{h*.7-1.8} h-1.8 v-{h*.7-1.8} h-{h*.28} v-1.8 h{h*.28}Z" fill="{G}" stroke="{lead}" stroke-width=".7"/>'
    star=lambda x,y,r:'<path d="M'+' L'.join(f"{x+(r if i%2==0 else r*.45)*__import__('math').sin(i*0.6283)},{y-(r if i%2==0 else r*.45)*__import__('math').cos(i*0.6283)}" for i in range(10))+f'Z" fill="{G}" stroke="{lead}" stroke-width=".5"/>'
    behind={'K':halo(22.5,9,8.5),'Q':halo(22.5,12,10.5),'P':halo(22.5,11.5,7.2),'B':halo(22.5,11,8.5)}.get(n,'')
    front={'K':cross(22.5,15,12),
           'Q':star(13,4,2)+star(22.5,2.3,2)+star(32,4,2)+star(22.5,26,2.6),
           'R':f'<circle cx="22.5" cy="20" r="4.2" fill="{pal[1]}" stroke="{lead}" stroke-width="1.2"/>'+''.join(f'<path d="M22.5,20 L{22.5+4.2*__import__("math").cos(i*0.785):.2f},{20+4.2*__import__("math").sin(i*0.785):.2f}" stroke="{lead}" stroke-width=".7"/>' for i in range(8))+f'<circle cx="22.5" cy="20" r="1.3" fill="{G}" stroke="{lead}" stroke-width=".6"/><path d="M19.5,35 L19.5,29.5 A3,3 0 0 1 25.5,29.5 L25.5,35Z" fill="{lead}"/>',
           'B':cross(22.5,10,11),
           'N':cross(25,22,10),
           'P':''}[n]
    body=body.replace(base,base+behind,1)+front
    d[n]=body
  return d
for side,(pal,lead,hi) in {'w':(['#f5ecd2','#ffe39a','#cfe6ee','#f3c97a','#fbf6e9','#d9edd0'],'#2a221a','#ffffff'),
                           'b':(['#7a1424','#1d3a7a','#1f5e3a','#4a1d5e','#a3301c','#143050'],'#0a0a0c','#ffd98a')}.items():
  for n,b in glass(pal,lead,hi).items():save('glass',side+n,b,lead)

# ================= MINIMAL: one flat mark per piece, no detail =================
def mini(c,k):
  s=f'fill="{c}" stroke="{k}" stroke-width="1.3" stroke-linejoin="round"'
  base=f'<rect x="12" y="36" width="21" height="3.2" rx="1.6" {s}/>'
  return {
   'P':base+f'<circle cx="22.5" cy="27" r="6.5" {s}/>',
   'R':base+f'<rect x="14" y="16" width="17" height="17" rx="1.5" {s}/>',
   'B':base+f'<path d="M22.5,8 C29,15 29,26 22.5,33 C16,26 16,15 22.5,8Z" {s}/><path d="M18.5,23 L25.5,16" stroke="{k if c!="#1c1c1e" else "#f2f2f0"}" stroke-width="1.6" stroke-linecap="round" fill="none"/>',
   'N':base+f'<path d="M15,33 L15,21 Q15,12 23,10 L31,10 L31,15 L23,17 L31,24 L31,33Z" {s}/>',
   'Q':base+f'<path d="M15,33 L18,15 L27,15 L30,33Z" {s}/><circle cx="22.5" cy="9" r="3.8" {s}/>',
   'K':base+f'<path d="M15,33 L18,15 L27,15 L30,33Z" {s}/><path d="M22.5,3.5 V12 M18.5,7.7 H26.5" stroke="{k}" stroke-width="4.2" stroke-linecap="round" fill="none"/><path d="M22.5,3.5 V12 M18.5,7.7 H26.5" stroke="{c}" stroke-width="1.8" stroke-linecap="round" fill="none"/>'}
for side,(c,k) in {'w':('#f7f6f2','#1c1c1e'),'b':('#1c1c1e','#0a0a0b')}.items():
  for n,b in mini(c,k).items():save('minimal',side+n,b,k)

# ================= ZOMBIE: rotten skin, brains, stitches, blood =================
import math
BL='#b3121b';BR='#e58aa0';BRd='#a94a64'
def zombie(c,sh,k,eye):
  st=f'stroke="{k}" stroke-width="1.5" stroke-linejoin="round"'
  def drip(x,y,l,w=1.6):return f'<path d="M{x-w/2},{y} L{x-w/2},{y+l} A{w/2},{w/2} 0 0 0 {x+w/2},{y+l} L{x+w/2},{y}Z" fill="{BL}"/><circle cx="{x}" cy="{y+l+.3}" r="{w*.75}" fill="{BL}"/>'
  def stitch(x1,y1,x2,y2,n=4):
    dx,dy=x2-x1,y2-y1;L=math.hypot(dx,dy);nx,ny=-dy/L*1.3,dx/L*1.3
    t=''.join(f'M{x1+dx*i/(n-1)+nx:.2f},{y1+dy*i/(n-1)+ny:.2f} L{x1+dx*i/(n-1)-nx:.2f},{y1+dy*i/(n-1)-ny:.2f} ' for i in range(n))
    return f'<path d="M{x1},{y1} L{x2},{y2} {t}" stroke="{k}" stroke-width=".8" fill="none" stroke-linecap="round"/>'
  def eyes(x,y,s=1):
    return (f'<circle cx="{x-2.3*s}" cy="{y}" r="{1.9*s}" fill="{eye}" stroke="{k}" stroke-width=".8"/><circle cx="{x-2.0*s}" cy="{y+.3}" r="{.6*s}" fill="{k}"/>'
            f'<path d="M{x+1.3*s},{y-1.2*s} L{x+3.7*s},{y+1.2*s} M{x+3.7*s},{y-1.2*s} L{x+1.3*s},{y+1.2*s}" stroke="{k}" stroke-width="{1*s}" stroke-linecap="round"/>')
  def mouth(x,y,w=6):
    return f'<path d="M{x-w/2},{y} Q{x},{y+2.2} {x+w/2},{y-.4}" fill="{k}" stroke="{k}" stroke-width=".8"/>'+''.join(f'<rect x="{x-w/2+1+i*1.5:.2f}" y="{y-.1+.15*i}" width=".9" height="1.1" fill="#efe9c8"/>' for i in range(int(w/1.5)-1))
  def brain(cx,cy,r):
    bumps=''.join(f'<circle cx="{cx+r*0.62*math.cos(a):.2f}" cy="{cy-r*0.25-r*0.45*math.sin(a):.2f}" r="{r*.42:.2f}" fill="{BR}" stroke="{BRd}" stroke-width=".8"/>' for a in [math.pi*i/4 for i in range(5)])
    return bumps+f'<path d="M{cx-r*.55},{cy-r*.5} q{r*.3},{-r*.35} {r*.55},0 q{r*.3},{r*.35} {r*.55},0" fill="none" stroke="{BRd}" stroke-width=".7"/>'
  base=f'<path d="M9.5,40 L35.5,40 L34,35 L11,35Z" fill="{sh}" {st}/>'+drip(14,39,0,1.4)
  # silhouettes with a bite taken out (white circle cut via even-odd is complex; draw bite as bg-less notch using a path)
  d={}
  def body(n,extra_sil=''):return f'<path d="{SIL[n]}" fill="{c}" {st}/>'
  d['P']=base+body('P')+f'<path d="M16,35 C17,30 19,26 19.5,24 L22,35Z" fill="{sh}"/>'+brain(22.5,12.2,4.3)+eyes(22.5,15.2,.75)+drip(19,19,3)+drip(26.5,21,5,1.3)+stitch(15.5,31,22,27,4)
  d['R']=base+body('R')+f'<path d="M24,17.5 L30,17.5 L31,31 L33,35 L25,35Z" fill="{sh}"/>'+drip(14.2,15,4)+drip(26.6,11,6,1.4)+drip(31,15,3,1.3)+eyes(22.5,21.5)+mouth(22.5,27,7)+stitch(15,32,20,30.5,3)
  d['B']=base+body('B')+f'<path d="M22.5,4 C29,9 30.5,16 27.5,22 L29,24 L26.5,26 C28,29 30,32 31,35 L23,35Z" fill="{sh}"/>'+f'<path d="M20,6.8 L23.5,12 L21.5,14.5 L25,19" stroke="{k}" stroke-width="1" fill="none"/>'+brain(21.5,9.5,2.6)+eyes(22.5,17,.8)+mouth(22.5,21.3,4.5)+drip(18.2,26,4)+drip(28.5,29,3,1.3)
  d['N']=base+body('N')+f'<path d="M26,9 C32,14 33,24 33,35 L25,35 C25,26 27,18 23,12Z" fill="{sh}"/>'+''.join(f'<path d="M{19+i*0.7},{25+i*2.6} q3,-1.5 6,0" stroke="{k}" stroke-width="1" fill="none"/>' for i in range(3))+f'<circle cx="18" cy="13.5" r="2.4" fill="{eye}" stroke="{k}" stroke-width=".8"/><circle cx="17.5" cy="13.8" r=".8" fill="{BL}"/>'+''.join(f'<path d="M{10.5+i*1.5},{22.6+i*.6} l.6,1.6 l.7,-1.6" fill="#efe9c8" stroke="{k}" stroke-width=".4"/>' for i in range(3))+brain(23.5,8.6,2.3)+drip(13,24,3,1.3)+drip(31.5,30,3,1.3)
  d['Q']=base+body('Q')+f'<path d="M22.5,16 L27.5,6.5 L28.5,17 L35,9.5 L30.5,22 L32,35 L23,35Z" fill="{sh}"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="1.9" fill="#efe9c8" stroke="{k}" stroke-width=".8"/>' for x,y in [(10,9.5),(17.5,6.5),(27.5,6.5),(35,9.5)])+brain(22.5,17.2,3.2)+eyes(22.5,23,.85)+mouth(22.5,28,5.5)+drip(15,24,4)+drip(30,25,3.5,1.3)
  d['K']=base+body('K')+f'<path d="M24,11 C29,10.5 33,13 32,17.5 L29,22 L31,35 L24,35Z" fill="{sh}"/>'+f'<path d="M21,2 L24,2 L24,5 L27,5 L27,8 L24,8 L24,11 L21,11 L21,8 L18,8 L18,5 L21,5Z" fill="#8c8471" {st} transform="rotate(14 22.5 11)"/>'+brain(22.5,15,3.6)+eyes(22.5,21.5,.9)+mouth(22.5,26.5,6)+drip(15,19,5)+drip(29.5,20,3,1.3)+stitch(17,31,28,31,6)
  return d
for side,(c,sh,k,eye) in {'w':('#c9d6a3','#a9b886','#1f2618','#f4f1d8'),'b':('#4b5a3a','#35422a','#0b0f08','#f2e14a')}.items():
  for n,b in zombie(c,sh,k,eye).items():save('zombie',side+n,b,k)

# ================= CHRISTMAS: snowman pawn, chimney rook, elf-hat bishop, reindeer knight, tree queen, Santa king =================
def xmas(side):
  W=side=='w'
  m='#f7f4ee' if W else '#2b2b30'      # main body: snow white / coal
  k='#3b1416' if W else '#000'
  red='#d42a2a' if W else '#9c1b1b'; grn='#2e8c43' if W else '#1d5a2c'; gold='#f3c24a'; skin='#f1c7a4'
  snow='#ffffff' if W else '#cdd8e0'; brown='#c99a6b' if W else '#4b2f1e'
  st=f'stroke="{k}" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round"'
  base=f'<path d="M9.5,40 L35.5,40 L34,35.5 L11,35.5Z" fill="{m}" {st}/><path d="M11,37.7 H34" stroke="{red}" stroke-width="1.4"/>'
  d={}
  d['P']=base+f'<circle cx="22.5" cy="28.5" r="7.2" fill="{m}" {st}/><circle cx="22.5" cy="16.5" r="5.3" fill="{m}" {st}/><rect x="18" y="20.6" width="9" height="2.6" rx="1.2" fill="{red}" {st}/><path d="M25,22.5 l1.2,5 l2,-.4 l-1.2,-4.6z" fill="{red}" {st}/><rect x="17.5" y="10.2" width="10" height="1.8" fill="{"#1b1b1b" if W else red}" {st}/><rect x="19" y="4.5" width="7" height="6" fill="{"#1b1b1b" if W else red}" {st}/><circle cx="20.7" cy="15.6" r=".8" fill="{"#111" if W else snow}"/><circle cx="24.3" cy="15.6" r=".8" fill="{"#111" if W else snow}"/><path d="M22.5,17 L27.5,18 L22.5,18.6Z" fill="#ee8a2a" stroke="{k}" stroke-width=".6"/>'+''.join(f'<circle cx="22.5" cy="{y}" r=".9" fill="{k if W else snow}"/>' for y in (26,29.5,33))
  bricks=''.join(f'<path d="M14,{y} H31" stroke="{k}" stroke-width=".6"/>' for y in (19,23,27,31))+''.join(f'<path d="M{x},{y} v4" stroke="{k}" stroke-width=".6"/>' for i,y in enumerate((15,19,23,27,31)) for x in ((18,24,29) if i%2 else (16,21,27)))
  d['R']=base+f'<rect x="14" y="15" width="17" height="20.5" fill="{red if W else "#5a2620"}" {st}/>'+bricks+f'<rect x="12" y="11" width="21" height="5" fill="{red if W else "#5a2620"}" {st}/><path d="M11,12 C12,8 15,9 16,10 C17,7.5 21,7.5 22,9.5 C23.5,7 28,7.5 29,10 C30.5,8.5 34,9.5 34,12.5 C33,14 31,13 30,14.5 C29,13 27,13.5 26,15 C24.5,13.5 21,13.5 20,15.5 C18.5,13.5 15,14 14,15 C13,13.5 11,14 11,12Z" fill="{snow}" {st}/>'
  d['B']=base+f'<path d="M15,30 C16,20 20,10 30,3 C27,12 28,22 30,30Z" fill="{m}" {st}/><path d="M30,3 C27,12 28,22 30,30 L25,30 C24,21 25,12 30,3Z" fill="{grn}" stroke="none"/><path d="M15,30 C16,20 20,10 30,3 C27,12 28,22 30,30Z" fill="none" {st}/>'+''.join(f'<path d="M{17+i*1.5},{26-i*4.5} l{6-i*.9},{-1.5}" stroke="{red}" stroke-width="2"/>' for i in range(4))+f'<rect x="13" y="29" width="19" height="6.5" rx="3" fill="{snow}" {st}/><circle cx="30.5" cy="3.5" r="2.6" fill="{gold}" {st}/>'
  d['N']=base+f'<path d="M14,35.5 L32,35.5 C32,27 31,20 27,15 C25,12.5 21,12 18,13 L11,19 C10,21 11,23.5 13,23.5 L19,22 C16,26 14,30 14,35.5Z" fill="{brown}" {st}/>'+f'<path d="M22,13 C20,8 18,6 15,4.5 M18.5,8.2 L15,8.5 M25,13.5 C27,8 30,6 33,5 M28.8,8.1 L32,9.5 M27,9.5 L27.5,6" fill="none" stroke="{"#8a5a32" if W else "#c49a6c"}" stroke-width="2.2" stroke-linecap="round"/><circle cx="11.5" cy="20.8" r="2.4" fill="#e0242b" {st}/><circle cx="19.5" cy="16.5" r="1.3" fill="{k}"/><path d="M14,33 C16,28 20,24 25,22" fill="none" stroke="{red}" stroke-width="2.4"/><circle cx="21" cy="25" r="1.6" fill="{gold}" {st}/>'
  d['Q']=base+f'<rect x="20" y="31" width="5" height="4.5" fill="{"#7a4a2a"}" {st}/><path d="M22.5,6 L30,15 L27,15 L33,23 L29.5,23 L35,31.5 L10,31.5 L15.5,23 L12,23 L18,15 L15,15Z" fill="{m if W else grn}" {st}/>'+(f'<path d="M15,15 L18,15 M27,15 L30,15 M12,23 L15.5,23 M29.5,23 L33,23" stroke="{grn}" stroke-width="1"/>' if W else '')+''.join(f'<circle cx="{x}" cy="{y}" r="1.5" fill="{c}" {st}/>' for x,y,c in [(19,19,red),(26,20,gold),(17,28,gold),(23,26,red),(29,28.5,red),(22.5,13,red)])+f'<path d="M14,25 Q22.5,29 32,24" fill="none" stroke="{gold}" stroke-width="1"/>'+'<path d="M'+' L'.join(f"{22.5+(3.6 if i%2==0 else 1.5)*math.sin(i*0.6283):.2f},{4.2-(3.6 if i%2==0 else 1.5)*math.cos(i*0.6283):.2f}" for i in range(10))+f'Z" fill="{gold}" {st}/>'
  d['K']=base+f'<path d="M13,35.5 L32,35.5 L29.5,22 L15.5,22Z" fill="{red}" {st}/><path d="M22.5,22 V35.5" stroke="{snow}" stroke-width="3"/><rect x="14" y="28" width="17" height="2.6" fill="#1b1b1b" {st}/><rect x="20.5" y="27.5" width="4" height="3.6" fill="{gold}" {st}/>'+f'<circle cx="22.5" cy="15" r="5.2" fill="{skin}" {st}/><path d="M16.5,15.5 C16,21 19,24.5 22.5,24.5 C26,24.5 29,21 28.5,15.5 C27,18 25,17.5 22.5,18 C20,17.5 18,18 16.5,15.5Z" fill="{snow}" {st}/><path d="M16,11 C16,4 24,2 30,5 L33,10 L29,8.5 C28,9 28,10 28.5,11Z" fill="{red}" {st}/><rect x="15" y="10" width="14.5" height="3.2" rx="1.6" fill="{snow}" {st}/><circle cx="33" cy="10.5" r="2.2" fill="{snow}" {st}/><circle cx="20.6" cy="15" r=".7" fill="#111"/><circle cx="24.4" cy="15" r=".7" fill="#111"/>'
  return d
for side in 'wb':
  for n,b in xmas(side).items():save('xmas',side+n,b,'')

# ================= WORDS: the piece is its name =================
NM={'K':'KING','Q':'QUEEN','R':'ROOK','B':'BISHOP','N':'KNIGHT','P':'PAWN'}
for side in 'wb':
  W=side=='w';fill='#ffffff' if W else '#1a1a1a';out='#1a1a1a' if W else '#e8e6e0'
  for n,t in NM.items():
    tl={4:30,5:36,6:40}[len(t)]
    save('words',side+n,f'<text x="22.5" y="27" text-anchor="middle" font-family="Arial Black,Arial,Helvetica,sans-serif" font-weight="900" font-size="11" textLength="{tl}" lengthAdjust="spacingAndGlyphs" fill="{fill}" stroke="{out}" stroke-width="2.2" paint-order="stroke" stroke-linejoin="round">{t}</text>','')

# ================= MEAT: lumpy raw flesh, fat marbling, slime, eyes, teeth =================
def meat(side):
  W=side=='w'
  c0,c1,c2=('#f2b6a6','#d9675e','#8e2a2f') if W else ('#7a2f3c','#4a1626','#1e0a10')
  k='#2a0709' if W else '#000'
  fat='#fff1cf' if W else '#b9a86a'; slime='#d8f08a' if W else '#7fae3a'; vein='#6b5bd0' if W else '#3c6b9a'
  sclera='#f4eed8' if W else '#d9d2a6'; iris='#c0392b' if W else '#e2c21b'
  random.seed(11 if W else 23)
  defs=f'<defs><radialGradient id="m" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="{c0}"/><stop offset=".55" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient></defs>'
  def blob(shapes):  # merged organic outline: stroke pass then fill pass
    return ''.join(s.replace('FILL','none').replace('STK',f'stroke="{k}" stroke-width="2.6"') for s in shapes)+''.join(s.replace('FILL','url(#m)').replace('STK','') for s in shapes)
  def eye(x,y,r,look=0):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{sclera}" stroke="{k}" stroke-width=".8"/>'
            +''.join(f'<path d="M{x+r*math.cos(a):.2f},{y+r*math.sin(a):.2f} L{x+r*.45*math.cos(a+.3):.2f},{y+r*.45*math.sin(a+.3):.2f}" stroke="#c0182a" stroke-width=".35"/>' for a in [i*1.1 for i in range(6)])
            +f'<circle cx="{x+look*r*.35:.2f}" cy="{y+r*.1:.2f}" r="{r*.45:.2f}" fill="{iris}"/><circle cx="{x+look*r*.35:.2f}" cy="{y+r*.1:.2f}" r="{r*.2:.2f}" fill="#000"/><circle cx="{x-r*.3:.2f}" cy="{y-r*.35:.2f}" r="{r*.15:.2f}" fill="#fff"/>')
  def mouth(x,y,w,h=2.6):
    t=''.join(f'<path d="M{x-w/2+1+i*1.6:.2f},{y-h/2+.2} l.8,{1.6+random.random():.2f} l.8,{-1.6-random.random():.2f}Z" fill="#f2e8c4" stroke="{k}" stroke-width=".3"/>' for i in range(int((w-2)/1.6)))
    b=''.join(f'<path d="M{x-w/2+1.8+i*1.6:.2f},{y+h/2-.2} l.8,{-1.5-random.random():.2f} l.8,{1.5+random.random():.2f}Z" fill="#e8dcae" stroke="{k}" stroke-width=".3"/>' for i in range(int((w-3)/1.6)))
    return f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="{h/2+.4}" fill="#2a0306" stroke="{k}" stroke-width=".9"/>'+t+b
  def marble(pts):return f'<path d="{pts}" fill="none" stroke="{fat}" stroke-width="1.1" stroke-linecap="round" opacity=".85"/>'
  def veins(x,y):return f'<path d="M{x},{y} q2,-2 1,-4 q-1,-2 1.5,-3.5 M{x+1},{y-4} q2,0 3,1.5" fill="none" stroke="{vein}" stroke-width=".7" stroke-linecap="round" opacity=".9"/>'
  def drip(x,y,l):return f'<path d="M{x-1.1},{y} C{x-1.1},{y+l*.6} {x-1.6},{y+l} {x},{y+l} C{x+1.6},{y+l} {x+1.1},{y+l*.6} {x+1.1},{y}Z" fill="{slime}" stroke="{k}" stroke-width=".5" opacity=".9"/>'
  def shine(x,y,r):return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.55}" fill="#fff" opacity=".45" transform="rotate(-30 {x} {y})"/>'
  def pus(x,y,r):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#f3e27a" if W else "#b7c04a"}" stroke="{k}" stroke-width=".5"/>'+shine(x-r*.3,y-r*.3,r*.35)
  C=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}" fill="FILL" STK/>'
  S=lambda d:f'<path d="{d}" fill="FILL" STK/>'
  base=[S('M9.5,40 C9,37 11,35.5 13,35.5 L32,35.5 C34.5,35.5 36,37 35.5,40Z'),C(12,37.5,2.6),C(33.5,38,2.2)]
  d={}
  d['P']=defs+blob(base+[S(SIL['P']),C(17.5,13,3),C(27.5,27,3.5),C(16,31,2.5)])+eye(22,13.5,3.2,.6)+eye(17.4,12.4,1.4,-1)+mouth(22.5,28.5,6)+marble('M15,33 q3,-4 6,-3 q3,1 5,-2')+veins(27,24)+pus(28,29,1.1)+drip(18,20,4)+shine(20,10,1.4)
  d['R']=defs+blob(base+[S(SIL['R']),C(14,13,3),C(31,22,3.2),C(14.5,28,2.4),C(28,9,2.2)])+mouth(22.5,25,11,4.5)+eye(18,17,2.2,.5)+eye(27,16.5,2.8,-.4)+eye(31.3,22,1.4,0)+marble('M15,31 q4,2 8,0 q4,-2 7,1')+marble('M14,11 q3,1 5,-1')+pus(16,21,1)+drip(26,28,5)+drip(15,15,3)+shine(19,12,1.6)+veins(30,32)
  d['B']=defs+blob(base+[S(SIL['B']),C(18,13,3),C(28,18,2.6),C(16,30,2.6),C(22.5,4.5,2)])+f'<path d="M24,6 C21,10 25,14 21.5,18 C24,20 22,23 23.5,24" fill="none" stroke="{k}" stroke-width="2.2"/><path d="M24,6 C21,10 25,14 21.5,18 C24,20 22,23 23.5,24" fill="none" stroke="#5a0710" stroke-width="1"/>'+eye(18.5,13,2.6,.6)+eye(27.6,17.5,1.6,-.5)+mouth(22.5,30,7.5)+marble('M17,22 q3,2 6,0 q3,-1 5,1')+pus(26,11,1.1)+drip(17,25,4)+shine(20,9,1.3)+veins(27,26)
  d['N']=defs+blob(base+[S(SIL['N']),C(28,12,3.2),C(31,26,3),C(12,21,2.6),C(16,30,2.6)])+eye(18,13.5,2.6,-.6)+eye(24,11,1.6,-.4)+eye(28.5,12,1.2,0)+mouth(13.6,22.2,6.5,2.8)+''.join(f'<path d="M{20+i*.8},{24+i*2.7} q4,-1.6 8,.3" stroke="{fat}" stroke-width="1.3" fill="none"/>' for i in range(3))+pus(29,31,1.2)+drip(12,24.5,4)+drip(24,33,3)+shine(15,15.5,1.2)+veins(30,22)
  fingers=''.join(f'<path d="M{x0},{y0} Q{x1},{y1} {x2},{y2}" fill="none" stroke="{k}" stroke-width="4.2" stroke-linecap="round"/>' for x0,y0,x1,y1,x2,y2 in [(15,20,11,15,10.5,8.5),(19,18,17,11,17.5,5.5),(22.5,17,23,10,22.5,4),(26,18,28,11,27.5,5.5),(30,20,34,15,34.5,8.5)])
  fingers2=''.join(f'<path d="M{x0},{y0} Q{x1},{y1} {x2},{y2}" fill="none" stroke="{c1}" stroke-width="2.4" stroke-linecap="round"/><ellipse cx="{x2}" cy="{y2-.4}" rx="1.1" ry="1.4" fill="#e9d9a8" stroke="{k}" stroke-width=".4"/>' for x0,y0,x1,y1,x2,y2 in [(15,20,11,15,10.5,8.5),(19,18,17,11,17.5,5.5),(22.5,17,23,10,22.5,4),(26,18,28,11,27.5,5.5),(30,20,34,15,34.5,8.5)])
  d['Q']=defs+fingers+blob(base+[S('M14,35.5 C13,30 15,24 15,19 C18,16 27,16 30,19 C30,24 32,30 31,35.5Z'),C(14.5,27,2.6),C(30.5,30,2.8)])+fingers2+eye(22.5,23,3.6,0)+eye(17.5,29,1.5,.5)+eye(28,25,1.3,-.5)+mouth(23,31.3,7)+marble('M16,20 q3,2 6,0 q3,-2 6,0')+pus(18,22,1.1)+drip(26,33,4)+shine(20,20,1.3)+veins(27,21)
  bone=f'<path d="M21,1.5 h3 v3.2 h3.2 v3 h-3.2 v4 h-3 v-4 h-3.2 v-3 h3.2Z" fill="#efe4c2" stroke="{k}" stroke-width="1.1"/><circle cx="21" cy="1.8" r="1" fill="#efe4c2" stroke="{k}" stroke-width=".6"/><circle cx="24" cy="1.8" r="1" fill="#efe4c2" stroke="{k}" stroke-width=".6"/>'
  d['K']=defs+bone+blob(base+[S('M13,35.5 C12,29 15,24 16,21 C11,19 11,12.5 17,11.5 C20,11 25,11 28,11.5 C34,12.5 34,19 29,21 C30,24 33,29 32,35.5Z'),C(12.5,16,3),C(33,16,2.6),C(30,30,3),C(15,31,2.4)])+eye(19,16.5,2.6,.5)+eye(26.5,16,3.2,-.3)+eye(13,16,1.3,.6)+eye(22.5,24.5,1.6,0)+mouth(22.5,30,9,3.6)+marble('M15,21.5 q4,2 7.5,0 q3.5,-2 7.5,.5')+pus(30.5,22,1.2)+pus(16,26,.8)+drip(18,33,4)+drip(28,20,3)+shine(18,13.5,1.4)+veins(31,27)
  return d
for side in 'wb':
  for n,b in meat(side).items():save('meat',side+n,b,'')
