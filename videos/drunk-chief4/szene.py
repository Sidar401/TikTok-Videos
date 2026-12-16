"""Drunk-Story 5/4: Teil 4: the city in the dark (Blender/bpy, Cycles CPU).

  python3 szene.py <ausgabe-ordner> [start end] [--still T ...]
Frames 540×960, 24 fps. Jede Szene ist eine Funktion der Zeit (keine Keyframes).
"""
import math
import sys

import bpy

FPS = 24
DAUER = 64.5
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

# ================================================================ NEU: Karaoke-Welt
for k, v in {"polW": ((0.92, 0.93, 0.95), 0.35), "polN": ((0.05, 0.1, 0.35), 0.35), "limo": ((0.01, 0.01, 0.012), 0.15, 0.3),
             "spk": ((0.06, 0.06, 0.07), 0.6), "spkC": ((0.2, 0.2, 0.22), 0.4, 0.5), "can": ((0.45, 0.5, 0.48), 0.35, 0.8),
             "paper": ((0.97, 0.97, 0.93), 0.7), "ink": ((0.05, 0.1, 0.5), 0.5), "suit": ((0.03, 0.03, 0.04), 0.6),
             "shirtW": ((0.95, 0.95, 0.95), 0.6), "tie": ((0.75, 0.05, 0.08), 0.4), "micH": ((0.08, 0.08, 0.09), 0.4, 0.5),
             "micG": ((0.6, 0.6, 0.62), 0.3, 1.0), "stick": ((0.8, 0.62, 0.38), 0.6)}.items():
    mat(k, *v)
mat("shade", (1.0, 0.85, 0.55), 0.6, emit=4.0)
mat("polR", (1.0, 0.05, 0.05), emit=0.01)
mat("polB", (0.1, 0.3, 1.0), emit=0.01)

# Nachbar-Tür
box("door", 5.6, 6.4, -0.04, 0.0, 0, 2.1)
box("trim", 5.52, 6.48, -0.05, -0.01, 2.1, 2.2)
obj(sph, "badge", (6.3, -0.07, 1.05), (0.04, 0.04, 0.04))

# Polizeiauto
POLCAR = empty("polcar", (0, 0, -100))
box("polW", -2.0, 2.0, -0.85, 0.85, 0.3, 0.95, parent=POLCAR, bevel=0.12)
box("polN", -0.2, 2.0, -0.87, 0.87, 0.45, 0.8, parent=POLCAR)
for xx in ((-1.0, -0.9), (1.2, 1.3)):
    for yy in ((-0.78, -0.68), (0.68, 0.78)):
        box("polW", xx[0], xx[1], yy[0], yy[1], 0.95, 1.9, parent=POLCAR)
box("polW", -1.05, 1.35, -0.8, 0.8, 1.9, 1.98, parent=POLCAR, bevel=0.03)
box("seat", 1.12, 1.25, -0.7, 0.7, 0.5, 1.45, parent=POLCAR)
box("polR", -0.45, -0.05, -0.3, 0.3, 1.98, 2.16, parent=POLCAR, bevel=0.03)
box("polB", 0.05, 0.45, -0.3, 0.3, 1.98, 2.16, parent=POLCAR, bevel=0.03)
for xx in (-1.25, 1.25):
    for sy in (-1, 1):
        obj(cyl, "tire", (xx, 0.78 * sy, 0.32), (0.32, 0.32, 0.12), (R(90), 0, 0), parent=POLCAR)
for sy in (-1, 1):
    obj(sph, "hlight", (-2.0, 0.5 * sy, 0.72), (0.04, 0.16, 0.1), parent=POLCAR)
PL = []
for i, (x, c) in enumerate([(-0.25, (1, 0.05, 0.05)), (0.25, (0.1, 0.3, 1))]):
    bpy.ops.object.light_add(type="POINT", location=(x, 0, 2.6))
    L = bpy.context.object
    L.parent = POLCAR
    L.data.color = c
    L.data.energy = 0
    L.data.shadow_soft_size = 0.3
    PL.append(L)


def police_lights(T, on):
    ph = int(T * 6) % 2
    M("polR").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 18 if on and ph == 0 else 0.3
    M("polB").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 18 if on and ph == 1 else 0.3
    PL[0].data.energy = 1400 if on and ph == 0 else 0
    PL[1].data.energy = 1800 if on and ph == 1 else 0


# Limousine
LIMO = empty("limo", (0, 0, -100))
box("limo", -3.4, 3.4, -0.9, 0.9, 0.28, 0.95, parent=LIMO, bevel=0.14)
box("limo", -1.9, 2.2, -0.8, 0.8, 0.95, 1.45, parent=LIMO, bevel=0.12)
box("winOff", -1.8, 2.1, -0.82, 0.82, 1.0, 1.4, parent=LIMO)
box("chrome", -3.42, 3.42, -0.92, 0.92, 0.5, 0.55, parent=LIMO)
for xx in (-2.5, 2.5):
    for sy in (-1, 1):
        obj(cyl, "tire", (xx, 0.8 * sy, 0.32), (0.32, 0.32, 0.12), (R(90), 0, 0), parent=LIMO)
        obj(cyl, "chrome", (xx, 0.86 * sy, 0.32), (0.18, 0.18, 0.08), (R(90), 0, 0), parent=LIMO)
for sy in (-1, 1):
    obj(sph, "hlight", (-3.38, 0.55 * sy, 0.7), (0.04, 0.16, 0.08), parent=LIMO)
LDOOR = empty("ldoor", (0.9, -0.9, 0.3), LIMO)
box("limo", -0.9, 0.0, -0.04, 0.02, 0.0, 1.1, parent=LDOOR)

# Bühnen-Kram
SPEAKER = empty("speaker", (0, 0, -100))
box("spk", -0.38, 0.38, -0.3, 0.3, 0.0, 1.2, parent=SPEAKER, bevel=0.03)
for z, r in ((0.38, 0.24), (0.88, 0.14)):
    obj(cyl, "spkC", (0, -0.31, z), (r, r, 0.02), (R(90), 0, 0), parent=SPEAKER)
    obj(sph, "black", (0, -0.32, z), (r * 0.35, 0.03, r * 0.35), parent=SPEAKER)
FLAMP = empty("flamp", (0, 0, -100))
obj(cyl, "pole", (0, 0, 0.02), (0.2, 0.2, 0.02), parent=FLAMP)
obj(cyl, "pole", (0, 0, 0.8), (0.025, 0.025, 0.8), parent=FLAMP)
obj(cone, "shade", (0, 0, 1.68), (0.28, 0.28, 0.22), parent=FLAMP, radius1=1.0, radius2=0.55)
bpy.ops.object.light_add(type="POINT", location=(0, 0, 1.6))
FLL = bpy.context.object
FLL.parent = FLAMP
FLL.data.energy = 0
FLL.data.color = (1.0, 0.75, 0.45)
CAN = empty("can", (0, 0, -100))
obj(cyl, "can", (0, 0, 0.45), (0.3, 0.3, 0.45), parent=CAN)
obj(cyl, "can", (0, 0, 0.93), (0.33, 0.33, 0.03), parent=CAN)
obj(sph, "can", (0, 0, 0.97), (0.06, 0.06, 0.04), parent=CAN)
PARTY = []
for i in range(3):
    bpy.ops.object.light_add(type="POINT", location=(0, 0, -50))
    L = bpy.context.object
    L.data.energy = 0
    L.data.shadow_soft_size = 0.6
    PARTY.append(L)
PCOL = [(1.0, 0.1, 0.6), (0.1, 0.6, 1.0), (0.3, 1.0, 0.2), (1.0, 0.8, 0.1), (0.6, 0.2, 1.0)]
bpy.ops.object.light_add(type="SPOT", location=(0, 0, -50))
SPOT = bpy.context.object
SPOT.data.spot_size = R(30)
SPOT.data.spot_blend = 0.4
SPOT.data.color = (1.0, 0.95, 0.8)
SPOT.data.energy = 0
STGT = empty("stgt")
spc = SPOT.constraints.new("TRACK_TO")
spc.target, spc.track_axis, spc.up_axis = STGT, "TRACK_NEGATIVE_Z", "UP_Y"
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


