"""broll3d.py SCENE OUTDIR FRAMES WORKER WORKERS [frame,frame] : vertical 3D B-roll (Blender Cycles, CPU), 720x1280.
Scenes: later (the goal is put off year after year), steps (climbing towards the goal flag). pip install bpy (Python 3.13). FONT=file.ttf sets the lettering.
Helpers come from v9-insta-post. The people are stylised toy characters, never a stand-in for a real customer. No results are shown."""
import bpy, sys, math, random
from mathutils import Vector
name, out, N, wk, wn = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
only = [int(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 else None
random.seed(4)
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
def person(p, rz, shirt, skin=0, girl=False, adult=False, sit=True, hands=None, look=0, ph=0., walk=False, worry=False, legs='3B4A7A'):
    """toy character facing local -Y. p is the floor point; hands are two local targets"""
    e = empty(p, rz); k = 1.0; sk = mat(SK[skin], .5, coat=.15); sh = mat(shirt, .7); hipz = .47 if sit else (.86 if adult else .6)
    tz = hipz + (.52 if adult else .36); hr = .165 if adult else .172
    rod((0, 0, hipz), (0, 0, tz), .185 if adult else .165, sh, e, .115); sph((0, 0, tz), .115, sh, e, (1, 1, .55)); sph((0, 0, hipz), .185 if adult else .165, sh, e, (1, 1, .45))
    if walk:
        for s in (-1, 1):
            g = empty((s * .085, 0, hipz)); g.parent = e; kn = empty((0, 0, -.4)); kn.parent = g; rod((0, 0, 0), (0, 0, -.4), .085, mat(legs, .7), g, .07); sph((0, 0, 0), .07, mat(legs, .7), kn); rod((0, 0, 0), (0, 0, -.38), .07, mat(legs, .7), kn, .055); sph((0, -.05, -.41), .07, mat('FFFFFF', .4), kn, (.95, 1.7, .7))
            def sw(t, p, g=g, kn=kn, s=s): a = math.sin(t * 6.6 + ph) * s; g.rotation_euler[0] = .48 * a; kn.rotation_euler[0] = -.75 * max(0, math.cos(t * 6.6 + ph) * s)
            anim.append(sw)
    elif not sit: rod((0, 0, .04), (0, 0, hipz), .25 if adult else .2, mat('3B2A7A' if adult else '23306E', .7), e, .18)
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
    for i in range(11): a = (i - 5) / 5; x = a * .045; z = c - (.075 if worry else .062) + (-.02 if worry else .02) * a * a; sp.points[i].co = (x, -math.sqrt(max(0, hr * hr - x * x - (z - c) ** 2)) * .985 - .002, z, 1)
    so = bpy.data.objects.new('s', cu); sc.collection.objects.link(so); cu.materials.append(mat('5E1F1B', .5)); so.parent = h
    if worry: [rod((x * .035, -hr * .93, c + .062), (x * .095, -hr * .86, c + .042), .0075, HAIR, h) for x in (-1, 1)]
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
import os
if os.environ.get('FONT'):
    _f = bpy.data.fonts.load(os.environ['FONT']); _t = txt
    def txt(*a, **k): o = _t(*a, **k); o.data.font = _f; return o
def tor(p, R, r, m, par=None, rot=(0, 0, 0)): bpy.ops.mesh.primitive_torus_add(location=p, rotation=rot, major_radius=R, minor_radius=r, major_segments=48, minor_segments=16); return fin(bpy.context.object, m, par, True)
def pop(o, t0, s=1, d=.32):                            # scale in with a small overshoot
    def u(t, p): q = min(1, max(0, (t - t0) / d)); k = 1 + 2.7 * (q - 1) ** 3 + 1.7 * (q - 1) ** 2; o.scale = (max(1e-4, s * k),) * 3
    anim.append(u); return o
def tree(x, y, s=1, c=('4CAF50', '3C9A48', '66BB5A')):
    rod((x, y, 0), (x, y, 1.3 * s), .11 * s, mat('8A5A3A', .8), None, .07 * s)
    for i in range(7): a = i * 2.4; sph((x + .42 * s * math.cos(a) * (i > 0), y + .42 * s * math.sin(a) * (i > 0), (1.95 if i == 0 else 1.55 + .1 * (i % 3)) * s), (.55 if i == 0 else .42) * s, mat(c[i % 3], .8))
def bush(x, y, s=.3): [sph((x + s * .8 * (i - 1), y, s * .55), s * (.8 if i == 1 else .6), mat(['3C9A48', '4CAF50'][i % 2], .8)) for i in range(3)]
def outside(): sc.world.node_tree.nodes['Background'].inputs[0].default_value = C('A9DBFF'); sc.world.node_tree.nodes['Background'].inputs[1].default_value = 1.0; light('SUN', (-4, -5, 6), (0, 0, 0), 4.4, col='FFE9C4', ang=.05); box((0, 6, -.06), (60, 60, .1), mat('86C95E', .9), bev=0)
def plate(p, r=.2, m=None): m = m or mat('F7F8FC', .3, coat=.5); rod(p, (p[0], p[1], p[2] + .012), r * .7, m, None, r); tor((p[0], p[1], p[2] + .014), r, .008, m)
def carrot(par=None, s=1): e = empty((0, 0, 0)); e.parent = par; rod((0, 0, 0), (0, 0, -.26 * s), .036 * s, mat('FF8A2B', .5), e, .006); [rod((0, 0, 0), (.03 * s * math.cos(a), .03 * s * math.sin(a), .12 * s), .008 * s, mat('3C9A48', .7), e) for a in (0, 2, 4)]; return e
def broccoli(s=1): e = empty((0, 0, 0)); rod((0, 0, -.1 * s), (0, 0, 0), .03 * s, mat('A6CF7A', .7), e, .045 * s); [sph((.05 * s * math.cos(i * 1.26) * (i > 0), .05 * s * math.sin(i * 1.26) * (i > 0), .04 * s + .03 * s * (i == 0)), .045 * s, mat('3C9A48', .95), e) for i in range(6)]; return e
def fruit(c, r=.075, leaf=True): e = empty((0, 0, 0)); sph((0, 0, 0), r, mat(c, .3, coat=.5), e, (1, 1, .92)); leaf and rod((0, 0, r * .8), (.01, 0, r * 1.25), .005, mat('6B4A2B'), e); leaf and sph((.03, 0, r * 1.1), .022, mat('3C9A48', .6), e, (1.5, .7, .3)); return e
def bottlegourd(): e = empty((0, 0, 0)); rod((0, 0, -.17), (0, 0, .17), .042, mat('4F9E3C', .45, coat=.4), e); [sph((0, 0, z), .042, mat('4F9E3C', .45, coat=.4), e) for z in (-.17, .17)]; return e

if name == 'later':
    room(wall='9FD8C6', board=False, ht=6); sunny(); pots(-1.55, 2.2); shelf(1.75, 2.75); red = mat('E5283B', .4, coat=.3); ink = mat('12352B', .5)
    chair(0, 1.32, 0, 'E5283B'); box((0, .75, .7), (1.9, .62, .05), WOOD, bev=.02); [rod((a * .86, .75 + b * .24, 0), (a * .86, .75 + b * .24, .7), .028, LEG) for a in (-1, 1) for b in (-1, 1)]
    M = person((0, 1.24, 0), 0, 'F2812F', 0, True, True, True, hands=[(-.12, -.2, 1.13), (.3, -.42, .79)], worry=True); chips = mat('E5283B', .35, coat=.6)
    box((.62, .72, .84), (.2, .1, .24), chips, bev=.03, rot=(-.15, 0, .2)); rod((-.62, .7, .725), (-.62, .7, .93), .055, mat('5A2418', .15, coat=1), None, .065); plate((.22, .6, .725), .14); [sph((.22 + .06 * math.cos(q), .6 + .05 * math.sin(q), .765), .045, mat('F6A81C', .6)) for q in (0, 2.1, 4.2)]
    e = empty((-.38, -.35, .13), .5); rod((-.2, 0, 0), (.2, 0, 0), .025, mat('C9D3E4', .25, .9), e); [rod((s * .2, 0, 0), (s * .32, 0, 0), .12, mat('23306E', .4), e) for s in (-1, 1)]
    e = empty((.45, -.2, .1), -.35); rod((-.42, 0, 0), (.42, 0, 0), .1, mat('7A5CFF', .8), e); [tor((s * .25, 0, 0), .1, .012, mat('FFD23F', .5), e, (0, math.pi / 2, 0)) for s in (-1, 1)]
    box((0, 2.95, 2.62), (1.86, .05, 1.75), mat('0B5B43', .4), bev=.03); [rod((x, 2.84, 3.4), (x, 2.84, 3.6), .02, mat('D9DEEA', .3, .9)) for x in (-.6, -.2, .2, .6)]
    FL = (1.15, 2.3)
    for i, yr in enumerate(('2024', '2025', '2026')):
        P = empty((0, 2.90 - .025 * (2 - i) + .0, 3.45)); P.location.y = 2.80 + .035 * i; box((0, 0, -.8), (1.68, .012, 1.56), W, P, .004); box((0, -.008, -.16), (1.68, .012, .3), red, P, .003); txt(yr, (0, -.02, -.66), .52, ink, par=P, ex=.004); txt('MY FITNESS GOAL', (-.52, -.02, -.94), .16, ink, par=P, al='LEFT')
        for q in ((-.1, 0), (.1, 0)): box((-.66 + q[0] * .6, -.018, -.885), (.014, .01, .13), ink, P, 0)
        for q in (-.06, .06): box((-.66, -.018, -.885 + q), (.13, .01, .014), ink, P, 0)
        S = empty((.02, -.05, -1.26)); S.parent = P; S.rotation_euler = (0, .12, 0); box((0, 0, 0), (1.02, .02, .36), red, S, .02); txt('LATER', (0, -.015, -.105), .3, mat('FFFFFF', .5, emit=.4), par=S, ex=.003); pop(S, (0, FL[0], FL[1])[i] + .42, d=.2)
        if i < 2:
            def fl(t, p, P=P, i=i): q = ease((t - FL[i]) / .42); P.rotation_euler[0] = -1.9 * q; P.location.z = 3.45 + 2.6 * max(0, q - .35); P.scale = (1 - .3 * q,) * 3
            anim.append(fl)
    anim.append(lambda t, p: setattr(M['head'], 'rotation_euler', (.1 - .1 * math.sin(t * 1.4), .1, .12 * math.sin(t * 2.2))))
    light('AREA', (.4, -1.8, 2.6), (0, 1.2, 1.2), 50, 1.8, 'FFE8CC'); shot((-.25, -3.5, 1.75), (.12, -2.95, 1.7), (0, 1.3, 1.45), (0, 1.3, 1.5), 60, 8, (0, 1.4, 1.5))
elif name == 'steps':
    outside(); sc.world.node_tree.nodes['Background'].inputs[0].default_value = C('5DB8FF'); sc.world.node_tree.nodes['Background'].inputs[1].default_value = 1.5; n = 12; dp, hh = .55, .2; cr = mat('FFF4DE', .6); gl = [mat(c, .45, coat=.3) for c in ('12A874', 'FFC72E', 'F2612F')]
    for i in range(n): box((0, i * dp + dp / 2, (i + 1) * hh / 2 - .02), (2.1, dp, (i + 1) * hh), cr, bev=.015); box((0, i * dp - .004, (i + .5) * hh), (1.96, .03, hh * .7), gl[i % 3], bev=.01)
    top = n * hh; box((0, n * dp + 1.3, top / 2 - .02), (3, 2.6, top), cr, bev=.02); [sph((x, y, top * .0 + .1), 1.5, mat(c, .9), None, (1, 1, .9)) for x, y, c in ((-3.2, 4.5, '4CAF50'), (3.3, 5, '3C9A48'), (-3.6, 8, '66BB5A'), (3.8, 8.6, '4CAF50'))]
    [tree(*q) for q in ((-2.2, 1.6, .95), (2.25, 2.6, 1.0), (-2.4, 4.6, 1.5), (2.6, 5.6, 1.6), (-3.4, 9, 2.1), (3.6, 9.6, 2.2))]; [bush(s * 1.5, .2 + i * 1.1, .24) for i in range(3) for s in (-1, 1)]
    F = empty((.1, n * dp + .7, top)); rod((0, 0, 0), (0, 0, 2.7), .045, mat('F4F6FB', .25, .7), F); sph((0, 0, 2.74), .09, mat('FFC72E', .25, .6), F); fl = []
    for i in range(14): o = box((.09 + i * .1, 0, 2.18), (.104, .025, .86), mat('E5283B', .5), F, 0); fl.append(o)
    L = [txt(c, (0, 0, 0), .5, mat('FFFFFF', .5, emit=.6), par=F, ex=.004) for c in 'GOAL']; wv = lambda x, t: .1 * x * math.sin(x * 4.2 - t * 6)
    def flag(t, p):
        for i, o in enumerate(fl): o.location.y = wv(.09 + i * .1, t); o.rotation_euler[2] = math.atan(wv(.14 + i * .1, t) / .1 - wv(.04 + i * .1, t) / .1)
        for i, o in enumerate(L): x = .27 + i * .33; o.location = (x, wv(x, t) - .075, 2.0)
    anim.append(flag); cs = ['FF5D5D', 'FFD400', '2EC58D', '4C7DFF', 'FF9F1C', 'FFFFFF']
    for i in range(70):
        x, y, z0, sp, a = random.uniform(-2, 2), random.uniform(3, 8.5), random.uniform(2, 6.5), random.uniform(.5, .9), random.uniform(0, 6); o = box((x, y, z0), (.07, .012, .05), mat(cs[i % 6], .5), None, 0)
        anim.append(lambda t, p, o=o, x=x, z0=z0, sp=sp, a=a: (setattr(o, 'location', (x + .12 * math.sin(t * 2 + a), o.location.y, z0 + .8 - sp * t)), setattr(o, 'rotation_euler', (t * 4 + a, t * 3, a))))
    M = person((0, 0, 0), math.pi, 'F2812F', 0, True, True, False, walk=True, legs='0B5B43'); T0 = math.pi / 6.6
    def climb(t):
        q = t / T0 + .3; i = math.floor(q); f = ease((q - i) / .9); return (i + f) * dp + .28, (i + min(1, f * 1.25)) * hh + hh
    def go(t, p):
        M['e'].location.y, M['e'].location.z = climb(t); a = math.sin(t * 6.6); [reach(M, k, (s * .25, -.12 - .22 * a * s, 1.0 + .08 * a * s)) for k, s in enumerate((-1, 1))]
    anim.append(go); D = N / 30; y1, z1 = climb(D); light('SUN', (3, -6, 4), (0, 2, 0), 1.4, col='FFF3DC')
    shot((-1.25, -4.4, 2.0), (-.75, y1 - 4.6, z1 + 1.75), (.12, 1.6, 1.75), (.2, y1 + 1.2, z1 + 1.35), 42, 8, (0, 2, 1.5))

r = sc.render; r.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = 4; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .06; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_prefilter = 'FAST'; cy.denoising_quality = 'FAST'
cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transparent_max_bounces = 6; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4
r.use_persistent_data = True; r.threads_mode = 'FIXED'; r.threads = max(1, 4 // wn); r.resolution_x, r.resolution_y = 720, 1280; r.film_transparent = False
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'; sc.view_settings.exposure = .2
r.image_settings.file_format = 'PNG'; r.image_settings.compression = 10
for f in only or [f for f in range(N) if f % wn == wk]:
    t = f / 30; [a(t, f / max(1, N - 1)) for a in anim]; r.filepath = f'{out}/{f:04d}.png'; bpy.ops.render.render(write_still=True)
