"""Drunk-Story 3 „You're drunk and get the hiccups“ (Blender/bpy, Cycles CPU).

  python3 szene.py <ausgabe-ordner> [start end] [--still T ...]
Frames 540×960, 24 fps. Jede Szene ist eine Funktion der Zeit (keine Keyframes).
"""
import math
import sys

import bpy

FPS = 24
DAUER = 68.4
args = [a for a in sys.argv[1:]]
out = args[0]
stills = []
if "--still" in args:
    stills = [float(x) for x in args[args.index("--still") + 1:]]
    args = args[:args.index("--still")]
f0, f1 = (int(args[1]), int(args[2])) if len(args) > 2 else (0, int(DAUER * FPS) - 1)
SAMPLES = 8

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 432, 768
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 2
sc.cycles.diffuse_bounces = 1
sc.cycles.glossy_bounces = 1
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "Medium High Contrast"
sc.render.use_persistent_data = True
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = 0.05
sc.render.image_settings.file_format = "PNG"

world = bpy.data.worlds.new("W")
sc.world = world
world.use_nodes = True
BG = world.node_tree.nodes["Background"]

# ---------------------------------------------------------------- Hilfen
MATS = {}


def mat(name, rgb, rough=0.55, metal=0.0, emit=0.0, alpha=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
    MATS[name] = m
    return m


def M(name):
    return MATS[name]


for k, v in {
    "asphalt": ((0.05, 0.05, 0.06), 0.9), "walk": ((0.32, 0.32, 0.34), 0.85), "line": ((0.85, 0.8, 0.5), 0.7),
    "wallA": ((0.55, 0.36, 0.28), 0.85), "wallB": ((0.42, 0.45, 0.52), 0.85), "wallC": ((0.62, 0.55, 0.45), 0.85),
    "shop": ((0.82, 0.72, 0.55), 0.8), "roof": ((0.22, 0.22, 0.24), 0.9), "brick": ((0.6, 0.25, 0.17), 0.85),
    "shutter": ((0.55, 0.57, 0.6), 0.5, 0.6), "shutterL": ((0.4, 0.42, 0.45), 0.5, 0.6),
    "pipe": ((0.25, 0.27, 0.3), 0.4, 0.8), "white": ((0.92, 0.92, 0.9), 0.5), "black": ((0.015, 0.015, 0.015), 0.35),
    "red": ((0.85, 0.08, 0.06), 0.5), "pole": ((0.12, 0.12, 0.13), 0.4, 0.7),
    "skinG": ((0.93, 0.66, 0.5), 0.5), "hoodie": ((0.95, 0.68, 0.08), 0.75), "pantsG": ((0.2, 0.22, 0.27), 0.8),
    "hair": ((0.85, 0.32, 0.06), 0.7), "shoe": ((0.9, 0.9, 0.9), 0.6), "cheek": ((0.95, 0.45, 0.42), 0.6),
    "navy": ((0.05, 0.08, 0.2), 0.7), "badge": ((0.95, 0.75, 0.2), 0.3, 1.0), "visor": ((0.02, 0.02, 0.03), 0.2),
    "apron": ((0.8, 0.12, 0.1), 0.7), "mous": ((0.06, 0.04, 0.03), 0.8),
    "pita": ((0.88, 0.7, 0.42), 0.7), "meat": ((0.45, 0.2, 0.08), 0.75), "lett": ((0.3, 0.7, 0.15), 0.6),
    "steel": ((0.55, 0.56, 0.58), 0.3, 1.0), "darksteel": ((0.12, 0.12, 0.13), 0.4, 0.8),
    "tile": ((0.86, 0.88, 0.86), 0.35), "wood": ((0.45, 0.28, 0.14), 0.6), "fridge": ((0.94, 0.95, 0.97), 0.3),
    "ice": ((0.7, 0.88, 1.0), 0.1), "door": ((0.35, 0.22, 0.12), 0.6), "leaf": ((0.12, 0.3, 0.12), 0.85),
    "grass": ((0.15, 0.35, 0.12), 0.9),
}.items():
    mat(k, *v)
mat("winOn", (1.0, 0.78, 0.38), emit=3.0)
mat("winOff", (0.07, 0.08, 0.12), rough=0.15)
mat("lamp", (1.0, 0.85, 0.55), emit=12.0)
mat("signTxt", (1.0, 0.55, 0.1), emit=6.0)
mat("signBg", (0.08, 0.06, 0.05), rough=0.6)
mat("closedTxt", (0.9, 0.05, 0.05), rough=0.5)
mat("flame", (1.0, 0.45, 0.05), emit=14.0)
mat("moon", (1.0, 0.97, 0.88), emit=6.0)
mat("smoke", (0.75, 0.75, 0.78), rough=0.9, alpha=0.55)
mat("menu", (0.1, 0.1, 0.1), rough=0.8)
mat("menuTxt", (1.0, 0.9, 0.3), emit=3.0)
mat("qmark", (1.0, 0.85, 0.1), emit=2.0)
mat("shopWin", (0.07, 0.08, 0.12), rough=0.15, emit=0.0001)
mat("catfur", (0.22, 0.22, 0.25), 0.8)
mat("catw", (0.92, 0.92, 0.9), 0.8)
mat("cateye", (0.45, 0.95, 0.2), 0.2, emit=0.6)
mat("pink", (1.0, 0.5, 0.6), 0.5)
for m in (M("smoke"),):
    m.blend_method = "BLEND" if hasattr(m, "blend_method") else None

for k, v in {"houseW": ((0.5, 0.62, 0.72), 0.85), "trim": ((0.95, 0.95, 0.92), 0.5), "doorG": ((0.1, 0.36, 0.22), 0.45),
             "flap": ((0.25, 0.27, 0.3), 0.35), "floorW": ((0.55, 0.36, 0.2), 0.5), "rug": ((0.7, 0.15, 0.15), 0.9),
             "fireRed": ((0.8, 0.05, 0.03), 0.3), "firecoat": ((0.3, 0.26, 0.16), 0.8), "dogfur": ((0.72, 0.46, 0.2), 0.8),
             "sawO": ((0.95, 0.45, 0.05), 0.4), "gold": ((0.95, 0.72, 0.25), 0.25, 1.0), "bedB": ((0.2, 0.35, 0.75), 0.85),
             "wallP": ((0.93, 0.85, 0.7), 0.85), "chrome": ((0.8, 0.8, 0.82), 0.2, 1.0), "tire": ((0.03, 0.03, 0.03), 0.9),
             "pyj": ((0.55, 0.7, 0.95), 0.8), "coat": ((0.45, 0.3, 0.2), 0.8)}.items():
    mat(k, *v)
mat("stripe", (0.95, 1.0, 0.35), 0.4, emit=0.4)
mat("spark", (1.0, 0.55, 0.1), emit=8.0)
mat("cutGlow", (1.0, 0.4, 0.05), emit=5.0)
mat("glass", (0.6, 0.8, 1.0), 0.05, alpha=0.35)
mat("lightR", (1.0, 0.05, 0.05), emit=0.01)
mat("lightB", (0.1, 0.3, 1.0), emit=0.01)
mat("screen", (0.8, 0.9, 1.0), emit=3.0)
for i in range(3):
    mm = mat(f"winW{i}", (0.07, 0.08, 0.12), rough=0.15, emit=0.0001)
    mm.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1.0, 0.78, 0.38, 1)

cube = bpy.ops.mesh.primitive_cube_add
sph = bpy.ops.mesh.primitive_uv_sphere_add
cyl = bpy.ops.mesh.primitive_cylinder_add
cone = bpy.ops.mesh.primitive_cone_add
COL = sc.collection


def obj(op, m, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), smooth=True, bevel=0.0, parent=None, **kw):
    if op is sph:
        kw.setdefault("segments", 28)
        kw.setdefault("ring_count", 14)
    if op is cyl or op is cone:
        kw.setdefault("vertices", 24)
    op(location=loc, rotation=rot, **kw)
    o = bpy.context.object
    o.scale = scale
    o.data.materials.append(M(m) if isinstance(m, str) else m)
    if smooth:
        bpy.ops.object.shade_smooth()
    if bevel:
        mod = o.modifiers.new("b", "BEVEL")
        mod.width, mod.segments = bevel, 3
    if parent:
        o.parent = parent
    return o


def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None)
    COL.objects.link(e)
    e.location = loc
    if parent:
        e.parent = parent
    return e


def text(body, m, loc, size, rot=(math.radians(90), 0, 0), extrude=0.03, parent=None):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    o = bpy.context.object
    o.data.body = body
    o.data.size = size
    o.data.extrude = extrude
    o.data.align_x = "CENTER"
    o.data.align_y = "CENTER"
    o.data.materials.append(M(m))
    if parent:
        o.parent = parent
    return o