class Dog:
    def __init__(self):
        self.objs = []
        a = self.objs.append
        self.root = empty("dog")
        r = self.root
        a(obj(sph, "dogfur", (0, 0, 0.42), (0.17, 0.32, 0.17), parent=r))
        self.legs = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                p = empty("dl", (0.1 * sx, 0.2 * sy, 0.36), r)
                a(obj(cyl, "dogfur", (0, 0, -0.17), (0.05, 0.05, 0.17), parent=p))
                a(obj(sph, "catw", (0, -0.02, -0.34), (0.06, 0.07, 0.035), parent=p))
                self.legs.append(p)
        self.head = empty("dh", (0, -0.34, 0.58), r)
        h = self.head
        a(obj(sph, "dogfur", (0, -0.04, 0.05), (0.16, 0.15, 0.15), parent=h))
        a(obj(sph, "catw", (0, -0.2, 0.0), (0.085, 0.11, 0.075), parent=h))
        a(obj(sph, "black", (0, -0.31, 0.03), (0.035, 0.025, 0.028), parent=h))
        for sx in (-1, 1):
            a(obj(sph, "white", (0.065 * sx, -0.16, 0.1), (0.035, 0.02, 0.04), parent=h))
            a(obj(sph, "black", (0.065 * sx, -0.178, 0.1), (0.017, 0.01, 0.022), parent=h))
            a(obj(sph, "meat", (0.15 * sx, 0.0, 0.02), (0.04, 0.08, 0.13), (0, R(-20 * sx), 0), parent=h))
        self.tongue = obj(sph, "pink", (0, -0.28, -0.06), (0.04, 0.07, 0.012), parent=h)
        a(self.tongue)
        a(obj(cyl, "red", (0, -0.28, 0.5), (0.14, 0.14, 0.025), (R(70), 0, 0), parent=r))
        self.tail = empty("dt", (0, 0.3, 0.5), r)
        a(obj(cyl, "dogfur", (0, 0, 0.13), (0.03, 0.03, 0.14), parent=self.tail))
        self.pose(visible=False)

    def pose(self, loc=(0, 0, -50), face=0.0, walk=0.0, wag=0.0, lick=0.0, nod=0.0, visible=True, scale=1.0):
        self.root.location = loc
        self.root.rotation_euler = (0, 0, face)
        self.root.scale = (scale,) * 3
        for i, p in enumerate(self.legs):
            p.rotation_euler = (R(25 * walk * (1 if i in (0, 3) else -1)), 0, 0)
        self.head.rotation_euler = (R(nod), 0, 0)
        self.tail.rotation_euler = (R(40), R(wag), 0)
        self.tongue.scale = (0.04, 0.07 + 0.06 * lick, 0.012)
        self.tongue.location.y = -0.28 - 0.06 * lick
        for o in self.objs:
            o.hide_render = not visible
        self.tongue.hide_render = (not visible) or lick <= 0


DOG = Dog()
BOSS = Char("boss", (0.8, 0.58, 0.42), "suit", "suit", hair="short", hair_m="black", scale=1.05, spiral=True)
for o in [obj(cube, "shirtW", (0, -0.205, 0.5), (0.09, 0.012, 0.2), parent=BOSS.torso),
          obj(cube, "tie", (0, -0.22, 0.45), (0.035, 0.012, 0.17), parent=BOSS.torso),
          obj(cube, "black", (0, -0.33, 0.4), (0.25, 0.03, 0.06), parent=BOSS.head, bevel=0.02)]:
    BOSS.objs.append(o)
GIRL = QUEUE[4]
for o in [obj(sph, "q4_hair", (0, 0.3, 0.48), (0.13, 0.14, 0.2), parent=GIRL.head),
          obj(sph, "q4_hair", (0, 0.06, 0.4), (0.37, 0.35, 0.33), parent=GIRL.head)]:
    GIRL.objs.append(o)


def micro(parent):
    e = empty("mic", (0.04, -0.47, 0.15), parent)
    e.rotation_euler = (R(-15), 0, 0)
    a = [obj(cyl, "micH", (0, 0, -0.2), (0.03, 0.03, 0.17), parent=e),
         obj(sph, "micG", (0, 0, 0.0), (0.07, 0.07, 0.075), parent=e)]
    return a


MIC_G = micro(GARY.head)
MIC_C = micro(COPS[0].head)
STICKS = [obj(cyl, "stick", (0, 0, -0.22), (0.018, 0.018, 0.25), parent=COPS[1].hands[i]) for i in (0, 1)]
PAPER = obj(cube, "paper", (0, -0.08, 0.0), (0.16, 0.012, 0.22), (R(-30), 0, 0), parent=BOSS.hands[1])
DPAPER = obj(cube, "paper", (0, 0.0, 0.6), (0.17, 0.23, 0.006), parent=DOG.root)
SIGN = obj(cube, "ink", (0.02, 0.06, 0.61), (0.1, 0.02, 0.004), parent=DOG.root)
PEN = obj(cyl, "ink", (0, -0.05, 0.05), (0.015, 0.015, 0.12), (R(70), 0, 0), parent=GARY.hands[1])
PROPS = MIC_G + MIC_C + STICKS + [PAPER, DPAPER, SIGN, PEN]


def show(objs, v):
    for o in objs:
        o.hide_render = not v


LAMPM = M("lamp").node_tree.nodes["Principled BSDF"]


def morning(s=0.0):
    """s=1: Morgenrot (6 Uhr), s=0: heller Tag."""
    BG.inputs[0].default_value = (*lerp3((0.45, 0.68, 1.0), (0.85, 0.5, 0.45), s), 1)
    BG.inputs[1].default_value = lerp(0.9, 0.55, s)
    SUN.data.energy = lerp(3.5, 1.6, s)
    SUN.data.color = lerp3((1.0, 0.92, 0.8), (1.0, 0.55, 0.3), s)
    SUN.rotation_euler = (R(lerp(50, 75, s)), R(10), R(-35))
    for L in LAMPS:
        L.data.energy = lerp(0, 120, s)
    PORCH.data.energy = 0
    WINON.inputs["Emission Strength"].default_value = lerp(0.0, 1.0, s)
    LAMPM.inputs["Emission Strength"].default_value = lerp(0.0, 4.0, s)
    for i in range(3):
        M(f"winW{i}").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.0001
    moon.hide_render = True
    TBLINK.hide_render = True
# ---------------------------------------------------------------- Bewegung
GP = Vector((0.5, -6.2, 0.0))
WIN_ON = 9.3          # ab hier sind alle Fenster an
POL_T = 30.43
LIMO_T = 50.77


def win_lights(T):
    for i, t0 in ((1, 9.3), (2, 10.2)):
        k = clamp((T - t0) / 0.15)
        M(f"winW{i}").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.0001 + 3.0 * k
    WINON.inputs["Emission Strength"].default_value = 3.0 + 2.0 * clamp((T - 8.9) / 0.2)


def party(T, on, e=500):
    for i, L in enumerate(PARTY):
        a = T * 1.3 + i * 2.1
        L.location = (GP.x + 3.0 * math.cos(a), GP.y + 2.2 * math.sin(a) - 1.0, 3.2)
        L.data.energy = e if on else 0
        L.data.color = PCOL[int(hsh(math.floor(T * 3.3), i) * len(PCOL))]


def spot(on, tgt=None, e=900):
    if not on:
        SPOT.data.energy = 0
        return
    t = Vector(tgt or (GP.x, GP.y, 1.0))
    SPOT.location = (t.x + 1.5, t.y - 4.5, 7.5)
    STGT.location = t
    SPOT.data.energy = e


def gary_sing(T, t, loud=1.0, loc=None, mic=True, **kw):
    p = Vector(loc) if loc else GP
    mo = "wide" if hsh(math.floor(T * 6), 3) > 0.35 else "open"
    d = dict(loc=(p.x + bob(T, 0.35, 0.06), p.y, p.z + 0.04 * abs(bob(T, 1.0, 1))), face=R(bob(T, 0.3, 10)),
             tilt=R(bob(T, 0.5, 5)), lean=-6 * loud, nod=-12 * loud + bob(T, 1.0, 4), htilt=bob(T, 0.45, 10),
             arms=((70 + 40 * loud + bob(T, 1.2, 15), 40 + 30 * loud), (95, 18)), mouth=mo, brows=14 * loud,
             spiral=True, spin=T * 4, squash=1 + 0.04 * loud * bob(T, 2.0, 1), puff=0.0)
    d.update(kw)
    GARY.pose(**d)
    show(MIC_G, mic)


def face_to(a, b):
    return math.atan2(b[0] - a[0], -(b[1] - a[1]))


def crowd_pos(i):
    a = R(-80 + i * 160 / 8)
    r = 3.3 + 0.5 * (i % 2)
    return Vector((GP.x + r * math.sin(a), GP.y - r * math.cos(a), 0.0))


def crowd_home(i):
    xs = [-9.5, -7.5, -14.5, 6.0, 7.5, -12.5, 8.5, -16.0, 2.0]
    return Vector((xs[i], -0.6, FZ0))


