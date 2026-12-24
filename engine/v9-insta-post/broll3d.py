"""broll3d.py SCENE OUTDIR FRAMES WORKER WORKERS [frame,frame] : 3D animated health-camp B-roll (Blender Cycles, CPU), 720x734.
Scenes: confuse, camp, meter, walk, basket, map. pip install bpy (Python 3.13). FONT=file.ttf sets the lettering.
Helpers come from v8 (person, room, light, shot); new here: walking legs, worried face, leafy outdoor set.
Everyone in these clips is a stylised toy character, never a stand-in for a real customer. No readings or results are shown."""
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

if name == 'confuse':
    room(wall='F6C99A', board=False); sunny(); shelf(2.3, 2.75); pots(-2.2, 2.3); box((0, 0, .72), (2.1, .8, .05), WOOD, bev=.02); [rod((a * .95, b * .32, 0), (a * .95, b * .32, .7), .03, LEG) for a in (-1, 1) for b in (-1, 1)]; chair(0, .62, 0, '2EC58D')
    M = person((0, .56, 0), 0, '2F8F83', 1, False, True, True, hands=[(-.13, -.12, 1.16), (.3, -.4, .8)], worry=True)
    reach(M, 0, (-.1, -.2, 1.13)); st = mat('CDD3DE', .22, .9)
    plate((0, -.2, .75), .2, st)
    plate((-.62, -.12, .75), .23); [sph((-.62 + .1 * math.cos(a), -.12 + .1 * math.sin(a), .81), .058, mat('F6A81C', .6)) for a in (0, 1.57, 3.14, 4.7)]; sph((-.62, -.12, .88), .058, mat('F6A81C', .6))
    [tor((-.87 + i * .04, .16, .765 + i * .026), .062 - i * .008, .014, mat('FF7A00', .25, coat=.8)) for i in range(3)]; rod((-.9, -.24, .75), (-.9, -.24, .95), .045, mat('4A1E12', .15, coat=1), None, .055)
    plate((.62, -.12, .75), .23)
    for i, (f, dx, dy, dz) in enumerate(((broccoli(1.2), -.08, .03, .14), (fruit('E5383B', .06), .07, -.08, .07), (broccoli(1.1), .06, .08, .14), (carrot(), -.02, -.11, .05), (fruit('E5383B', .055), .13, .02, .07))): f.location = (.62 + dx, -.12 + dy, .75 + dz); f.rotation_euler = (0, 1.4 if i == 3 else 0, .4)
    a = fruit('6CBF3A', .085); a.location = (.92, .16, .83); a = fruit('E5383B', .085); a.location = (.8, .22, .83)
    Y = mat('FFC400', .3, emit=.4, coat=.5); qs = []
    for i, (x, z, s) in enumerate(((-.62, 1.3, .54), (.62, 1.3, .54), (0, 1.8, .42))): e = empty((x, .1, z)); q = txt('?', (0, 0, -.15), s, [mat('FF4B3E', .3, emit=.4, coat=.5), mat('22B86A', .3, emit=.4, coat=.5), Y][i], par=e, ex=.03); pop(e, .12 + i * .28); qs.append(e)
    def u(t, p):
        for i, e in enumerate(qs): e.rotation_euler = (0, .16 * math.sin(t * 4 + i), .3 * math.sin(t * 2.6 + i)); e.location.z = (1.3, 1.3, 1.8)[i] + .03 * math.sin(t * 4 + i * 2)
        M['head'].rotation_euler = (.2, 0, .55 * math.sin(t * 3.1 - .4))
    anim.append(u); light('AREA', (.3, -2.2, 2.2), (0, .4, 1), 34, 1.6, 'FFE8CC')
    shot((-.18, -2.9, 1.66), (.12, -2.55, 1.56), (0, .3, 1.2), (0, .3, 1.24), 47, 5, (0, .4, 1.2))
