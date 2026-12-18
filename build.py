from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path
from shapely.geometry import LineString, Point
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
import unicodedata as ud, math
from pathlib import Path
ACCENTS='\u0300\u0301\u0302\u0303\u0308\u0327\u030a'

def accented_letters():
 # Precomposed Latin letters supported by the existing handwritten accents.
 for start,end in ((0x0100,0x0250),(0x1E00,0x1F00)):
  for codepoint in range(start,end):
   c=chr(codepoint); n=ud.normalize('NFD',c)
   if len(n) in (2,3) and n[0] in D and all(mark in ACCENTS for mark in n[1:]):
    yield c
# Hand reconstructed centerlines, coordinates in a 100-unit cap-height system, y down.
D={}
def add(c,w,p): D[c]=(w,p)
raw='''A|70|M5 0 L48 -100 L60 0 M20 -35 L56 -35
B|69|M12 0 L12 -94 M5 -88 C40 -119 76 -84 43 -57 L15 -52 C78 -65 83 8 30 0 Q13 -2 5 -12
C|70|M62 -84 C39 -123 3 -85 5 -42 C6 -3 34 15 65 -12
D|72|M12 0 L12 -97 C82 -110 91 -5 12 0
E|60|M55 -96 L10 -96 L12 0 L57 -5 M12 -50 L49 -54
F|61|M10 0 L10 -98 L58 -98 M11 -54 L49 -56
G|75|M65 -84 C35 -120 4 -86 5 -43 C6 -2 44 13 65 -9 L65 -46 L38 -46
H|72|M10 -100 L10 0 M62 -99 L62 0 M10 -50 L62 -53
I|35|M5 -98 L30 -98 M18 -98 L18 0 M5 0 L30 0
J|58|M8 -98 L53 -98 M40 -98 L40 -25 Q40 12 8 -3 Q2 -7 3 -18
K|70|M10 -100 L10 0 M62 -100 L11 -45 L65 0
L|61|M10 -100 L10 0 L58 -5
M|86|M5 0 L13 -100 L43 -57 L72 -100 L80 0
N|76|M9 0 L9 -100 Q38 -43 64 0 L68 -100
O|76|M38 -100 C-7 -99 -7 0 37 0 C82 0 83 -100 38 -100 Z
P|65|M10 0 L10 -98 C75 -112 81 -45 10 -48
Q|76|M38 -100 C-7 -99 -7 0 37 0 C82 0 83 -100 38 -100 Z M42 -25 L73 12
R|70|M10 0 L10 -98 C76 -110 79 -49 10 -50 M33 -50 L65 0
S|65|M59 -85 C35 -115 2 -94 10 -71 C17 -50 61 -49 60 -23 C59 6 25 11 5 -10
T|70|M3 -98 L67 -98 M35 -98 L35 0
U|72|M8 -100 L9 -31 C9 12 64 12 64 -31 L65 -100
V|72|M5 -100 L33 0 L67 -100
W|95|M5 -100 C4 -23 10 8 29 -2 Q45 -8 47 -52 C48 -4 73 17 83 -14 Q94 -49 88 -100
X|69|M5 -98 L64 0 M64 -98 L5 0
Y|72|M5 -100 L35 -43 L67 -100 M35 -43 L24 0
Z|68|M5 -95 L63 -100 L7 0 L65 -5 M17 -48 L55 -52
a|48|M39 -42 C20 -69 2 -48 6 -20 C9 8 34 1 39 -17 M39 -49 Q37 -16 43 0
b|49|M9 -99 L8 -2 M9 -39 C43 -77 60 -28 34 -7 Q21 4 8 -2
c|43|M38 -47 C17 -65 1 -44 5 -22 Q10 8 39 -7
d|51|M42 -100 L39 0 M39 -44 C13 -68 1 -39 7 -16 Q18 12 39 -9
e|46|M6 -27 Q52 -29 37 -48 C17 -66 0 -39 7 -18 Q15 9 41 -8
f|39|M14 0 C13 -44 5 -89 25 -100 Q44 -104 34 -75 Q28 -58 8 -48 M2 -49 L36 -49
g|49|M39 -46 C13 -70 0 -36 8 -17 Q20 4 39 -17 M39 -50 L39 23 C39 52 0 36 1 18
h|51|M9 -100 L8 0 M9 -35 C27 -70 43 -49 43 -26 L43 0
i|21|M10 -51 L10 0 M10 -76 L10 -75
j|25|M15 -52 L15 23 Q15 48 -6 29 M15 -76 L15 -75
k|48|M9 -100 L9 0 M43 -55 L10 -24 L45 0
l|23|M10 -100 Q7 -48 12 0
m|76|M7 0 L7 -51 M7 -35 Q27 -68 37 -42 L37 0 M37 -34 Q64 -69 69 -38 L69 0
n|51|M7 0 L7 -52 M7 -34 Q40 -73 44 -34 L44 0
o|48|M25 -55 C-2 -55 -2 0 24 0 C53 0 53 -55 25 -55 Z
p|50|M8 39 L8 -52 M8 -44 C39 -72 60 -33 37 -13 Q25 1 8 -5
q|49|M38 -45 C16 -68 1 -42 7 -19 Q16 5 38 -13 M38 -49 Q35 -5 42 35
r|37|M7 0 L7 -50 M7 -33 Q18 -60 34 -47
s|42|M37 -47 C19 -66 0 -45 11 -34 Q17 -28 29 -25 C52 -13 27 10 5 -5
t|36|M15 -87 L14 -19 Q14 11 33 -5 M2 -51 L33 -54
u|50|M7 -53 L8 -18 Q12 13 41 -13 M42 -53 L42 0
v|48|M5 -53 L23 0 L43 -54
w|70|M5 -53 Q4 5 23 -2 Q35 -7 35 -36 Q36 6 53 -2 Q67 -13 65 -53
x|48|M5 -52 L43 0 M43 -53 L5 0
y|48|M5 -53 L22 -4 M43 -53 L13 37
z|44|M5 -51 L39 -53 L5 0 L40 -2 M11 -27 L32 -29
0|59|M31 -96 C-4 -96 -3 0 28 0 C62 0 64 -96 31 -96 Z M40 -105 L18 9
1|35|M4 -76 L21 -97 L21 0
2|58|M5 -75 C9 -110 61 -105 51 -70 Q42 -44 5 0 L54 0
3|58|M5 -87 Q51 -113 50 -77 Q48 -54 24 -50 C69 -53 67 9 6 -3
4|60|M42 0 L42 -99 L5 -32 L56 -32
5|58|M52 -96 L12 -96 L9 -51 C62 -75 73 13 5 -5
6|58|M48 -92 C11 -119 -6 -42 9 -12 C32 22 72 -24 44 -48 Q25 -61 9 -37
7|57|M5 -96 L53 -96 L17 0 M15 -52 L47 -52
8|58|M29 -50 C-17 -80 20 -119 45 -92 C66 -67 38 -54 29 -50 C-22 -20 14 17 42 -5 C72 -28 40 -45 29 -50 Z
9|58|M48 -56 C16 -25 -9 -71 12 -92 C41 -117 64 -82 48 -35 L37 0
'''
for line in raw.strip().splitlines():
 c,w,p=line.split('|');add(c,int(w),p)