def crowd(T, mode, idx=range(9), walk_k=1.0):
    for i in idx:
        c = QUEUE[i]
        p = crowd_pos(i)
        if mode == "walk":
            h = crowd_home(i)
            k = clamp(walk_k - 0.06 * i)
            q = h.lerp(p, ease(k))
            st = math.sin(T * 9 + i) * 28 * (1 if 0 < k < 1 else 0)
            c.pose(loc=q, face=face_to(q, p) if k < 1 else face_to(p, GP), arms=((st, 10), (-st, 10)), legs=(st, -st),
                   mouth="smile", nod=-4)
        elif mode == "dance":
            j = abs(math.sin(T * 5.2 + i * 1.3))
            up = 150 + 25 * math.sin(T * 5.2 + i)
            c.pose(loc=(p.x, p.y, 0.18 * j), face=face_to(p, GP) + R(bob(T + i, 0.6, 15)), arms=((up, 20), (up, 20)),
                   legs=(10 * j, -10 * j), mouth="wide" if j > 0.5 else "open", nod=-15, htilt=bob(T + i, 1.1, 12),
                   squash=1 + 0.06 * j)
        elif mode == "freeze":
            c.pose(loc=p, face=face_to(p, GP), arms=((150, 20), (150, 20)), mouth="o", eye=1.3, nod=-10)
        elif mode == "watch":
            c.pose(loc=p, face=face_to(p, GP), arms=((10, 8), (95, 10)), mouth="o", eye=1.15, nod=-6)


def nb_pos():
    return Vector((GP.x + 2.0, GP.y + 0.6, 0.0))


POLC = Vector((6.8, -11.0, 0.0))


def polcar_at(T):
    k = eout((T - POL_T) / 1.6)
    POLCAR.location = (lerp(30, POLC.x, k), POLC.y, 0)
    POLCAR.rotation_euler = (0, R(-2 * (1 - k) * math.sin(T * 3)), 0)
    police_lights(T, True)


LIMOC = Vector((-0.5, -10.2, 0.0))


def limo_at(T):
    k = eout((T - LIMO_T) / 2.0)
    LIMO.location = (lerp(-34, LIMOC.x, k), LIMOC.y, 0)


# ================================================================ NEU: Polizeichef-Welt (Teil 1 + 2)
mat("dough", (0.85, 0.55, 0.25), 0.6)
mat("icing", (1.0, 0.45, 0.7), 0.35)
mat("gold", (1.0, 0.75, 0.15), 0.25, metal=0.8)
mat("sash", (0.85, 0.1, 0.12), 0.5)
mat("pop", (1.0, 0.92, 0.55), 0.8)
mat("bag", (0.55, 0.42, 0.25), 0.85)
mat("thiefS", (0.15, 0.15, 0.18), 0.7)
mat("gray", (0.7, 0.7, 0.72), 0.6)
mat("awn", (1.0, 0.5, 0.75), 0.6)
mat("dsign", (1.0, 0.4, 0.7), emit=3.0)
tor = bpy.ops.mesh.primitive_torus_add


def donut(parent, loc=(0, -0.06, 0.06), s=1.0, rot=(R(90), 0, 0)):
    d = obj(tor, "dough", loc, (s, s, s), rot, parent=parent, major_radius=0.08, minor_radius=0.035)
    i = obj(tor, "icing", (0, 0, 0.012), (1, 1, 1), parent=d, major_radius=0.08, minor_radius=0.03)
    return [d, i]


# Donut-Laden = Nachbarhaus (Tür x 5.6..6.4)
box("awn", 5.3, 6.7, -0.75, 0.0, 2.3, 2.42)
text("DONUTS", "dsign", (6.0, -0.06, 2.75), 0.55)
obj(cyl, "pole", (8.7, -0.35, 1.2), (0.04, 0.04, 1.2))
GIANT = obj(tor, "dough", (8.7, -0.4, 2.9), (1, 1, 1), (R(90), 0, 0), major_radius=0.6, minor_radius=0.26)
obj(tor, "icing", (0, 0, 0.09), (1, 1, 1), parent=GIANT, major_radius=0.6, minor_radius=0.22)

# Lenkrad im Polizeiauto
WHEEL = obj(tor, "tire", (-0.55, -0.35, 1.0), (1, 1, 1), (0, R(65), 0), parent=POLCAR, major_radius=0.17, minor_radius=0.025)

# Requisiten
DON_C = [donut(COPS[i].hands[1]) for i in (0, 1)]
DON_Q = [donut(QUEUE[i].hands[1]) for i in range(9)]
POPC = [obj(cyl, "white", (0, -0.2, 0.16), (0.2, 0.2, 0.24), parent=QUEUE[2].hands[1]),
        obj(cyl, "red", (0, -0.2, 0.16), (0.205, 0.205, 0.07), parent=QUEUE[2].hands[1])]
POPC += [obj(sph, "pop", (0.1 * math.cos(a), -0.2 + 0.1 * math.sin(a), 0.44), (0.09, 0.09, 0.08), parent=QUEUE[2].hands[1])
         for a in (0, 1.25, 2.5, 3.75, 5.0)] + [obj(sph, "pop", (0, -0.2, 0.5), (0.09, 0.09, 0.08), parent=QUEUE[2].hands[1])]
SASH = obj(cube, "sash", (0, -0.215, 0.36), (0.07, 0.012, 0.42), (0, R(38), 0), parent=BOSS.torso)
SUNG = BOSS.objs[-1]          # Sonnenbrille (zuletzt angehängt)
HATG = [obj(cyl, "navy", (0, 0.02, 0.5), (0.44, 0.44, 0.14), parent=GARY.head, vertices=32),
        obj(cyl, "navy", (0, 0.0, 0.66), (0.52, 0.5, 0.04), parent=GARY.head, vertices=32),
        obj(cube, "visor", (0, -0.4, 0.42), (0.3, 0.14, 0.02), (R(-12), 0, 0), parent=GARY.head, bevel=0.01),
        obj(cyl, "gold", (0, -0.47, 0.58), (0.07, 0.07, 0.015), (R(90), 0, 0), parent=GARY.head)]
MEDAL = [obj(cyl, "gold", (0, -0.24, 0.32), (0.09, 0.09, 0.02), (R(90), 0, 0), parent=GARY.torso),
         obj(cube, "sash", (0, -0.225, 0.5), (0.05, 0.01, 0.12), parent=GARY.torso)]
THIEF = Char("thief", (0.9, 0.68, 0.55), "thiefS", "black", hair="none", scale=1.0)
for o in [obj(sph, "black", (0, 0.02, 0.5), (0.36, 0.34, 0.26), parent=THIEF.head),
          obj(cube, "black", (0, -0.3, 0.4), (0.3, 0.05, 0.07), parent=THIEF.head, bevel=0.02)]:
    THIEF.objs.append(o)
for z in (0.15, 0.35, 0.55):
    THIEF.objs.append(obj(cube, "white", (0, 0, z), (0.32, 0.22, 0.035), parent=THIEF.torso, bevel=0.01))
BAG = [obj(sph, "bag", (0, 0.0, -0.3), (0.3, 0.26, 0.32), parent=THIEF.hands[1]),
       text("$", "gold", (0, -0.27, -0.3), 0.35, parent=THIEF.hands[1])]
BOSS2 = Char("boss2", (0.93, 0.72, 0.6), "suit", "suit", hair="short", hair_m="gray", mustache=True, scale=1.08)
for o in [obj(cube, "shirtW", (0, -0.205, 0.5), (0.09, 0.012, 0.2), parent=BOSS2.torso),
          obj(cube, "red", (0, -0.22, 0.45), (0.035, 0.012, 0.17), parent=BOSS2.torso)]:
    BOSS2.objs.append(o)
PROPS2 = sum(DON_C, []) + sum(DON_Q, []) + POPC + [SASH] + HATG + MEDAL + BAG


def car_place(c, T=0.0, loc=(0, 0, 0), yaw=0.0, roll=0.0):
    POLCAR.location = loc
    POLCAR.rotation_euler = (roll, 0, yaw)


def in_car(c, local, **kw):
    """Figur sitzt im Polizeiauto (local = Sitz relativ zum Auto)."""
    bpy.context.view_layer.update()
    w = POLCAR.matrix_world @ Vector((local[0], local[1], -0.3))
    d = dict(loc=w, face=POLCAR.rotation_euler.z - R(90), legs=(85, 85), arms=((60, 8), (60, 8)))
    d.update(kw)
    c.pose(**d)


SEAT_D = (0.1, -0.35)     # Fahrer (Seite zur Kamera)
SEAT_P = (0.1, 0.35)      # Beifahrer
SEAT_B1 = (0.95, -0.35)   # hinten
SEAT_B2 = (0.95, 0.35)


def win_lights2(T, t1, t2):
    for i, t0 in ((1, t1), (2, t2)):
        k = clamp((T - t0) / 0.15)
        M(f"winW{i}").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.0001 + 3.0 * k
    WINON.inputs["Emission Strength"].default_value = 3.0 + 2.0 * clamp((T - t1 + 0.4) / 0.2)


def ring_pos(i, c, r0=3.4):
    a = R(-75 + i * 150 / 8)
    r = r0 + 0.5 * (i % 2)
    return Vector((c[0] + r * math.sin(a), c[1] + r * math.cos(a) * 0.55 + 1.0, 0.0))


