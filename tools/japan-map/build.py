"""일본 경현치 지도를 trips.json 하나에서 다시 그린다.

여행이 늘면 trips.json의 trips에 여행 한 줄, places에 들른 시정촌을 더하고
python tools/japan-map/build.py 를 돌리면 assets/about/japan-keikenchi.png가 새로 써진다.
"""
from pathlib import Path
from collections import Counter
import json, math, html
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
# The canvas follows the main-island map extent. Titles, keys and insets use
# open water inside it rather than adding header/footer bands to the figure.
MAP_BOUNDS = (128.6, 30.25, 145.85, 45.6)
PAD, SCALE_X, SCALE_Y, SS = 32, 86, 110, 2
W = math.ceil((MAP_BOUNDS[2]-MAP_BOUNDS[0])*SCALE_X + PAD*2)
H = math.ceil((MAP_BOUNDS[3]-MAP_BOUNDS[1])*SCALE_Y + PAD*2)
PAPER = '#f7f6f2'
INK = '#252a25'
MUTED = '#747d73'
LAND = '#d9ddd4'
LINE = '#adb5aa'
DOT = '#e94c37'
NIGHT_DOT = '#984940'
HOME_DOT = '#73548a'
# Preserve the original category hues, with quieter saturation.
COLORS = {0:'#efefeb', 1:'#a6bfd1', 2:'#9fbea8', 3:'#e4d397', 4:'#cf928b', 5:'#b196c2'}
STAGES = {0:'미방문',1:'통과',2:'접지',3:'방문',4:'숙박',5:'거주'}
PREFS = ['北海道','青森県','岩手県','宮城県','秋田県','山形県','福島県','茨城県','栃木県','群馬県','埼玉県','千葉県','東京都','神奈川県','新潟県','富山県','石川県','福井県','山梨県','長野県','岐阜県','静岡県','愛知県','三重県','滋賀県','京都府','大阪府','兵庫県','奈良県','和歌山県','鳥取県','島根県','岡山県','広島県','山口県','徳島県','香川県','愛媛県','高知県','福岡県','佐賀県','長崎県','熊本県','大分県','宮崎県','鹿児島県','沖縄県']
PREF_KO = ['홋카이도','아오모리','이와테','미야기','아키타','야마가타','후쿠시마','이바라키','도치기','군마','사이타마','치바','도쿄','가나가와','니가타','도야마','이시카와','후쿠이','야마나시','나가노','기후','시즈오카','아이치','미에','시가','교토','오사카','효고','나라','와카야마','돗토리','시마네','오카야마','히로시마','야마구치','도쿠시마','카가와','에히메','고치','후쿠오카','사가','나가사키','구마모토','오이타','미야자키','가고시마','오키나와']
OUTPUT = ROOT.parent.parent / 'assets' / 'about' / 'japan-keikenchi'

# 여행 기록: trips는 왼쪽 일정표와 도도부현 단계, places는 지도 위 점.
record = json.loads((ROOT/'trips.json').read_text('utf-8'))
PID = {name: i+1 for i, name in enumerate(PREF_KO)}
STAY_LEVEL = {'visit':3, 'overnight':4, 'residence':5}
municipalities = json.loads((DATA/'localgovjp.json').read_text('utf-8-sig'))

levels = [0]*47
for trip in record['trips']:
    for name, level in trip['prefs']:
        levels[PID[name]-1] = max(levels[PID[name]-1], level)

points = []
for place in record['places']:
    pid = PID[place['pref']]
    if 'lon' in place:
        lon, lat = place['lon'], place['lat']
    else:
        matches = [m for m in municipalities if int(m['pid']) == pid and m['city'] == place['city']]
        assert len(matches) == 1, f"localgovjp에서 못 찾음: {place['pref']} {place['city']}"
        lon, lat = float(matches[0]['lng']), float(matches[0]['lat'])
    points.append({'prefecture':pid, 'name':place['city'], 'lon':lon, 'lat':lat, 'stay':place['stay']})
    levels[pid-1] = max(levels[pid-1], STAY_LEVEL[place['stay']])

SCORE = sum(levels)
STAY_COUNTS = Counter(p['stay'] for p in points)
TOKYO_LEVELS = {p['name']: STAY_LEVEL[p['stay']] for p in points if p['prefecture'] == 13}