raw=r'''.|18|M9 -2 L9 0
,|20|M12 -4 L6 13
:|20|M10 -40 L10 -39 M10 -2 L10 0
;|20|M10 -40 L10 -39 M12 -4 L6 13
!|22|M11 -96 L10 -24 M10 -2 L10 0
?|48|M4 -79 C9 -107 48 -103 44 -76 Q42 -61 25 -49 L24 -24 M24 -2 L24 0
+|62|M5 -40 L57 -40 M31 -69 L31 -11
-|44|M4 -40 L40 -40
_|52|M2 7 L50 7
=|58|M5 -50 L53 -50 M5 -28 L53 -28
/|55|M4 8 L51 -100
\|55|M4 -100 L51 8
(|32|M28 -101 Q-13 -49 28 9
)|32|M4 -101 Q45 -49 4 9
[|32|M28 -100 L8 -100 L8 8 L28 8
]|32|M4 -100 L24 -100 L24 8 L4 8
{|38|M34 -100 Q12 -103 17 -77 Q20 -51 3 -47 Q20 -44 17 -19 Q12 9 34 8
}|38|M4 -100 Q26 -103 21 -77 Q18 -51 35 -47 Q18 -44 21 -19 Q26 9 4 8
<|48|M42 -78 L6 -40 L42 -5
>|48|M6 -78 L42 -40 L6 -5
*|48|M24 -100 L24 -52 M4 -88 L44 -64 M44 -88 L4 -64
#|75|M25 -94 L15 0 M57 -94 L47 0 M5 -65 L70 -65 M3 -31 L68 -31
$|60|M53 -82 C26 -110 3 -82 12 -65 Q19 -52 40 -47 C77 -30 43 16 5 -8 M30 -110 L30 10
%|80|M8 0 L73 -100 M17 -96 C0 -96 0 -65 17 -65 C34 -65 34 -96 17 -96 Z M62 -35 C45 -35 45 -4 62 -4 C79 -4 79 -35 62 -35 Z
@|94|M88 -9 C-8 39 -19 -100 49 -100 C100 -100 100 -25 69 -25 Q58 -25 65 -64 M65 -60 C39 -87 19 -44 37 -28 Q53 -15 65 -44
&|72|M66 0 C44 -19 4 -63 16 -88 C34 -120 65 -83 36 -58 C-24 -20 14 24 48 -8 L67 -40
^|48|M5 -65 L24 -94 L43 -65
~|58|M4 -38 Q15 -63 29 -43 Q44 -23 54 -48
'|15|M8 -98 L6 -80
"|28|M7 -98 L6 -80 M21 -98 L20 -80
`|18|M5 -99 L13 -85
–|65|M3 -40 L62 -40
—|95|M3 -40 L92 -40
…|52|M8 -2 L8 0 M26 -2 L26 0 M44 -2 L44 0
°|28|M14 -99 C0 -99 0 -76 14 -76 C28 -76 28 -99 14 -99 Z
€|66|M61 -86 C26 -122 4 -78 13 -35 Q23 14 62 -9 M2 -60 L48 -60 M2 -44 L44 -44
£|64|M56 -86 Q31 -116 19 -82 L22 -24 Q22 -8 6 0 L60 0 M5 -47 L49 -47
¢|46|M41 -48 Q10 -71 6 -29 Q5 9 41 -7 M26 -77 L18 15
±|62|M5 -53 L57 -53 M31 -79 L31 -27 M5 0 L57 0
×|48|M5 -65 L43 -20 M43 -65 L5 -20
÷|58|M5 -40 L53 -40 M29 -66 L29 -65 M29 -14 L29 -13
§|52|M45 -91 C19 -115 0 -83 17 -68 L36 -55 C64 -33 24 -11 10 -33 C-10 -53 20 -69 36 -55 C65 -27 49 13 8 -3
«|55|M28 -65 L6 -40 L28 -15 M49 -65 L27 -40 L49 -15
»|55|M6 -65 L28 -40 L6 -15 M27 -65 L49 -40 L27 -15
‘|15|M10 -98 Q3 -90 6 -81
’|15|M6 -98 Q12 -90 5 -81
“|29|M10 -98 Q3 -90 6 -81 M24 -98 Q17 -90 20 -81
”|29|M6 -98 Q12 -90 5 -81 M20 -98 Q26 -90 19 -81
'''
# pipe delimiter is also a glyph, added separately
for line in raw.strip().splitlines():
 c,w,p=line.split('|');add(c,int(w),p)