def crowd2(T, mode, c, look, idx=range(9), held=False):
    for i in idx:
        q = QUEUE[i]
        p = ring_pos(i, c)
        f = face_to(p, look)
        if mode == "watch":
            q.pose(loc=p, face=f, arms=((10, 8), (95, 10)), mouth="o", eye=1.15, nod=-6)
        elif mode == "cheer":
            j = abs(math.sin(T * 6 + i * 1.7))
            q.pose(loc=(p.x, p.y, 0.25 * j), face=f, arms=((160, 25 + 10 * j), (160, 25 + 10 * j)), mouth="wide",
                   legs=(15 * j, -15 * j), nod=-12, squash=1 + 0.05 * j)
        elif mode == "dance":
            j = abs(math.sin(T * 5.2 + i * 1.3))
            up = 150 + 25 * math.sin(T * 5.2 + i)
            q.pose(loc=(p.x, p.y, 0.18 * j), face=f + R(bob(T + i, 0.6, 15)), arms=((up, 20), (up, 20)),
                   legs=(10 * j, -10 * j), mouth="wide" if j > 0.5 else "open", nod=-15, htilt=bob(T + i, 1.1, 12),
                   squash=1 + 0.06 * j)
        elif mode == "scream":
            q.pose(loc=p, face=f, arms=((150, 30), (150, 30)), mouth="wide", eye=1.35, brows=22, nod=-8,
                   lean=-6 + 4 * bob(T + i, 3, 1))
        elif mode == "sleep":
            q.pose(loc=(p.x, p.y + 0.4, 0), pitch=R(90), face=R(90 * (i % 2)), mouth="o", eye=0.15)
        if held:
            show(DON_Q[i], q.visible)


def run_pose(c, a, b, k, T, f=10, **kw):
    q = Vector(a).lerp(Vector(b), k)
    st = math.sin(T * f) * 32 * (1 if 0 < k < 1 else 0)
    d = dict(loc=q, face=face_to(a, b), arms=((st + 20, 10), (-st + 20, 10)), legs=(st, -st), lean=12)
    d.update(kw)
    c.pose(**d)
    return q


def pant(c, loc, look, T, **kw):
    br = abs(math.sin(T * 7))
    d = dict(loc=loc, face=face_to(loc, look), lean=38 + 6 * br, nod=-30, arms=((40, 25), (40, 25)), mouth="wide",
             eye=0.7, brows=-10, squash=1 + 0.05 * br, legs=(8, -8))
    d.update(kw)
    c.pose(**d)


# ================================================================ NEU: Rathaus-Welt (Teil 3 + 4)
import colorsys
mat("marble", (0.9, 0.88, 0.82), 0.5)
mat("marbleD", (0.75, 0.72, 0.66), 0.55)
mat("doorIn", (1.0, 0.72, 0.4), emit=2.5)
mat("bulb", (1.0, 0.8, 0.45), emit=6.0)
mat("banner", (0.75, 0.05, 0.1), 0.6)
mat("steelbox", (0.45, 0.47, 0.5), 0.4, metal=0.6)
mat("btnR", (1.0, 0.05, 0.03), 0.3, emit=0.6)
mat("warnY", (1.0, 0.8, 0.05), 0.5)
mat("stageM", (0.18, 0.1, 0.06), 0.6)
mat("cloth", (0.95, 0.95, 0.97), 0.7)
mat("tvscr", (0.05, 0.12, 0.35), emit=1.5)
mat("tvtxt", (1.0, 1.0, 1.0), emit=4.0)
mat("tvred", (0.9, 0.05, 0.05), emit=2.5)
mat("tvyel", (1.0, 0.85, 0.1), emit=4.0)
mat("lens", (1.0, 0.95, 0.7), emit=8.0)
mat("plug", (0.1, 0.1, 0.11), 0.5)
CH = []
a = CH.append
a(box("marble", -5.6, 4.3, -0.45, -0.25, 0, 8.0))
a(box("marbleD", -5.4, 4.1, -1.9, -0.45, 0.12, 0.3))
a(box("marbleD", -5.4, 4.1, -1.5, -0.45, 0.3, 0.48))
for x in (-5.0, -3.5, -2.1, 0.3, 1.8):
    a(obj(cyl, "marble", (x, -1.05, 3.24), (0.26, 0.26, 2.76), vertices=20))
    a(box("marbleD", x - 0.36, x + 0.36, -1.41, -0.69, 0.48, 0.66))
    a(box("marbleD", x - 0.36, x + 0.36, -1.41, -0.69, 5.82, 6.0))
a(box("marble", -5.7, 4.4, -1.45, -0.25, 6.0, 6.9))
a(text("CITY HALL", "gold", (-0.65, -1.47, 6.45), 0.6))
for i, (x0, x1) in enumerate(((-5.2, 3.9), (-4.0, 2.7), (-2.6, 1.3))):
    a(box("marble", x0, x1, -1.3, -0.3, 6.9 + 0.4 * i, 7.3 + 0.4 * i))
DOORIN = box("doorIn", -1.7, -0.1, -0.48, -0.44, 0.48, 3.4)
a(DOORIN)
a(box("banner", -1.95, 0.15, -1.42, -1.36, 4.2, 5.0))
a(text("MAYOR'S GALA", "white", (-0.9, -1.44, 4.6), 0.26))
BULBS = []
for row, z0 in enumerate((5.5,)):
    for i in range(34):
        x = -5.5 + i * 9.7 / 33
        z = z0 - 0.35 * math.sin(math.pi * ((x + 5.5) % 2.4) / 2.4)
        BULBS.append(obj(sph, "bulb", (x, -1.62, z), (0.06, 0.06, 0.07), segments=10, ring_count=6))
CH += BULBS
# Stromkasten mit rotem Knopf (rechts am Rathaus)
a(box("steelbox", 3.0, 3.8, -0.62, -0.45, 1.15, 2.35, bevel=0.03))
BTN = obj(cyl, "btnR", (3.4, -0.68, 1.65), (0.2, 0.2, 0.07), (R(90), 0, 0))
a(BTN)
a(box("warnY", 2.75, 4.05, -0.48, -0.45, 2.75, 3.2))
a(text("DO NOT TOUCH", "black", (3.4, -0.5, 2.97), 0.17))
a(text("MAIN POWER", "white", (3.4, -0.64, 2.12), 0.12))
# Bühne + Pult
a(box("stageM", 0.6, 4.4, -5.4, -3.4, 0, 0.55))
a(box("banner", 0.6, 4.4, -5.42, -5.38, 0.02, 0.5))
a(box("wood", 2.2, 2.8, -4.55, -4.2, 0.55, 1.6, bevel=0.03))
a(obj(cyl, "gold", (2.5, -4.57, 1.2), (0.16, 0.16, 0.015), (R(90), 0, 0)))
MICST = [obj(cyl, "pole", (2.5, -4.6, 1.72), (0.015, 0.015, 0.13)),
         obj(sph, "micG", (2.5, -4.6, 1.9), (0.07, 0.07, 0.075))]
CH += MICST
# Buffet
a(box("cloth", -4.9, -3.0, -3.0, -2.5, 0.12, 0.95))
PILE = []
for lvl, n in enumerate((4, 3, 2, 1)):
    for j in range(n):
        x = -3.95 - (n - 1) * 0.11 + j * 0.22
        d = obj(tor, "dough", (x, -2.75, 1.0 + lvl * 0.075), (1.3, 1.3, 1.3), major_radius=0.08, minor_radius=0.035)
        obj(tor, "icing", (0, 0, 0.012), (1, 1, 1), parent=d, major_radius=0.08, minor_radius=0.03)
        PILE.append(d)
CH += PILE
# Hund: Polizeimütze
HATD = [obj(cyl, "navy", (0, -0.04, 0.22), (0.13, 0.13, 0.05), parent=DOG.head, vertices=24),
        obj(cyl, "navy", (0, -0.05, 0.27), (0.16, 0.15, 0.012), parent=DOG.head, vertices=24),
        obj(cube, "visor", (0, -0.17, 0.19), (0.09, 0.05, 0.008), (R(-12), 0, 0), parent=DOG.head),
        obj(cyl, "gold", (0, -0.17, 0.24), (0.025, 0.025, 0.006), (R(90), 0, 0), parent=DOG.head)]
# echter Bürgermeister: Perücke
WIG = [o for o in BOSS2.objs if o.parent == BOSS2.head and o.data.materials[0].name == "gray"]
WIGF = obj(sph, "gray", (0, 0, -100), (0.36, 0.33, 0.2), segments=32, ring_count=16)
# Taschenlampe
FLASH = [obj(cyl, "pole", (0, 0, -0.1), (0.055, 0.055, 0.14), parent=GARY.hands[1]),
         obj(cyl, "lens", (0, 0, -0.245), (0.07, 0.07, 0.012), parent=GARY.hands[1])]
