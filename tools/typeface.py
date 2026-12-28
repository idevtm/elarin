"""Build the three proofs, tracing sheets and Elarin Orbit fonts."""
from pathlib import Path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.ttLib import TTFont
from shapely import LineString, Point, Polygon, union_all
from shapely.geometry.polygon import orient
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from script import ALPHA, strokes, encode
from native import TO_NATIVE

OUT = Path("script/fonts")
FAMILY = "Elarin Orbit"


def contour(gid, style=2, rough=False):
    shapes = []
    for i, line in enumerate(strokes(gid, rough)):
        pts = [(x*86+60, (8-y)*100) for x,y in line]
        x,y = pts[0]
        if style and len(pts)>2:
            for _ in range(3):
                new = [pts[0]]
                for a,b in zip(pts,pts[1:]):
                    for t in (.20,.80):
                        new.append(tuple(v+(w-v)*t for v,w in zip(a,b)))
                pts = new+[pts[-1]]
        if style == 1:
            pts = [(u+v*.17,v) for u,v in pts]
        shapes.append(LineString(pts).buffer(31 if style else 33, quad_segs=5))
        if style == 2 and not i and int(gid[1:]) <= 16:
            shapes.append(Polygon([(x-57,y),(x,y+65),(x+57,y),(x,y-65)]))
    return union_all(shapes).simplify(1.6)


def rings(shape, clockwise=True):
    for poly in getattr(shape, "geoms", [shape]):
        if poly.is_empty:
            continue
        poly = orient(poly, sign=-1 if clockwise else 1)
        for ring in [poly.exterior,*poly.interiors]:
            yield [(round(x),round(y)) for x,y in list(ring.coords)[:-1]]


def build(tt):
    cmap = {ord(ch):gid for gid,ch in TO_NATIVE.items() if ch!='\n'}
    shapes = {g:contour(g) for g in cmap.values()}
    shapes['.notdef'] = Polygon([(120,0),(120,600),(860,600),(860,0)]).boundary.buffer(30)
    for ch,g in ALPHA.items():
        if ch in '^\n':
            continue
        cmap[ord(ch)] = g
        if ch.isalpha():
            name = g+"cap"
            cmap[ord(ch.upper())] = name
            from shapely.affinity import translate, scale
            mark = translate(scale(shapes["A16"],.45,.45,origin=(0,0)),0,220)
            shapes[name] = union_all([mark,translate(shapes[g],465,0)])
    fb = FontBuilder(1000,isTTF=tt)
    fb.setupGlyphOrder(['.notdef'] + sorted(set(shapes)-{'.notdef'}))
    fb.setupCharacterMap(cmap)
    metrics, glyphs = {}, {}
    for g,shape in shapes.items():
        width = 1450 if g.endswith("cap") else 540 if shape.is_empty else 980
        metrics[g] = (width,0 if shape.is_empty else round(shape.bounds[0]))
        pen = TTGlyphPen(None) if tt else T2CharStringPen(width,None)
        for pts in rings(shape,tt):
            pen.moveTo(pts[0])
            for point in pts[1:]:
                pen.lineTo(point)
            pen.closePath()
        glyphs[g] = pen.glyph() if tt else pen.getCharString()
    if tt:
        fb.setupGlyf(glyphs)
    else:
        fb.setupCFF("ElarinOrbit-Regular",dict(FullName=FAMILY, FamilyName=FAMILY, Weight="Regular"),glyphs,{})
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=900, descent=-200)
    fb.setupNameTable(dict(familyName=FAMILY,styleName="Regular",fullName=FAMILY,
                           uniqueFontIdentifier="Elarin Orbit 1.0",psName="ElarinOrbit-Regular",version="Version 1.000"))
    fb.setupOS2(sTypoAscender=900,sTypoDescender=-200,usWinAscent=900,usWinDescent=200)
    fb.setupPost()
    fb.font.recalcTimestamp=False
    fb.font['head'].created=fb.font['head'].modified=3800000000
    for fmt in (["ttf","woff2"] if tt else ["otf"]):
        fb.font.flavor = "woff2" if fmt=="woff2" else None
        path = OUT/f"ElarinOrbit.{fmt}"
        fb.save(path)
        with TTFont(path) as check:
            assert check.getBestCmap()==cmap


def proof():
    c = Canvas("script/practice.pdf",pagesize=(595,842),invariant=True)
    c.setTitle("Elarin Orbit | Writing book")
    def label(x,y,s,size=12):
        c.setFillColor(HexColor('#163a44'))
        c.setFont("Helvetica",size)
        c.drawString(x,y,s)
    def write(x,y,word,size,style=2,rough=False,color='#154957'):
        c.setFillColor(HexColor(color))
        for g in encode(word):
            path=c.beginPath()
            for pts in rings(contour(g,style,rough)):
                path.moveTo(x+pts[0][0]*size/1000,y+pts[0][1]*size/1000)
                for a,b in pts[1:]:
                    path.lineTo(x+a*size/1000,y+b*size/1000)
                path.close()
            c.drawPath(path,stroke=0,fill=1)
            x+=size
    label(38,779,"Elarin   /   Three hands",26)
    label(38,748,"Same skeleton, three treatments. The lower rows simulate quick pen strokes.")
    for i,title in enumerate(["Facet   /   angular","Current   /   sloped","Orbit   /   rounded with star terminals"]):
        y=676-i*208
        label(38,y,title,16)
        for j,word in enumerate(["Elarin","Selai","Solmir"]):
            x=38+j*174
            label(x,y-30,word)
            write(x,y-69,word,22,i)
            write(x,y-107,word,22,i,True,'#a35237')
            write(x,y-132,word,12,i)
    c.showPage()
    chars = ''.join(k for k in ALPHA if k not in '^ \n')+'A'
    for page in range(3):
        label(38,780,f"Orbit    /    Trace and copy     {page+1}",22)
        label(38,752,"Trace twice, then write once slowly and once quickly. Keep the signs separate.")
        for i,ch in enumerate(chars[page*11:page*11+11]):
            y=686-i*59
            label(38,y,ch,18)
            c.setStrokeColor(HexColor('#acc5c8'))
            for delta in [0,24]:
                c.line(75,y+delta,550,y+delta)
            for x in [80,170,260]:
                write(x,y,ch,40,color='#154957' if x==80 else '#bdd0d3')
        c.showPage()
    c.save()


if __name__=="__main__":
    build(True)
    build(False)
    proof()