add('|',20,'M10 -100 L10 12')
# Independently redrawn from the photographed letter shapes.
add('f',39,'M14 0 C17 -30 11 -65 18 -89 C22 -111 36 -101 36 -79 C36 -61 23 -49 5 -44 M2 -45 Q19 -48 36 -43')
F=dict(D)
raw2="""a|53|M8 -40 Q20 -65 39 -49 Q49 -36 43 -8 C29 8 7 1 7 -15 C8 -31 31 -35 43 -15
b|48|M12 -103 Q8 -51 10 -4 C29 7 51 -17 45 -35 Q39 -51 13 -34
c|43|M39 -45 Q24 -59 10 -39 C-2 -19 8 5 30 -3 L40 -10
d|53|M43 -100 Q38 -48 43 -4 M42 -38 C28 -64 6 -46 6 -21 Q5 9 30 -3 L43 -17
e|48|M7 -29 Q31 -27 41 -42 Q35 -60 19 -47 C-1 -32 2 -7 20 -2 Q35 1 44 -10
f|44|M14 0 Q18 -39 14 -71 C13 -105 28 -117 38 -90 C47 -67 24 -51 5 -43 M2 -44 Q19 -48 39 -43
g|54|M43 -43 C30 -67 7 -49 8 -25 Q8 -4 27 -7 Q40 -9 44 -26 M43 -48 Q49 0 45 27 C40 51 1 32 1 16 Q3 8 14 10
h|53|M10 -104 Q15 -57 11 0 M12 -33 Q31 -62 43 -38 Q48 -25 47 -2
i|22|M10 -52 Q8 -26 12 -1 M8 -76 L11 -73
j|27|M17 -51 Q20 -8 17 25 C13 45 -8 30 -10 13 M15 -77 L17 -75
k|52|M12 -101 Q8 -52 13 0 M43 -57 L14 -25 L49 -3
l|23|M8 -105 Q13 -51 10 -12 Q10 -2 19 -2
m|82|M7 -49 Q12 -25 10 0 M10 -33 Q27 -58 37 -36 L40 -4 M39 -32 Q62 -59 72 -31 Q77 -17 75 -2
n|55|M8 -47 L12 0 M11 -32 Q31 -59 44 -36 Q50 -21 48 -3
o|53|M31 -53 C11 -54 0 -34 7 -17 C15 7 43 3 47 -19 Q52 -43 31 -53 Z
p|55|M9 -56 Q13 -9 17 39 M12 -43 C28 -69 51 -53 49 -31 Q44 -8 13 -9
q|53|M42 -42 C26 -63 5 -46 7 -24 Q8 -3 26 -7 Q39 -11 42 -28 M43 -48 Q37 -4 44 36 M30 13 L51 7
r|39|M8 -49 Q12 -26 10 0 M10 -33 Q21 -58 36 -43
s|44|M38 -48 Q12 -61 9 -42 Q6 -31 28 -24 Q50 -14 30 -3 Q17 4 5 -8
t|44|M15 -95 Q12 -55 18 -18 Q20 8 40 -12 M2 -48 L37 -43
u|53|M7 -51 Q3 -12 20 -5 Q36 2 43 -24 M43 -50 Q40 -20 46 -1
v|49|M5 -51 Q12 -23 24 -2 L45 -49
w|69|M5 -51 Q2 -6 18 -4 Q34 -2 34 -37 Q34 -2 49 -5 Q66 -12 62 -53
x|47|M7 -50 L43 -4 M41 -52 L5 -3
y|47|M5 -52 Q10 -9 25 -14 M42 -53 Q29 -10 15 37
z|44|M5 -49 L38 -53 L7 -3 L40 -7 M13 -28 L34 -30
A|73|M4 -1 L55 -101 Q60 -48 64 1 M22 -37 L59 -40
O|78|M45 -101 C15 -110 0 -72 7 -39 C13 -3 33 9 55 -7 C83 -27 81 -86 45 -101 Z
J|63|M5 -98 L59 -95 M40 -95 Q48 -30 35 -9 Q17 8 4 -13
R|75|M10 0 L9 -96 Q46 -111 61 -84 Q74 -59 13 -52 M32 -53 L69 -1
"""
for line in raw2.strip().splitlines():
 c,w,p=line.split('|');F[c]=(int(w),p)