bpy.ops.object.light_add(type="SPOT", location=(0, 0, -50))
TORCH = bpy.context.object
TORCH.data.spot_size = R(38)
TORCH.data.spot_blend = 0.5
TORCH.data.color = (1.0, 0.95, 0.8)
TORCH.data.energy = 0
TORCH.data.shadow_soft_size = 0.05
TTGT = empty("ttgt")
tcc = TORCH.constraints.new("TRACK_TO")
tcc.target, tcc.track_axis, tcc.up_axis = TTGT, "TRACK_NEGATIVE_Z", "UP_Y"
# Kabel + Stecker + Steckdose (am Donut-Laden)
SOCK = box("steelbox", 4.85, 5.2, -0.06, 0.0, 0.45, 0.8)
CABG = box("plug", 0.8, 4.4, -2.25, -2.15, 0.12, 0.17)
CAB = obj(cyl, "plug", (0, 0, -100), (0.04, 0.04, 1))
PLUG = empty("plug", (0, 0, -100))
box("plug", -0.1, 0.1, -0.1, 0.1, -0.12, 0.12, parent=PLUG, bevel=0.02)
for sx in (-1, 1):
    box("steel", 0.04 * sx - 0.012, 0.04 * sx + 0.012, -0.012, 0.012, 0.12, 0.22, parent=PLUG)
PLUGO = [o for o in bpy.data.objects if o.parent == PLUG]
SPARKS = [obj(sph, "spark", (0, 0, -100), (0.05, 0.05, 0.05), segments=8, ring_count=4) for _ in range(14)]
# Schlafzimmer (Flur) + Fernseher
BED = [box("wood", -2.72, -0.9, 2.3, 4.72, FZ0, FZ0 + 0.4),
       box("cloth", -2.68, -0.94, 2.34, 4.68, FZ0 + 0.4, FZ0 + 0.62),
       box("bedB", -2.7, -0.92, 2.32, 3.95, FZ0 + 0.62, FZ0 + 1.1, bevel=0.06),
       obj(sph, "cloth", (-1.8, 4.35, FZ0 + 0.75), (0.55, 0.25, 0.16)),
       box("wood", -2.72, -0.9, 4.62, 4.72, FZ0, FZ0 + 1.3)]
TV = [box("black", 2.66, 2.74, 0.95, 2.45, 1.3, 2.15),
      box("tvscr", 2.645, 2.66, 1.02, 2.38, 1.36, 2.09),
      box("tvred", 2.64, 2.645, 1.02, 2.38, 1.36, 1.56)]
TVROT = (R(90), 0, R(-90))
TVTXT = [text("BREAKING NEWS", "tvtxt", (2.632, 1.7, 1.46), 0.12, rot=TVROT, extrude=0.002),
         text("NEW MAYOR:", "tvtxt", (2.632, 1.7, 1.93), 0.12, rot=TVROT, extrude=0.002),
         text("GARY!", "tvyel", (2.632, 1.7, 1.73), 0.22, rot=TVROT, extrude=0.002)]
PROPS3 = HATD + WIG + [WIGF] + FLASH + [CAB] + PLUGO + SPARKS

CITYMUL = None
for lk in M("cityM").node_tree.links:
    if lk.to_socket.name == "Emission Strength":
        CITYMUL = lk.from_node
CITYB = M("cityM").node_tree.nodes["Principled BSDF"]
WHITEB = M("white").node_tree.nodes["Principled BSDF"]
WHITEB.inputs["Emission Color"].default_value = (0.92, 0.92, 0.9, 1)
BULBB = M("bulb").node_tree.nodes["Principled BSDF"]
DOORB = M("doorIn").node_tree.nodes["Principled BSDF"]
DSIGNB = M("dsign").node_tree.nodes["Principled BSDF"]
EMS = lambda name: M(name).node_tree.nodes["Principled BSDF"]


def glow_eyes(k):
    WHITEB.inputs["Emission Strength"].default_value = 2.5 * k


def power(k_lamp=1.0, k_win=1.0, k_city=1.0, k_hall=1.0, k_sky=1.0):
    """Licht der Stadt dimmen (0 = Stromausfall)."""
    for L in LAMPS:
        L.data.energy = 300 * k_lamp
    LAMPM.inputs["Emission Strength"].default_value = 12.0 * k_lamp + 0.0001
    PORCH.data.energy = 70 * k_lamp
    WINON.inputs["Emission Strength"].default_value = 3.0 * k_win + 0.0001
    for i in range(3):
        EMS(f"winW{i}").inputs["Emission Strength"].default_value = 3.0 * k_win + 0.0001
    CITYMUL.inputs[1].default_value = 3.0 * k_city
    BULBB.inputs["Emission Strength"].default_value = 6.0 * k_hall + 0.0001
    DOORB.inputs["Emission Strength"].default_value = 2.5 * k_hall + 0.0001
    DSIGNB.inputs["Emission Strength"].default_value = 3.0 * k_hall + 0.0001
    BG.inputs[1].default_value = 0.15 + 0.85 * k_sky
    SUN.data.energy = 0.08 + 0.37 * k_sky
    TBLINK.hide_render = k_city < 0.5


def hue(h, s=0.9, v=1.0):
    return colorsys.hsv_to_rgb(h % 1.0, s, v)


def disco(T, on=True):
    """Ganze Stadt in Disco-Farben."""
    c = (*hue(T * 0.35), 1)
    c2 = (*hue(T * 0.35 + 0.33), 1)
    c3 = (*hue(T * 0.35 + 0.66), 1)
    CITYB.inputs["Emission Color"].default_value = c if on else (1.0, 0.78, 0.4, 1)
    CITYMUL.inputs[1].default_value = 5.0 if on else 3.0
    for nm, cc in (("winOn", c2), ("winW0", c3), ("winW1", c), ("winW2", c2)):
        EMS(nm).inputs["Emission Color"].default_value = cc if on else (1.0, 0.78, 0.38, 1)
        if on:
            EMS(nm).inputs["Emission Strength"].default_value = 5.0
    LAMPM.inputs["Emission Color"].default_value = c3 if on else (1.0, 0.85, 0.55, 1)
    for i, L in enumerate(LAMPS):
        L.data.color = hue(T * 0.35 + i * 0.5)[:3] if on else (1.0, 0.78, 0.5)
    BULBB.inputs["Emission Color"].default_value = c2 if on else (1.0, 0.8, 0.45, 1)


def disco_off():
    disco(0, False)
    for i in (1, 2):
        EMS(f"winW{i}").inputs["Emission Color"].default_value = (1.0, 0.78, 0.38, 1)


def boss2(wig=True, **kw):
    BOSS2.pose(**kw)
    show(WIG, wig and BOSS2.visible)


def dog_hat(on=True):
    show(HATD, on and not DOG.objs[0].hide_render)


def torch(on, tgt=None, e=900):
    show(FLASH, on and GARY.visible)
    if not on:
        TORCH.data.energy = 0
        return
    TORCH.location = hand_pos(GARY, 1, (0, 0, -0.3))
    TTGT.location = tgt
    TORCH.data.energy = e


def plug_at(p, rot=(0, 0, 0)):
    PLUG.location = p
    PLUG.rotation_euler = rot
    show(PLUGO, True)
    set_line(CAB, (4.4, -2.2, 0.145), Vector(p) + Vector((0, 0, -0.12)), 0.04)


# ---------------------------------------------------------------- Szenen Teil 3
WIN = (-9, -9)
GS = Vector((2.5, -3.95, 0.55))      # Gary am Pult
BS = Vector((3.75, -4.0, 0.55))      # Kumpel auf der Bühne
RM = Vector((-0.55, -5.7, 0.0))      # echter Bürgermeister
DOGP = Vector((0.2, -5.0, 0.0))
GL = Vector((-2.05, -2.45, 0.12))
GR = Vector((0.25, -2.45, 0.12))
CB1 = Vector((-4.45, -2.15, 0.12))
CB2 = Vector((-3.45, -2.15, 0.12))
BTNW = Vector((3.4, -0.99, 0.48))    # Gary lehnt am Knopf
T_HIC = 14.02
T_WIG = 45.71


def crowd_p(i):
    if i < 5:
        return Vector((0.2 + i * 1.1 + 0.15 * hsh(i, 5), -6.75 - 0.2 * hsh(i, 6), 0))
    return Vector((0.75 + (i - 5) * 1.1, -7.75 - 0.2 * hsh(i, 7), 0))