# The same ten route categories as the source chart. Lines are intentionally
# schematic connections between station coordinates, rather than track surveys.
ROUTES = [
 ('도카이도','#2b7cbb',[(139.767,35.681),(139.617,35.508),(139.155,35.257),(139.078,35.103),(138.912,35.127),(138.663,35.142),(138.389,34.972),(138.014,34.770),(137.735,34.704),(137.382,34.763),(136.882,35.170),(136.686,35.315),(136.290,35.314),(135.759,34.985),(135.500,34.733)]),
 ('산요','#4766aa',[(135.500,34.733),(135.196,34.706),(134.961,34.665),(134.691,34.828),(134.474,34.819),(133.919,34.666),(133.361,34.489),(133.190,34.430),(133.083,34.400),(132.761,34.390),(132.476,34.398),(132.150,34.165),(131.802,34.051),(131.396,34.093),(131.159,34.054),(130.948,34.006),(130.882,33.886),(130.420,33.590)]),
 ('규슈','#198e81',[(130.420,33.590),(130.491,33.371),(130.501,33.319),(130.493,33.178),(130.688,32.790),(130.675,32.517),(130.429,32.209),(130.358,32.090),(130.307,31.813),(130.542,31.583)]),
 ('니시큐슈','#8c5ba4',[(130.022,33.197),(129.986,33.101),(129.952,32.930),(130.041,32.851),(129.870,32.752)]),
 ('도호쿠','#338b5b',[(139.767,35.681),(139.624,35.906),(139.806,36.314),(139.899,36.559),(140.020,36.931),(140.188,37.123),(140.387,37.398),(140.461,37.755),(140.633,38.003),(140.882,38.260),(140.967,38.570),(141.137,38.926),(141.121,39.282),(141.136,39.701),(141.431,40.509),(140.694,40.828)]),
 ('홋카이도','#76a367',[(140.694,40.828),(140.514,41.181),(140.433,41.679),(140.647,41.904)]),
 ('조에쓰','#d15478',[(139.624,35.906),(139.013,36.322),(138.977,36.694),(138.809,36.936),(138.922,37.168),(138.854,37.448),(139.061,37.913)]),
 ('호쿠리쿠','#3597a9',[(139.013,36.322),(138.636,36.342),(138.463,36.277),(138.250,36.396),(138.189,36.644),(138.359,36.845),(138.273,37.082),(137.861,37.044),(137.481,36.875),(137.213,36.701),(137.010,36.707),(136.648,36.578),(136.452,36.402),(136.221,36.062),(136.075,35.645)]),
 ('야마가타','#d48c36',[(140.461,37.755),(140.128,37.909),(140.149,38.048),(140.282,38.153),(140.327,38.248),(140.370,38.359),(140.385,38.478),(140.375,38.596),(140.303,38.763)]),
 ('아키타','#a96194',[(141.136,39.701),(140.974,39.690),(140.722,39.700),(140.568,39.590),(140.478,39.466),(140.129,39.716)]),
]

pref_geo = json.loads((DATA/'japan.geojson').read_text('utf-8'))['features']
tokyo_geo = json.loads((DATA/'tokyo.geojson').read_text('utf-8'))['features']
assert {int(f['properties']['id']) for f in pref_geo} == set(range(1,48))

def rdp(points, tolerance=0.004):
    if len(points) < 6: return points
    pts = points[:-1] if points[0] == points[-1] else points
    # Split a closed ring at its farthest point before simplifying.
    if len(pts) < 4: return points
    split = max(range(1,len(pts)), key=lambda i:(pts[i][0]-pts[0][0])**2+(pts[i][1]-pts[0][1])**2)
    def simplify(seq):
        keep={0,len(seq)-1}; stack=[(0,len(seq)-1)]
        while stack:
            a,b=stack.pop()
            if b<=a+1: continue
            x,y=seq[a]; dx,dy=seq[b][0]-x,seq[b][1]-y; d=dx*dx+dy*dy
            best=(-1,-1)
            for i in range(a+1,b):
                t=max(0,min(1,((seq[i][0]-x)*dx+(seq[i][1]-y)*dy)/d)) if d else 0
                dist=(seq[i][0]-x-t*dx)**2+(seq[i][1]-y-t*dy)**2
                if dist>best[0]: best=(dist,i)
            if best[0]>tolerance*tolerance:
                keep.add(best[1]); stack.extend([(a,best[1]),(best[1],b)])
        return [seq[i] for i in sorted(keep)]
    return simplify(pts[:split+1])[:-1]+simplify(pts[split:]+[pts[0]])