# A fuller handwritten period; Faithful's sits nearer the comma's head.
D['.']=(18,'M8 -5 L10 -1')
F['.']=(18,'M8 -7 L10 -3')
# The f in café: leftward leaning stem, open upper hook, separate crossbar.
D['f']=(44,'M27 0 C23.82 -13 22.32 -38 22.26 -59 C21.2 -80 14.44 -96 26.28 -102 C39.4 -110 56.16 -94 54.92 -78 Q54.68 -62 43.14 -51 M11.78 -27 Q29.2 -30 47.06 -29')
F['f']=(46,'M28.86 1 C24.26 -9 23.76 -34 22.84 -56 C23.36 -74 15.16 -94 25.14 -101 C37.54 -111 57.3 -95 56.2 -80 Q58.1 -65 43.14 -51 M12.64 -26 Q28.2 -30 47.92 -28')
F['D']=(78,'M15 -2 Q23 -47 14 -98 M3 -91 C23 -107 59 -107 70 -78 C88 -38 62 -3 15 -2')
F['F']=(65,'M13 1 Q16 -48 8 -95 M3 -94 Q31 -100 61 -104 M12 -51 Q30 -55 48 -59')
F['P']=(65,'M14 0 Q12 -47 10 -91 M5 -87 C18 -111 52 -105 59 -85 C67 -62 40 -47 13 -49')
F['R']=(75,'M12 0 Q15 -47 9 -91 M3 -87 C21 -108 54 -105 61 -83 C68 -62 42 -50 13 -51 M33 -52 Q46 -27 69 -1')
# Restore previously supported symbols without replacing existing glyphs.
D['−'] = F['−'] = (62, 'M5 -40 L57 -40')
D['¬'] = (56, 'M5 -47 L49 -47 L49 -25')
D['¦'] = (20, 'M10 -100 L10 -60 M10 -36 L10 0')
F['¬'] = (56, 'M5 -46 Q26 -48 49 -49 L48 -25')
F['¦'] = (20, 'M10 -100 Q9 -80 10 -60 M10 -36 Q11 -18 10 0')
# Additional handwritten symbols from the third reference sheet.
extra = {
 '¡':(20,'M10 -54 L9 13 M10 -78 L10 -77'),
 '¤':(59,'M29 -68 C5 -68 5 -24 29 -24 C53 -24 53 -68 29 -68 Z M7 -75 L15 -62 M51 -75 L43 -62 M7 -17 L15 -30 M51 -17 L43 -30'),
 '¼':(76,'M5 -86 L15 -99 L15 -55 M12 0 L64 -100 M54 -44 L41 -15 L70 -15 M62 -45 L62 0'),
 '½':(76,'M5 -86 L15 -99 L15 -55 M12 0 L64 -100 M45 -38 Q63 -58 69 -39 Q72 -29 46 -2 L72 -2'),
 '¾':(83,'M4 -98 Q35 -106 23 -82 L13 -77 Q39 -77 24 -59 Q14 -51 4 -57 M17 0 L69 -100 M59 -44 L46 -15 L75 -15 M67 -45 L67 0'),
 '¥':(65,'M5 -99 L32 -55 L60 -99 M32 -55 L32 0 M13 -49 L51 -49 M13 -33 L51 -33'),
 '¶':(65,'M36 -98 C-5 -106 -5 -49 36 -51 M36 -98 L36 0 M49 -98 L49 0 M36 -98 L57 -98'),
 '·':(19,'M9 -43 L9 -42'),
 'µ':(57,'M9 -53 L6 32 M9 -42 Q2 -4 24 -4 Q43 -5 43 -49 M43 -50 Q40 -3 53 -5'),
 '¿':(48,'M24 -77 L24 -76 M24 -54 Q25 -40 12 -29 C-12 -5 25 14 42 -5'),
 '˙':(20,'M10 -94 L10 -93'),
 '¹':(25,'M5 -84 L15 -98 L15 -55'),
 '˝':(36,'M6 -82 L17 -97 M20 -82 L31 -97'),
 '¸':(24,'M14 0 Q7 7 15 11 Q23 20 5 22'),
 '¯':(48,'M4 -93 Q25 -96 44 -94'),
 '˛':(24,'M17 0 Q-1 14 16 18 L22 15'),
 '˘':(40,'M5 -98 Q18 -77 35 -98'),
 '˚':(31,'M16 -104 C0 -104 0 -81 16 -81 C32 -81 32 -104 16 -104 Z'),
 'ˀ':(32,'M5 -99 Q36 -108 25 -91 Q12 -84 16 -74'),
 'ˇ':(40,'M5 -98 L20 -82 L35 -98'),
 '´':(20,'M5 -83 L15 -98'),
}
for table in (D,F):
 table.update(extra)
 # Spacing acute and keyboard apostrophe use exactly the same outline.
 table["'"]=table['´']
 # Dead-key spacing diaeresis matches the keyboard double quote.
 table['¨']=table['"']