def crowd3(T, mode="watch", look=None, idx=range(9), surf=None):
    look = look or GS
    for i in idx:
        q = QUEUE[i]
        p = crowd_p(i)
        f = face_to(p, look)
        if mode == "watch":
            q.pose(loc=p, face=f, arms=((8, 8), (8, 8)), mouth="smile", nod=-4)
        elif mode == "gasp":
            q.pose(loc=p, face=f, arms=((70, 20), (70, 20)), mouth="o", eye=1.3, brows=20, lean=-6)
        elif mode == "confused":
            q.pose(loc=p, face=f, arms=((40, 30), (10, 8)), mouth="line", htilt=18 * (1 if i % 2 else -1), brows=-10)
        elif mode == "cheer":
            j = abs(math.sin(T * 6 + i * 1.7))
            q.pose(loc=(p.x, p.y, 0.25 * j), face=f, arms=((160, 25 + 10 * j), (160, 25 + 10 * j)), mouth="wide",
                   legs=(15 * j, -15 * j), nod=-12, squash=1 + 0.05 * j, brows=12)
        elif mode == "vote":
            q.pose(loc=p, face=f, arms=((8, 8), (175, 5)), mouth="smile", nod=-10, brows=8)
        elif mode == "surf":
            q.pose(loc=p, face=f, arms=((170, 12), (170, 12)), mouth="wide", nod=-30, brows=14)
        elif mode == "dance":
            j = abs(math.sin(T * 5.2 + i * 1.3))
            up = 150 + 25 * math.sin(T * 5.2 + i)
            q.pose(loc=(p.x, p.y, 0.18 * j), face=f + R(bob(T + i, 0.6, 15)), arms=((up, 20), (up, 20)),
                   legs=(10 * j, -10 * j), mouth="wide" if j > 0.5 else "open", nod=-15, htilt=bob(T + i, 1.1, 12),
                   squash=1 + 0.06 * j)
        elif mode == "lost":
            q.pose(loc=p, face=f + R(60 * math.sin(T * 0.9 + i * 2.1)), arms=((90, 12), (90, 12)), mouth="o",
                   eye=1.25 if hsh(math.floor(T * 2.5), i) > 0.12 else 0.08, brows=18)
        elif mode == "jump":
            q.pose(loc=p, face=f + R(180), arms=((150, 40), (150, 40)), mouth="wide", eye=1.35, brows=22, lean=-10)


def gary3(T, loc, **kw):
    d = dict(loc=loc, face=R(bob(T, 0.3, 8)), tilt=R(bob(T, 0.5, 4)), arms=((15, 12), (15, 12)), mouth="smile",
             spiral=True, spin=T * 4, brows=8)
    d.update(kw)
    GARY.pose(**d)
    show(MEDAL, GARY.visible)


def buddy(T, loc, sung=True, hic=0.0, **kw):
    d = dict(loc=(loc[0], loc[1], loc[2] + 0.22 * hic), face=0.0, arms=((10, 8), (10, 8)), mouth="smile",
             spiral=not sung, spin=T * 4, squash=1 + 0.12 * hic, tilt=R(bob(T, 0.45, 5)))
    d.update(kw)
    BOSS.pose(**d)
    show([SASH], BOSS.visible)
    SUNG.hide_render = not (sung and BOSS.visible)


def hicv(T, t0, w=0.12):
    return math.exp(-((T - t0) / w) ** 2)


def guards(T, salute=0.0, aside=0.0, look=None):
    for c, p, sx in ((COPS[2], GL, -1), (COPS[3], GR, 1)):
        q = p + Vector((0.6 * sx * aside, 0, 0))
        c.pose(loc=q, face=face_to(q, look) if look is not None else 0.0, mouth="line", brows=-12,
               arms=((5, 8), (8 + 140 * salute, 8 + 50 * salute)))


def stage_base(T, crowd="watch", look=None, boss_on=True, rm=True, dog=True, mic_stand=False):
    crowd3(T, crowd, look)
    if boss_on:
        buddy(T, BS, face=face_to(BS, (BS.x, -8, 0)) + R(-25), arms=((10, 8), (10, 8)))
    if rm:
        boss2(loc=RM, face=face_to(RM, GS), mouth="frown", brows=-15, arms=((8, 8), (8, 8)))
    if dog:
        DOG.pose(loc=DOGP, face=face_to(DOGP, GS), scale=1.3, wag=bob(T, 3, 30))
        dog_hat(False)
    show(MICST, mic_stand)
    guards(T)
    spot(True, (GS.x, GS.y, 1.6), e=700)


def gary_podium(T, **kw):
    d = dict(face=0.0, arms=((15, 12), (100, 12)), mouth="wide")
    d.update(kw)
    loc = d.pop("loc", GS)
    gary3(T, loc, **d)
    show(MIC_G, True)


def dance(c, loc, T, ph=0.0, face=0.0, **kw):
    j = abs(math.sin(T * 5.2 + ph))
    up = 150 + 25 * math.sin(T * 5.2 + ph)
    d = dict(loc=(loc[0] + 0.15 * math.sin(T * 2.6 + ph), loc[1], (loc[2] if len(loc) > 2 else 0) + 0.16 * j), face=face + R(bob(T + ph, 0.6, 20)),
             arms=((up, 25), (up - 40 * math.sin(T * 2.6 + ph), 25)), legs=(18 * j, -18 * j), mouth="wide",
             nod=-10, htilt=bob(T + ph, 1.1, 15), tilt=R(bob(T + ph, 1.1, 6)), squash=1 + 0.06 * j, brows=12)
    d.update(kw)
    c.pose(**d)


# ---------------------------------------------------------------- Szenen Teil 4
GD = Vector((-2.4, -5.9, 0.0))      # Gary im Dunkeln
SHOP = Vector((6.0, -0.9, 0.12))    # vor dem Donut-Laden
SOCKP = Vector((5.02, -0.14, 0.62))
GZ = Vector((4.55, -0.8, 0.12))     # Gary an der Steckdose
T_ZAP = 30.05
T_HIC1 = 42.22
T_HIC2 = 60.60
# Schlafzimmer
GB = Vector((-1.8, 2.5, 0.95))
DB = Vector((-1.3, 2.75, FZ0 + 1.1))
SLEEP = [(BOSS2, Vector((0.0, 0.55, 0.33))), (COPS[0], Vector((0.8, 0.5, 0.33))), (COPS[1], Vector((1.55, 0.6, 0.33))),
         (COPS[2], Vector((2.25, 0.5, 0.33)))]


def dark(T, eyes=1.0):
    power(0, 0, 0, 0, 0)
    glow_eyes(eyes)


def lit(T):
    power(1, 1, 1, 1, 1)
    disco(T, True)
    party(T, True, e=650)


def gary4(T, loc, **kw):
    gary3(T, loc, **kw)


def r1(t, T):  # You're fucking drunk, and you just turned off the whole city!
    dark(T)
    crowd3(T, "lost", look=(2.5, -10, 0))
    if t < 1.8:
        cam((2.6, -12.8, 2.2), (2.4, -6.6, 1.6), 24, t=t)
    else:
        gary4(T, BTNW, face=0.0, mouth="wide", brows=12, arms=((40, 30), (40, 30)), htilt=12)
        cam((3.4, -2.3, 2.05), (3.4, -0.99, 2.05), 30, t=t)


def bump(c, a, b, t, t_hit, T, fall_dir=1):
    if t < t_hit:
        k = t / t_hit
        p = a.lerp(b, k)
        st = math.sin(T * 6) * 20
        c.pose(loc=p, face=face_to(a, b), arms=((90, 10), (90, 10)), legs=(st, -st), mouth="o", eye=1.25, brows=16)
    else:
        u = ease((t - t_hit) / 0.35)
        back = (b - a).normalized() * -0.5 * u
        c.pose(loc=b + back + Vector((0, 0, 0.3 * u)), face=face_to(a, b), pitch=R(-80 * u), arms=((150, 30), (150, 30)),
               legs=(40 * u, 10 * u), mouth="wide", eye=1.35, brows=24)


def r2(t, T):  # It's so dark, everybody bumps into everybody.
    dark(T)
    crowd3(T, "lost", idx=range(4, 9), look=(2.5, -10, 0))
    bump(QUEUE[0], Vector((-0.6, -6.9, 0)), Vector((0.85, -6.9, 0)), t, 1.4, T)
    bump(QUEUE[1], Vector((2.3, -6.9, 0)), Vector((1.25, -6.9, 0)), t, 1.4, T)
    bump(QUEUE[2], Vector((2.0, -8.6, 0)), Vector((3.0, -8.6, 0)), t, 2.2, T)
    bump(QUEUE[3], Vector((4.2, -8.6, 0)), Vector((3.4, -8.6, 0)), t, 2.2, T)
    cam((1.9, -12.6, 1.6), (1.9, -7.6, 1.2), 24, t=t)


def r3(t, T):  # The real mayor screams: Who did this?
    dark(T)
    crowd3(T, "lost", look=(2.5, -10, 0))
    scream = t > 1.3
    boss2(wig=False, loc=RM, face=0.0, mouth="wide" if scream else "frown", brows=-30, eye=1.3,
          arms=((165, 35), (165, 35)) if scream else ((40, 30), (40, 30)), lean=-8 if scream else 0,
          squash=1 + 0.05 * abs(math.sin(T * 8)) * scream)
    fill((RM.x + 0.6, RM.y - 1.5, 2.3), 25)
    cam((RM.x + 0.2, RM.y - 2.3, 2.0), (RM.x, RM.y, 2.05), 28, shake=0.04 * scream, t=t)