def hsh(*v):
    x = math.sin(sum(a * b for a, b in zip(v, (12.9898, 78.233, 37.719, 4.581))) ) * 43758.5453
    return x - math.floor(x)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def eout(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def lerp(a, b, x):
    return a + (b - a) * x


def lerp3(a, b, x):
    return tuple(lerp(p, q, x) for p, q in zip(a, b))


def back(x, s=1.7):
    x = clamp(x)
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


R = math.radians

# ---------------------------------------------------------------- Figuren
CHARS = []


def spiral_obj(name, parent, loc, r0=0.004, r1=0.062, turns=3.2, depth=0.0058):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = depth
    cu.bevel_resolution = 2
    spl = cu.splines.new("POLY")
    n = 70
    spl.points.add(n - 1)
    for i in range(n):
        f = i / (n - 1)
        th = f * turns * math.tau
        r = r0 + (r1 - r0) * f
        spl.points[i].co = (r * math.cos(th), r * math.sin(th), 0, 1)
    o = bpy.data.objects.new(name, cu)
    COL.objects.link(o)
    o.data.materials.append(M("black"))
    o.parent = parent
    o.location = loc
    o.rotation_mode = "ZXY"
    o.rotation_euler = (R(90), 0, 0)
    return o


class Char:
    def __init__(self, name, skin, shirt, pants, hair="none", hair_m="hair", cop=False, apron=False,
                 mustache=False, scale=1.0, cheeks=False, fire=False, hood=False, spiral=False):
        self.name = name
        self.objs = []
        self.skin = mat(f"{name}_skin", skin)
        self.skin_base = skin
        a = self.objs.append
        self.root = empty(name)
        r = self.root
        r.scale = (scale,) * 3
        self.base_scale = scale
        self.hips = empty(name + "_hips", (0, 0, 0.72), r)
        self.torso = empty(name + "_torso", (0, 0, 0), self.hips)
        a(obj(cube, shirt, (0, 0, 0.34), (0.31, 0.21, 0.36), parent=self.torso, bevel=0.12, smooth=True))
        if apron:
            a(obj(cube, "white", (0, -0.2, 0.22), (0.25, 0.03, 0.3), parent=self.torso, bevel=0.02))
        if fire:
            for z in (0.12, 0.46):
                a(obj(cube, "stripe", (0, 0, z), (0.32, 0.22, 0.03), parent=self.torso, bevel=0.01))
        if hood:
            a(obj(sph, shirt, (0, 0.17, 0.68), (0.27, 0.15, 0.11), parent=self.torso))
        if cop:
            a(obj(cyl, "badge", (0.14, -0.215, 0.5), (0.05, 0.05, 0.01), (R(90), 0, 0), parent=self.torso))
            a(obj(cube, "black", (0, 0, 0.04), (0.32, 0.22, 0.04), parent=self.torso, bevel=0.02))
        # Beine
        self.legs = []
        for sx in (-1, 1):
            p = empty(f"{name}_leg{sx}", (0.15 * sx, 0, 0.72), r)
            a(obj(cyl, pants, (0, 0, -0.34), (0.11, 0.11, 0.34), parent=p))
            a(obj(sph, "shoe" if not (cop or fire) else "black", (0, -0.06, -0.69), (0.13, 0.19, 0.08), parent=p))
            self.legs.append(p)
        # Arme
        self.arms = []
        self.hands = []
        for sx in (-1, 1):
            p = empty(f"{name}_arm{sx}", (0.36 * sx, 0, 0.6), self.torso)
            a(obj(cyl, shirt, (0, 0, -0.27), (0.085, 0.085, 0.28), parent=p))
            h = empty(f"{name}_hand{sx}", (0, 0, -0.6), p)
            a(obj(sph, self.skin, (0, 0, 0), (0.1, 0.1, 0.1), parent=h))
            self.arms.append(p)
            self.hands.append(h)
        # Kopf
        self.head = empty(name + "_head", (0, 0, 0.7), self.torso)
        hd = self.head
        a(obj(sph, self.skin, (0, 0, 0.33), (0.34, 0.32, 0.34), parent=hd, segments=40, ring_count=20))
        for sx in (-1, 1):
            a(obj(sph, self.skin, (0.33 * sx, 0, 0.32), (0.06, 0.04, 0.08), parent=hd))
        a(obj(sph, self.skin, (0, -0.33, 0.29), (0.075, 0.085, 0.075), parent=hd))
        self.eyes, self.pupils, self.brows, self.cheeks = [], [], [], []
        for sx in (-1, 1):
            e = obj(sph, "white", (0.115 * sx, -0.285, 0.4), (0.075, 0.05, 0.085), parent=hd)
            pu = obj(sph, "black", (0.115 * sx, -0.325, 0.4), (0.035, 0.02, 0.04), parent=hd)
            b = obj(cube, "black" if hair != "ginger" else "hair", (0.12 * sx, -0.3, 0.52), (0.075, 0.02, 0.018), parent=hd, bevel=0.01)
            a(e); a(pu); a(b)
            self.eyes.append(e); self.pupils.append(pu); self.brows.append(b)
            if cheeks:
                ck = obj(sph, "cheek", (0.2 * sx, -0.27, 0.25), (0.06, 0.03, 0.04), parent=hd)
                a(ck)
                self.cheeks.append(ck)
        self.mouth = obj(sph, "black", (0, -0.3, 0.17), (0.09, 0.03, 0.025), parent=hd)
        a(self.mouth)
        self.spirals = [spiral_obj(f"{name}_sp{sx}", hd, (0.115 * sx, -0.342, 0.4)) for sx in (-1, 1)] if spiral else []
        if mustache:
            a(obj(sph, "mous", (0, -0.33, 0.215), (0.13, 0.04, 0.035), (0, R(0), 0), parent=hd))
        if hair == "ginger":
            for i, (th, ph) in enumerate([(0, 0), (40, 0), (40, 72), (40, 144), (40, 216), (40, 288), (70, 20), (70, 70),
                                          (70, 110), (70, 160), (70, 200), (70, 250), (70, 290), (70, 340), (90, 180), (90, 130), (90, 230)]):
                t, p = R(th), R(ph)
                x, y, z = math.sin(t) * math.sin(p), math.sin(t) * math.cos(p), math.cos(t)
                if y < -0.55 and th > 60:
                    continue
                a(obj(sph, "hair", (0.33 * x, 0.31 * y + 0.02, 0.36 + 0.31 * z), (0.13, 0.13, 0.12), parent=hd, segments=16, ring_count=8))
        elif hair == "short":
            a(obj(sph, hair_m, (0, 0.04, 0.39), (0.355, 0.33, 0.3), parent=hd, segments=32, ring_count=16))
        if cop:
            a(obj(cyl, "navy", (0, 0.02, 0.62), (0.3, 0.3, 0.09), parent=hd, vertices=32))
            a(obj(cyl, "navy", (0, 0.0, 0.72), (0.36, 0.34, 0.03), parent=hd, vertices=32))
            a(obj(cube, "visor", (0, -0.28, 0.55), (0.2, 0.1, 0.015), (R(-12), 0, 0), parent=hd, bevel=0.01))
            a(obj(cyl, "badge", (0, -0.31, 0.66), (0.04, 0.04, 0.01), (R(90), 0, 0), parent=hd))
        if fire:
            a(obj(sph, "fireRed", (0, 0.02, 0.52), (0.37, 0.37, 0.32), parent=hd))
            a(obj(cyl, "fireRed", (0, 0.07, 0.5), (0.42, 0.5, 0.02), parent=hd, vertices=32))
            a(obj(cube, "badge", (0, -0.36, 0.62), (0.08, 0.02, 0.09), parent=hd, bevel=0.01))
        # Kochmütze (erst später sichtbar)
        self.hat = [obj(cyl, "white", (0, 0, 0.7), (0.24, 0.24, 0.12), parent=hd, vertices=32),
                    obj(sph, "white", (0, 0, 0.92), (0.33, 0.33, 0.2), parent=hd)]
        a(self.hat[0]); a(self.hat[1])
        self.kebab = []
        h = self.hands[1]
        k = [obj(cone, "pita", (0, -0.02, 0.12), (0.1, 0.1, 0.22), (R(180), 0, 0), parent=h),
             obj(sph, "meat", (0, -0.02, 0.27), (0.085, 0.085, 0.06), parent=h),
             obj(sph, "lett", (0.02, -0.04, 0.32), (0.06, 0.06, 0.04), parent=h)]
        self.kebab = k
        for o in k:
            a(o)
        CHARS.append(self)
        self.reset()

    def show(self, v):
        for o in self.objs:
            o.hide_render = not v
        if v:
            for o in self.hat:
                o.hide_render = not self.hat_on
            for o in self.kebab:
                o.hide_render = not self.kebab_on

    def reset(self):
        self.hat_on = False
        self.kebab_on = False
        self.visible = False
        self.hat[0].scale = (0.24, 0.24, 0.12)
        self.hat[1].scale = (0.33, 0.33, 0.2)
        self.pose(visible=False)

    def pose(self, loc=(0, 0, 0), pitch=0.0, face=0.0, lean=0.0, tilt=0.0, nod=0.0, turn=0.0, htilt=0.0,
             arms=((0, 8), (0, 8)), legs=(0, 0), mouth="smile", brows=0.0, look=(0, 0), eye=1.0,
             skin=None, squash=1.0, hat=None, kebab=None, kebab_bite=0.0, visible=True, hip_z=0.72, sit=False,
             spiral=False, spin=0.0, puff=0.0):
        r = self.root
        r.location = loc
        r.rotation_euler = (pitch, tilt, face)
        s = self.base_scale
        r.scale = (s / math.sqrt(squash), s / math.sqrt(squash), s * squash)
        self.hips.location = (0, 0, hip_z)
        self.torso.rotation_euler = (R(lean), 0, 0)
        self.head.rotation_euler = (R(nod), R(htilt), R(turn))
        for i, (p, (fw, sd)) in enumerate(zip(self.arms, arms)):
            p.rotation_euler = (R(-fw), R(sd if i == 0 else -sd), 0)
        for p, fw in zip(self.legs, legs):
            p.rotation_euler = (R(-fw), 0, 0)
            p.location.z = hip_z
        ms = {"smile": (0.1, 0.03, 0.022), "line": (0.07, 0.03, 0.012), "open": (0.07, 0.035, 0.07),
              "wide": (0.12, 0.035, 0.06), "o": (0.045, 0.035, 0.05), "frown": (0.08, 0.03, 0.015)}[mouth]
        self.mouth.scale = ms
        self.mouth.location.z = 0.17 if mouth != "frown" else 0.15
        for i, b in enumerate(self.brows):
            sx = -1 if i == 0 else 1
            b.rotation_euler = (0, R(brows * sx), 0)
            b.location.z = 0.52 + (0.03 if abs(brows) > 12 and brows > 0 else 0)
        for i, (e, pu) in enumerate(zip(self.eyes, self.pupils)):
            sx = -1 if i == 0 else 1
            e.scale = (0.075 * min(eye, 1.25), 0.05, 0.085 * eye)
            pu.scale = (0.035, 0.02, 0.04 * min(eye, 1.1))
            pu.location = (0.115 * sx + look[0] * 0.03, -0.325, 0.4 + look[1] * 0.03)
        c = skin or self.skin_base
        self.skin.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*c, 1)
        if hat is not None:
            self.hat_on = hat
        if kebab is not None:
            self.kebab_on = kebab
        self.kebab[0].scale = (0.1, 0.1, 0.22 * (1 - kebab_bite))
        self.kebab[0].location.z = 0.12 - 0.11 * kebab_bite * 0
        for o in self.kebab[1:]:
            o.hide_render = (not self.kebab_on) or kebab_bite > 0.45
        self.visible = visible
        self.show(visible)
        if visible:
            for o in self.kebab[1:]:
                o.hide_render = (not self.kebab_on) or kebab_bite > 0.45
        sp = bool(self.spirals) and spiral
        for i, o in enumerate(self.spirals):
            o.hide_render = not (visible and sp)
            o.rotation_euler = (R(90), 0, spin * (1 if i else -1))
        if sp:
            for e in self.eyes:
                e.scale = (0.088, 0.05, 0.092)
            for pu in self.pupils:
                pu.hide_render = True
        for ck in self.cheeks:
            ck.scale = (0.06 * (1 + 1.3 * puff), 0.03 * (1 + 2.5 * puff), 0.04 * (1 + 1.0 * puff))
            ck.location.y = -0.27 - 0.05 * puff
        self.head.scale = (1 + 0.12 * puff, 1, 1)



from mathutils import Vector  # noqa: E402


def box(m, x0, x1, y0, y1, z0, z1, parent=None, bevel=0.0):
    return obj(cube, m, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), ((x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2),
               smooth=False, parent=parent, bevel=bevel)


def set_line(o, a, b, r=0.02):
    a, b = Vector(a), Vector(b)
    d = b - a
    o.location = (a + b) / 2
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = d.to_track_quat("Z", "Y")
    o.scale = (r, r, max(0.001, d.length / 2))
    o.hide_render = False


def hand_pos(c, i, off=(0, 0, 0)):
    bpy.context.view_layer.update()
    return c.hands[i].matrix_world @ Vector(off)