# Combining marks use zero advance and are positioned over the preceding glyph.
combining={'\u0301':'´','\u0307':'˙','\u030b':'˝','\u0327':'¸','\u0304':'¯','\u0328':'˛','\u0306':'˘','\u030a':'˚','\u030c':'ˇ','\u0323':'·','\u031b':'˛','\u0335':'¯'}
for table in (D,F):
 for mark,base in combining.items(): table[mark]=table[base]
 # Real combining accents retain their accent shapes, not quotation shapes.
 table['\u0300']=(20,'M5 -98 L15 -83')
 table['\u0302']=(40,'M5 -83 L20 -98 L35 -83')
 table['\u0303']=(40,'M5 -88 Q12 -98 20 -88 T35 -88')
 table['\u0308']=(28,'M7 -94 L7 -93 M21 -94 L21 -93')
 table['\u0323']=(19,'M9 13 L9 14')
 table['\u031b']=(24,'M8 -58 Q25 -59 19 -73')
 table['\u0335']=(48,'M4 -30 L44 -30')
# Refined uppercase F: gently bowed stem and hand-drawn crossbars.
# Faithful retains its original independent definition.
D['F']=(61,'M12 0 Q8 -48 12 -96 Q34 -100 58 -96 M11 -53 Q30 -57 49 -55')
class Sample(BasePen):
 def __init__(self): super().__init__(None); self.paths=[]
 def _moveTo(self,p): self.paths.append([p])
 def _lineTo(self,p): self.paths[-1].append(p)
 def _curveToOne(self,b,c,d):
  a=self.paths[-1][-1]
  for i in range(1,25):
   t=i/24; u=1-t; self.paths[-1].append(tuple(u**3*a[j]+3*u*u*t*b[j]+3*u*t*t*c[j]+t**3*d[j] for j in range(2)))
 def _qCurveToOne(self,b,c):
  a=self.paths[-1][-1]
  for i in range(1,20):
   t=i/19;u=1-t;self.paths[-1].append(tuple(u*u*a[j]+2*u*t*b[j]+t*t*c[j] for j in range(2)))
 def _closePath(self): self.paths[-1].append(self.paths[-1][0])
 def _endPath(self): pass

