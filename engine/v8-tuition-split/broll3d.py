"""broll3d.py SCENE OUTDIR FRAMES WORKER WORKERS [frame,frame] : 3D animated tuition B-roll (Blender Cycles, CPU).
Scenes: exam, classroom, batch (split panel) and coaching, care (full screen). pip install bpy (Python 3.13).
Everyone in these clips is a stylised toy character, never a stand-in for a real student or teacher."""
import bpy, sys, math, random
from mathutils import Vector
name, out, N, wk, wn = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
only = [int(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 else None
FULL = name in ('coaching', 'care'); random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
C = lambda h: tuple(((int(h[i:i+2], 16) / 255 + .055) / 1.055) ** 2.4 if int(h[i:i+2], 16) > 10 else int(h[i:i+2], 16) / 3294 for i in (0, 2, 4)) + (1,)
_m = {}
def mat(h, rough=.55, metal=0, emit=0, alpha=1, coat=0):
    k = (h, rough, metal, emit, alpha, coat)
    if k in _m: return _m[k]
    m = bpy.data.materials.new(h); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = C(h); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Alpha'].default_value = alpha; b.inputs['Coat Weight'].default_value = coat
    if emit: b.inputs['Emission Color'].default_value = C(h); b.inputs['Emission Strength'].default_value = emit
    _m[k] = m; return m
def fin(o, m, par=None, smooth=False):
    o.data.materials.append(m); o.parent = par
    if smooth: o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    return o
def box(p, s, m, par=None, bev=.01, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=p, rotation=rot); o = bpy.context.object; o.scale = s
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = min(bev, min(s) * .49); b.segments = 3
    return fin(o, m, par, bool(bev))
def sph(p, r, m, par=None, s=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=24, radius=r, location=p); o = bpy.context.object; o.scale = s; return fin(o, m, par, True)
def rod(a, b, r, m, par=None, r2=None):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cone_add(vertices=28, radius1=r, radius2=r if r2 is None else r2, depth=d.length, location=(a + b) / 2)
    o = bpy.context.object; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return fin(o, m, par, True)
def txt(s, p, size, m, rot=(math.pi / 2, 0, 0), par=None, ex=.002, al='CENTER'):
    bpy.ops.object.text_add(location=p, rotation=rot); o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = ex
    o.data.align_x = al; o.data.offset = size * .012; return fin(o, m, par)
def empty(p, rz=0):
    o = bpy.data.objects.new('e', None); sc.collection.objects.link(o); o.location = p; o.rotation_euler[2] = rz; return o
anim = []                                              # functions of (t seconds, p 0..1), run before every frame
ease = lambda x: (lambda c: c * c * (3 - 2 * c))(min(1, max(0, x)))
SK = ['B97A52', 'A3673F', 'C98B62', '8D5836', 'BC8058']; HAIR = mat('15100F', .35); W = mat('F7F8FC', .5); EYE = mat('140C0A', .15, coat=1)
def person(p, rz, shirt, skin=0, girl=False, adult=False, sit=True, hands=None, look=0, ph=0., hold=None):
    """toy character facing local -Y. p is the floor point; hands are two local targets"""
    e = empty(p, rz); k = 1.0; sk = mat(SK[skin], .5, coat=.15); sh = mat(shirt, .7); hipz = .47 if sit else (.86 if adult else .6)
    tz = hipz + (.52 if adult else .36); hr = .165 if adult else .172
    rod((0, 0, hipz), (0, 0, tz), .185 if adult else .165, sh, e, .115); sph((0, 0, tz), .115, sh, e, (1, 1, .55)); sph((0, 0, hipz), .185 if adult else .165, sh, e, (1, 1, .45))
    if not sit: rod((0, 0, .04), (0, 0, hipz), .25 if adult else .2, mat('3B2A7A' if adult else '23306E', .7), e, .18)
    else:
        for x in (-.09, .09): rod((x, 0, .45), (x, -.3, .45), .075, mat('23306E', .7), e); rod((x, -.3, .45), (x, -.32, .06), .062, sk, e); sph((x, -.36, .05), .075, mat('1A1A22', .4), e, (1, 1.5, .7))
    rod((0, 0, tz), (0, 0, tz + .09), .052, sk, e)
    h = empty((0, 0, tz + .06)); h.parent = e; c = hr + .02
    sph((0, 0, c), hr, sk, h, (1, .97, 1.05)); sph((0, .03, c + .032), hr * 1.045, HAIR, h, (1.02, 1, 1.02))
    for x in (-1, 1):
        sph((x * hr, 0, c - .01), .033, sk, h); sph((x * .06, -hr * .93, c + .005), .021, EYE, h, (1, .6, 1.25)); sph((x * .06 - .006, -hr * .93 - .012, c + .015), .006, mat('FFFFFF', .3, emit=1), h)
        sph((x * .1, -hr * .8, c - .048), .026, mat('D9785F', .8), h, (1, .4, .7))
        if girl and not adult: sph((x * (hr + .035), .06, c - .03), .06, HAIR, h, (.8, .8, 1.5)); sph((x * (hr + .012), .05, c + .05), .026, mat('FF4F7B', .5), h)
    if adult and girl: sph((0, hr * .95, c - .06), .085, HAIR, h); sph((0, -hr * 1.0, c + .062), .009, mat('C4122F', .4), h)
    cu = bpy.data.curves.new('s', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0055; sp = cu.splines.new('POLY'); sp.points.add(10)
    for i in range(11): a = (i - 5) / 5; x = a * .045; z = c - .062 + .02 * a * a; sp.points[i].co = (x, -math.sqrt(max(0, hr * hr - x * x - (z - c) ** 2)) * .985 - .002, z, 1)
    so = bpy.data.objects.new('s', cu); sc.collection.objects.link(so); cu.materials.append(mat('5E1F1B', .5)); so.parent = h
    hands = hands or [(-.17, -.33, hipz + .2), (.17, -.33, hipz + .2)]; arms = []
    for x, t in zip((-1, 1), hands):
        s = Vector((x * .125, 0, tz - .03)); t = Vector(t); el = (s + t) / 2 + Vector((x * .07, .03, -.09 if t.z < s.z + .1 else -.02))
        sph(s, .06, sh, e); rod(s, el, .055, sh, e, .047); sph(el, .047, sh, e); f = rod(el, t, .04, sk, e, .032); hd = sph(t, .047, sk, e); arms.append((f, hd, el, t))
    def upd(t, p): h.rotation_euler = (.16 * look + .05 * math.sin(t * 3.1 + ph), 0, .10 * math.sin(t * 2.0 + ph * 2)); e.scale = (1, 1, 1 + .006 * math.sin(t * 4 + ph))
    anim.append(upd); e['h'] = 0; return dict(e=e, head=h, arms=arms)
def reach(P, i, tgt):                                  # move one forearm to a new local target
    f, hd, el, _ = P['arms'][i]; t = Vector(tgt); d = t - el; f.location = (el + t) / 2; f.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); hd.location = t
WOOD = mat('D9A066', .45, coat=.3); LEG = mat('39427A', .4, .3)
def desk(x, y, w=1.0, d=.5, h=.72):
    box((x, y, h), (w, d, .04), WOOD, bev=.015); [rod((x + a * (w / 2 - .06), y + b * (d / 2 - .06), 0), (x + a * (w / 2 - .06), y + b * (d / 2 - .06), h), .018, LEG) for a in (-1, 1) for b in (-1, 1)]
def chair(x, y, rz, c='FF7A3D'):
    e = empty((x, y, 0), rz); box((0, 0, .42), (.4, .4, .04), mat(c, .4), e, .018); box((0, .19, .72), (.38, .035, .26), mat(c, .4), e, .016)
    for a in (-1, 1):
        for b in (-1, 1): rod((a * .16, b * .16, 0), (a * .16, b * .17, .42 if b < 0 else .8), .014, LEG, e)
def book(x, y, z, c, rz=0, w=.21, d=.28, h=.035): e = empty((x, y, z), rz); box((0, 0, h / 2), (w, d, h), mat(c, .45), e, .006); box((.006, 0, h / 2), (w, d * .96, h * .72), W, e, 0); return e
def openbook(x, y, z, rz=0):
    e = empty((x, y, z), rz); box((0, 0, .006), (.46, .3, .012), mat('2C49D9', .5), e, .003)
    for s in (-1, 1): box((s * .108, 0, .02), (.21, .275, .016), W, e, .005, (0, s * .05, 0)); [box((s * .108, .095 - i * .034, .0295), (.15 - (i % 3) * .02, .007, .002), mat('8E97B8', .8), e, 0, (0, s * .05, 0)) for i in range(6)]
    return e
def room(w=7.4, back=3.0, front=-6.5, ht=5.2, wall='8FB2FF', board=True):
    box((0, (back + front) / 2, -.05), (w, back - front, .1), mat('E8D2B0', .35, coat=.4), bev=0)
    for i in range(int((back - front) / .6)): box((0, front + i * .6, .001), (w, .008, .002), mat('C9AE86', .6), bev=0)
    box((0, back + .05, ht / 2), (w, .1, ht), mat(wall, .8), bev=0); box((w / 2 + .05, (back + front) / 2, ht / 2), (.1, back - front, ht), mat('F3F0FF', .8), bev=0)
    box((0, back - .01, .06), (w, .04, .12), W); box((0, back - .008, .55), (w, .02, .05), mat('5B6BF0', .6))
    for y0, y1 in ((back - .1, back - .75), (back - 2.15, back - 2.95), (back - 4.35, front)): box((-w / 2 - .05, (y0 + y1) / 2, ht / 2), (.1, y0 - y1, ht), mat('F3F0FF', .8), bev=0)
    for yc in (back - 1.45, back - 3.65):                       # two sunny windows on the left
        box((-w / 2 - .05, yc, .45), (.1, 1.4, .9), mat('F3F0FF', .8), bev=0); box((-w / 2 - .05, yc, (ht + 2.7) / 2), (.1, 1.4, ht - 2.7), mat('F3F0FF', .8), bev=0)
        for dy in (-.7, 0, .7): box((-w / 2, yc + dy, 1.8), (.08, .05, 1.85), W)
        for z in (.9, 1.8, 2.7): box((-w / 2, yc, z), (.09, 1.45, .05), W)
    if board: box((0, back - .04, 1.72), (3.3, .05, 1.35), mat('9AA6D6', .4, .5), bev=.02); box((0, back - .07, 1.72), (3.16, .04, 1.21), mat('FCFDFF', .25, coat=.5), bev=.005); box((0, back - .11, 1.03), (1.6, .09, .03), mat('9AA6D6', .4))
def shelf(x, y):
    for z in (.02, .45, .88, 1.31): box((x, y, z), (1.0, .3, .035), WOOD)
    for s in (-1, 1): box((x + s * .5, y, .67), (.035, .3, 1.34), WOOD)
    cs = ['FF5D5D', 'FFD400', '2C49D9', '2EC58D', 'FF9F1C', '7A5CFF', '38C6E8']
    for z in (.04, .47, .90):
        a = x - .45
        while a < x + .4: w = random.uniform(.03, .06); h = random.uniform(.24, .34); box((a + w / 2, y - .02, z + h / 2), (w, .2, h), mat(random.choice(cs), .5), bev=.004); a += w + .003
def globe(x, y, z, r=.13):
    rod((x, y, z), (x, y, z + .03), r * .7, WOOD); rod((x, y, z), (x, y, z + .1), .012, mat('D9B24A', .3, .9)); g = sph((x, y, z + .1 + r), r, mat('2E8BFF', .3, coat=.6))
    for i in range(9): v = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, .6))).normalized() * r * .9; sph(v, r * .34, mat('45C26B', .6), g, (1, 1, 1))
    anim.append(lambda t, p: setattr(g, 'rotation_euler', (0, .3, t * 1.4)))