def polygons(feature):
    g=feature['geometry']
    return g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]

class Figure:
    def __init__(self, title, description):
        self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc"><title id="title">{html.escape(title)}</title><desc id="desc">{html.escape(description)}</desc><rect width="100%" height="100%" fill="{PAPER}"/>']
        self.image=Image.new('RGB',(W*SS,H*SS),PAPER)
        self.draw=ImageDraw.Draw(self.image)
        self.fonts={}
    def rect(self,xy,fill,stroke=None,width=1):
        x,y,x2,y2=xy
        self.parts.append(f'<rect x="{x}" y="{y}" width="{x2-x}" height="{y2-y}" fill="{fill}" stroke="{stroke or "none"}" stroke-width="{width}"/>')
        self.draw.rectangle(tuple(v*SS for v in xy),fill=fill,outline=stroke,width=max(1,round(width*SS)))
    def line(self,xy,stroke,width=1):
        if len(xy)<2:return
        self.parts.append(f'<polyline points="{" ".join(f"{x:.2f},{y:.2f}" for x,y in xy)}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>')
        self.draw.line([(round(x*SS),round(y*SS)) for x,y in xy],fill=stroke,width=max(1,round(width*SS)),joint='curve')
    def circle(self,x,y,r,fill,stroke=None,width=1,tag=None):
        self.parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}" stroke="{stroke or "none"}" stroke-width="{width}"'+(f' data-visit="{html.escape(tag)}"' if tag else '')+'/>')
        self.draw.ellipse(((x-r)*SS,(y-r)*SS,(x+r)*SS,(y+r)*SS),fill=fill,outline=stroke,width=max(1,round(width*SS)))
    def marker(self,x,y,r,stay,tag=None):
        if tag:
            self.parts.append(f'<g data-visit="{html.escape(tag)}" data-stay="{stay}">')
        if stay == 'visit':
            self.circle(x,y,r,DOT,PAPER,1.6)
        elif stay == 'overnight':
            self.polygon([[(x-r,y-r),(x+r,y-r),(x+r,y+r),(x-r,y+r)]],NIGHT_DOT,PAPER,1.8)
        else:
            r *= 1.55
            self.polygon([[(x,y-r),(x+r,y),(x,y+r),(x-r,y)]],HOME_DOT,PAPER,1.9)
        if tag:
            self.parts.append('</g>')
    def font(self,size,bold=False,family='Malgun Gothic'):
        key=(size,bold,family)
        if key not in self.fonts:
            if family=='Malgun Gothic':
                filename='malgunbd.ttf' if bold else 'malgun.ttf'
                font=ImageFont.truetype('C:/Windows/Fonts/'+filename,round(size*SS))
            else:
                filename={'Noto Sans KR':'NotoSansKR-VF.ttf','Noto Serif KR':'NotoSerifKR-VF.ttf'}[family]
                font=ImageFont.truetype('C:/Windows/Fonts/'+filename,round(size*SS))
                font.set_variation_by_axes([700 if bold else 400])
            self.fonts[key]=font
        return self.fonts[key]
    def text(self,x,y,text,size=24,fill=INK,bold=False,family='Malgun Gothic'):
        fallback='serif' if family=='Noto Serif KR' else 'sans-serif'
        self.parts.append(f'<text x="{x}" y="{y}" font-family="{family}, {fallback}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{fill}">{html.escape(text)}</text>')
        self.draw.text((x*SS,y*SS),text,font=self.font(size,bold,family),fill=fill,anchor='ls')
    def polygon(self,rings,fill,stroke,width=.8,tag=None):
        if not rings or len(rings[0])<3:return
        d=' '.join('M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in ring)+' Z' for ring in rings if len(ring)>2)
        self.parts.append(f'<path d="{d}" fill="{fill}" fill-rule="evenodd" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"'+(f' data-prefecture="{tag}"' if tag else '')+'/>')
        for i,ring in enumerate(rings):
            xy=[(round(x*SS),round(y*SS)) for x,y in ring]
            self.draw.polygon(xy,fill=fill if i==0 else PAPER)
            self.draw.line(xy+[xy[0]],fill=stroke,width=max(1,round(width*SS)),joint='curve')
    def save(self):
        self.image.resize((W,H),Image.Resampling.LANCZOS).save(OUTPUT.with_suffix('.png'),optimize=True)

def clip(poly,rect):
    x0,y0,x1,y1=rect
    for axis,bound,positive in [(0,x0,True),(0,x1,False),(1,y0,True),(1,y1,False)]:
        if not poly:break
        output=[]; previous=poly[-1]
        def inside(p):return p[axis]>=bound if positive else p[axis]<=bound
        for current in poly:
            a,b=inside(previous),inside(current)
            if a!=b:
                t=(bound-previous[axis])/(current[axis]-previous[axis])
                output.append((previous[0]+t*(current[0]-previous[0]),previous[1]+t*(current[1]-previous[1])))
            if b:output.append(current)
            previous=current
        poly=output
    return poly

MAIN_RECT=(PAD,PAD,W-PAD,H-PAD)
def project(lon,lat):
    return (PAD+(lon-MAP_BOUNDS[0])*SCALE_X,
            PAD+(MAP_BOUNDS[3]-lat)*SCALE_Y)
def draw_geography(fig,transform,rect,coloured=False,tokyo=False,level_overrides=None,tokyo_islands=True,show_dokdo=True):
    for f in (tokyo_geo if tokyo else pref_geo):
        pid=int(f['properties'].get('id',13))
        if not tokyo and pid==47:continue
        level=(TOKYO_LEVELS.get(f['properties']['ward_ja'],0) if tokyo
               else (level_overrides or {}).get(pid,levels[pid-1]))
        fill=COLORS[level] if coloured else LAND
        for p in polygons(f):
            if not show_dokdo and pid==32 and all(
                131.85<lon<131.89 and 37.23<lat<37.26 for lon,lat,*_ in p[0]
            ):
                continue
            # The Izu and Ogasawara groups are south of Tokyo Bay.
            if not tokyo_islands and not tokyo and pid==13 and max(v[1] for v in p[0])<35:
                continue
            # Keep whole islands; do not leave a cut-off offshore polygon at
            # the eastern frame edge of the Hokkaido overview.
            if not tokyo and pid == 1 and min(v[0] for v in p[0]) > 145.85:
                continue
            rings=[]
            for ring in p:
                coords=clip([transform(*a[:2]) for a in rdp(ring,.001 if tokyo else .004)],rect)
                if len(coords)>=3:rings.append(coords)
            border='#8f9b8c' if tokyo else ('#9ba698' if coloured else LINE)
            width=1.15 if tokyo and f['properties'].get('area_ja')=='都区部' else .85
            if rings:fig.polygon(rings,fill,border,width,tag=pid if not tokyo else None)

def draw_points(fig,transform,rect,selection=None,radius=5.8):
    selected = selection if selection is not None else points
    # Put lodging and residence over ordinary visits in the crowded Tokyo area.
    for p in sorted(selected, key=lambda p: {'visit':0,'overnight':1,'residence':2}[p['stay']]):
        x,y=transform(p['lon'],p['lat'])
        if rect[0]<=x<=rect[2] and rect[1]<=y<=rect[3]:
            fig.marker(x,y,radius,p['stay'],tag=p['name'])

def draw_okinawa(fig,coloured=False,box=None,family='Malgun Gothic'):
    if box is None:
        box=(W-400,H-365,W-32,H-150)
    scale_x=(box[2]-box[0])/368
    scale_y=(box[3]-box[1])/215
    fig.text(box[0],box[1]-16,'오키나와',23,family=family)
    fig.rect(box,PAPER,'#c6ccc2',1.4)
    transform=lambda lon,lat:(box[0]+(lon-126.65)*158*scale_x,box[1]+(26.95-lat)*180*scale_y)
    f=next(f for f in pref_geo if int(f['properties']['id'])==47)
    for p in polygons(f):
        rings=[]
        for ring in p:
            coords=clip([transform(*a[:2]) for a in rdp(ring,.002)],box)
            if len(coords)>=3:rings.append(coords)
        if rings:fig.polygon(rings,COLORS[levels[46]] if coloured else LAND,LINE,1,tag=47)
    draw_points(fig,transform,box,[p for p in points if p['prefecture']==47],6)

def point_legend(fig,y,vertical=False,family='Malgun Gothic'):
    for i,(stay,label) in enumerate([('visit','방문'),('overnight','숙박'),('residence','거주')]):
        x=48 if vertical else 48+i*205
        row=y+i*42 if vertical else y
        fig.marker(x,row,7.5,stay)
        fig.text(x+21,row+8,f'{label} {STAY_COUNTS[stay]}곳',23,MUTED,family=family)

ITINERARY_INK = {1:'#365d85',2:'#37684d',3:'#826100',4:'#a23d35',5:'#6c4486'}


def draw_itinerary(fig):
    family='Noto Sans KR'
    size=17
    line_height=22
    right=824
    y=345
    regular=fig.font(size,family=family)
    bold=fig.font(size,True,family)
    width=lambda label:regular.getlength(label)/SS
    for trip in record['trips']:
        date,title,child,places=trip['date'],trip['title'],trip['sub'],trip['prefs']
        indent=20 if child else 0
        title_x=205+indent
        fig.text(38+indent,y,date,size,'#5c665c',family=family)
        fig.text(title_x,y,title,size,bold=True,family=family)
        region_x=title_x+bold.getlength(title)/SS+10
        fig.text(region_x,y,'(',size,family=family)
        x=region_x+width('(')
        for index,(name,stage) in enumerate(places):
            punctuation=')' if index==len(places)-1 else ','
            if x+width(name+punctuation)>right:
                y+=line_height
                x=region_x+width('(')
            fig.text(x,y,name,size,ITINERARY_INK[stage],family=family)
            x+=width(name)
            fig.text(x,y,punctuation,size,family=family)
            x+=width(punctuation+' ')
        y+=line_height
    assert y-line_height<=827, '여행 일정이 아래 여백을 넘음'


def make_map():
    fig=Figure(f'일본 경현치 {SCORE}점과 신칸센',
               f'도도부현별 경현치 색상, 방문지 {len(points)}곳과 신칸센 {len(ROUTES)}개 노선. 도쿄 확대도와 오키나와 분리 지도 포함. 여행별 날짜와 방문 지역을 실제 이동 순서로 표시.')
    draw_geography(fig,project,MAIN_RECT,coloured=True,tokyo_islands=False,show_dokdo=False)
    for label,color,route in ROUTES:
        xy=[project(*v) for v in route]
        fig.line(xy,PAPER,5.4)
        fig.line(xy,color,2.8)
    draw_points(fig,project,MAIN_RECT,[p for p in points if p['prefecture']!=47],5.5)

    family='Noto Sans KR'
    fig.text(36,80,'일본 경현치 + 신칸센',44,bold=True,family='Noto Serif KR')
    fig.text(38,124,f'{SCORE}점 / 방문지 {len(points)}곳 / 신칸센 {len(ROUTES)}개 노선',24,MUTED,family=family)
    for i,level in enumerate([5,4,3,2,1,0]):
        x=38+i*110;y=172
        fig.rect((x,y-16,x+20,y+4),COLORS[level],'#a6afa1',.6)
        fig.text(x+30,y+1,f'{STAGES[level]} {level}',18,family=family)
    for i,(label,color,route) in enumerate(ROUTES):
        x=38+(i//2)*164;y=221+(i%2)*29
        fig.line([(x,y),(x+27,y)],color,3)
        fig.text(x+35,y+6,label,18,family=family)

    box=(934,1299,W-32,H-30)
    fig.text(box[0],box[1]-18,'도쿄 확대',22,family=family)
    fig.rect(box,PAPER,'#c6ccc2',1.3)
    scale_x=(box[2]-box[0])/666
    scale_y=(box[3]-box[1])/485
    transform=lambda lon,lat:(box[0]+(lon-139.22)*850*scale_x,box[1]+(35.91-lat)*1080*scale_y)
    draw_geography(fig,transform,box,coloured=True,level_overrides={13:0})
    draw_geography(fig,transform,box,coloured=True,tokyo=True)
    draw_points(fig,transform,box,[p for p in points if p['prefecture']==13],6)
    draw_okinawa(fig,coloured=True,box=(W-400,1060,W-32,1275),family=family)
    draw_itinerary(fig)
    fig.text(36,H-16,'지도 국토지리원 / 방문지 localgovjp / 경현치 uub.jp',11,MUTED,family=family)
    point_legend(fig,287,family=family)
    fig.save()


make_map()
print(json.dumps({'score':SCORE,'points':len(points),'stayCounts':dict(STAY_COUNTS),'output':str(OUTPUT)+'.png'},ensure_ascii=False))