def paths(c):
 if c in D:
  w,p=D[c]; s=Sample();parse_path(p,s);return w,s.paths
 if c in 'ªº²³':
  w,ps=paths(dict(zip('ªº²³','ao23'))[c]); return w*.65, [[(x*.65,y*.55-65) for x,y in p] for p in ps]
 if c in '©®':
  w,ps=paths('C' if c=='©' else 'R'); _,circle=paths('O');return 86,[[(x*.55+23,y*.55-23) for x,y in p] for p in ps]+[[(x+5,y) for x,y in p] for p in circle]
 if c in 'ÆæŒœß':
  pair={'Æ':'AE','æ':'ae','Œ':'OE','œ':'oe','ß':'Bs'}[c];w,a=paths(pair[0]);v,b=paths(pair[1]);return w+v-12,a+[[(x+w-12,y) for x,y in p] for p in b]
 if c in 'Øø':
  w,p=paths('O' if c=='Ø' else 'o');return w,p+[[(5,4),(w-5,-100 if c=='Ø' else -58)]]
 if c=='ð':return paths('d')
 if c=='Ð':return paths('D')
 if c in 'Þþ':return paths('P' if c=='Þ' else 'p')
 n=ud.normalize('NFD',c)
 if len(n) in (2,3) and n[0] in D and all(mark in ACCENTS for mark in n[1:]):
  w,p=paths(n[0]); p=list(p); x=w/2; y=-116 if n[0].isupper() else -75
  if n[0]=='i':p=p[:1]
  above=sum(mark!='\u0327' for mark in n[1:]); level=0
  for mark in n[1:]:
   # Stack two accents within the existing ascent; below-letter cedilla
   # does not consume an above-letter level.
   height=y+(11-16*level if above==2 else 0)
   marks={'\u0301':f'M{x-5} {height} l12 -13','\u0300':f'M{x-7} {height-13} l12 13','\u0302':f'M{x-12} {height} l12 -13 l12 13','\u0303':f'M{x-15} {height-3} q7 -10 15 0 t15 -3','\u0308':f'M{x-9} {height-5} l0 1 M{x+9} {height-5} l0 1','\u0327':f'M{x} 0 q-7 9 0 13 q9 9 -5 16','\u030a':f'M{x} {height} a8 8 0 1 0 0 -16 a8 8 0 1 0 0 16'}
   s=Sample();parse_path(marks[mark],s);p+=s.paths
   if mark!='\u0327':level+=1
  return w,p
 return None