def munch(i, c, p, T, talkit=False):
    chew = abs(math.sin(T * 9 + i))
    c.pose(loc=p, face=face_to(p, (p.x + 0.5 * (1 - 2 * i), -6, 0)), arms=((60, 10), (100 + 20 * chew, 10)),
           mouth=talk(T) if talkit else ("wide" if chew > 0.5 else "o"), puff=0.0 if talkit else 0.8 * chew, nod=-5,
           eye=1.2, brows=10)
    show(DON_C[i], True)


def r4(t, T):  # Nobody answers. The cops are still eating donuts in the dark.
    dark(T)
    show(PILE[-6:], False)
    for i, (c, p) in enumerate(((COPS[0], CB1), (COPS[1], CB2))):
        munch(i, c, p, T)
    fill((-3.9, -5.0, 2.0), 18)
    if t < 1.6:
        crowd3(T, "lost", look=(2.5, -10, 0))
        cam((0.6, -11.6, 1.7), (-0.2, -5.0, 1.4), 22, t=t)
    else:
        cam((-3.95, -6.0, 1.75), (-3.95, -3.4, 1.7), 28, t=t)


def r5(t, T):  # One cop says: They taste better in the dark.
    dark(T)
    show(PILE[-6:], False)
    munch(0, COPS[0], CB1, T, talkit=0.9 < t < 2.9)
    munch(1, COPS[1], CB2, T)
    fill((-4.4, -5.0, 2.0), 18)
    f = COPS[0].root.rotation_euler.z
    fw = Vector((math.sin(f), -math.cos(f), 0))
    cam(CB1 + fw * 1.35 + Vector((0.25, 0, 1.95)), CB1 + Vector((0, 0, 1.95)), 30, t=t)


def r6(t, T):  # You find a flashlight. Now you're the hero.
    dark(T)
    crowd3(T, "lost", look=GD)
    on = t > 0.15
    if t < 1.4:
        gary4(T, GD, face=0.0, arms=((10, 8), (35, -30)), mouth="wide", brows=-18, spiral=True)
        if on:
            torch(True, hand_pos(GARY, 1, (0, 0, -0.3)) + Vector((0.0, 0.05, 1.0)), e=40)
            fill((GD.x, GD.y - 0.6, 1.2), 8)
        else:
            show(FLASH, True)
        cam((GD.x + 0.1, GD.y - 1.5, 2.0), (GD.x, GD.y, 2.0), 30, t=t)
    else:
        u = t - 1.4
        gary4(T, GD, face=R(-15), arms=((40, -30), (170, 15)), mouth="smile", brows=-12, lean=-8, spiral=True,
              tilt=R(3 * math.sin(T * 2)))
        torch(True, Vector((GD.x - 1.0, GD.y + 6, 9)), e=1600)
        fill((GD.x + 0.6, GD.y - 1.2, 0.4), 30)
        cam((GD.x + 0.9, GD.y - 2.6, 0.45), (GD.x, GD.y, 1.9), 22, t=t)


def walkers(T, t, a, b, k):
    p = a.lerp(b, k)
    DOG.pose(loc=p + Vector((0.9, 0, 0)), face=face_to(a, b), walk=math.sin(T * 14), scale=1.3, nod=20 + 10 * math.sin(T * 9),
             wag=bob(T, 3, 40))
    dog_hat(False)
    st = math.sin(T * 7) * 25
    gary4(T, p, face=face_to(a, b), arms=((st + 10, 10), (70, 5)), legs=(st, -st), mouth="smile", spiral=True)
    torch(True, p + Vector((1.0, 0, 0.3)), e=900)
    for i in range(4):
        q = QUEUE[i]
        qp = p - (b - a).normalized() * (0.8 * (i + 1))
        st2 = math.sin(T * 7 + i) * 25
        q.pose(loc=qp, face=face_to(a, b), arms=((90, 15), (90, 15)), legs=(st2, -st2), mouth="o", eye=1.2, brows=12)
    return p


def r7(t, T):  # The dog takes the lead. He knows the way.
    dark(T)
    a, b = Vector((-3.0, -5.6, 0)), Vector((1.5, -5.6, 0))
    p = walkers(T, t, a, b, t / 2.67)
    cam((p.x + 3.4, -9.4, 1.4), (p.x, -5.6, 0.9), 24, t=t)


def r8(t, T):  # He walks straight to the donut shop.
    dark(T)
    k = clamp(t / 1.5)
    a, b = Vector((4.6, -2.8, 0.0)), SHOP
    p = a.lerp(b, k)
    DOG.pose(loc=p, face=face_to(a, b) if k < 1 else 0.0, walk=math.sin(T * 14) * (k < 1), scale=1.3,
             wag=bob(T, 4, 50), lick=1.0 if k >= 1 else 0.0, nod=-20 if k >= 1 else 15)
    dog_hat(False)
    gp = Vector((4.2, -2.6, 0.12))
    gary4(T, gp, face=face_to(gp, p), arms=((10, 10), (80, 5)), mouth="smile", spiral=True)
    torch(True, (p.x, p.y, 0.6) if t < 1.6 else (6.0, -0.06, 2.75), e=900)
    cam((4.4, -5.2, 1.4), (5.6, -0.6, 1.3), 24, t=t)


def r9(t, T):  # There's a big cable on the ground. You think: Why not?
    dark(T)
    DOG.pose(loc=SHOP, face=0.0, scale=1.3, wag=bob(T, 4, 50), lick=1.0, nod=-20)
    dog_hat(False)
    gp = Vector((3.45, -2.6, 0.0))
    shrug = ease((t - 2.4) / 0.3)
    if t < 2.3:
        gary4(T, gp, face=face_to(gp, (4.5, -2.2)), arms=((10, 10), (60, 5)), mouth="o", nod=25, spiral=True)
        torch(True, (4.55, -2.2, 0.15), e=900)
        plug_at((4.55, -2.2, 0.24), rot=(R(90), 0, R(90)))
        cam((4.1, -4.2, 1.5), (4.5, -2.2, 0.2), 26, t=t)
    else:
        gary4(T, gp, face=R(-10), arms=((60 * shrug, 50 * shrug), (60 * shrug, 50 * shrug)), mouth="smile", brows=20 * shrug,
              htilt=15 * shrug, spiral=True)
        torch(True, (4.6, -2.2, 0.15), e=600)
        hp = hand_pos(GARY, 1, (0, 0, -0.12))
        plug_at(hp, rot=(0, 0, 0))
        show(FLASH, False)
        fill((gp.x, gp.y - 1.0, 1.5), 25)
        cam((gp.x + 0.2, gp.y - 2.0, 1.9), (gp.x, gp.y, 1.85), 28, t=t)


def r10(t, T):  # You plug it in. Zap!
    dark(T)
    DOG.pose(loc=SHOP + Vector((0.4, -0.2, 0)), face=R(30), scale=1.3, wag=bob(T, 4, 50), lick=1.0)
    dog_hat(False)
    k = ease(t / 0.9)
    zap = T > T_ZAP
    zz = clamp((T - T_ZAP) / 1.0)
    j = (hsh(math.floor(T * 30), 3) - 0.5) * 0.08 if zap else 0
    gary4(T, GZ + Vector((j, 0, 0)), face=face_to(GZ, SOCKP), arms=((10, 10), (60 + 20 * k, 0)) if not zap else ((170, 60), (170, 60)),
          mouth="smile" if not zap else "wide", eye=1.0 if not zap else 1.4, brows=10 if not zap else 30,
          skin=(0.75, 0.85, 1.0) if zap and hsh(math.floor(T * 15), 4) > 0.5 else None, spin=T * (4 if not zap else 25),
          squash=1 + 0.06 * math.sin(T * 50) * zap, pitch=0)
    if not zap:
        hp = hand_pos(GARY, 1, (0, 0, -0.12))
        plug_at(hp.lerp(SOCKP, k), rot=(R(-90), 0, 0))
    else:
        plug_at(SOCKP, rot=(R(-90), 0, 0))
        for i, s in enumerate(SPARKS):
            a = hsh(i, math.floor(T * 20)) * math.tau
            r = 0.15 + 0.6 * hsh(i, math.floor(T * 20) + 5)
            s.location = (SOCKP.x + r * math.cos(a), SOCKP.y - 0.15, SOCKP.z + r * math.sin(a) + 0.4)
            s.hide_render = False
        fill((SOCKP.x, SOCKP.y - 0.8, 1.2), 250 * (1 - zz) + 30)
        power(k_hall=0.6 if hsh(math.floor(T * 12), 8) > 0.5 else 0.0, k_lamp=0, k_win=0, k_city=0, k_sky=0)
    glow_eyes(1.0)
    cam((6.3, -2.4, 1.6), (4.8, -0.5, 1.3), 26, shake=0.05 * zap, t=t)