elif name == 'camp':
    outside(); box((0, -2, -.004), (4, 12, .02), mat('E9D3AC', .9), bev=0); [tree(*q) for q in ((-3.3, 3.6, 1.3), (3.4, 3.2, 1.4), (-4.6, 1.2, 1.1), (4.9, 1, 1.2), (.8, 6, 1.7), (-1.7, 6.6, 1.5))]
    mr = mat('8C1C3C', .6); gd = mat('F6B83C', .5); cr = mat('FFF4DE', .7)
    for a in (-1, 1): [rod((a * 1.75, y, 0), (a * 1.75, y, 2.25), .035, mat('E8ECF4', .3, .6)) for y in (.1, 2.2)]
    for i in range(10): x = -1.8 + i * .4; m = mr if i % 2 == 0 else cr; box((x, .75, 2.62), (.4, 1.72, .03), m, bev=0, rot=(math.radians(26), 0, 0)); box((x, 1.95, 2.62), (.4, 1.2, .03), m, bev=0, rot=(math.radians(-30), 0, 0)); sph((x, -.03, 2.2), .2, m, None, (1, .12, .75))
    box((0, -.08, 1.92), (3.5, .04, .6), mr, bev=.01); txt('DIABETES AWARENESS', (0, -.11, 1.95), .27, mat('FFFFFF', .5, emit=.5), ex=.006); txt('& NUTRITION CAMP', (0, -.11, 1.71), .235, mat('FFD34D', .5, emit=.5), ex=.006)
    box((0, 1.0, .72), (2.2, .6, .05), WOOD, bev=.02); box((0, .72, .38), (2.16, .03, .66), cr, bev=.005); box((0, .7, .45), (.9, .02, .22), gd, bev=.005); txt('WELCOME', (0, .685, .4), .13, mr, ex=.003)
    person((-.5, 1.62, 0), 0, '8C1C3C', 2, True, True, True, hands=[(-.2, -.4, .8), (.2, -.42, .85)], ph=.4); person((.5, 1.62, 0), 0, '2F8F83', 0, False, True, True, ph=2)
    for i, x in enumerate((-.75, -.5, .75)): f = fruit(('E5383B', '6CBF3A', 'FF9F1C')[i], .07); f.location = (x * 1.2, .85, .81)
    v = [person((x, 0, 0), math.pi, c, s, g, True, False, walk=True, ph=q, legs=l) for x, c, s, g, q, l in ((-1.15, 'F2994A', 3, True, 0, '7A3B69'), (1.2, '4C7DFF', 1, False, 1.8, '2C3350'))]
    def go(t, p):
        for i, q in enumerate(v): q['e'].location.y = -2.1 + .95 * t - i * .25; a = math.sin(t * 6.6 + (0, 1.8)[i]); [reach(q, k, (s * .23, -.05 + .2 * a * s, .95)) for k, s in enumerate((-1, 1))]
    anim.append(go); cs = ['FF5D5D', 'FFD400', '2EC58D', '4C7DFF', 'FF9F1C']
    for i in range(17):
        x = -2.4 + i * .3; o = rod((x, -.35, 2.92 - .16 * math.sin(math.pi * i / 16)), (x, -.35, 2.74 - .16 * math.sin(math.pi * i / 16)), .085, mat(cs[i % 5], .6), None, .001); anim.append(lambda t, p, o=o, i=i: setattr(o, 'rotation_euler', (math.pi + .25 * math.sin(t * 5 + i), 0, 0)))
    light('AREA', (0, -1.5, 2.6), (0, 1.4, 1), 60, 2, 'FFF0DA'); shot((-.5, -5.6, 1.75), (.25, -4.5, 1.65), (0, .6, 1.4), (0, .8, 1.42), 38, 8, (0, .3, 1.5))