def build(refined):
 global D
 original=D
 if not refined: D=F
 name='Sans Cerrif '+('Refined' if refined else 'Faithful'); cmap={}; gs={}; metrics={}
 for c in sorted(set(D)|set(chr(i) for i in range(32,256))|set('€–—…‘’“”Œœ')|set(accented_letters())):
  result=paths(c)
  if not result:continue
  w,ps=result; shapes=[]
  for p in ps:
   if len(p)<2:continue
   if not refined:
    seed={'¨':'"','´':"'"}.get(c,c)
    p=[(x+0.7*math.sin(y*.07+ord(seed)),y+4.2*math.sin(ord(ud.normalize("NFD",seed)[0])*2.1)) for x,y in p]
   shapes.append(LineString(p).buffer(2.45 if refined else 2.15,quad_segs=6))
  geom=unary_union(shapes); pen=TTGlyphPen(None)
  left=geom.bounds[0]; shift=5-left
  for poly in ([geom] if geom.geom_type=='Polygon' else geom.geoms):
   poly=orient(poly,sign=-1)
   for ring in [poly.exterior,*poly.interiors]:
    pts=[(round((x+shift)*7),round(-y*7)) for x,y in list(ring.coords)[:-1]]
    pen.moveTo(pts[0]);[pen.lineTo(pt) for pt in pts[1:]];pen.closePath()
  g=f'uni{ord(c):04X}';cmap[ord(c)]=g;gs[g]=pen.glyph();metrics[g]=(round((geom.bounds[2]-left+10)*7),35)
  if refined and c=="F":
   gs[g].coordinates.translate((18,0));metrics[g]=(metrics[g][0],53)
  if ud.combining(c):
   # Shift outline left for basic combining behavior without a base glyph.
   from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
   dx=-180 if c=="\u031b" else -250
   gs[g].coordinates.translate((dx,0));metrics[g]=(0,35+dx)
 for g in ['.notdef','space']:gs[g]=TTGlyphPen(None).glyph();metrics[g]=(210,0)
 cmap[32]=cmap[160]='space';fb=FontBuilder(1000,isTTF=True);fb.setupGlyphOrder(['.notdef','space']+[g for g in gs if g not in ['.notdef','space']]);fb.setupCharacterMap(cmap);fb.setupGlyf(gs);fb.setupHorizontalMetrics(metrics);fb.setupHorizontalHeader(ascent=980,descent=-320);fb.setupNameTable({'familyName':name,'styleName':'Regular','uniqueFontIdentifier':name+' v5','fullName':name,'psName':name.replace(' ','')});fb.setupOS2(sTypoAscender=980,sTypoDescender=-320,usWinAscent=1000,usWinDescent=350);fb.setupPost();fb.save(Path(__file__).parent/(name.replace(' ','')+'.ttf'))
 D=original