FZ0 = 0.12   # Gehweg-/Hausboden
DX = -0.9    # Tür-Mitte (x)

# ---------------------------------------------------------------- Straße
obj(cube, "asphalt", (0, -9, -0.05), (60, 6, 0.05), smooth=False)
for x in range(-30, 31, 4):
    obj(cube, "line", (x, -8.5, 0.002), (1.2, 0.07, 0.01), smooth=False)
obj(cube, "walk", (0, -1.5, 0.06), (60, 1.5, 0.06), smooth=False)
obj(cube, "walk", (0, -3.0, 0.05), (60, 0.08, 0.07), smooth=False)

# ---------------------------------------------------------------- Garys Haus (x -3..3, Front y=0)
box("houseW", -3, DX - 0.5, 0, 0.2, 0, 6.4)
box("houseW", DX + 0.5, 3, 0, 0.2, 0, 6.4)
box("houseW", DX - 0.5, DX + 0.5, 0, 0.2, FZ0 + 2.2, 6.4)
box("houseW", -3, 3, 4.8, 5.0, 0, 6.4)
box("houseW", -3, -2.8, 0, 5, 0, 6.4)
box("houseW", 2.8, 3, 0, 5, 0, 6.4)
box("roof", -3.1, 3.1, -0.1, 5.1, 6.4, 6.5)
for (x0, x1, y0, y1) in [(-3.1, 3.1, -0.1, 0.05), (-3.1, 3.1, 4.95, 5.1), (-3.1, -2.95, -0.1, 5.1), (2.95, 3.1, -0.1, 5.1)]:
    box("trim", x0, x1, y0, y1, 6.5, 6.75)
box("trim", -3.0, 3.0, -0.06, 0.0, 3.15, 3.3)          # Stockwerk-Leiste
box("brick", 1.2, 1.9, 2.5, 3.2, 6.5, 7.6)              # Schornstein
# innen: Flur
box("floorW", -2.8, 2.8, 0.2, 4.8, 0, FZ0)
box("wallP", -2.8, 2.8, 0.2, 4.8, 3.2, 3.3)
box("wallP", -2.8, 2.8, 4.74, 4.8, FZ0, 3.2)
box("wallP", -2.8, -2.74, 0.2, 4.8, FZ0, 3.2)
box("wallP", 2.74, 2.8, 0.2, 4.8, FZ0, 3.2)
box("wallP", -2.8, DX - 0.5, 0.2, 0.26, FZ0, 3.2)
box("wallP", DX + 0.5, 2.8, 0.2, 0.26, FZ0, 3.2)
box("wallP", DX - 0.5, DX + 0.5, 0.2, 0.26, FZ0 + 2.2, 3.2)
box("rug", DX - 0.6, DX + 0.6, 0.5, 2.6, FZ0, FZ0 + 0.01)
box("wood", -2.74, -2.7, 1.4, 2.4, 1.3, 2.1)             # Bild
box("bedB", -2.7, -2.69, 1.5, 2.3, 1.4, 2.0)
box("wood", 1.6, 2.6, 3.6, 4.7, FZ0, FZ0 + 0.9)           # Kommode
obj(cyl, "green" if "green" in MATS else "leaf", (2.3, 4.2, FZ0 + 1.2), (0.25, 0.25, 0.3))
for sx in (0.35, 0.6):
    obj(sph, "shoe", (DX + sx + 0.3, 0.9, FZ0 + 0.06), (0.1, 0.17, 0.07))
bpy.ops.object.light_add(type="POINT", location=(DX + 0.3, 2.2, 2.9))
HALL = bpy.context.object
HALL.data.energy = 130
HALL.data.color = (1.0, 0.8, 0.55)
HALL.data.shadow_soft_size = 0.5
# Türrahmen außen
box("trim", DX - 0.62, DX - 0.5, -0.05, 0.0, FZ0, FZ0 + 2.2)
box("trim", DX + 0.5, DX + 0.62, -0.05, 0.0, FZ0, FZ0 + 2.2)
box("trim", DX - 0.62, DX + 0.62, -0.05, 0.0, FZ0 + 2.2, FZ0 + 2.32)
# Tür (Gruppe, Ursprung = Unterkante Mitte)
DOOR = empty("door", (DX, 0.1, FZ0))
box("doorG", -0.5, 0.5, -0.05, 0.05, 0, 0.08, parent=DOOR)
box("doorG", -0.5, -0.3, -0.05, 0.05, 0.08, 0.64, parent=DOOR)
box("doorG", 0.3, 0.5, -0.05, 0.05, 0.08, 0.64, parent=DOOR)
box("doorG", -0.5, 0.5, -0.05, 0.05, 0.64, 2.2, parent=DOOR)
for sy in (-1, 1):
    box("trim", -0.38, 0.38, -0.06 * sy - 0.005, -0.06 * sy + 0.005, 1.0, 1.95, parent=DOOR)
    box("doorG", -0.33, 0.33, -0.065 * sy - 0.005, -0.065 * sy + 0.005, 1.05, 1.9, parent=DOOR)
    obj(sph, "badge", (0.38, -0.08 * sy, 1.05), (0.05, 0.05, 0.05), parent=DOOR)
    box("flap", -0.34, 0.34, -0.065 * sy - 0.01, -0.065 * sy + 0.01, 0.04, 0.08, parent=DOOR)
    box("flap", -0.34, 0.34, -0.065 * sy - 0.01, -0.065 * sy + 0.01, 0.64, 0.68, parent=DOOR)
    box("flap", -0.34, -0.3, -0.065 * sy - 0.01, -0.065 * sy + 0.01, 0.04, 0.68, parent=DOOR)
    box("flap", 0.3, 0.34, -0.065 * sy - 0.01, -0.065 * sy + 0.01, 0.04, 0.68, parent=DOOR)
text("7", "badge", (0, -0.08, 1.48), 0.32, parent=DOOR)
box("badge", -0.2, 0.2, -0.075, -0.06, 0.82, 0.87, parent=DOOR)
FLAP = empty("flapP", (0, 0, 0.64), DOOR)
box("flap", -0.29, 0.29, -0.012, 0.012, -0.55, 0, parent=FLAP)
# Fenster
def window(x, z, hw, hh, glass="winOff"):
    box("trim", x - hw - 0.08, x + hw + 0.08, -0.06, 0.0, z - hh - 0.08, z + hh + 0.08)
    g = box(glass, x - hw, x + hw, -0.09, -0.06, z - hh, z + hh)
    box("trim", x - hw - 0.15, x + hw + 0.15, -0.2, 0.0, z - hh - 0.14, z - hh - 0.08)
    box("trim", x - 0.02, x + 0.02, -0.1, -0.06, z - hh, z + hh)
    return g


window(1.5, FZ0 + 1.5, 0.55, 0.5)
window(-2.3, FZ0 + 1.5, 0.35, 0.5)
window(-1.6, 4.6, 0.5, 0.55)
BW = (1.4, 4.6)
BWG = box("winOff", BW[0] - 0.6, BW[0] + 0.6, -0.09, -0.06, BW[1] - 0.6, BW[1] + 0.6)
box("trim", BW[0] - 0.68, BW[0] + 0.68, -0.06, 0.0, BW[1] - 0.68, BW[1] + 0.68)
BWBARS = [box("trim", BW[0] - 0.02, BW[0] + 0.02, -0.1, -0.06, BW[1] - 0.6, BW[1] + 0.6),
          box("trim", BW[0] - 0.6, BW[0] + 0.6, -0.1, -0.06, BW[1] - 0.02, BW[1] + 0.02)]
BWHOLE = [box("black", BW[0] - 0.6, BW[0] + 0.6, -0.11, -0.09, BW[1] - 0.6, BW[1] + 0.6)]
for i in range(7):
    a = i / 7 * math.tau
    BWHOLE.append(obj(cone, "glass", (BW[0] + 0.55 * math.cos(a), -0.1, BW[1] + 0.55 * math.sin(a)),
                      (0.12, 0.12, 0.22), (R(90), 0, a + R(90)), smooth=False, vertices=3))
box("trim", BW[0] - 0.8, BW[0] + 0.8, -0.22, 0.0, BW[1] - 0.74, BW[1] - 0.68)
obj(sph, "lamp", (DX + 0.75, -0.12, FZ0 + 2.35), (0.08, 0.08, 0.1))
bpy.ops.object.light_add(type="POINT", location=(DX + 0.75, -0.45, FZ0 + 2.3))
PORCH = bpy.context.object
PORCH.data.energy = 70
PORCH.data.color = (1.0, 0.75, 0.45)
PORCH.data.shadow_soft_size = 0.2
box("walk", DX - 0.75, DX + 0.75, -0.45, 0.0, FZ0, FZ0 + 0.1)   # Stufe

# Nachbarhäuser
WAKE = []
for bi, (x, w, h, m) in enumerate([(-8.5, 2.6, 9, "wallB"), (-14.5, 3.0, 12, "wallA"), (7.2, 2.8, 8, "wallC"),
                                   (-20.5, 2.8, 10, "wallC"), (19.0, 3.0, 11, "wallA")]):
    obj(cube, m, (x, 3.0, h / 2), (w, 3.0, h / 2), smooth=False)
    nx = max(2, int(w * 2 / 1.3))
    for ix in range(nx):
        for iz in range(int((h - 1.5) / 1.6)):
            wx = x - w + (ix + 0.5) * (2 * w / nx)
            r = hsh(bi, ix, iz)
            mm = "winOn" if r > 0.85 else f"winW{int(r * 3) % 3}"
            obj(cube, mm, (wx, -0.02, 1.4 + iz * 1.6), (0.35, 0.03, 0.42), smooth=False)
WINON = M("winOn").node_tree.nodes["Principled BSDF"]
obj(cube, "walk", (6.4, -0.45, 3.0), (0.7, 0.45, 0.05), smooth=False)   # Balkon Nachbar
obj(cube, "pole", (6.4, -0.88, 3.3), (0.7, 0.02, 0.3), smooth=False)
obj(cube, "wallB", (4, 30, 18), (5, 4, 18), smooth=False)
for ix in range(8):
    for iz in range(20):
        if hsh(9, ix, iz) > 0.35:
            obj(cube, "winOn", (4 - 4.3 + ix * 1.23, 25.95, 2 + iz * 1.7), (0.4, 0.03, 0.5), smooth=False)
LAMPS = []
for x in (-6.6, 5.0):
    obj(cyl, "pole", (x, -2.6, 2.2), (0.06, 0.06, 2.2))
    obj(cube, "pole", (x, -2.3, 4.42), (0.04, 0.35, 0.04), smooth=False)
    obj(sph, "lamp", (x, -2.0, 4.32), (0.16, 0.16, 0.1))
    bpy.ops.object.light_add(type="POINT", location=(x, -2.0, 4.1))
    L = bpy.context.object
    L.data.energy = 300
    L.data.color = (1.0, 0.78, 0.5)
    L.data.shadow_soft_size = 0.4
    LAMPS.append(L)