elif name == 'meter':
    box((0, 0, .7), (3.4, 2, .06), WOOD, bev=.02); box((0, 5, 1), (14, .1, 8), mat('FFD9B0', .8), bev=0); [sph((-2.2 + i * 1.1, 4, 1.3 + .4 * (i % 2)), .5, mat(['7CC576', '5FB35F'][i % 2], .9)) for i in range(5)]
    G = empty((-.36, -.08, .735), .16); G.scale = (1.25,) * 3; wh = mat('F8FAFF', .25, coat=.7); box((0, 0, .035), (.36, .56, .07), wh, G, .06); box((0, .1, .07), (.29, .24, .012), mat('17323A', .2, coat=1), G, .02); tq = mat('35F0C0', .4, emit=4)
    hcu = lambda s, m, par, ex=.003: (lambda cu: (setattr(cu, 'dimensions', '2D'), setattr(cu, 'fill_mode', 'BOTH'), setattr(cu, 'extrude', ex), cu)[-1])(bpy.data.curves.new('h', 'CURVE'))
    def heart(s, p, m, par, ex=.003, rot=(0, 0, 0)):
        cu = hcu(s, m, par, ex); sp = cu.splines.new('POLY'); sp.points.add(47); sp.use_cyclic_u = True
        for j in range(48): a = j / 48 * 2 * math.pi; sp.points[j].co = (s * math.sin(a) ** 3, s * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16, 0, 1)
        o = bpy.data.objects.new('h', cu); sc.collection.objects.link(o); o.location = p; o.rotation_euler = rot; o.parent = par; cu.materials.append(m); return o
    H = heart(.055, (0, .1, .079), tq, G); anim.append(lambda t, p: setattr(H, 'scale', (1 + .16 * abs(math.sin(t * 5)),) * 3))
    for i in range(3): d = sph(((i - 1) * .04, .005, .078), .008, tq, G); anim.append(lambda t, p, d=d, i=i: setattr(d, 'scale', (.5 + .8 * max(0, math.sin(t * 7 - i)),) * 3))
    rod((0, -.12, .068), (0, -.12, .08), .05, mat('FF7A3D', .3, coat=.6), G); [rod((a * .1, -.13, .068), (a * .1, -.13, .076), .026, mat('C9D3E4', .4), G) for a in (-1, 1)]; box((0, -.35, .035), (.05, .16, .008), mat('F2F4FA', .4), G, .002); box((0, -.42, .04), (.03, .025, .002), mat('E5383B', .3), G, 0)
    N2 = empty((.52, .3, .735), -.14); box((0, 0, .012), (.62, .74, .024), mat('8C1C3C', .5), N2, .012); box((.01, 0, .026), (.57, .7, .01), W, N2, .003); txt('DAILY PLAN', (0, .24, .034), .075, mat('8C1C3C', .5), (0, 0, 0), N2, .001)
    for i, s in enumerate(('FOOD', 'WALK', 'WATER', 'SLEEP')):
        y = .12 - i * .125; box((-.2, y + .02, .033), (.06, .06, .004), mat('D9DEEA', .6), N2, .001); txt(s, (-.13, y, .034), .065, mat('33405E', .5), (0, 0, 0), N2, .001, 'LEFT'); T = empty((-.2, y + .02, .04)); T.parent = N2; gm = mat('12A862', .4, emit=.5); rod((-.025, .005, 0), (-.005, -.02, 0), .009, gm, T); rod((-.005, -.02, 0), (.04, .04, 0), .009, gm, T); pop(T, .4 + i * .3)
    a = fruit('6CBF3A', .13); a.location = (-.66, .5, .85); rod((-.98, .15, .73), (-.98, .15, 1.05), .08, mat('BFE8FF', .05, alpha=.45, coat=1), None, .095); rod((-.98, .15, .74), (-.98, .15, .96), .072, mat('8AD1FF', .05, alpha=.6), None, .085)
    light('SUN', (-3, 1.5, 4), (0, 0, .7), 3.4, col='FFE6BD', ang=.06); light('AREA', (1.6, -1.6, 2.6), (0, 0, .7), 34, 1.8)
    shot((-.25, -1.25, 2.05), (.14, -1.05, 1.9), (.0, .0, .74), (.0, .03, .74), 38, 8, (0, 0, .76))