def pots(x, y): rod((x, y, 0), (x, y, .34), .13, mat('FF7A3D', .6), None, .18); [sph((x + .17 * math.cos(a), y + .17 * math.sin(a), .62 + .13 * (i % 3)), .16, mat(['3FAF5E', '2F9650'][i % 2], .6), None, (.55, .9, 1.4)) for i, a in enumerate([j * .9 for j in range(7)])]
def light(kind, p, tgt, e, size=1, col='FFFFFF', ang=.03):
    l = bpy.data.lights.new('l', kind); l.energy = e; l.color = C(col)[:3]; o = bpy.data.objects.new('l', l); sc.collection.objects.link(o); o.location = p
    o.rotation_euler = (Vector(tgt) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    if kind == 'AREA': l.size = size
    if kind == 'SUN': l.angle = ang
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_fit = 'HORIZONTAL'
def shot(a, b, ta, tb, lens, fstop=2.8, foc=None):
    cam.data.lens = lens; cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = fstop
    def u(t, p):
        q = .85 * p + .15 * ease(p); c = Vector(a).lerp(Vector(b), q); g = Vector(ta).lerp(Vector(tb), q); cam.location = c
        cam.rotation_euler = (g - c).to_track_quat('-Z', 'Y').to_euler(); cam.data.dof.focus_distance = (Vector(foc or g) - c).length
    anim.append(u)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = C('CFE3FF'); w.node_tree.nodes['Background'].inputs[1].default_value = .75
def sunny(): light('SUN', (-6, -1, 4.6), (0, .9, .2), 4.2, col='FFE9C4'); light('AREA', (1.5, -2.5, 2.9), (0, 1, .8), 95, 2.6, 'FFF6EA')
INK = mat('1E35C8', .5); RED = mat('E5383B', .5)
def boardmaths(back):
    y = back - .093; txt('a² + b² = c²', (-.62, y, 1.98), .27, INK); txt('x = 3   y = 4', (-.72, y, 1.6), .2, RED); [rod(a, b, .011, mat('119E63', .5)) for a, b in (((.62, y, 1.4), (1.3, y, 1.4)), ((.62, y, 1.4), (.62, y, 2.05)), ((.62, y, 2.05), (1.3, y, 1.4)))]
    txt('a', (.52, y, 1.68), .14, INK); txt('b', (.95, y, 1.24), .14, INK); txt('c', (1.08, y, 1.78), .14, INK)

if name == 'exam':
    box((0, 0, .7), (2.6, 1.5, .06), WOOD, bev=.02); box((0, 6, 1), (14, .1, 6), mat('AFC6FF', .8), bev=0); shelf(-1.5, 3.4); pots(1.7, 3.0)
    P = empty((0, 0, .731), .1); box((0, 0, .002), (.62, .8, .004), W, P, 0); txt('EXAM', (0, .3, .005), .085, INK, (0, 0, 0), P, .001); box((0, .275, .005), (.52, .005, .002), INK, P, 0)
    G = mat('A4ADC9', .8); ws = []
    for i in range(5):
        y = .2 - i * .115; txt(f'{i+1}.', (-.27, y - .012, .005), .04, INK, (0, 0, 0), P, .0005); box((-.02, y + .003, .005), (.4 - .05 * (i % 2), .008, .001), G, P, 0)
        a = box((0, y - .045, .0055), (1, .009, .001), INK, P, 0); ws.append((a, y - .045, .42 - .07 * (i % 3)))
    tk = [txt('✓', (.265, .185 - i * .115, .006), .075, mat('12A862', .5), (0, 0, .1), P, .001) for i in range(3)]
    pen = empty((0, 0, 0)); pen.parent = P; d = Vector((.42, -.5, .95)).normalized(); rod((0, 0, 0), d * .035, .0005, mat('2A2A2A'), pen, .006); rod(d * .035, d * .075, .006, mat('F0C89A'), pen, .0125); rod(d * .075, d * .36, .0125, mat('FFC400', .35, coat=.5), pen); rod(d * .36, d * .385, .0135, mat('C9CEDA', .3, .9), pen); rod(d * .385, d * .41, .012, mat('FF7C93'), pen)
    sk = mat(SK[0], .5, coat=.15); g = d * .12; sph(g + Vector((.045, -.05, -.02)), .06, sk, pen, (1, 1.15, .8)); [rod(g + Vector((.05 + i * .012, -.045 + i * .008, .012 - i * .02)), g + Vector((-.012 + i * .012, .004 - i * .016, .006 - i * .028)), .0165, sk, pen) for i in range(4)]
    rod(g + Vector((.06, -.08, -.02)), g + Vector((.2, -.38, .0)), .044, sk, pen, .05); rod(g + Vector((.15, -.27, -.01)), g + Vector((.32, -.7, .06)), .068, mat('F4F6FF', .7), pen, .085)
    def wr(t, p):
        q = 2.35 + p * 2.5; done = int(q)
        for i, (o, y, L) in enumerate(ws): f = min(1, max(.001, q - i)); o.scale = (L * f, 1, 1); o.location = (-.23 + L * f / 2, y, .0055)
        i = min(4, done); L = ws[i][2]; f = q - i; pen.location = (-.23 + L * f, ws[i][1] + .008 * math.sin(t * 38), .006 + .004 * abs(math.sin(t * 19)))
        for i, o in enumerate(tk): o.scale = (1, 1, 1)
    anim.append(wr)
    book(-.72, .18, .73, 'FF5D5D', .25, .34, .46, .06); book(-.7, .2, .79, '2C49D9', .1, .32, .44, .055); book(-.72, .18, .845, 'FFD400', .35, .3, .42, .05); globe(.72, .5, .73, .15); box((.5, .12, .745), (.1, .055, .03), mat('FF7C93', .6), rot=(0, 0, .5), bev=.01)
    rod((-.5, .55, .73), (-.5, .55, .93), .06, mat('38C6E8', .3, coat=.6)); [rod((-.5 + .02 * math.cos(i * 1.6), .55 + .02 * math.sin(i * 1.6), .76), (-.5 + .06 * math.cos(i * 1.6), .55 + .06 * math.sin(i * 1.6), 1.06), .009, mat(c)) for i, c in enumerate(('FF5D5D', 'FFC400', '2EC58D', '7A5CFF'))]
    light('SUN', (-3, 1.5, 4), (0, 0, .7), 3.6, col='FFE6BD', ang=.05); light('AREA', (1.8, -1.2, 2.6), (0, 0, .7), 32, 1.6)
    shot((-.12, -1.02, 1.62), (.1, -.86, 1.42), (0, .06, .74), (.03, .03, .74), 34, 4)
elif name == 'classroom':
    room(); boardmaths(3.0); sunny(); shelf(2.9, 2.75); pots(-3.2, 2.5)
    cols = ['FF7A3D', '2EC58D', 'FFC400']; k = 0
    for r, y in enumerate((1.35, -.05, -1.45)):
        for c, x in enumerate((-1.75, 0, 1.75)):
            desk(x, y); chair(x, y - .55, math.pi, cols[(r + c) % 3])
            openbook(x - .1, y, .742, .05 * (c - 1))
            if (r, c) != (0, 1) and (r, c) != (2, 0): person((x, y - .5, 0), math.pi, 'F4F6FF', k % 5, k % 2 == 0, look=.4, ph=k * 1.7); k += 1
    AC = empty((-.0, 2.86, 2.66)); box((0, 0, 0), (1.25, .26, .34), mat('FFFFFF', .25, coat=.6), AC, .05); box((0, -.125, -.1), (1.1, .03, .05), mat('2A3350', .4), AC); fl = box((0, -.15, -.14), (1.1, .09, .012), W, AC, .004)
    txt('18°', (.42, -.137, .02), .11, mat('17D3FF', .4, emit=5), par=AC); anim.append(lambda t, p: setattr(fl, 'rotation_euler', (.5 + .35 * math.sin(t * 3), 0, 0)))
    air = mat('8FE9FF', .3, emit=1.5, alpha=.38)
    for i in range(9):
        cu = bpy.data.curves.new('a', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .016; sp = cu.splines.new('POLY'); sp.points.add(40); x0 = -.52 + i * .13
        for j in range(41): u = j / 40; sp.points[j].co = (x0 * (1 + 2.2 * u) + .05 * math.sin(u * 9 + i), 2.68 - 3.0 * u, 2.48 - .95 * u ** 1.5 + .05 * math.sin(u * 11 + i * 2), 1); sp.points[j].radius = math.sin(math.pi * u) ** .6 + .02
        o = bpy.data.objects.new('a', cu); sc.collection.objects.link(o); cu.materials.append(air)
        def fl2(t, p, cu=cu, i=i): a = (t * 1.05 + i * .37) % 1.35 - .3; cu.bevel_factor_start = max(0, a); cu.bevel_factor_end = min(1, max(.001, a + .34))
        anim.append(fl2)
    shot((1.5, -4.5, 2.05), (.75, -3.5, 1.95), (-.1, 1.6, 1.2), (0, 1.9, 1.38), 27, 11)
elif name == 'batch':
    room(); boardmaths(3.0); sunny(); shelf(2.7, 2.75); pots(-3.1, 2.4)
    bpy.ops.mesh.primitive_cylinder_add(vertices=80, radius=.86, depth=.05, location=(0, .3, .7)); t0 = bpy.context.object; b = t0.modifiers.new('b', 'BEVEL'); b.width = .015; b.segments = 3; fin(t0, WOOD, None); rod((0, .3, 0), (0, .3, .68), .07, LEG); rod((0, .3, 0), (0, .3, .03), .34, LEG)
    for i, (a, g) in enumerate(((195, 1), (150, 0), (30, 1), (-15, 0))):
        r = math.radians(a); x, y = 1.12 * math.cos(r), .3 + 1.12 * math.sin(r); rz = math.atan2(.3 - y, 0 - x) + math.pi / 2; chair(x, y, rz, ['FF7A3D', '2EC58D', 'FFC400', 'FF5D9A'][i])
        person((x, y, 0), rz, 'F4F6FF', i, bool(g), hands=[(-.15, -.42, .78), (.15, -.42, .78)], look=.7, ph=i * 1.9); openbook(.58 * math.cos(r), .3 + .58 * math.sin(r), .727, rz)
    T = person((0, 1.52, 0), 0, 'FF4F7B', 2, True, True, False, hands=[(-.3, -.42, 1.04), (.3, -.36, 1.2)], look=.5); anim.append(lambda t, p: reach(T, 1, (.3 + .07 * math.sin(t * 5), -.38, 1.2 + .06 * math.sin(t * 5 + 1))))
    globe(.08, .45, .727, .1); book(-.2, .4, .727, 'FF5D5D', .4); book(-.2, .4, .762, 'FFD400', .1)
    shot((-1.05, -2.75, 2.0), (.75, -2.6, 1.85), (0, .55, .98), (0, .6, 1.0), 31, 5)
elif name == 'coaching':
    room(board=True); boardmaths(3.0); sunny(); pots(1.95, 2.5)
    T = person((-1.5, 2.4, 0), .35, 'FF4F7B', 2, True, True, False, hands=[(-.28, -.24, 1.02), (.42, .12, 1.62)], ph=.6)
    st = rod((0, 0, 0), (.42, .18, .06), .009, mat('5B3A1E', .4)); st.parent = T['e']
    def pt(t, p):
        g = Vector((.4 + .05 * math.sin(t * 4), .1, 1.55 + .1 * math.sin(t * 3))); reach(T, 1, g); st.location = g + Vector((.2, .08, .03))
    anim.append(pt)
    for i, (x, y, g) in enumerate(((-.62, .35, 1), (.42, .35, 0), (-.1, -.75, 1))):
        desk(x, y + .5, .85, .44); chair(x, y, math.pi, ['FF7A3D', '2EC58D', 'FFC400'][i]); openbook(x, y + .48, .742); person((x, y, 0), math.pi, 'F4F6FF', i, bool(g), look=-.25, ph=i * 2.1, hands=[(-.15, -.4, .78), (.15, -.4, .78)])
    light('AREA', (-.4, .4, 2.8), (-.5, 2.8, 1.5), 40, 1.5)
    shot((.75, -3.6, 1.72), (.3, -2.85, 1.62), (-.3, 2.4, 1.15), (-.36, 2.5, 1.27), 51, 4, (-.7, 2.4, 1.4))
elif name == 'care':
    room(wall='A99CFF', board=False); sunny(); shelf(1.55, 2.75); pots(-1.7, 2.45); txt('YOU CAN DO IT!', (-.05, 2.97, 2.62), .27, mat('FF4F7B', .5), ex=.02); desk(0, 0, 1.35, .62)
    chair(-.26, .58, 0, '2EC58D'); chair(.42, .66, -.2, 'FFC400')
    K = person((-.26, .55, 0), .12, 'F4F6FF', 0, False, hands=[(-.16, -.44, .78), (.12, -.46, .79)], look=.75)
    T = person((.4, .62, 0), -.42, 'FF4F7B', 2, True, True, True, hands=[(-.36, -.42, .8), (.2, -.36, .79)], look=.55, ph=1); T['e'].location.z = .03
    openbook(-.16, .02, .742, .06); globe(.52, -.02, .742, .1); book(-.52, .1, .742, 'FF5D5D', .3); book(-.52, .1, .777, '2C49D9', .1)
    pc = rod((0, 0, 0), (.05, -.03, .16), .008, mat('FFC400', .4)); pc.parent = K['e']
    def wrt(t, p): g = Vector((.12 + .03 * math.sin(t * 9), -.46, .79 + .006 * math.sin(t * 18))); reach(K, 1, g); pc.location = g + Vector((.01, -.03, .05)); T['head'].rotation_euler[2] = -.28 + .05 * math.sin(t * 2)
    anim.append(wrt)
    hm = mat('FF2E63', .3, emit=.5, coat=.6)
    for i, (x, s, d) in enumerate(((.05, .1, 0), (-.42, .065, .35), (.62, .06, .6))):
        cu = bpy.data.curves.new('h', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = .18; cu.bevel_depth = .03; sp = cu.splines.new('POLY'); sp.points.add(47); sp.use_cyclic_u = True
        for j in range(48): a = j / 48 * 2 * math.pi; sp.points[j].co = (16 * math.sin(a) ** 3 / 16, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16, 0, 1)
        o = bpy.data.objects.new('h', cu); sc.collection.objects.link(o); cu.materials.append(hm)
        def hv(t, p, o=o, x=x, s=s, d=d): q = ease((t - .25 - d) / .4); o.scale = (s * q + 1e-4,) * 3; o.location = (x, .55, 1.62 + .16 * max(0, t - d) * .8 + .1 * (i == 0)); o.rotation_euler = (math.pi / 2, 0, .35 * math.sin(t * 3 + d * 5))
        anim.append(hv)
    light('AREA', (.2, -1.6, 2.2), (0, .5, 1), 30, 1.2, 'FFE3C2')
    shot((-.42, -2.55, 1.5), (.2, -2.2, 1.42), (.05, .45, 1.08), (.07, .45, 1.12), 49, 3.5, (.0, .45, 1.1))

r = sc.render; r.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = 5; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .06; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'
cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transparent_max_bounces = 6; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4
r.use_persistent_data = True; r.threads_mode = 'FIXED'; r.threads = max(1, 4 // wn); r.resolution_x, r.resolution_y = (720, 1280) if FULL else (900, 716); r.film_transparent = False
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - High Contrast'; sc.view_settings.exposure = .5
r.image_settings.file_format = 'PNG'; r.image_settings.compression = 10
for f in only or [f for f in range(N) if f % wn == wk]:
    t = f / 30; [a(t, f / max(1, N - 1)) for a in anim]; r.filepath = f'{out}/{f:04d}.png'; bpy.ops.render.render(write_still=True)