moon = obj(sph, "moon", (-25, 70, 40), (3, 3, 3))
for x in (-11.5, 17.5):
    obj(cyl, "door", (x, -2.2, 0.9), (0.12, 0.12, 0.9))
    obj(sph, "leaf", (x, -2.2, 2.4), (1.0, 1.0, 1.1))
for x in (-2.6, 2.6):
    obj(sph, "leaf", (x, -0.45, FZ0 + 0.35), (0.45, 0.4, 0.4))


# ================================================================ NEU: Schluckauf-Welt
for k, v in {"carR": ((0.75, 0.1, 0.08), 0.35), "carB": ((0.1, 0.25, 0.65), 0.35), "carY": ((0.9, 0.7, 0.1), 0.35),
             "fence": ((0.6, 0.42, 0.25), 0.8), "plane": ((0.93, 0.94, 0.96), 0.35), "planeB": ((0.12, 0.3, 0.7), 0.4),
             "seat": ((0.15, 0.15, 0.18), 0.7), "heliR": ((0.85, 0.12, 0.1), 0.35), "pigeon": ((0.5, 0.52, 0.58), 0.8),
             "pigeonD": ((0.3, 0.32, 0.38), 0.8), "neck": ((0.3, 0.55, 0.45), 0.4, 0.4), "beak": ((0.2, 0.18, 0.18), 0.6),
             "orange": ((1.0, 0.5, 0.05), 0.4), "coffee": ((0.25, 0.12, 0.04), 0.2), "netM": ((0.95, 0.95, 0.9), 0.7),
             "bird": ((0.08, 0.08, 0.1), 0.7), "tower": ((0.35, 0.4, 0.5), 0.7), "ground": ((0.04, 0.04, 0.05), 0.95)}.items():
    mat(k, *v)
mat("cloud", (0.55, 0.6, 0.75), 0.95, emit=0.12)
mat("ring", (1.0, 1.0, 1.0), 0.5, emit=1.5, alpha=0.5)
mat("panel", (0.3, 1.0, 0.5), emit=4.0)
mat("panelR", (1.0, 0.3, 0.2), emit=4.0)
mat("hlight", (1.0, 0.9, 0.7), emit=2.0)
mat("tlight", (1.0, 0.05, 0.02), emit=1.0)
mat("blinker", (1.0, 0.55, 0.05), emit=0.01)
mat("spot", (1.0, 0.97, 0.85), emit=8.0)
mat("pglass", (0.7, 0.85, 1.0), 0.05, alpha=0.1)


