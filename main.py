import math
import os
import struct
import sys
import zlib

S = 2
W = H = 1024
INK = (19, 30, 49)
buf = bytearray(W * H * S * S * 3)

def rgb(value):
    return tuple(bytes.fromhex(value.lstrip('#')))

def paint_span(y, x0, x1, color):
    x0, x1 = max(0, x0), min(W * S, x1)
    if x1 > x0 and 0 <= y < H * S:
        start = (y * W * S + x0) * 3
        buf[start:start + (x1 - x0) * 3] = bytes(color) * (x1 - x0)

def poly(points, color, bottom=None):
    points = [(x * S, y * S) for x, y in points]
    lo = max(0, int(min(y for x, y in points)))
    hi = min(H * S, math.ceil(max(y for x, y in points)))
    edges = list(zip(points, points[1:] + points[:1]))
    for y in range(lo, hi):
        yy = y + .5
        cuts = sorted(a[0] + (yy - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
                      for a, b in edges if min(a[1], b[1]) <= yy < max(a[1], b[1]))
        c = color
        if bottom:
            t = (y - lo) / max(1, hi - lo - 1)
            c = tuple(round(a + (b - a) * t) for a, b in zip(color, bottom))
        for i in range(0, len(cuts) - 1, 2):
            paint_span(y, math.ceil(cuts[i] - .5), math.ceil(cuts[i + 1] - .5), c)

def ellipse(cx, cy, rx, ry, color, bottom=None):
    poly([(cx + rx * math.cos(i * math.tau / 120), cy + ry * math.sin(i * math.tau / 120))
          for i in range(120)], color, bottom)

def line(points, color, width):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        dx, dy = x1 - x0, y1 - y0
        n = math.hypot(dx, dy)
        if n:
            ox, oy = -dy / n * width / 2, dx / n * width / 2
            poly([(x0 + ox, y0 + oy), (x1 + ox, y1 + oy),
                  (x1 - ox, y1 - oy), (x0 - ox, y0 - oy)], color)
    for x, y in points:
        ellipse(x, y, width / 2, width / 2, color)

def shape(points, color, width=6, bottom=None):
    poly(points, color, bottom)
    if width:
        line(points + [points[0]], INK, width)

def oval(cx, cy, rx, ry, color, width=5, bottom=None):
    ellipse(cx, cy, rx + width / 2, ry + width / 2, INK)
    ellipse(cx, cy, rx - width / 2, ry - width / 2, color, bottom)

def rr(x, y, w, h, r, color, width=0, bottom=None):
    pts = []
    for cx, cy, start in [(x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)]:
        pts += [(cx+r*math.cos(math.radians(start+i*90/12)),
                 cy+r*math.sin(math.radians(start+i*90/12))) for i in range(13)]
    shape(pts, color, width, bottom)

def eye(x, y, dx=0, dy=0, r=17):
    oval(x, y, r, r*1.2, (255, 252, 229), 4)
    ellipse(x+dx, y+dy, r*.43, r*.59, INK)
    ellipse(x+dx-2, y+dy-4, 2.5, 3.5, (255, 255, 255))

def clock_digit(x, y, digit):
    segments = {'0':'abcedf','3':'abgcd','2':'abged','1':'bc'}[digit]
    coords = {'a':((x+4,y),(x+22,y)), 'b':((x+26,y+4),(x+26,y+18)),
              'c':((x+26,y+26),(x+26,y+40)), 'd':((x+4,y+44),(x+22,y+44)),
              'e':((x,y+26),(x,y+40)), 'f':((x,y+4),(x,y+18)),
              'g':((x+4,y+22),(x+22,y+22))}
    for s in segments:
        line(list(coords[s]), (123, 228, 213), 4)

def draw():
    # The refrigerator bulb makes a little midnight stage for the cover-up.
    # Milk watches the door while the guilty cake repairs its missing slice.
    # Swiss-cheese holes betray the substitute beneath the fresh pink icing.
    poly([(0,0),(1024,0),(1024,1024),(0,1024)], rgb('071322'), rgb('182944'))
    rr(29,25,966,982,49,rgb('54778d'),8,rgb('183147'))
    rr(53,45,918,943,36,rgb('a2bbbf'),4,rgb('3c647a'))
    rr(80,72,864,887,23,rgb('203e58'),7,rgb('0c2139'))
    poly([(85,87),(191,159),(191,876),(85,950)],rgb('294e67'),rgb('17384f'))
    poly([(939,87),(850,159),(850,876),(939,950)],rgb('3d5e70'),rgb('1d3b53'))
    rr(190,151,660,727,12,rgb('284a60'),0,rgb('16344e'))
    for x in (207,830):
        rr(x,200,10,623,5,rgb('35596e'))
        for y in range(220,820,70):
            rr(x+2,y,6,20,2,rgb('0d263e'))
    poly([(276,153),(724,153),(932,806),(105,806)],rgb('2e5064'),rgb('1b3a51'))
    rr(348,85,329,61,24,rgb('10283b'),4)
    rr(366,97,293,33,15,rgb('f4e4ad'),0,rgb('baae83'))
    rr(382,99,261,17,8,rgb('fff5c9'))
    rr(740,178,137,67,10,rgb('112a3c'),3)
    clock_digit(754,188,'3')
    for yy in (201,219):
        ellipse(791,yy,2.5,2.5,rgb('7be4d5'))
    clock_digit(801,188,'0')
    clock_digit(836,188,'0')
    rr(137,301,749,14,6,rgb('7896a0'),3)
    line([(140,301),(884,301)],rgb('b1c9c4'),3)
    for x,y,rx in [(286,273,31),(350,278,29)]:
        oval(x,y,rx,22,rgb('607b69'),3)
        line([(x,y-20),(x+3,y-29)],rgb('779285'),4)
    rr(465,243,145,56,13,rgb('34536a'),3)
    rr(455,238,165,14,6,rgb('6e8a8c'),3)
    for x in (488,529,572):
        ellipse(x,267,8,9,rgb('627765'))
    poly([(116,755),(909,755),(943,811),(82,811)],rgb('6e929c'),rgb('385e73'))
    rr(81,808,863,26,8,rgb('a4c3c7'),5,rgb('40687e'))
    line([(94,812),(931,812)],rgb('d2e4d6'),4)
    rr(126,861,772,78,13,rgb('24485f'),4,rgb('18394f'))
    rr(393,877,236,11,5,rgb('52788b'))
    for x,y in [(215,911),(280,921),(802,917)]:
        ellipse(x,y,33,15,rgb('354f55'))
    ellipse(571,779,327,27,rgb('10283e'))
    ellipse(580,763,294,40,rgb('284a5b'))
    oval(584,746,291,44,rgb('d6ded1'),5,rgb('8daeb5'))
    oval(580,738,267,32,rgb('f3e8cf'),3,rgb('b2c6c2'))
    line([(218,690),(200,758),(176,767)],INK,10)
    line([(278,691),(298,752),(321,760)],INK,10)
    shape([(150,408),(246,361),(321,410),(321,683),(151,683)],rgb('e9e9d5'),7,rgb('b2d3d4'))
    shape([(246,361),(321,410),(321,683),(246,655)],rgb('76aec1'),6,rgb('3e819e'))
    shape([(150,408),(178,361),(273,361),(246,408)],rgb('e2e9d7'),6)
    shape([(178,361),(188,338),(265,338),(273,361)],rgb('71b2c4'),5)
    line([(189,342),(260,342)],rgb('cae4de'),4)
    rr(167,559,62,91,12,rgb('5cabc0'))
    shape([(181,577),(210,577),(216,595),(215,624),(180,624),(177,595)],rgb('d8eee5'),0)
    eye(179,477,-6,-1,15)
    eye(218,477,-6,-1,15)
    line([(165,447),(190,454)],INK,6)
    line([(205,453),(225,445)],INK,6)
    ellipse(201,518,9,12,INK)
    line([(160,550),(126,573),(137,529),(194,529)],INK,10)
    oval(193,532,13,11,rgb('e7e5d2'),3)
    line([(199,534),(199,507)],rgb('e7e5d2'),11)
    line([(300,539),(326,506),(342,507)],INK,9)
    line([(341,506),(335,486)],rgb('b8d7d6'),11)
    line([(113,432),(101,421)],rgb('aac6bc'),3)
    line([(111,454),(95,454)],rgb('aac6bc'),3)
    rr(372,449,418,236,12,rgb('824b45'),0,rgb('422d39'))
    ellipse(581,680,209,61,rgb('492f39'))
    poly([(372,526),(790,526),(790,557),(372,557)],rgb('ebc48a'),rgb('cb976b'))
    ellipse(581,550,209,45,rgb('d6a477'))
    poly([(372,604),(790,604),(790,636),(372,636)],rgb('f2d69a'),rgb('c99b73'))
    ellipse(581,627,209,48,rgb('dcb183'))
    poly([(372,635),(790,635),(790,679),(372,679)],rgb('75463f'),rgb('51313a'))
    ellipse(581,678,209,62,rgb('65403e'))
    line([(372,475),(372,679)],INK,6)
    line([(790,475),(790,679)],INK,6)
    oval(581,465,210,85,rgb('fbb3b4'),7,rgb('e886a4'))
    poly([(372,467),(790,467),(790,501),(372,501)],rgb('ef98ad'))
    for x,y,r,h in [(385,494,13,25),(418,511,17,34),(460,520,15,22),(510,530,17,28),(552,532,12,19),(755,505,18,24)]:
        rr(x-r,y-13,r*2,h+13,r,rgb('ed94aa'))
    ellipse(581,461,195,71,rgb('f6b6b8'))
    shape([(582,461),(783,485),(701,537),(701,732),(582,658)],rgb('19364b'),6)
    shape([(582,461),(701,537),(701,732),(582,658)],rgb('b57e62'),5,rgb('7c514b'))
    line([(585,515),(698,586)],rgb('efd5a2'),17)
    line([(585,593),(698,665)],rgb('efd5a2'),17)
    line([(585,479),(585,653)],rgb('f0c297'),3)
    for x,y in [(414,425),(471,401),(544,393),(621,399),(711,430)]:
        oval(x,y,18,11,rgb('fff0da'),3)
        oval(x,y-6,13,10,rgb('fff4df'),2)
    line([(529,395),(540,363),(557,356)],INK,5)
    oval(530,391,21,20,rgb('d94f63'),4,rgb('9f2b4d'))
    ellipse(523,383,6,4,rgb('ff9d96'))
    eye(458,580,6,-5,23)
    eye(525,580,5,-5,23)
    line([(434,544),(468,533)],INK,7)
    line([(505,534),(539,544)],INK,7)
    line([(469,632),(487,622),(506,630),(523,622)],INK,6)
    ellipse(418,613,18,8,rgb('b85c67'))
    ellipse(553,613,12,7,rgb('b85c67'))
    shape([(557,551),(565,534),(574,554),(571,563),(562,564)],rgb('b8e5e2'),3)
    line([(388,586),(350,633),(393,685),(537,720),(673,720),(718,678)],INK,12)
    line([(760,558),(840,483),(835,418)],INK,12)
    oval(835,419,17,18,rgb('eea2b2'),4)
    shape([(598,471),(717,547),(717,740),(598,664)],rgb('f3bd4c'),6,rgb('df9431'))
    shape([(717,547),(799,495),(799,688),(717,740)],rgb('eab13b'),5,rgb('c78a2c'))
    shape([(598,471),(799,495),(717,547)],rgb('ffe17b'),6)
    for x,y,rx,ry in [(624,545,15,19),(672,590,18,22),(626,620,14,18),(686,674,16,21),(765,570,16,21),(760,645,14,19)]:
        ellipse(x,y,rx,ry,rgb('ae6c2d'))
        line([(x-rx*.5,y+ry*.6),(x+rx*.35,y+ry*.75)],rgb('f5c15a'),3)
    ellipse(706,500,15,6,rgb('d59835'))
    ellipse(748,514,11,5,rgb('d59835'))
    line([(565,453),(586,461),(604,476),(621,482),(640,497)],INK,24)
    line([(565,453),(586,461),(604,476),(621,482),(640,497)],rgb('f4a4b5'),18)
    line([(565,449),(587,457),(605,472),(622,478),(640,493)],rgb('ffcfca'),5)
    oval(722,678,20,19,rgb('f5adbb'),4)
    line([(711,666),(703,660)],INK,12)
    line([(711,666),(703,660)],rgb('f5adbb'),7)
    for x,y in [(717,666),(725,674),(730,682)]:
        line([(x,y),(x+9,y-5)],rgb('a85671'),3)
    shape([(779,351),(817,365),(836,411),(664,480),(648,470),(768,380)],rgb('f4e9cd'),6,rgb('d2bcb0'))
    line([(774,363),(812,379)],rgb('d792a6'),13)
    line([(775,381),(785,412),(672,464)],rgb('fff7df'),7)
    shape([(648,470),(664,480),(646,501),(635,494)],rgb('86adbb'),4)
    line([(641,498),(640,497)],rgb('f6adbd'),10)
    line([(780,351),(778,336),(795,346),(812,338),(817,365)],INK,5)
    oval(836,418,19,16,rgb('f5adbb'),4)
    for x,y in [(824,407),(835,410),(845,416)]:
        line([(x,y),(x-6,y+13)],rgb('a85671'),3)
    for x,y in [(842,348),(862,368),(872,401)]:
        line([(x,y),(x+9,y-12)],rgb('f0d8b6'),4)
    for x,y in [(853,753),(827,770),(358,752)]:
        ellipse(x,y,5,3,rgb('bc855d'))
    line([(60,83),(60,945)],rgb('c7d8cd'),5)
    line([(962,86),(962,944)],rgb('668b9b'),5)

def png_bytes():
    stride = W * S * 3
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        row0, row1 = y * S * stride, (y * S + 1) * stride
        for x in range(W):
            k0, k1 = row0 + x * S * 3, row1 + x * S * 3
            for c in range(3):
                raw.append((buf[k0+c]+buf[k0+3+c]+buf[k1+c]+buf[k1+3+c]+2)//4)
    def chunk(kind, data):
        return struct.pack('!I',len(data)) + kind + data + struct.pack('!I',zlib.crc32(kind+data)&0xffffffff)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR',struct.pack('!2I5B',W,H,8,2,0,0,0))
            + chunk(b'IDAT',zlib.compress(raw,9)) + chunk(b'IEND',b''))

def main():
    destination = sys.argv[1] if len(sys.argv) > 1 else '/output/entry.png'
    draw()
    data = png_bytes()
    os.makedirs(os.path.dirname(os.path.abspath(destination)),exist_ok=True)
    with open(destination,'wb') as handle:
        handle.write(data)
    print(f'{destination}: {W}x{H}, {len(data)} bytes')

if __name__ == '__main__':
    main()