def r11(t, T):  # The power is back. But now the whole city is a disco.
    if t < 0.6:
        dark(T)
        power(k_hall=1.0 if hsh(math.floor(T * 14), 6) > 0.5 else 0, k_lamp=0, k_win=0, k_city=0, k_sky=0)
        disco(T, True)
        cam((5.0, -3.6, 2.2), (6.0, -0.1, 2.7), 26, t=t)
    else:
        lit(T)
        crowd3(T, "cheer", look=(2, -2, 3))
        gary4(T, GZ + Vector((0, -0.6, 0.2 * abs(math.sin(T * 6)))), face=R(-20), arms=((165, 35), (165, 35)),
              mouth="wide", brows=20)
        u = ease((t - 0.6) / 3.8)
        cam((6.5, -15.0, 2.5 + 3.5 * u), (0.0, 0.0, 4.0 + 1.5 * u), 18, t=t)


def r12(t, T):  # Every window. Every street light. Every building.
    lit(T)
    if t < 1.0:
        cam((6.0, -3.6, 4.0), (7.2, 0.0, 4.4), 30, t=t)
    elif t < 2.0:
        cam((5.6, -4.0, 3.2), (5.0, -2.2, 4.3), 28, t=t)
    else:
        u = ease((t - 2.0) / 1.4)
        cam((12.5, -9.0, 1.0), (12.5, 2.0, 18 + 8 * u), 18, t=t)


def r13(t, T):  # The crowd dances. The cops dance. Your buddy dances. Hic.
    lit(T)
    crowd3(T, "dance", look=(2.5, -4, 0))
    car_place(None, loc=(-6.5, -9.0, 0))
    dance(COPS[0], Vector((-0.6, -5.6, 0)), T, 0.0, face_to((-0.6, -5.6), (-0.6, -9)))
    dance(COPS[1], Vector((0.4, -5.3, 0)), T, 1.7, face_to((0.4, -5.3), (0.4, -9)))
    if t < 1.1:
        cam((2.4, -12.0, 2.4), (2.4, -7.0, 1.3), 24, t=t)
    elif t < 2.2:
        cam((-1.9, -7.6, 1.6), (-0.1, -5.4, 1.6), 26, t=t)
    else:
        bp = Vector((3.4, -4.0, 0.55))
        hic = hicv(T, T_HIC1)
        dance(BOSS, Vector((bp.x, bp.y, bp.z + 0.4 * hic)), T, 2.4, 0.0, mouth="o" if hic > 0.3 else "wide",
              squash=1 + 0.15 * hic)
        show([SASH], True)
        SUNG.hide_render = False
        cam((3.5, -6.4, 2.0), (3.4, -4.0, 1.95), 28, t=t)


def r14(t, T):  # Even the real mayor dances, with no wig.
    lit(T)
    crowd3(T, "dance", look=(2.5, -4, 0))
    dance(BOSS2, RM, T, 0.5, 0.0, brows=18)
    show(WIG, False)
    WIGF.hide_render = True
    party(T, True, e=900)
    cam((RM.x + 0.5, RM.y - 2.6, 1.9 + 0.2 * math.sin(T)), (RM.x, RM.y, 1.75), 28, t=t)


def bedroom(T, gary_eye=1.0, gary_kw=None):
    morning(0.0)
    HALL.data.energy = 160
    fill((0.6, 2.2, 2.8), 260)
    kw = dict(loc=GB, pitch=R(-90), face=0.0, arms=((0, 8), (0, 8)), mouth="line", eye=gary_eye, spiral=False, brows=-6)
    kw.update(gary_kw or {})
    GARY.pose(**kw)
    show(MEDAL, False)
    for i, (c, p) in enumerate(SLEEP):
        snore = abs(math.sin(T * 1.6 + i))
        kwc = dict(loc=p, pitch=R(-90), face=R(8 * (i - 1)), arms=((150 - 30 * (i % 2), 25), (20, 15)),
                   legs=(10 * (i % 2), -10), mouth="o" if snore > 0.5 else "line", eye=0.12, squash=1 + 0.03 * snore)
        if c is BOSS2:
            boss2(wig=False, **kwc)
        else:
            c.pose(**kwc)
    DOG.pose(loc=DB, face=R(50), scale=1.15, wag=0)
    dog_hat(True)


def r15(t, T):  # The next morning, you wake up at home.
    op = ease((t - 0.9) / 0.4)
    bedroom(T, gary_eye=lerp(0.1, 1.0, op), gary_kw=dict(mouth="line" if t < 1.5 else "o", brows=-10 + 25 * op))
    cam((-1.2, 3.3, 2.35), (-1.8, 4.25, 0.95), 26, t=t)


def r16(t, T):  # Next to you: the mayor, three cops, and the dog in a police hat.
    bedroom(T)
    if t < 1.5:
        cam((0.6, 3.6, 1.6), (0.0, 2.3, 0.4), 26, t=t)
    elif t < 2.7:
        u = (t - 1.5) / 1.2
        cam((0.6 + 0.9 * u, 3.7, 1.7), (0.8 + 0.9 * u, 2.2, 0.4), 24, t=t)
    else:
        DOG.pose(loc=DB, face=R(50), scale=1.15, wag=bob(T, 3, 40), lick=1.0 if t > 3.4 else 0.0)
        dog_hat(True)
        cam((-0.3, 1.7, 1.75), (-1.3, 2.75, 1.65), 28, t=t)


def r17(t, T):  # On TV: Breaking news! The new mayor is Gary.
    bedroom(T, gary_kw=dict(turn=-60, mouth="o", eye=1.2, brows=18))
    u = ease(t / 4.5)
    cam((0.45 + 0.3 * u, 1.7, 1.72), (2.65, 1.7, 1.72), 24 + 3 * u, t=t)


def r18(t, T):  # You look at the TV. You look at the dog.
    turn = -60 if t < 1.3 else 25
    bedroom(T, gary_kw=dict(turn=turn, mouth="o", eye=1.3, brows=20))
    cam((-0.7, 3.3, 2.0), (-1.75, 4.15, 0.95), 26, t=t)


def r19(t, T):  # Hic. Same time tomorrow?
    hic = hicv(T, T_HIC2, 0.12)
    grin = T > T_HIC2 + 0.15
    bedroom(T, gary_kw=dict(loc=(GB.x, GB.y, GB.z + 0.35 * hic), turn=25, mouth="wide" if grin else "o", eye=1.0,
                            spiral=grin, spin=T * 4, brows=18, squash=1 + 0.1 * hic))
    nod = 20 * math.sin(T * 10) if T > 62.3 else 0
    DOG.pose(loc=DB, face=R(75), scale=1.15, wag=bob(T, 4, 50), lick=1.0 if T > 62.3 else 0.0, nod=nod)
    dog_hat(True)
    cam((-0.2, 2.3, 1.9), (-1.6, 3.6, 1.1), 26, t=t)


SHOTS = [(0.0, r1), (3.60, r2), (6.87, r3), (9.59, r4), (13.62, r5), (16.85, r6), (20.24, r7), (22.91, r8),
         (25.26, r9), (28.93, r10), (31.04, r11), (35.47, r12), (38.86, r13), (43.09, r14), (46.60, r15),
         (48.99, r16), (53.42, r17), (57.93, r18), (60.60, r19)]



def frame_at(T):
    for c in CHARS:
        c.reset()
    night()
    LAMPM.inputs["Emission Strength"].default_value = 12.0
    WINON.inputs["Emission Strength"].default_value = 3.0
    moon.hide_render = False
    SUN.rotation_euler = (R(55), R(10), R(-35))
    win_lights2(T, *WIN)
    CAT.pose(visible=False)
    DOG.pose(visible=False)
    DOG.root.rotation_euler = (0, 0, 0)
    phones(False)
    show(PROPS, False)
    show(PROPS2, False)
    show(PROPS3, False)
    show(MICST, True)
    show(PILE, True)
    WIGF.location = (0, 0, -100)
    BTN.location.y = -0.68
    PLUG.location = (0, 0, -100)
    TORCH.data.energy = 0
    glow_eyes(0)
    disco_off()
    power()
    HALL.data.energy = 130
    SUNG.hide_render = True
    for o in HATG:
        o.location.z = HAT_Z[o.name]
    police_lights(T, False)
    party(T, False)
    spot(False)
    POLCAR.location = (0, 0, -100)
    POLCAR.rotation_euler = (0, 0, 0)
    LIMO.location = (0, 0, -100)
    LDOOR.rotation_euler = (0, 0, 0)
    for o in (SPEAKER, FLAMP, CAN):
        o.location = (0, 0, -100)
    FLL.data.energy = 0
    FILL.data.energy = 0
    TOWER.location = (0, 0, 0)
    for o in BWHOLE:
        o.hide_render = True
    idx = max(i for i, (s, _) in enumerate(SHOTS) if s <= T + 1e-6)
    s, fn = SHOTS[idx]
    fn(T - s, T)
    for c in QUEUE:     # niemand direkt vor der Linse
        if c.visible and (Vector(c.root.location[:2]) - Vector(CAM.location[:2])).length < 1.0:
            c.show(False)
            show(DON_Q[QUEUE.index(c)], False)


HAT_Z = {o.name: o.location.z for o in HATG}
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