elif name == 'walk':
    outside(); box((0, 0, 0), (2.5, 60, .02), mat('E3C79C', .9), bev=0); [box((s * 1.28, 0, .03), (.09, 60, .07), mat('F4EDE0', .7), bev=0) for s in (-1, 1)]
    for i in range(16): s = -1 if i % 2 else 1; tree(s * (2.5 + .7 * ((i * 7) % 3)), 9 - i * 1.25 + 1, 1.0 + .13 * ((i * 5) % 4)); bush(s * 1.72, 8.4 - i * 1.2, .24)
    [sph((random.choice((-1, 1)) * random.uniform(1.45, 2.3), random.uniform(-9, 8), .06), .045, mat(random.choice(('FF5D8F', 'FFD400', 'FFFFFF')), .6)) for i in range(90)]
    for y in (3.2, -3): box((-1.75, y, .42), (.4, 1.2, .05), WOOD); box((-1.94, y, .72), (.05, 1.2, .3), WOOD); [box((-1.75, y + a, .2), (.36, .06, .4), LEG) for a in (-.5, .5)]
    v = [person((x, 0, 0), 0, c, s, g, True, False, walk=True, ph=q, legs=l) for x, c, s, g, q, l in ((-.42, 'E8447A', 2, True, 0, '3A2F5B'), (.42, '2EA8E0', 1, False, .5, '2C3350'))]; band = mat('FFD34D', .6)
    def go(t, p):
        for i, q in enumerate(v): q['e'].location.y = 1.9 - 1.5 * t; q['e'].location.z = .03 + .025 * abs(math.sin(t * 6.6 + .5 * i)); a = math.sin(t * 6.6 + .5 * i); [reach(q, k, (s * .24, -.16 - .2 * a * s, 1.0 + .06 * a * s)) for k, s in enumerate((-1, 1))]
    anim.append(go); D = N / 30
    shot((-.3, -1.6, 1.3), (.25, -1.5 - 1.5 * D, 1.2), (0, 1.9, 1.02), (0, 1.9 - 1.5 * D, 1.02), 33, 3.2); light('SUN', (3, -6, 3), (0, 0, 0), 1.2, col='FFFFFF')
elif name == 'basket':
    room(wall='CFE8C9', board=False); sunny(); shelf(1.9, 2.75); pots(-1.9, 2.3); box((0, .1, .72), (2.6, 1.1, .06), WOOD, bev=.02); wk2 = mat('C98A45', .7); wk3 = mat('A96C2E', .7); B = empty((0, .05, .75))
    for i in range(9): tor((0, 0, .02 + i * .034), .27 + .013 * i, .021, wk2 if i % 2 else wk3, B)
    [rod((.27 * math.cos(a), .27 * math.sin(a), 0), (.385 * math.cos(a), .385 * math.sin(a), .31), .013, wk3, B) for a in [j * math.pi / 9 for j in range(18)]]; rod((0, 0, 0), (0, 0, .03), .28, wk3, B); tor((0, 0, .31), .385, .03, wk2, B)
    items = [(fruit('E5383B', .1), -.17, -.1, .3, 0), (bottlegourd(), .2, .12, .42, .5), (broccoli(2.2), 0, .13, .4, 0), (fruit('FF9F1C', .1), .12, -.18, .33, 0), (carrot(None, 1.5), -.24, .12, .52, -.5), (carrot(None, 1.4), -.13, .2, .55, -.2), (fruit('6CBF3A', .105), -.03, -.12, .43, 0), (fruit('8E44AD', .085), .24, -.05, .4, 0), (broccoli(1.8), -.2, .02, .46, .2), (fruit('F6D32D', .07), .06, .0, .52, 0)]
    L = N / 30
    for i, (o, x, y, z, r) in enumerate(items):
        def fall(t, p, o=o, x=x, y=y, z=z, r=r, i=i):
            q = (t - i * L * .072) / .34; h = 1.9 * (1 - q * q) if q < 1 else .14 * max(0, math.sin((q - 1) * 5)) * math.exp(-(q - 1) * 2.4); o.location = (x * (1 if q > 1 else .7 + .3 * max(0, q)), .05 + y, .75 + z + max(0, h)); s = max(0, 1 - q); o.rotation_euler = (s * 3, r + s * 2, i)
        anim.append(fall)
    anim.append(lambda t, p: setattr(B, 'scale', (1, 1, 1 - .025 * abs(math.sin(t * 13)) * (t < L * .8))))
    for x, y, c in ((-.85, -.1, 'E5383B'), (-.68, -.22, 'FF9F1C'), (.8, -.12, '6CBF3A')): f = fruit(c, .085); f.location = (x, y, .83)
    rod((.95, .3, .75), (.95, .3, 1.1), .085, mat('BFE8FF', .05, alpha=.4, coat=1), None, .1); rod((.95, .3, .76), (.95, .3, 1.02), .076, mat('7FCB4F', .2, alpha=.9), None, .092); light('AREA', (.4, -2, 2.4), (0, 0, 1), 36, 1.5, 'FFF0DA')
    shot((-.4, -2.35, 1.72), (.2, -1.95, 1.62), (0, .05, 1.0), (0, .05, 1.0), 37, 5, (0, -.1, 1.05))