def city_mat():
    m = bpy.data.materials.new("cityM")
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    b = nt.nodes["Principled BSDF"]
    geo = N("ShaderNodeNewGeometry")
    sep = N("ShaderNodeSeparateXYZ")
    L(geo.outputs["Position"], sep.inputs[0])
    nsep = N("ShaderNodeSeparateXYZ")
    L(geo.outputs["Normal"], nsep.inputs[0])

    def op(o, a, bb=None, c=None):
        n = N("ShaderNodeMath")
        n.operation = o
        for i, v in enumerate((a, bb, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                L(v, n.inputs[i])
        return n.outputs[0]

    u = op("DIVIDE", op("ADD", sep.outputs[0], sep.outputs[1]), 1.3)
    v = op("DIVIDE", sep.outputs[2], 1.7)
    fu, fv = op("FRACT", u), op("FRACT", v)
    win = op("MULTIPLY", op("MULTIPLY", op("GREATER_THAN", fu, 0.25), op("LESS_THAN", fu, 0.75)),
             op("MULTIPLY", op("GREATER_THAN", fv, 0.3), op("LESS_THAN", fv, 0.8)))
    wall = op("LESS_THAN", nsep.outputs[2], 0.5)
    win = op("MULTIPLY", win, wall)
    comb = N("ShaderNodeCombineXYZ")
    L(op("FLOOR", u), comb.inputs[0])
    L(op("FLOOR", v), comb.inputs[1])
    wn = N("ShaderNodeTexWhiteNoise")
    wn.noise_dimensions = "3D"
    L(comb.outputs[0], wn.inputs["Vector"])
    lit = op("GREATER_THAN", wn.outputs["Value"], 0.62)
    mix = N("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs["A"].default_value = (0.22, 0.24, 0.3, 1)
    mix.inputs["B"].default_value = (0.04, 0.045, 0.07, 1)
    L(win, mix.inputs["Factor"])
    L(mix.outputs["Result"], b.inputs["Base Color"])
    b.inputs["Emission Color"].default_value = (1.0, 0.78, 0.4, 1)
    L(op("MULTIPLY", op("MULTIPLY", win, lit), 3.0), b.inputs["Emission Strength"])
    b.inputs["Roughness"].default_value = 0.6
    MATS["cityM"] = m


city_mat()
# Boden + Stadt drumherum
obj(cube, "ground", (0, 0, -0.12), (400, 400, 0.05), smooth=False)
for ix, x in enumerate(range(-96, 97, 12)):
    for iy, y in enumerate(range(-96, 97, 12)):
        if -30 < x < 30 and -20 < y < 14:
            continue
        if -14 < y < -4:            # Straße frei lassen
            continue
        h = 6 + 26 * hsh(ix, iy, 31) ** 1.6
        w = 3.0 + 1.6 * hsh(ix, iy, 32)
        obj(cube, "cityM", (x + (hsh(ix, iy, 33) - 0.5) * 3, y, h / 2), (w, w * 0.9, h / 2), smooth=False)

# Hochhaus (Turm)
TX0, TX1, TH = 10.1, 14.9, 40.0
TOWER = empty("tower")
box("cityM", TX0, TX1, 0.0, 6.0, 0, TH, parent=TOWER)
box("roof", TX0 - 0.1, TX1 + 0.1, -0.1, 6.1, TH, TH + 0.25, parent=TOWER)
box("trim", TX0 - 0.15, TX1 + 0.15, -0.15, 0.05, TH + 0.25, TH + 0.6, parent=TOWER)
obj(cyl, "pole", (13.8, 4.5, TH + 2.2), (0.05, 0.05, 2.0), parent=TOWER)
TBLINK = obj(sph, "tlight", (13.8, 4.5, TH + 4.25), (0.12, 0.12, 0.12), parent=TOWER)

# Zaun zwischen den Häusern
for x in (3.08, 3.7, 4.32):
    box("fence", x - 0.05, x + 0.05, -0.2, -0.05, FZ0, 1.35)
for z in (0.45, 1.05):
    box("fence", 3.0, 4.4, -0.17, -0.08, z, z + 0.12)
for i in range(8):
    x = 3.12 + i * 0.165
    box("fence", x, x + 0.13, -0.24, -0.17, FZ0, 1.25)

# Autos
CARS = []
for i, (x, m) in enumerate([(-10.5, "carB"), (-6.0, "carR"), (-1.5, "carY")]):
    c = empty(f"car{i}", (x, -10.5, 0))
    box(m, -1.9, 1.9, -0.85, 0.85, 0.3, 0.95, parent=c, bevel=0.12)
    box(m, -1.0, 0.9, -0.75, 0.75, 0.95, 1.5, parent=c, bevel=0.12)
    box("winOff", -0.9, 0.8, -0.77, 0.77, 1.0, 1.42, parent=c)
    for xx in (-1.2, 1.2):
        for sy in (-1, 1):
            obj(cyl, "tire", (xx, 0.78 * sy, 0.32), (0.32, 0.32, 0.12), (R(90), 0, 0), parent=c)
    for sy in (-1, 1):
        box("blinker", 1.88, 1.95, 0.5 * sy - 0.18, 0.5 * sy + 0.18, 0.62, 0.8, parent=c)
        box("blinker", -1.95, -1.88, 0.5 * sy - 0.18, 0.5 * sy + 0.18, 0.62, 0.8, parent=c)
    CARS.append(c)
CLIGHTS = []
for c in CARS:
    bpy.ops.object.light_add(type="POINT", location=(0, -1.2, 1.2))
    L = bpy.context.object
    L.parent = c
    L.data.color = (1.0, 0.55, 0.1)
    L.data.energy = 0
    CLIGHTS.append(L)
RING = None
bpy.ops.mesh.primitive_torus_add(location=(0, 0, -50), major_radius=1.0, minor_radius=0.04)
RING = bpy.context.object
RING.data.materials.append(M("ring"))


def alarm(T, on):
    blink = on and int(T * 3) % 2 == 0
    M("blinker").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 12 if blink else 0.01
    for L in CLIGHTS:
        L.data.energy = 250 if blink else 0


def ring(t, center, rmax=6.0, dur=0.6):
    if 0 <= t < dur:
        f = t / dur
        RING.location = center
        RING.scale = (0.3 + rmax * eout(f),) * 2 + (0.3,)
        M("ring").node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.6 * (1 - f)
    else:
        RING.location = (0, 0, -50)


# Wolken
CLOUDS = []
for i, (x, y, z, s) in enumerate([(-9, 6, 30, 2.4), (6, 9, 36, 3.0), (-14, -12, 40, 2.6), (14, -10, 33, 2.2),
                                  (-4, 14, 46, 3.2), (-20, 2, 24, 2.8), (18, 16, 48, 3.4), (2, -18, 28, 2.5)]):
    for j in range(4):
        obj(sph, "cloud", (x + (j - 1.5) * s * 0.55, y + (hsh(i, j) - 0.5) * s * 0.4, z + hsh(i, j, 2) * s * 0.3),
            (s * 0.55, s * 0.45, s * 0.38))

# Vögel
class Bird:
    def __init__(self, i, m="bird", s=0.18):
        self.root = empty(f"bird{i}")
        self.objs = [obj(sph, m, (0, 0, 0), (s * 0.5, s, s * 0.45), parent=self.root),
                     obj(sph, m, (0, -s * 0.9, s * 0.2), (s * 0.3, s * 0.3, s * 0.3), parent=self.root),
                     obj(cone, "orange", (0, -s * 1.25, s * 0.2), (s * 0.08, s * 0.08, s * 0.2), (R(90), 0, 0), parent=self.root)]
        self.wings = []
        for sx in (-1, 1):
            w = empty(f"bw{i}{sx}", (0.15 * s * sx, 0, s * 0.1), self.root)
            self.objs.append(box(m, 0 if sx > 0 else -s * 2.2, s * 2.2 if sx > 0 else 0, -s * 0.4, s * 0.4, -s * 0.05, s * 0.05, parent=w))
            self.wings.append(w)

    def pose(self, loc=(0, 0, -50), face=0.0, flap=0.0):
        self.root.location = loc
        self.root.rotation_euler = (0, 0, face)
        for i, w in enumerate(self.wings):
            w.rotation_euler = (0, R(flap) * (1 if i else -1), 0)


BIRDS = [Bird(i) for i in range(7)]


class Pigeon:
    def __init__(self):
        self.root = empty("pigeon")
        r = self.root
        obj(sph, "pigeon", (0, 0, 0), (0.17, 0.3, 0.17), parent=r)
        obj(sph, "neck", (0, -0.2, 0.12), (0.12, 0.11, 0.13), parent=r)
        self.head = empty("ph", (0, -0.27, 0.28), r)
        h = self.head
        obj(sph, "pigeonD", (0, 0, 0), (0.1, 0.11, 0.1), parent=h)
        obj(cone, "beak", (0, -0.15, -0.02), (0.025, 0.025, 0.07), (R(90), 0, 0), parent=h)
        obj(sph, "white", (0, -0.1, 0.0), (0.03, 0.025, 0.02), parent=h)
        self.eyes = []
        for sx in (-1, 1):
            obj(sph, "orange", (0.07 * sx, -0.06, 0.03), (0.032, 0.03, 0.032), parent=h)
            obj(sph, "black", (0.085 * sx, -0.07, 0.03), (0.016, 0.016, 0.018), parent=h)
        obj(cube, "pigeonD", (0, 0.36, 0.0), (0.09, 0.12, 0.02), parent=r)
        self.wings = []
        for sx in (-1, 1):
            w = empty(f"pw{sx}", (0.13 * sx, -0.02, 0.07), r)
            box("pigeonD", 0 if sx > 0 else -0.5, 0.5 if sx > 0 else 0, -0.16, 0.18, -0.02, 0.02, parent=w)
            self.wings.append(w)

    def pose(self, loc=(0, 0, -50), face=0.0, flap=0.0, turn=0.0, nod=0.0, s=1.0):
        self.root.location = loc
        self.root.rotation_euler = (0, 0, face)
        self.root.scale = (s,) * 3
        self.head.rotation_euler = (R(nod), 0, R(turn))
        for i, w in enumerate(self.wings):
            w.rotation_euler = (0, R(flap) * (1 if i else -1), 0)


PIGEON = Pigeon()

# Flugzeug (lokal: Nase zeigt +x, Cockpit x 5..7.6, Seitenfenster auf -y)
PLANE = empty("plane", (0, 0, -100))
obj(cyl, "plane", (-1.5, 0, 0), (1.3, 1.3, 6.5), (0, R(90), 0), parent=PLANE, vertices=32)
obj(sph, "plane", (-8.0, 0, 0), (1.2, 1.3, 1.3), parent=PLANE)
box("plane", 5.0, 7.6, -1.25, 1.25, -1.1, -1.0, parent=PLANE)          # Boden
box("plane", 5.0, 7.6, -1.25, 1.25, 1.1, 1.2, parent=PLANE)            # Dach
box("plane", 5.0, 7.6, 1.15, 1.25, -1.1, 1.2, parent=PLANE)            # Wand +y
box("plane", 5.0, 6.0, -1.25, -1.15, -1.1, 1.2, parent=PLANE)           # Wand -y mit Fenster
box("plane", 6.9, 7.6, -1.25, -1.15, -1.1, 1.2, parent=PLANE)
box("plane", 6.0, 6.9, -1.25, -1.15, -1.1, -0.1, parent=PLANE)
box("plane", 6.0, 6.9, -1.25, -1.15, 0.6, 1.2, parent=PLANE)
box("planeB", 5.0, 7.6, -1.28, -1.25, -0.65, -0.45, parent=PLANE)
box("planeB", -8, 5.0, -1.32, -1.28, -0.65, -0.45, parent=PLANE)
PGLASS = box("pglass", 6.0, 6.9, -1.21, -1.19, -0.1, 0.6, parent=PLANE)
box("plane", 7.5, 7.6, -1.25, 1.25, -1.1, 1.2, parent=PLANE)            # Front innen
obj(cone, "plane", (8.3, 0, 0.0), (1.25, 1.25, 0.8), (0, R(90), 0), parent=PLANE, vertices=32)
box("visor", 7.55, 7.75, -0.9, 0.9, 0.35, 0.95, parent=PLANE)
box("seat", 7.0, 7.45, -1.1, 1.1, -1.0, 0.15, parent=PLANE)            # Instrumente
for i in range(10):
    box("panel" if i % 3 else "panelR", 6.98, 7.0, -0.9 + i * 0.18, -0.83 + i * 0.18, -0.15 + 0.12 * (i % 2), -0.08 + 0.12 * (i % 2), parent=PLANE)
box("seat", 5.6, 5.85, -0.85, -0.05, -1.0, 0.55, parent=PLANE)         # Sitz Pilot
box("seat", 5.6, 5.85, 0.15, 0.95, -1.0, 0.55, parent=PLANE)
for i in range(9):
    obj(cyl, "visor", (-6.5 + i * 1.2, -1.27, 0.25), (0.22, 0.22, 0.03), (R(90), 0, 0), parent=PLANE)
for sy in (-1, 1):
    box("plane", -2.5, 0.5, 1.2 * sy if sy > 0 else -9.5, 9.5 if sy > 0 else -1.2, -0.75, -0.6, parent=PLANE)
    obj(cyl, "planeB", (-0.8, 4.2 * sy, -1.15), (0.45, 0.45, 1.0), (0, R(90), 0), parent=PLANE)
box("planeB", -8.6, -6.8, -0.08, 0.08, 0.8, 3.2, parent=PLANE)
box("plane", -8.4, -7.0, -3.0, 3.0, 0.3, 0.42, parent=PLANE)
bpy.ops.object.light_add(type="POINT", location=(6.3, 0.2, 0.9))
PLIGHT = bpy.context.object
PLIGHT.parent = PLANE
PLIGHT.data.energy = 60
PLIGHT.data.color = (1.0, 0.9, 0.75)
PILOT = Char("pilot", (0.9, 0.68, 0.55), "white", "navy", hair="none", cop=True, mustache=True)
CUP = empty("cup")
obj(cyl, "white", (0, 0, 0), (0.06, 0.06, 0.08), parent=CUP)
obj(cyl, "coffee", (0, 0, 0.075), (0.052, 0.052, 0.008), parent=CUP)
COFFEE = [obj(sph, "coffee", (0, 0, -50), (0.04, 0.04, 0.04), segments=10, ring_count=6) for _ in range(16)]
STAINS = [obj(sph, "coffee", (0, 0, -50), (0.09, 0.012, 0.07)) for _ in range(5)]

# Hubschrauber (lokal: Nase -x)
HELI = empty("heli", (0, 0, -100))
obj(sph, "heliR", (0, 0, 0), (1.3, 0.85, 0.85), parent=HELI)
obj(sph, "glass", (-0.75, 0, 0.12), (0.75, 0.72, 0.62), parent=HELI)
obj(cyl, "heliR", (2.2, 0, 0.15), (0.13, 0.13, 1.6), (0, R(90), 0), parent=HELI)
box("heliR", 3.5, 3.9, -0.04, 0.04, 0.1, 1.0, parent=HELI)
TROT = empty("trot", (3.75, -0.12, 0.6), HELI)
box("black", -0.04, 0.04, -0.01, 0.01, -0.45, 0.45, parent=TROT)
obj(cyl, "pole", (0, 0, 0.9), (0.08, 0.08, 0.15), parent=HELI)
HROT = empty("hrot", (0, 0, 1.05), HELI)
for a in (0, 90):
    b = box("black", -2.8, 2.8, -0.09, 0.09, -0.02, 0.02, parent=HROT)
    b.rotation_euler = (0, 0, R(a))
for sy in (-1, 1):
    obj(cyl, "pole", (0, 0.65 * sy, -1.05), (0.04, 0.04, 1.0), (0, R(90), 0), parent=HELI)
    for x in (-0.5, 0.5):
        obj(cyl, "pole", (x, 0.55 * sy, -0.9), (0.03, 0.03, 0.2), parent=HELI)
    text("NEWS 7", "white", (0.3, 0.86 * sy, -0.05), 0.42, rot=(R(90), 0, R(180) if sy > 0 else 0), parent=HELI)
bpy.ops.object.light_add(type="SPOT", location=(-1.0, 0, -0.7))
HSPOT = bpy.context.object
HSPOT.parent = HELI
HSPOT.data.energy = 0
HSPOT.data.spot_size = R(28)
HSPOT.data.color = (1.0, 0.97, 0.9)
HSC = HSPOT.constraints.new("TRACK_TO")
HSC.track_axis, HSC.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
GTGT = empty("gtgt")
HSC.target = GTGT

# Netz
bpy.ops.mesh.primitive_grid_add(x_subdivisions=15, y_subdivisions=15, size=3.6, location=(0, 0, -50))
NET = bpy.context.object
NET.data.materials.append(M("netM"))
wm = NET.modifiers.new("w", "WIREFRAME")
wm.thickness = 0.035
NETBASE = [v.co.copy() for v in NET.data.vertices]
NETRIM = empty("netrim", (0, 0, -50))
for (x0, x1, y0, y1) in [(-1.85, 1.85, -1.85, -1.75), (-1.85, 1.85, 1.75, 1.85), (-1.85, -1.75, -1.85, 1.85), (1.75, 1.85, -1.85, 1.85)]:
    box("red", x0, x1, y0, y1, -0.05, 0.05, parent=NETRIM)


def net_set(center, sag=0.0):
    NET.location = center
    NETRIM.location = center
    for v, b0 in zip(NET.data.vertices, NETBASE):
        r2 = (b0.x * b0.x + b0.y * b0.y) / (1.8 * 1.8)
        v.co = (b0.x, b0.y, -sag * max(0.0, 1 - r2))
    NET.data.update()


# ---------------------------------------------------------------- Sonne/Mond-Licht
bpy.ops.object.light_add(type="SUN", rotation=(R(55), R(10), R(-35)))
SUN = bpy.context.object
SUN.data.angle = R(6)
bpy.ops.object.light_add(type="POINT", location=(0, 0, -50))
FILL = bpy.context.object
FILL.data.color = (0.9, 0.9, 1.0)
FILL.data.shadow_soft_size = 1.5

# ---------------------------------------------------------------- Figuren
GARY = Char("gary", (0.93, 0.66, 0.5), "hoodie", "pantsG", hair="ginger", cheeks=True, hood=True, spiral=True)
NB = Char("nb", (0.9, 0.68, 0.55), "pyj", "pyj", hair="short", hair_m="hair", scale=0.98)
COPS = [Char(f"cop{i}", [(0.93, 0.7, 0.55), (0.55, 0.36, 0.24), (0.8, 0.58, 0.42), (0.35, 0.22, 0.15)][i], "navy", "navy",
             cop=True, mustache=i in (0, 2), scale=1.0 + 0.05 * hsh(i, 41)) for i in range(4)]
QUEUE = []
SHIRTS = [(0.2, 0.5, 0.85), (0.85, 0.2, 0.3), (0.2, 0.65, 0.35), (0.55, 0.3, 0.75), (0.95, 0.5, 0.2), (0.15, 0.6, 0.65),
          (0.9, 0.85, 0.3), (0.35, 0.35, 0.4), (0.85, 0.4, 0.6), (0.3, 0.45, 0.2)]
SKINS = [(0.93, 0.7, 0.55), (0.55, 0.36, 0.24), (0.8, 0.58, 0.42), (0.35, 0.22, 0.15), (0.95, 0.75, 0.6)]
HAIRS = [(0.08, 0.05, 0.03), (0.45, 0.28, 0.1), (0.9, 0.75, 0.35), (0.2, 0.2, 0.2), (0.6, 0.15, 0.05)]
for i in range(9):
    mat(f"q{i}_shirt", SHIRTS[i])
    mat(f"q{i}_hair", HAIRS[i % 5])
    QUEUE.append(Char(f"q{i}", SKINS[i % 5], f"q{i}_shirt", "pantsG" if i % 2 else "navy",
                      hair="short" if i % 3 else "none", hair_m=f"q{i}_hair", scale=0.92 + 0.1 * hsh(i, 3)))
PHONES = []
for c in QUEUE + [NB]:
    ph = obj(cube, "black", (0, -0.05, 0.08), (0.04, 0.02, 0.09), parent=c.hands[1])
    scr = obj(cube, "screen", (0, -0.075, 0.08), (0.033, 0.003, 0.078), parent=c.hands[1])
    PHONES.append((ph, scr))


def phones(on):
    for a, b in PHONES:
        a.hide_render = b.hide_render = not on


class Cat:
    def __init__(self):
        self.objs = []
        a = self.objs.append
        self.root = empty("cat")
        r = self.root
        self.body = obj(sph, "catfur", (0, 0.03, 0.17), (0.15, 0.16, 0.19), parent=r)
        a(self.body)
        a(obj(sph, "catw", (0, -0.08, 0.17), (0.09, 0.06, 0.12), parent=r))
        for sx in (-1, 1):
            a(obj(sph, "catw", (0.06 * sx, -0.1, 0.03), (0.045, 0.06, 0.035), parent=r))
        self.head = empty("cathead", (0, -0.02, 0.4), r)
        h = self.head
        a(obj(sph, "catfur", (0, 0, 0), (0.15, 0.13, 0.13), parent=h))
        a(obj(sph, "catw", (0, -0.11, -0.04), (0.06, 0.035, 0.04), parent=h))
        a(obj(sph, "pink", (0, -0.14, -0.015), (0.015, 0.01, 0.012), parent=h))
        for sx in (-1, 1):
            a(obj(cone, "catfur", (0.085 * sx, 0, 0.11), (0.055, 0.035, 0.08), (0, R(15 * sx), 0), parent=h))
        self.eyes = [obj(sph, "cateye", (0.055 * sx, -0.115, 0.025), (0.035, 0.02, 0.032), parent=h) for sx in (-1, 1)]
        self.pup = [obj(sph, "black", (0.055 * sx, -0.13, 0.025), (0.008, 0.01, 0.026), parent=h) for sx in (-1, 1)]
        for o in self.eyes + self.pup:
            a(o)
        self.mouth = obj(sph, "black", (0, -0.12, -0.075), (0.035, 0.02, 0.03), parent=h)
        self.tail = empty("cattail", (0, 0.17, 0.06), r)
        a(obj(cyl, "catfur", (0, 0.0, 0.17), (0.028, 0.028, 0.18), parent=self.tail))
        self.pose(visible=False)

    def pose(self, loc=(0, 0, -50), face=0.0, squint=1.0, tail=0.0, nod=0.0, visible=True, scale=1.3, pitch=0.0,
             roll=0.0, scream=0.0, puff=0.0, eye=1.0, tail_up=0.0):
        self.root.location = loc
        self.root.rotation_euler = (pitch, roll, face)
        self.root.scale = (scale * (1 + 0.25 * puff),) * 3
        self.head.rotation_euler = (R(nod), 0, 0)
        for e in self.eyes:
            e.scale = (0.035 * eye, 0.02, 0.032 * squint * eye)
        for pu in self.pup:
            pu.scale = (0.008 * (1 + 2 * (eye - 1)), 0.01, 0.026 * squint)
        self.tail.rotation_euler = (R(35 - 40 * tail_up), R(tail), 0)
        for o in self.objs:
            o.hide_render = not visible
        self.mouth.hide_render = not (visible and scream > 0)
        self.mouth.scale = (0.035 + 0.02 * scream, 0.02, 0.01 + 0.05 * scream)


CAT = Cat()

# ---------------------------------------------------------------- Kamera
bpy.ops.object.camera_add()
CAM = bpy.context.object
sc.camera = CAM
CAM.data.clip_end = 800
TGT = empty("tgt")
tc = CAM.constraints.new("TRACK_TO")
tc.target, tc.track_axis, tc.up_axis = TGT, "TRACK_NEGATIVE_Z", "UP_Y"


def cam(loc, tgt, lens=32, shake=0.0, t=0.0):
    sx = (hsh(math.floor(t * 12), 1) - 0.5) * shake
    sy = (hsh(math.floor(t * 12), 2) - 0.5) * shake
    CAM.location = (loc[0] + sx, loc[1], loc[2] + sy)
    TGT.location = tgt
    CAM.data.lens = lens


def night():
    BG.inputs[0].default_value = (0.03, 0.06, 0.18, 1)
    BG.inputs[1].default_value = 1.0
    SUN.data.energy = 0.45
    SUN.data.color = (0.55, 0.65, 1.0)
    for L in LAMPS:
        L.data.energy = 300
    PORCH.data.energy = 70
    for i in range(3):
        M(f"winW{i}").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3.0 if i == 0 else 0.0001
    TBLINK.hide_render = False


def fill(p, e=150):
    FILL.location = p
    FILL.data.energy = e


# ---------------------------------------------------------------- Bewegung
def bob(t, f=1.6, a=1.0):
    return math.sin(t * f * math.tau) * a


def talk(t, rate=9):
    return "open" if hsh(math.floor(t * rate), 7) > 0.45 else "o"


HICS = [(3.75, 0.4), (6.64, 0.6), (8.0, 0.8), (10.62, 1.0), (26.78, 1.0), (28.55, 1.0), (29.7, 1.0), (32.9, 1.0),
        (37.75, 1.0), (41.0, 1.0), (45.0, 1.0), (48.0, 1.0), (51.3, 0.8)]
SKY_UP = [(26.78, 5), (28.55, 4), (29.7, 4), (32.9, 4), (37.75, 4), (41.0, 3), (45.0, 3), (48.0, 3)]


def hic(T):
    """0..1 Impuls kurz nach jedem Hickser."""
    v = 0.0
    for t0, a in HICS:
        d = T - t0
        if 0 <= d < 0.4:
            v = max(v, a * math.sin(math.pi * d / 0.4))
    return v


G0 = (DX + 0.15, -1.6, FZ0)
GX_END, GY_END = 8.2, -2.2
LAUNCH = 23.25
FALL0, FALL1 = 58.3, 60.28
NETC = (8.2, -3.6, 1.05)


def gary_air(T):
    """Position der Füße im Flug."""
    if T < LAUNCH:
        return G0
    z = 0.12 + 9.4 * eout((T - LAUNCH) / 1.5) + 0.15 * max(0.0, T - LAUNCH - 1.5)
    for t0, dz in SKY_UP:
        z += dz * eout((T - t0) / 0.35)
    f = ease((T - 45.15) / 2.4)
    x = lerp(G0[0], GX_END, f) + bob(T, 0.17, 0.25)
    y = lerp(G0[1], GY_END, f) + bob(T, 0.13, 0.2)
    if T > FALL0:
        z_top = gary_air(FALL0)[2]
        k = clamp((T - FALL0) / (FALL1 - FALL0))
        z = lerp(z_top, NETC[2] + 0.05, k * k)
        x = lerp(x, NETC[0], k)
        y = lerp(y, NETC[1], k)
    return (x, y, z)


def gary_fly(T, t, **kw):
    p = gary_air(T)
    h = hic(T)
    fl = math.sin(T * 7.5)
    d = dict(loc=(p[0], p[1], p[2] + 0.2 * h), face=R(bob(T, 0.21, 18)), tilt=R(bob(T, 0.3, 8)), lean=4,
             arms=((120 + 30 * fl, 40 + 10 * fl), (120 - 30 * fl, 40 - 10 * fl)), legs=(25 * fl, -25 * fl),
             mouth="o" if h > 0.2 else "wide", spiral=True, spin=T * 5, squash=1 - 0.15 * h, brows=10,
             htilt=bob(T, 0.4, 8), nod=-8)
    d.update(kw)
    GARY.pose(**d)
    return p


def gary_street(T, t, **kw):
    h = hic(T)
    d = dict(loc=(G0[0] + bob(T, 0.3, 0.08), G0[1], G0[2] + 0.35 * h), face=R(bob(T, 0.25, 10)), tilt=R(bob(T, 0.45, 4)),
             lean=5, nod=-4 + bob(T, 0.5, 4), htilt=bob(T, 0.35, 10), turn=bob(T, 0.2, 8), arms=((10 + 20 * h, 14 + 30 * h), (10 + 20 * h, 12 + 30 * h)),
             mouth="o" if h > 0.15 else "smile", squash=1 - 0.12 * h, spiral=True, spin=T * 4, brows=-6)
    d.update(kw)
    GARY.pose(**d)


# ---------------------------------------------------------------- Szenen
def b1(t, T):  # You're fucking drunk, 3 AM, hiccups
    gary_street(T, t)
    cam((DX + 0.9, -7.6 + t * 0.6, 1.6), (DX + 0.1, -1.5, 1.45 + 0.1 * hic(T)), 30, t=t)


def b2(t, T):  # The first one is tiny. Hic.
    gary_street(T, t, mouth="smile" if hic(T) < 0.15 else "o")
    cam((G0[0] + 0.35, -3.45, 1.95), (G0[0], G0[1], 1.95 + 0.25 * hic(T)), 36, t=t)


def b3(t, T):  # The second one scares your cat off the fence.
    gary_street(T, t, loc=(1.7, -1.5, FZ0 + 0.4 * hic(T)), face=R(-25))
    k = clamp((t - 0.72) / 0.75)
    if t < 0.72:
        CAT.pose(loc=(3.7, -0.13, 1.35), face=R(-30 + bob(t, 0.3, 10)), squint=0.55, tail=bob(t, 0.6, 25), nod=10)
    else:
        CAT.pose(loc=(3.7 + 0.5 * k, -0.13 + 1.6 * k, 1.35 + 1.4 * k - 3.6 * k * k), face=R(-30 + 300 * k), puff=1.0,
                 eye=1.5, tail_up=1.0, scream=1.0 if k < 0.6 else 0, visible=k < 0.98, roll=R(80 * k))
    cam((1.2, -5.7, 1.45), (2.6, -0.8, 1.25), 28, t=t)


def b4(t, T):  # The third one sets off every car alarm.
    alarm(T, t > 0.55)
    gary_street(T, t)
    ring(t - 0.48, (G0[0], G0[1], 0.6), 9.0, 0.7)
    for i, c in enumerate(CARS):
        j = max(0.0, 1 - (t - 0.6 - 0.08 * i) * 1.6) if t > 0.6 + 0.08 * i else 0
        c.location.z = 0.18 * abs(math.sin((t - 0.6) * 18)) * j
        c.rotation_euler = (R(3 * math.sin(t * 20) * j), 0, 0)
    cam((-7.5, -15.5, 2.8), (-2.0, -5.0, 0.9), 22, t=t, shake=0.12 if 0.48 < t < 1.0 else 0)


def b5(t, T):  # Your neighbor yells: Hold your breath!
    alarm(T, True)
    yell = 0.45 < t
    NB.pose(loc=(6.4, -0.5, 3.05), face=R(-55), arms=((60, 25), (80 + bob(t, 3, 15), -10)) if yell else ((10, 8), (10, 8)),
            mouth=talk(t, 8) if yell else "frown", brows=22, eye=1.05, nod=12, lean=10 if yell else 0)
    cam((4.6, -5.2, 1.7), (6.3, -0.5, 4.1), 30, t=t)


def b6(t, T):  # So you hold it. You turn red. Then purple.
    alarm(T, True)
    r = ease((t - 1.5) / 0.35)
    pu = ease((t - 2.55) / 0.35)
    sk = lerp3(lerp3((0.93, 0.66, 0.5), (0.95, 0.18, 0.12), r), (0.5, 0.2, 0.75), pu)
    sh = (0.015 + 0.02 * r + 0.02 * pu)
    gary_street(T, t, loc=(G0[0] + (hsh(math.floor(t * 20), 4) - 0.5) * sh * 2, G0[1], G0[2]), puff=ease(t / 0.4),
                mouth="line", skin=sk, brows=-14, arms=((5, 6), (5, 6)), face=0, turn=0, htilt=0)
    cam((G0[0] + 0.3, -3.3 - t * 0.12, 2.0), (G0[0], G0[1], 1.95), 38, t=t)


def b7(t, T):  # Then comes the biggest hiccup in history.
    pu = 1 - ease((t - 2.5) / 0.15)
    sh = 0.03 + 0.07 * clamp(t / 2.5)
    big = clamp((t - 2.55) / 0.3)
    sq = 1 - 0.35 * math.sin(math.pi * big) if big > 0 else 1 - 0.1 * clamp(t / 2.5)
    gary_street(T, t, loc=(G0[0] + (hsh(math.floor(t * 24), 4) - 0.5) * sh * 2, G0[1], G0[2]), puff=pu,
                skin=lerp3((0.5, 0.2, 0.75), (0.93, 0.66, 0.5), big), mouth="wide" if big > 0 else "line", squash=sq,
                brows=-16, face=0, turn=0, htilt=0, arms=((5 + 120 * big, 6 + 40 * big), (5 + 120 * big, 6 + 40 * big)))
    ring(t - 2.6, (G0[0], G0[1], 0.4), 12.0, 0.6)
    cam((G0[0] + 1.6, -5.4 + t * 0.4, 1.3), (G0[0], G0[1], 1.3), 30, t=t, shake=0.04 + 0.12 * clamp(t / 2.6) + 0.3 * (big > 0))


def b8(t, T):  # It launches you straight up into the sky.
    p = gary_fly(T, t, mouth="wide", arms=((175, 15), (175, 15)), legs=(0, 0), squash=1.15)
    ring(t - 0.05, (G0[0], G0[1], 0.3), 14.0, 0.8)
    alarm(T, t < 1.6)
    fill((p[0] - 2, p[1] - 3, p[2] + 2), 120)
    cam((DX + 3.8, -8.0, 0.6), (DX + 0.1, -1.6, min(p[2] + 1.0, 12.0)), 20, t=t, shake=0.25 if t < 0.6 else 0)


def b9(t, T):  # Every hiccup pushes you higher. Past the roofs. Past the birds.
    p = gary_fly(T, t)
    fill((p[0] - 2, p[1] - 3, p[2] + 2.5), 140)
    bt = T - 29.75
    if bt > 0:
        for i, b in enumerate(BIRDS):
            b.pose(loc=(p[0] + 6 - bt * 7 + i * 0.6 * hsh(i, 1), p[1] - 1.5 + (i % 3) * 0.7, p[2] + 0.8 + (i % 4) * 0.35 + 0.3 * hsh(i, 2)),
                   face=R(90), flap=40 * math.sin((T + i * 0.2) * 22))
    cam((p[0] + 2.6, p[1] - 4.8, p[2] + 0.4 + 0.5 * hic(T)), (p[0], p[1], p[2] + 1.0), 26, t=t)


def b10(t, T):  # A pigeon looks at you like you owe him money.
    p = gary_fly(T, t, turn=lerp(0, 45, ease((t - 0.5) / 0.4)), arms=((60, 20), (60, 20)), legs=(10, -10))
    fill((p[0] - 1.5, p[1] - 3, p[2] + 2.5), 140)
    st = ease((t - 0.5) / 0.3)
    PIGEON.pose(loc=(p[0] + 0.95, p[1] - 0.15, p[2] + 1.75 + bob(t, 2, 0.05)), face=R(-90 + 20 * st),
                flap=45 * math.sin(T * 20), turn=lerp(0, -40, st), nod=lerp(0, 18, st), s=1.3)
    cam((p[0] + 0.55, p[1] - 2.9, p[2] + 1.95), (p[0] + 0.45, p[1], p[2] + 1.75), 30, t=t)


PZ = 29.8


def plane_at(T, slide=0.0):
    g = gary_air(min(T, 37.7))
    PLANE.location = (g[0] - 6.6 - slide, g[1] + 2.4, PZ)
    return Vector(PLANE.location)


def pilot(T, t, wave=0.0, spill=0.0, scare=0.0, look=1.0, px=5.95):
    pl = Vector(PLANE.location)
    PILOT.pose(loc=(pl.x + px, pl.y - 0.4, PZ - 1.5), face=R(90), turn=-70 * look, arms=((lerp(40, 160, wave), lerp(10, 50, wave)), (60, -5)),
               mouth="wide" if scare > 0.3 else ("open" if look > 0.5 else "smile"), eye=1.0 + 0.4 * look, brows=20 * look)
    if wave > 0:
        PILOT.arms[0].rotation_euler.y += R(20 * math.sin(t * 16))
    CUP.location = hand_pos(PILOT, 1, (0, -0.02, 0.1))
    CUP.rotation_euler = (R(-70 * spill), 0, 0)


def b11(t, T):  # A pilot sees you right outside his window.
    sl = 25 * (1 - eout(t / 1.6))
    pl = plane_at(T, sl)
    p = gary_fly(T, t, turn=lerp(0, 70, ease((t - 1.6) / 0.3)))
    pilot(T, t, look=ease((t - 1.8) / 0.3), px=6.45)
    fill((p[0] + 1, p[1] - 3, p[2] + 3), 160)
    cam((p[0] - 3.2, p[1] - 3.8, p[2] + 2.0), (p[0] - 0.3, p[1] + 0.8, p[2] + 1.5), 24, t=t)


def b12(t, T):  # He waves. You hiccup. Coffee everywhere.
    pl = plane_at(T)
    if t < 1.1:
        p = gary_fly(T, t, turn=60, arms=((150 + 20 * math.sin(t * 14), 30), (60, 20)))
    else:
        p = gary_fly(T, t, turn=60)
    sp = clamp((t - 1.85) / 0.25)
    pilot(T, t, wave=ease(t / 0.2) * (1 - ease((t - 1.1) / 0.2)), spill=sp, scare=sp, look=1.0)
    cup = Vector(CUP.location)
    for i, c in enumerate(COFFEE):
        if t > 1.85:
            k = t - 1.85
            v = Vector(((hsh(i, 3) - 0.5) * 1.2, -0.6 - hsh(i, 4) * 1.4, 0.8 + hsh(i, 5) * 1.6))
            q = cup + v * k + Vector((0, 0, -2.5 * k * k))
            q.y = max(q.y, pl.y - 1.17)
            c.location = q
    for i, s in enumerate(STAINS):
        if t > 2.05:
            s.location = (pl.x + 6.2 + i * 0.13, pl.y - 1.17, PZ + 0.05 + 0.35 * hsh(i, 9))
            s.rotation_euler = (0, R(60 * i), 0)
    fill((p[0], p[1] - 2.5, p[2] + 2.5), 120)
    cam((pl.x + 6.5, pl.y + 1.0, PZ + 0.45), (pl.x + 6.55, pl.y - 1.6, PZ + 0.3), 22, t=t)


def b13(t, T):  # Below, the whole city is filming.
    p = gary_fly(T, t)
    fill((p[0] - 2, p[1] - 3, p[2] + 2), 600)
    phones(True)
    for i, c in enumerate(QUEUE):
        x = -4.2 + i * 0.85 + (hsh(i, 21) - 0.5) * 0.4
        y = -6.0 - (i % 3) * 0.7
        c.pose(loc=(x, y, 0.0), face=R(180 + (hsh(i, 22) - 0.5) * 40), arms=((10, 8), (150, -10)), nod=-45, mouth="o",
               eye=1.1, look=(0, 0.9))
    cam((2.5, -12.5, 1.0), (0.0, -2.0, 9.0), 20, t=t)


def heli_at(T):
    g = gary_air(min(T, 45.0))
    a = eout((T - 42.97) / 2.0)
    pos = Vector((g[0] - lerp(18, 5.0, a), g[1] - lerp(4, 1.2, a), g[2] + 1.6))
    rot = 0.0
    tilt = 0.0
    if T > 45.1:
        k = T - 45.1
        pos += Vector((-4.5 * k * k - 2 * k, -1.5 * k, 1.2 * k))
        rot = R(720 * k)
        tilt = R(25 * math.sin(k * 6))
    HELI.location = pos
    HELI.rotation_euler = (tilt, R(-8), rot)
    HROT.rotation_euler = (0, 0, T * 40)
    TROT.rotation_euler = (0, T * 50, 0)
    GTGT.location = (g[0], g[1], g[2] + 1.0)
    HSPOT.data.energy = 900
    return pos


def b14(t, T):  # A news helicopter flies in.
    p = gary_fly(T, t, turn=-40)
    hp = heli_at(T)
    fill((p[0] - 2, p[1] - 3, p[2] + 2), 120)
    cam((p[0] + 3.0, p[1] - 9.0, p[2] + 2.0), (lerp(hp.x, p[0], 0.55), p[1], p[2] + 1.4), 22, t=t)


def b15(t, T):  # You hiccup, and it spins away.
    p = gary_fly(T, t, turn=-40)
    hp = heli_at(T)
    fill((p[0] - 2, p[1] - 3, p[2] + 2), 120)
    ring(t - 0.12, (p[0], p[1], p[2] + 1.0), 6.0, 0.6)
    RING.rotation_euler = (0, R(90), 0)
    cam((p[0] + 3.0, p[1] - 9.0, p[2] + 2.0), (p[0] - 3.0 - 1.0 * t, p[1], p[2] + 1.6), 22, t=t, shake=0.15 if 0.1 < t < 0.6 else 0)


def cops_net(t, center, run=0.0, hold=1.0):
    for i, c in enumerate(COPS):
        sx, sy = (-1, -1, 1, 1)[i], (-1, 1, -1, 1)[i]
        loc = (center[0] + 1.85 * sx * 1.12, center[1] + 1.85 * sy * 1.12, 0.0)
        f = math.atan2(-(center[0] - loc[0]), (center[1] - loc[1])) if run <= 0 else R(-90)
        st = math.sin(t * 12 + i) * 35 * run
        c.pose(loc=loc, face=f + R(180), arms=((70, 10), (70, 10)), legs=(st, -st), mouth="open" if run else "line",
               eye=1.05, nod=-20 * hold, look=(0, 0.6))


def b16(t, T):  # The police bring a giant net.
    p = gary_fly(T, t)
    k = ease(t / 2.2)
    ctr = (lerp(1.5, NETC[0], k), NETC[1], NETC[2] + 0.05 * abs(math.sin(t * 12)) * (1 - k))
    net_set(ctr)
    cops_net(t, ctr, run=1 - k)
    fill((p[0] - 2, p[1] - 3, p[2] + 2), 400)
    cam((3.0, -12.5, 1.8), (7.0, -3.0, 3.2), 22, t=t)


def b17(t, T):  # Then your cat climbs the tallest building.
    p = gary_fly(T, t)
    net_set(NETC)
    cops_net(t, NETC)
    k = clamp((t - 0.3) / 2.3)
    cz = lerp(1.0, TH - 0.6, k ** 1.3)
    cx = 11.2 + 0.3 * math.sin(t * 9)
    CAT.pose(loc=(cx, -0.02, cz), pitch=R(-90), face=R(180), tail=bob(t, 3, 30), nod=-30, scale=1.6)
    fill((cx - 1, -3, cz + 1), 150)
    cam((cx + 1.4, -2.7, max(cz - 0.9, 1.3)), (cx, 0, cz + 0.3), 26, t=t)


def b18(t, T):  # It jumps on your head and screams in your ear.
    p = gary_fly(T, t, turn=lerp(-10, 35, ease((t - 0.2) / 0.3)))
    head = Vector((p[0], p[1], p[2] + 1.95))
    st = Vector((TX0 + 0.3, -0.25, TH + 0.25))
    k = clamp((t - 0.1) / 0.55)
    if t < 0.1:
        CAT.pose(loc=st, face=R(130), nod=10, scale=1.8)
    elif k < 1:
        q = st.lerp(head, k) + Vector((0, 0, 1.6 * math.sin(math.pi * k)))
        CAT.pose(loc=q, face=R(130), pitch=R(-40 * math.sin(math.pi * k)), scale=1.8, tail_up=1)
    else:
        sc_ = clamp((t - 1.2) / 0.2)
        CAT.pose(loc=head + Vector((0.08, 0.05, 0.0)), face=R(60), nod=10, scale=1.4, scream=sc_, puff=sc_, eye=1 + 0.5 * sc_, tail_up=sc_)
        if sc_ > 0:
            GARY.pose(**{**dict(loc=GARY.root.location[:], face=GARY.root.rotation_euler.z), "mouth": "wide", "spiral": True,
                         "spin": T * 14, "brows": 25, "arms": ((170, 40), (170, 40)), "squash": 1.08, "eye": 1.3})
    fill((p[0] - 1.5, p[1] - 3, p[2] + 3), 160)
    if t < 1.15:
        cam((p[0] - 2.4, p[1] - 3.0, p[2] + 0.9), (p[0] + 1.2, p[1] + 1.2, p[2] + 0.6), 24, t=t)
    else:
        cam((p[0] - 0.9, p[1] - 2.3, p[2] + 2.35), (p[0], p[1], p[2] + 2.15), 30, t=t, shake=0.05)


def b19(t, T):  # You get so scared, the hiccups stop.
    sober = t > 1.72
    p = gary_fly(T, t, mouth="o" if not sober else "line", spiral=not sober, spin=T * 16, eye=1.35 if sober else 1.0,
                 brows=24, arms=((20, 15), (20, 15)), legs=(0, 0), face=0, turn=0, htilt=0, tilt=0, squash=1.0)
    k = clamp(t / 0.5)
    head = Vector((p[0], p[1], p[2] + 1.95))
    if k < 1:
        CAT.pose(loc=head.lerp(Vector((TX0 + 0.3, -0.25, TH + 0.25)), k) + Vector((0, 0, 1.2 * math.sin(math.pi * k))),
                 face=R(-60), scale=1.4, tail_up=1)
    fill((p[0] - 1, p[1] - 3, p[2] + 2.5), 160)
    cam((p[0] + 0.2, p[1] - 2.6 + t * 0.15, p[2] + 2.0), (p[0], p[1], p[2] + 2.0), 34, t=t)


def b20(t, T):  # And you fall. Right into the net.
    net_set(NETC, sag=0.0)
    cops_net(t, NETC)
    k = clamp((T - FALL0) / (FALL1 - FALL0))
    fl = math.sin(T * 14)
    p = gary_fly(T, t, mouth="wide", spiral=False, eye=1.35, brows=24, pitch=R(-70 * ease(k * 3)),
                 arms=((160 + 20 * fl, 50), (160 - 20 * fl, 50)), legs=(30 * fl, -30 * fl), face=0)
    if T >= FALL1:
        d = T - FALL1
        sag = 0.9 * math.exp(-d * 3.0) * math.cos(d * 14)
        net_set(NETC, sag=max(-0.2, sag))
        GARY.pose(loc=(NETC[0], NETC[1] - 0.9, NETC[2] + 0.12 - sag * 0.9), pitch=R(-90), face=0, mouth="wide", eye=1.3, brows=20,
                  arms=((150, 40), (150, 40)), legs=(30, 30))
    phones(True)
    for i, c in enumerate(QUEUE):
        c.pose(loc=(4.0 + i * 1.05, -7.6 - (i % 2) * 0.6, 0), face=R(180 + (hsh(i, 22) - 0.5) * 30), arms=((10, 8), (150, -10)),
               nod=-20, mouth="o", eye=1.1)
    if t < 1.3:
        cam((p[0] + 0.8, p[1] - 1.5, p[2] + 4.5), (p[0], p[1], p[2] - 3), 24, t=t)
    else:
        cam((4.6, -10.8, 4.2), (NETC[0], NETC[1], 1.2), 26, t=t)


def b21(t, T):  # Everybody cheers.
    net_set(NETC, sag=0.05 * math.sin(t * 8) * math.exp(-t))
    cops_net(t, NETC)
    for c in COPS:
        c.pose(loc=c.root.location[:], face=c.root.rotation_euler.z, arms=((70, 10), (70, 10)), mouth="wide", eye=1.0)
    GARY.pose(loc=(NETC[0], NETC[1] - 0.9, NETC[2] + 0.12), pitch=R(-90), face=0, mouth="smile", eye=1.0, brows=-4,
              arms=((150 + 20 * math.sin(t * 9), 30), (150 - 20 * math.sin(t * 9), 30)), legs=(20, 20))
    for i, c in enumerate(QUEUE):
        j = abs(math.sin((t + i * 0.13) * 7))
        c.pose(loc=(4.0 + i * 1.05, -7.6 - (i % 2) * 0.6, 0.12 * j), face=R(180 + (hsh(i, 22) - 0.5) * 30),
               arms=((165, 25 + 10 * j), (165, 25 + 10 * j)), mouth="wide", eye=1.0)
    cam((8.4, -1.0, 3.6), (NETC[0], -6.6, 0.9), 24, t=t)


def b22(t, T):  # Then, from the roof: Hic. Now your cat has the hiccups.
    if t < 1.0:
        net_set(NETC)
        GARY.pose(loc=(NETC[0], NETC[1] - 0.9, NETC[2] + 0.12), pitch=R(-90), face=0, mouth="o", eye=1.2, brows=20,
                  arms=((20, 10), (20, 10)), nod=-30 + 0 * t)
        cops_net(t, NETC)
        cam((NETC[0] + 0.15, NETC[1] + 0.2, NETC[2] + 2.4), (NETC[0], NETC[1] + 0.85, NETC[2] + 0.3), 30, t=t)
        return
    ch = 0.0
    for t0, a in [(63.98, 1.0), (65.15, 1.0), (66.25, 1.3)]:
        d = T - t0
        if 0 <= d < 0.45:
            ch = max(ch, a * math.sin(math.pi * d / 0.45))
    lift = 0.0
    if T > 66.25:
        lift = 0.55 * eout((T - 66.25) / 1.6)
    CAT.pose(loc=(12.3, -0.35, TH + 0.25 + 0.45 * ch + lift), face=R(bob(t, 0.3, 8)), scale=1.4, eye=1 + 0.5 * ch,
             puff=0.4 * ch, nod=10 - 15 * ch, tail_up=ch, squint=1.0, scream=0.3 if ch > 0.3 else 0)
    fill((12.3, -2.5, TH + 2), 150)
    cam((12.3 + 0.3, -2.4, TH + 0.9), (12.3, -0.35, TH + 0.75 + 0.2 * lift), 30, t=t)


SHOTS = [(0.0, b1), (4.88, b2), (7.31, b3), (10.14, b4), (13.57, b5), (16.45, b6), (20.12, b7), (23.15, b8), (26.46, b9),
         (31.05, b10), (33.52, b11), (36.63, b12), (40.34, b13), (42.97, b14), (44.84, b15), (46.95, b16), (49.86, b17),
         (52.45, b18), (55.24, b19), (57.8, b20), (61.11, b21), (62.58, b22)]


def frame_at(T):
    for c in CHARS:
        c.reset()
    night()
    CAT.pose(visible=False)
    PIGEON.pose()
    for b in BIRDS:
        b.pose()
    phones(False)
    alarm(T, False)
    ring(-1, (0, 0, 0))
    RING.rotation_euler = (0, 0, 0)
    for c in CARS:
        c.location.z = 0
        c.rotation_euler = (0, 0, 0)
    PLANE.location = (0, 0, -100)
    HELI.location = (0, 0, -100)
    HSPOT.data.energy = 0
    CUP.location = (0, 0, -50)
    for o in COFFEE + STAINS:
        o.location = (0, 0, -50)
    net_set((0, 0, -50))
    FILL.data.energy = 0
    TOWER.location = (0, 0, -200) if 33.5 <= T < 40.34 else (0, 0, 0)
    for o in BWHOLE:
        o.hide_render = True
    idx = max(i for i, (s, _) in enumerate(SHOTS) if s <= T + 1e-6)
    s, fn = SHOTS[idx]
    fn(T - s, T)


if stills:
    sc.render.resolution_x, sc.render.resolution_y = 270, 480
    sc.cycles.samples = 8
    for T in stills:
        frame_at(T)
        sc.render.filepath = f"{out}/still_{T:05.2f}.png"
        bpy.ops.render.render(write_still=True)
else:
    for f in range(f0, f1 + 1):
        frame_at(f / FPS)
        sc.render.filepath = f"{out}/f{f:04d}.png"
        bpy.ops.render.render(write_still=True)