def build_mono():
 # Derive from the approved refined outlines, keeping vertical metrics intact.
 from fontTools.ttLib import TTFont
 from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
 root=Path(__file__).parent
 font=TTFont(root/'SansCerrifRefined.ttf')
 cmap=font.getBestCmap(); glyf=font['glyf']; metrics=font['hmtx'].metrics
 marks={g for c,g in cmap.items() if ud.combining(chr(c))}
 cell=390
 for g in font.getGlyphOrder():
  glyph=glyf[g]
  if not glyph.numberOfContours:
   metrics[g]=(cell,0); continue
  glyph.recalcBounds(glyf)
  # Fit centerlines before stroking, rather than squeezing finished outlines.
  c=next(chr(cp) for cp,name in cmap.items() if name==g)
  _,ps=paths(c)
  if c in "'´": ps=[[(7,-98),(7,-80)]]
  if c==';': ps=[[(10,-43),(10,-40)],[(13,-5),(5,17)]]
  # Shorten these round symbols around their vertical center, before stroking.
  if c in "@©®":
   ys=[y for p in ps for x,y in p]
   cy=(min(ys)+max(ys))/2
   ps=[[(x,cy+(y-cy)*0.78) for x,y in p] for p in ps]
  xs=[x for p in ps for x,y in p]
  mid=(min(xs)+max(xs))/2
  radius=2.45
  scale=min(1.0,(350/7-2*radius)/max(max(xs)-min(xs),1))
  geom=unary_union([LineString([((x-mid)*scale,y) for x,y in p]).buffer(radius,quad_segs=6) for p in ps if len(p)>=2])
  center=-195 if g in marks else 195
  if c=="F": center+=18
  pen=TTGlyphPen(None)
  for poly in ([geom] if geom.geom_type=='Polygon' else geom.geoms):
   poly=orient(poly,sign=-1)
   for ring in [poly.exterior,*poly.interiors]:
    pts=[(round(x*7+center),round(-y*7)) for x,y in list(ring.coords)[:-1]]
    pen.moveTo(pts[0]);[pen.lineTo(pt) for pt in pts[1:]];pen.closePath()
  glyf[g]=glyph=pen.glyph()
  glyph.recalcBounds(glyf)
  metrics[g]=(0 if g in marks else cell,glyph.xMin)
 font['post'].isFixedPitch=1
 font['OS/2'].panose.bProportion=9
 font['OS/2'].xAvgCharWidth=cell
 names={1:'Sans Cerrif Mono',2:'Regular',3:'Sans Cerrif Mono v2',4:'Sans Cerrif Mono',6:'SansCerrifMono',16:'Sans Cerrif Mono',17:'Regular'}
 for record in font['name'].names:
  if record.nameID in names: record.string=names[record.nameID]
 font.save(root/'SansCerrifMono.ttf')

if __name__=='__main__':
 import argparse
 parser=argparse.ArgumentParser(description='Build Sans Cerrif fonts')
 parser.add_argument('variant',nargs='?',choices=('all','faithful','refined','mono'),default='all')
 variant=parser.parse_args().variant
 if variant in ('all','faithful'):build(False)
 if variant in ('all','refined'):build(True)
 if variant in ('all','mono'):build_mono()