elif name == 'map':
    outside(); box((0, 0, 0), (9, 9, .04), mat('DDF0C8', .9), bev=0); rd = mat('FFFFFF', .7); yl = mat('FFD34D', .7)
    for x in (-3.2, -1.9, -.55, .85, 2.2, 3.4): box((x, 0, .025), (.2, 9, .02), yl if x == .85 else rd, bev=0)
    for y in (-2.9, -1.6, -.3, 1.0, 2.3, 3.5): box((0, y, .026), (9, .2, .02), yl if y == -.3 else rd, bev=0)
    rv = empty((0, 0, 0)); cu = bpy.data.curves.new('r', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .2; sp = cu.splines.new('POLY'); sp.points.add(40)
    for j in range(41): sp.points[j].co = (-4.6 + j * .23, 3.0 - .25 * math.sin(j * .3) - j * .012, -.13, 1)
    ro = bpy.data.objects.new('r', cu); sc.collection.objects.link(ro); cu.materials.append(mat('6CC5F2', .15, coat=1)); ro.location.z = .02
    xs = (-3.9, -2.55, -1.22, .15, 1.52, 2.8); ys = (-3.5, -2.25, -.95, .35, 1.65)
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            if (i, j) == (3, 2): continue
            for a in (-1, 1):
                for b in (-1, 1):
                    if random.random() < .2: sph((x + a * .27, y + b * .25, .2), .17, mat('5FB35F', .9)); continue
                    h = random.uniform(.25, .75) if y > -2 or abs(x + a * .27 - .15) > 1.6 else random.uniform(.08, .14); box((x + a * .27, y + b * .25, h / 2), (.4, .38, h), mat(random.choice(('FFE7C7', 'FFD1B0', 'F7F3EC', 'CFE0F7', 'F9C9CF')), .7), bev=.03); box((x + a * .27, y + b * .25, h + .01), (.3, .28, .04), mat(random.choice(('E07A5F', '8C1C3C', 'F2A65A')), .7), bev=.01)
    P = empty((.15, -.95, 0)); R = mat('E5203B', .2, coat=1); sph((0, 0, 1.12), .4, R, P); rod((0, 0, .03), (0, 0, .97), .004, R, P, .375); sph((0, -.26, 1.18), .2, W, P, (1, .9, 1))
    def dr(t, p): q = t / .38; h = 3.4 * (1 - q * q) if q < 1 else .3 * abs(math.sin((q - 1) * 3.6)) * math.exp(-(q - 1) * 1.7); P.location.z = h; k = 1 - .14 * math.exp(-((q - 1.03) * 9) ** 2); P.scale = (2 - k, 2 - k, k)
    anim.append(dr); rg = [tor((.15, -.95, .05), 1, .022, mat('E5203B', .5, emit=.8)) for i in range(2)]
    anim.append(lambda t, p: [setattr(o, 'scale', ((lambda q: (.01,) * 3 if q <= 0 else (.95 * (q % 1) + .05,) * 2 + (1 - q % 1,))((t - .4 - i * .4) / .8))) for i, o in enumerate(rg)])
    S = empty((.15, -1.62, .1)); box((0, 0, .3), (2.2, .08, .5), mat('8C1C3C', .5), S, .06); txt('SAIDAPET', (0, -.05, .175), .36, mat('FFFFFF', .4, emit=.8), par=S, ex=.01); pop(S, .55)
    light('AREA', (.2, -4, 3), (0, -1, .6), 60, 2); shot((-1.2, -4.7, 4.6), (-.1, -4.2, 4.0), (.12, -.75, .3), (.15, -.8, .4), 38, 8)

r = sc.render; r.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = 4; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .06; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_prefilter = 'FAST'; cy.denoising_quality = 'FAST'
cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transparent_max_bounces = 6; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4
r.use_persistent_data = True; r.threads_mode = 'FIXED'; r.threads = max(1, 4 // wn); r.resolution_x, r.resolution_y = 720, 734; r.film_transparent = False
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'; sc.view_settings.exposure = .2
r.image_settings.file_format = 'PNG'; r.image_settings.compression = 10
for f in only or [f for f in range(N) if f % wn == wk]:
    t = f / 30; [a(t, f / max(1, N - 1)) for a in anim]; r.filepath = f'{out}/{f:04d}.png'; bpy.ops.render.render(write_still=True)
