"""Drunk-Story 2 „You're drunk and can't find your keys“ (Blender/bpy, Cycles CPU).

  python3 szene.py <ausgabe-ordner> [start end] [--still T ...]
Frames 540×960, 24 fps. Jede Szene ist eine Funktion der Zeit (keine Keyframes).
"""
import math
import sys

import bpy

FPS = 24
DAUER = 68.5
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


class Char:
    def __init__(self, name, skin, shirt, pants, hair="none", hair_m="hair", cop=False, apron=False,
                 mustache=False, scale=1.0, cheeks=False, fire=False, hood=False):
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
        self.eyes, self.pupils, self.brows = [], [], []
        for sx in (-1, 1):
            e = obj(sph, "white", (0.115 * sx, -0.285, 0.4), (0.075, 0.05, 0.085), parent=hd)
            pu = obj(sph, "black", (0.115 * sx, -0.325, 0.4), (0.035, 0.02, 0.04), parent=hd)
            b = obj(cube, "black" if hair != "ginger" else "hair", (0.12 * sx, -0.3, 0.52), (0.075, 0.02, 0.018), parent=hd, bevel=0.01)
            a(e); a(pu); a(b)
            self.eyes.append(e); self.pupils.append(pu); self.brows.append(b)
            if cheeks:
                a(obj(sph, "cheek", (0.2 * sx, -0.27, 0.25), (0.06, 0.03, 0.04), parent=hd))
        self.mouth = obj(sph, "black", (0, -0.3, 0.17), (0.09, 0.03, 0.025), parent=hd)
        a(self.mouth)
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
             skin=None, squash=1.0, hat=None, kebab=None, kebab_bite=0.0, visible=True, hip_z=0.72, sit=False):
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
                                   (13.0, 2.8, 14, "wallB"), (-20.5, 2.8, 10, "wallC"), (19.0, 3.0, 11, "wallA")]):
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
for x in (-11.5, 10.2):
    obj(cyl, "door", (x, -2.2, 0.9), (0.12, 0.12, 0.9))
    obj(sph, "leaf", (x, -2.2, 2.4), (1.0, 1.0, 1.1))
for x in (-2.6, 2.6):
    obj(sph, "leaf", (x, -0.45, FZ0 + 0.35), (0.45, 0.4, 0.4))

# ---------------------------------------------------------------- Feuerwehrauto
TRUCK = empty("truck", (3.5, -6.2, 0))
box("fireRed", -3.6, 2.2, -1.1, 1.1, 0.55, 2.2, parent=TRUCK, bevel=0.04)
box("fireRed", 2.2, 3.6, -1.1, 1.1, 0.55, 2.65, parent=TRUCK, bevel=0.06)
box("visor", 3.58, 3.64, -0.95, 0.95, 1.65, 2.45, parent=TRUCK)
for sy in (-1, 1):
    box("visor", 2.4, 3.4, 1.1 * sy - 0.02, 1.1 * sy + 0.02, 1.65, 2.45, parent=TRUCK)
    for xx in (-3.3, -2.0, -0.7, 0.6):
        box("shutterL", xx, xx + 1.1, 1.1 * sy - 0.015, 1.1 * sy + 0.015, 1.25, 2.05, parent=TRUCK)
box("stripe", -3.62, 3.62, -1.12, 1.12, 0.95, 1.1, parent=TRUCK)
box("chrome", 3.6, 3.75, -1.0, 1.0, 0.55, 0.85, parent=TRUCK)
for x in (-2.7, -1.5, 2.6):
    for sy in (-1, 1):
        obj(cyl, "tire", (x, 1.02 * sy, 0.5), (0.5, 0.5, 0.14), (R(90), 0, 0), parent=TRUCK)
        obj(cyl, "chrome", (x, 1.12 * sy, 0.5), (0.22, 0.22, 0.05), (R(90), 0, 0), parent=TRUCK)
TLR = box("lightR", 2.55, 3.0, -0.55, 0.0, 2.65, 2.82, parent=TRUCK)
TLB = box("lightB", 2.55, 3.0, 0.0, 0.55, 2.65, 2.82, parent=TRUCK)
TLIGHTS = []
for i, (pos, col) in enumerate([((2.8, -1.2, 3.1), (1.0, 0.08, 0.05)), ((2.8, 1.2, 3.1), (0.1, 0.3, 1.0))]):
    bpy.ops.object.light_add(type="POINT", location=pos)
    L = bpy.context.object
    L.parent = TRUCK
    L.data.color = col
    L.data.energy = 0
    TLIGHTS.append(L)
obj(cyl, "chrome", (-1.0, 0, 2.3), (0.5, 0.5, 0.1), parent=TRUCK)
LADP = (-1.0, 0, 2.45)
LADDER = empty("lad", LADP, TRUCK)
LADS = empty("lads", (0, 0, 0), LADDER)
box("chrome", 0, 1, -0.36, -0.3, -0.06, 0.06, parent=LADS)
box("chrome", 0, 1, 0.3, 0.36, -0.06, 0.06, parent=LADS)
for i in range(24):
    u = (i + 0.5) / 24
    box("chrome", u - 0.002, u + 0.002, -0.3, 0.3, -0.02, 0.02, parent=LADS)
HOOKS = [obj(cyl, "black", (0, 0, -50), (0.02, 0.02, 0.3)) for _ in range(1)]
ROPE = HOOKS[0]


def ladder_set(yaw, elev, length):
    LADDER.rotation_euler = (0, -R(elev), R(yaw))
    LADS.scale = (length, 1, 1)
    p = Vector(TRUCK.location) + Vector(LADP)
    return (p.x + length * math.cos(R(elev)) * math.cos(R(yaw)), p.y + length * math.cos(R(elev)) * math.sin(R(yaw)),
            p.z + length * math.sin(R(elev)))


def ladder_aim(target):
    p = Vector(TRUCK.location) + Vector(LADP)
    d = Vector(target) - p
    hz = math.hypot(d.x, d.y)
    return math.degrees(math.atan2(d.y, d.x)), math.degrees(math.atan2(d.z, hz)), d.length


def truck_lights(T, on):
    blink = int(T * 4) % 2
    for i, L in enumerate(TLIGHTS):
        L.data.energy = (900 if (i == blink) else 80) if on else 0
    M("lightR").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = (15 if blink == 0 else 2) if on else 0.01
    M("lightB").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = (15 if blink == 1 else 2) if on else 0.01


# ---------------------------------------------------------------- Säge, Funken, Schnitt
SAW = empty("saw")
box("sawO", -0.22, 0.22, -0.12, 0.12, -0.1, 0.16, parent=SAW, bevel=0.03)
obj(cyl, "black", (0, 0, 0.25), (0.05, 0.05, 0.1), parent=SAW)
box("black", -0.32, -0.2, -0.04, 0.04, 0.0, 0.1, parent=SAW)
DISC = obj(cyl, "steel", (0.15, -0.16, -0.12), (0.22, 0.22, 0.008), (R(90), 0, 0), parent=SAW)
SPARKS = [obj(sph, "spark", (0, 0, -50), (0.014, 0.014, 0.014), segments=8, ring_count=4) for _ in range(20)]
CUTL = [obj(cube, "cutGlow", (0, 0, -50), (0.02, 0.02, 0.02), smooth=False) for _ in range(3)]


def sparks(t, p, on=True, spread=1.0):
    for i, s in enumerate(SPARKS):
        if not on:
            s.location = (0, 0, -50)
            continue
        ph = (t * 3.5 + i / len(SPARKS)) % 1.0
        a = hsh(i, 3) * math.tau
        v = (math.cos(a) * 1.4 * spread, -0.8 - hsh(i, 4) * 1.2, 0.6 + hsh(i, 5) * 1.6)
        s.location = (p[0] + v[0] * ph, p[1] + v[1] * ph, p[2] + v[2] * ph - 4.5 * ph * ph)


def cutline(p):
    L = [2.22, 1.04, 2.22]
    d = p * sum(L)
    x0, x1, z0, z1, y = DX - 0.52, DX + 0.52, FZ0, FZ0 + 2.22, -0.08
    pts = [((x0, z0), (x0, z1)), ((x0, z1), (x1, z1)), ((x1, z1), (x1, z0))]
    tip = (x0, y, z0)
    for i, (l, (a, b)) in enumerate(zip(L, pts)):
        f = clamp(d / l)
        d -= l
        if f <= 0:
            CUTL[i].location = (0, 0, -50)
            continue
        e = (lerp(a[0], b[0], f), lerp(a[1], b[1], f))
        set_line(CUTL[i], (a[0], y, a[1]), (e[0], y, e[1]), r=0.03)
        tip = (e[0], y, e[1])
    return tip


# ---------------------------------------------------------------- Schlüssel, Schild
KEYS = empty("keys")
bpy.ops.mesh.primitive_torus_add(location=(0, 0, 0), major_radius=0.05, minor_radius=0.009)
o = bpy.context.object
o.data.materials.append(M("gold"))
o.parent = KEYS
o.rotation_euler = (R(90), 0, 0)
for i, a in enumerate((-30, 25)):
    k = empty(f"key{i}", (0, 0, 0), KEYS)
    k.rotation_euler = (0, R(a), 0)
    obj(cyl, "gold", (0, 0, -0.09), (0.035, 0.035, 0.008), (R(90), 0, 0), parent=k)
    box("gold", -0.012, 0.012, -0.005, 0.005, -0.25, -0.12, parent=k)
    box("gold", 0.012, 0.03, -0.005, 0.005, -0.23, -0.2, parent=k)
    box("gold", 0.012, 0.026, -0.005, 0.005, -0.18, -0.16, parent=k)
box("red", -0.03, 0.03, -0.012, 0.012, 0.04, 0.13, parent=KEYS, bevel=0.01)
KEYS.scale = (1.4, 1.4, 1.4)
SIGN = empty("sign")
box("trim", -0.75, 0.75, -0.03, 0.03, 0.0, 0.55, parent=SIGN)
obj(cyl, "wood", (0, 0.05, -0.4), (0.03, 0.03, 0.55), parent=SIGN)
text("DOOR GUY", "closedTxt", (0, -0.05, 0.28), 0.27, parent=SIGN)
GLINT = obj(sph, "lamp", (0, 0, -50), (0.05, 0.05, 0.05))

# ---------------------------------------------------------------- Schlafzimmer (x=150)
def bx(m, x0, x1, y0, y1, z0, z1):
    return box(m, 150 + x0, 150 + x1, y0, y1, z0, z1)


bx("floorW", -4, 4, -3.2, 3.2, -0.1, 0)
bx("wallP", -4, 4, 3, 3.2, 0, 3.6)
bx("wallP", -4.2, -4, -3.2, 3.2, 0, 3.6)
bx("wallP", 4, 4.2, -3.2, 3.2, 0, 3.6)
bx("wallP", -4, -1.4, -3.2, -3, 0, 3.6)
bx("wallP", 1.4, 4, -3.2, -3, 0, 3.6)
bx("wallP", -1.4, 1.4, -3.2, -3, 0, 0.9)
bx("wallP", -1.4, 1.4, -3.2, -3, 2.9, 3.6)
bx("wallP", -4.2, 4.2, -3.2, 3.2, 3.6, 3.7)
for (x0, x1, z0, z1) in [(-1.5, -1.4, 0.8, 3.0), (1.4, 1.5, 0.8, 3.0), (-1.5, 1.5, 0.8, 0.9), (-1.5, 1.5, 2.9, 3.0)]:
    bx("trim", x0, x1, -2.98, -2.9, z0, z1)
BRG = [bx("glass", -1.4, 1.4, -3.12, -3.08, 0.9, 2.9), bx("trim", -0.03, 0.03, -3.13, -3.07, 0.9, 2.9),
       bx("trim", -1.4, 1.4, -3.13, -3.07, 1.87, 1.93)]
bx("rug", -1.6, 1.6, -2.2, 0.2, 0, 0.01)
bx("wood", -0.8, 0.8, -0.6, 1.6, 0, 0.35)
bx("white", -0.75, 0.75, -0.55, 1.55, 0.35, 0.6)
bx("bedB", -0.78, 0.78, -0.6, 0.85, 0.36, 0.63)
obj(sph, "white", (150, 1.3, 0.66), (0.5, 0.24, 0.1))
bx("wood", -0.8, 0.8, 1.6, 1.7, 0, 0.95)
bx("wood", -1.6, -1.0, 1.0, 1.6, 0, 0.6)
obj(cyl, "pipe", (148.7, 1.3, 0.75), (0.06, 0.06, 0.15))
obj(sph, "lamp", (148.7, 1.3, 0.98), (0.16, 0.16, 0.12))
bx("wood", -3.95, -2.6, 0.5, 2.9, 0, 2.4)                  # Schrank
bx("black", -2.62, -2.6, 1.68, 1.72, 0.2, 2.3)
bx("signBg", -1.2, 1.2, 2.96, 3.0, 1.6, 2.6)               # Poster
text("PARTY", "signTxt", (150, 2.94, 2.1), 0.45)
bx("wallB", -14, 14, -16, -15.8, 0, 14)                    # Haus gegenüber
for ix in range(10):
    for iz in range(7):
        if hsh(ix, iz, 7) > 0.5:
            bx("winOn", -12 + ix * 2.6, -11.3 + ix * 2.6, -15.85, -15.8, 1 + iz * 1.8, 2 + iz * 1.8)
bpy.ops.object.light_add(type="POINT", location=(148.7, 1.1, 1.3))
BLAMP = bpy.context.object
BLAMP.data.energy = 80
BLAMP.data.color = (1.0, 0.75, 0.45)
bpy.ops.object.light_add(type="AREA", location=(150, -4.5, 3.0), rotation=(R(-60), 0, 0))
BWIN = bpy.context.object
BWIN.data.size = 3
bpy.ops.object.light_add(type="AREA", location=(150, 0, 3.5))
BTOP = bpy.context.object
BTOP.data.size = 4
SHARDS = [obj(cone, "glass", (0, 0, -50), (0.08, 0.08, 0.16), smooth=False, vertices=3) for _ in range(14)]


def shards(t, origin, vy, on=True, floor=0.02):
    for i, s in enumerate(SHARDS):
        if not on:
            s.location = (0, 0, -50)
            continue
        vx = (hsh(i, 11) - 0.5) * 3
        vyy = vy * (0.5 + hsh(i, 12))
        vz = 1 + hsh(i, 13) * 2.5
        z = origin[2] + (hsh(i, 14) - 0.5) * 1.6 + vz * t - 4.9 * t * t
        s.location = (origin[0] + vx * t * 0.6 + (hsh(i, 15) - 0.5) * 2.2, origin[1] + vyy * t, max(floor, z))
        s.rotation_euler = (t * 7 * hsh(i, 16), t * 5, i)


# ---------------------------------------------------------------- Sonne
bpy.ops.object.light_add(type="SUN", rotation=(R(55), R(10), R(-35)))
SUN = bpy.context.object
SUN.data.angle = R(6)

# ---------------------------------------------------------------- Figuren
GARY = Char("gary", (0.93, 0.66, 0.5), "hoodie", "pantsG", hair="ginger", cheeks=True, hood=True)
FIRE = [Char(f"fire{i}", [(0.93, 0.7, 0.55), (0.55, 0.36, 0.24), (0.8, 0.58, 0.42), (0.35, 0.22, 0.15), (0.95, 0.75, 0.6),
                          (0.7, 0.5, 0.35)][i], "firecoat", "firecoat", fire=True, mustache=i in (0, 3, 4),
             scale=1.05 if i == 0 else 0.95 + 0.08 * hsh(i, 8)) for i in range(6)]
NB = Char("nb", (0.9, 0.68, 0.55), "pyj", "pyj", hair="short", hair_m="hair", scale=0.98)
QUEUE = []
SHIRTS = [(0.2, 0.5, 0.85), (0.85, 0.2, 0.3), (0.2, 0.65, 0.35), (0.55, 0.3, 0.75), (0.95, 0.5, 0.2), (0.15, 0.6, 0.65),
          (0.9, 0.85, 0.3), (0.35, 0.35, 0.4), (0.85, 0.4, 0.6), (0.3, 0.45, 0.2)]
SKINS = [(0.93, 0.7, 0.55), (0.55, 0.36, 0.24), (0.8, 0.58, 0.42), (0.35, 0.22, 0.15), (0.95, 0.75, 0.6)]
HAIRS = [(0.08, 0.05, 0.03), (0.45, 0.28, 0.1), (0.9, 0.75, 0.35), (0.2, 0.2, 0.2), (0.6, 0.15, 0.05)]
for i in range(9):
    mat(f"q{i}_shirt", SHIRTS[i] if i else (0.45, 0.3, 0.2))
    mat(f"q{i}_hair", HAIRS[i % 5])
    QUEUE.append(Char(f"q{i}", SKINS[i % 5], f"q{i}_shirt", "pantsG" if i % 2 else "navy",
                      hair="short" if i % 3 else "none", hair_m=f"q{i}_hair", scale=0.92 + 0.1 * hsh(i, 3)))
PHONES = []
for c in QUEUE[1:] + [NB]:
    ph = obj(cube, "black", (0, -0.05, 0.08), (0.04, 0.02, 0.09), parent=c.hands[1])
    scr = obj(cube, "screen", (0, -0.075, 0.08), (0.033, 0.003, 0.078), parent=c.hands[1])
    PHONES.append((ph, scr))


def phones(on, which=None):
    for i, (a, b) in enumerate(PHONES):
        v = on and (which is None or i in which)
        a.hide_render = not v
        b.hide_render = not v


class Cat:
    def __init__(self):
        self.objs = []
        a = self.objs.append
        self.root = empty("cat")
        r = self.root
        a(obj(sph, "catfur", (0, 0.03, 0.17), (0.15, 0.16, 0.19), parent=r))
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
        self.tail = empty("cattail", (0, 0.17, 0.06), r)
        a(obj(cyl, "catfur", (0, 0.0, 0.17), (0.028, 0.028, 0.18), parent=self.tail))
        self.pose(visible=False)

    def pose(self, loc=(0, 0, -50), face=0.0, squint=1.0, tail=0.0, nod=0.0, visible=True, scale=1.3):
        self.root.location = loc
        self.root.rotation_euler = (0, 0, face)
        self.root.scale = (scale,) * 3
        self.head.rotation_euler = (R(nod), 0, 0)
        for e in self.eyes:
            e.scale = (0.035, 0.02, 0.032 * squint)
        for pu in self.pup:
            pu.scale = (0.008, 0.01, 0.026 * squint)
        self.tail.rotation_euler = (R(35), R(tail), 0)
        for o in self.objs:
            o.hide_render = not visible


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


CAT = Cat()
DOG = Dog()
LEASH = obj(cyl, "red", (0, 0, -50), (0.012, 0.012, 0.5))

# ---------------------------------------------------------------- Kamera
bpy.ops.object.camera_add()
CAM = bpy.context.object
sc.camera = CAM
TGT = empty("tgt")
tc = CAM.constraints.new("TRACK_TO")
tc.target, tc.track_axis, tc.up_axis = TGT, "TRACK_NEGATIVE_Z", "UP_Y"


def cam(loc, tgt, lens=32, shake=0.0, t=0.0):
    sx = (hsh(math.floor(t * 12), 1) - 0.5) * shake
    sy = (hsh(math.floor(t * 12), 2) - 0.5) * shake
    CAM.location = (loc[0] + sx, loc[1], loc[2] + sy)
    TGT.location = tgt
    CAM.data.lens = lens


# ---------------------------------------------------------------- Licht
def wake(T):
    for i in range(3):
        on = T > 23.9 + i * 0.35
        M(f"winW{i}").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3.0 if on else 0.0001


def night(T=0.0):
    BG.inputs[0].default_value = (0.03, 0.06, 0.18, 1)
    BG.inputs[1].default_value = 1.0
    SUN.data.energy = 0.35
    SUN.data.color = (0.55, 0.65, 1.0)
    SUN.rotation_euler = (R(55), R(10), R(-35))
    for L in LAMPS:
        L.data.energy = 300
    PORCH.data.energy = 70
    WINON.inputs["Emission Strength"].default_value = 3.0
    M("lamp").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 12
    moon.hide_render = False
    wake(T)
    BLAMP.data.energy = 80
    BWIN.data.energy = 40
    BWIN.data.color = (0.5, 0.6, 1.0)
    BTOP.data.energy = 25


def morning(sunrise=0.0):
    BG.inputs[0].default_value = (*lerp3((0.45, 0.68, 1.0), (0.95, 0.6, 0.45), sunrise), 1)
    BG.inputs[1].default_value = 0.9
    SUN.data.energy = lerp(3.5, 2.5, sunrise)
    SUN.data.color = lerp3((1.0, 0.92, 0.8), (1.0, 0.6, 0.3), sunrise)
    SUN.rotation_euler = (R(lerp(55, 78, sunrise)), R(10), R(-35))
    for L in LAMPS:
        L.data.energy = 0
    PORCH.data.energy = 0
    WINON.inputs["Emission Strength"].default_value = 0.0
    M("lamp").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0
    for i in range(3):
        M(f"winW{i}").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.0001
    moon.hide_render = True
    BLAMP.data.energy = 0
    BWIN.data.energy = 600
    BWIN.data.color = (1.0, 0.85, 0.65)
    BTOP.data.energy = 120


def bob(t, f=1.6, a=1.0):
    return math.sin(t * f * math.tau) * a


def talk(t, rate=9):
    return "open" if hsh(math.floor(t * rate), 7) > 0.45 else "o"


DRUNK = dict(eye=0.6, brows=-8)


def rig(base, yaw=0.0, mode="back", sq=1.0, push=0.0, droll=0.0, **gp):
    """Tür + Gary (Hals steckt in der Katzenklappe). base = Tür-Unterkante Mitte."""
    DOOR.location = base
    DOOR.rotation_euler = (R(droll), 0, R(yaw))
    y = R(yaw)
    ly = -1.6 * sq - push
    g = (base[0] - ly * math.sin(y), base[1] + ly * math.cos(y), base[2] + 0.36)
    if mode == "back":
        GARY.pose(loc=g, pitch=R(-90), face=y, squash=sq, **gp)
    else:
        GARY.pose(loc=g, pitch=R(90), face=y + R(180), squash=sq, **gp)


HOUSE_DOOR = (DX, 0.1, FZ0)


def kick(t, f=3.0, a=40):
    c = math.sin(t * f * math.tau)
    return (a * c, -a * c)


# ---------------------------------------------------------------- Szenen
def a1(t, T):  # You're fucking drunk, 4 AM, can't find your keys
    night(T)
    sway = bob(t, 0.45, 7)
    pat = math.sin(t * 7) * 10 if t > 2.6 else 0
    GARY.pose(loc=(DX + 0.15 + bob(t, 0.3, 0.1), -1.15, FZ0), face=R(bob(t, 0.25, 10)), tilt=R(sway * 0.6), lean=6,
              nod=-4 + bob(t, 0.5, 4), htilt=bob(t, 0.35, 10), turn=bob(t, 0.2, 8),
              arms=((lerp(30, -5, ease((t - 2.4) / 0.4)) + pat, 18), (lerp(40, -5, ease((t - 2.4) / 0.4)) - pat, 12)),
              mouth="o" if 1.2 < t < 2.4 else ("frown" if t > 3.3 else "smile"), look=(bob(t, 0.7, 0.8), 0.2), **DRUNK)
    cam((DX + 0.9, -7.2 + t * 0.45, 1.6), (DX + 0.1, -1.1, 1.5), 30, t=t)


def a2(t, T):  # Left pocket. Right pocket. Nothing.
    night(T)
    L = 0 <= t < 1.1
    Rr = 1.1 <= t < 2.2
    sh = ease((t - 2.3) / 0.3)
    pl = math.sin(t * 16) * 8
    arms = ((-10 + (pl if L else 0), 6 if L else 10), (-10 + (pl if Rr else 0), 6 if Rr else 10))
    if t > 2.3:
        arms = ((lerp(-10, 40, sh), lerp(10, 60, sh)), (lerp(-10, 40, sh), lerp(10, 60, sh)))
    GARY.pose(loc=(DX + 0.15, -1.15, FZ0), face=R(10), lean=8 if t < 2.3 else 0, nod=20 if t < 2.3 else 0,
              htilt=-12 if L else (12 if Rr else 10 * sh), look=(-0.7 if L else (0.7 if Rr else 0), -0.8 if t < 2.3 else 0),
              arms=arms, mouth="frown" if t > 2.3 else "line", brows=18 * sh, eye=lerp(0.7, 1.1, sh))
    cam((DX + 0.5, -3.6, 1.45), (DX + 0.15, -1.15, 1.25 + 0.2 * sh), 34, t=t)


def a3(t, T):  # But hey, there's the cat flap.
    night(T)
    look = ease(t / 0.5)
    idea = ease((t - 0.7) / 0.3)
    FLAP.rotation_euler = (R(bob(t, 0.8, 6)), 0, 0)
    GARY.pose(loc=(DX + 0.75, -1.05, FZ0), face=R(lerp(10, 50, look)), lean=lerp(0, 25, look), nod=lerp(0, 30, look),
              arms=((10, 10), (lerp(10, 80, idea), -10)), mouth="wide" if t > 0.7 else "o", brows=lerp(0, 16, idea),
              eye=lerp(0.7, 1.25, idea), look=(-0.6, -0.6))
    cam((DX - 0.6, -4.6, 1.3), lerp3((DX + 0.5, -1.0, 1.4), (DX + 0.3, -0.6, 0.9), ease((t - 0.2) / 0.8)), 26, t=t)


def a4(t, T):  # Your head fits. Your shoulders don't.
    night(T)
    go = ease(t / 1.1)
    bump = clamp((t - 1.15) / 0.5)
    push = lerp(0.75, 0.0, go)
    sq = 1 - 0.12 * math.sin(math.pi * bump) if t > 1.15 else 1.0
    FLAP.rotation_euler = (R(lerp(0, 65, ease((t - 0.3) / 0.5))), 0, 0)
    k = kick(t, 2.5, 25) if t > 1.4 else (0, 0)
    rig(HOUSE_DOOR, 0, "prone", sq=sq, push=push, arms=((lerp(150, 20, ease((t - 1.2) / 0.3)), 20), (lerp(150, 20, ease((t - 1.2) / 0.3)), 20)),
        legs=k, mouth="o" if t > 1.2 else "smile", eye=1.2 if t > 1.2 else 0.7, brows=14 if t > 1.2 else -6, nod=-30)
    cam((DX - 2.6, -2.0, 1.05), (DX - 0.1, -0.7, 0.55), 28, shake=0.12 if 1.15 < t < 1.4 else 0, t=t)


def a5(t, T):  # Now you're stuck. Half inside, half outside.
    night(T)
    FLAP.rotation_euler = (R(85), 0, 0)
    k = kick(t, 2.2, 35)
    rig(HOUSE_DOOR, 0, "prone", arms=((20 + k[0] * 0.5, 25), (20 + k[1] * 0.5, 25)), legs=k, mouth="frown", eye=0.6,
        brows=-10, nod=-55)
    if t < 1.75:
        cam((DX + 1.9, -3.9, 1.25), (DX, -0.9, 0.45), 30, t=t)
    else:
        HALL.data.energy = 130
        cam((DX + 0.55, 1.55, 0.3), (DX, 0.35, 0.6), 28, t=t)


def a6(t, T):  # Inside, your cat just stares and judges you.
    night(T)
    FLAP.rotation_euler = (R(85), 0, 0)
    rig(HOUSE_DOOR, 0, "prone", arms=((20, 25), (20, 25)), legs=kick(t, 1.0, 10), mouth="line", eye=lerp(0.9, 0.5, ease(t / 1.5)),
        brows=-14, nod=-55, look=(0, 0.5))
    CAT.pose(loc=(DX + 0.05, 1.45, FZ0), face=0, squint=lerp(1.0, 0.35, ease((t - 1.2) / 0.8)), tail=bob(t, 0.6, 25),
             nod=lerp(0, 18, ease((t - 1.2) / 0.8)))
    if t < 1.5:
        cam((DX + 1.9, 0.75, 0.45), (DX + 0.02, 0.8, 0.55), 28, t=t)
    else:
        cam((DX + 0.12, 0.8, 0.62), (DX + 0.05, 1.5, 0.66), 42, t=t)


def a7(t, T):  # Outside, the neighbor's dog is licking your butt
    night(T)
    FLAP.rotation_euler = (R(85), 0, 0)
    arrive = ease(t / 1.3)
    lick = max(0.0, math.sin(t * 18)) if t > 1.4 else 0.0
    shock = t > 1.5
    k = kick(t, 4.0 if shock else 1.0, 45 if shock else 10)
    rig(HOUSE_DOOR, 0, "prone", arms=((20 + k[0] * 0.4, 30), (20 + k[1] * 0.4, 30)), legs=k, mouth="o", eye=1.2, brows=16,
        nod=-55)
    dx = lerp(DX + 2.6, DX + 0.62, arrive)
    DOG.pose(loc=(dx, -0.72, FZ0), face=R(-90), walk=math.sin(t * 12) * (1 - arrive), wag=bob(t, 3, 35), lick=lick,
             nod=-10 if t > 1.4 else 0)
    nx = lerp(DX + 4.4, DX + 2.6, arrive)
    QUEUE[0].pose(loc=(nx, -1.65, FZ0), face=R(-75), arms=((10, 8), (40, -5)), legs=((math.sin(t * 11) * 25 * (1 - arrive),) * 1 + (-math.sin(t * 11) * 25 * (1 - arrive),)),
                  mouth="o" if t > 1.6 else "smile", brows=14 if t > 1.6 else 0, eye=1.1, look=(-0.6, -0.3))
    hp = hand_pos(QUEUE[0], 1)
    d = DOG.root.location
    set_line(LEASH, hp, (d.x - 0.28, d.y, d.z + 0.5), 0.012)
    cam((DX + 1.3, -4.6, 1.25), (DX + 1.0, -0.9, 0.65), 28, t=t)


def a8(t, T):  # You scream so loud the whole street wakes up.
    night(T)
    FLAP.rotation_euler = (R(85), 0, 0)
    if t < 1.6:
        rig(HOUSE_DOOR, 0, "prone", arms=((40, 40), (40, 40)), legs=kick(t, 5, 40), mouth="wide", eye=1.3, brows=22, nod=-55,
            look=(0, 0.4))
        j = ease(t / 0.3)
        CAT.pose(loc=(DX + 0.05 + 1.2 * ease((t - 0.3) / 0.6), 1.45, FZ0 + 0.6 * math.sin(math.pi * clamp(t / 0.6))), face=R(-60 * j),
                 squint=1.3, tail=60, nod=-10)
        cam((DX + 0.45, 1.45, 0.28), (DX, 0.35, 0.6), 28, shake=0.18, t=t)
    else:
        k = t - 1.6
        rig(HOUSE_DOOR, 0, "prone", arms=((40, 40), (40, 40)), legs=kick(t, 5, 40), mouth="wide", eye=1.3, brows=22, nod=-55)
        DOG.pose(loc=(DX + 2.2, -0.9, FZ0), face=R(-40), wag=0, nod=20)
        QUEUE[0].pose(loc=(DX + 3.0, -1.7, FZ0), face=R(-60), arms=((40, 40), (40, 40)), mouth="open", eye=1.2, brows=18)
        cam((1.0, -16.5 + k * 0.4, 4.2), (0.0, 0.0, 4.6), 24, t=t)


def a9(t, T):  # Somebody calls the fire department.
    night(T)
    phones(True, [len(PHONES) - 1])
    NB.pose(loc=(6.4, -0.45, 3.05), face=R(-25), arms=((10, 8), (150, -45)), mouth=talk(t, 11), brows=-20, eye=1.1,
            look=(-0.6, 0), lean=-5)
    cam((4.2, -7.8, 3.3), (5.6, -0.4, 3.85), 34, t=t)


def fire_line(t, heave, fall=0.0):
    for i, c in enumerate(FIRE):
        y = -2.0 - i * 0.62
        z = FZ0 if y > -3.0 else 0.0
        if fall > 0:
            c.pose(loc=(DX + 0.05 * (i % 2), y - 0.5 * fall, z), face=R(180), lean=lerp(-25, -10, fall), hip_z=lerp(0.72, 0.25, fall),
                   legs=(lerp(0, 85, fall), lerp(0, 80, fall)), arms=((lerp(70, 140, fall), 30), (lerp(70, 140, fall), 30)),
                   mouth="o", eye=1.2, brows=12)
        else:
            c.pose(loc=(DX + 0.05 * (i % 2), y, z), face=R(180), lean=-18 - 10 * heave, legs=(-20, 25), arms=((75, 8), (75, 8)),
                   mouth="line" if heave < 0.5 else "frown", eye=0.8, brows=-16, nod=-8)


def a10(t, T):  # Six firefighters pull your legs. Nothing.
    night(T)
    truck_lights(T, True)
    FLAP.rotation_euler = (R(85), 0, 0)
    fall = ease((t - 2.45) / 0.3)
    heave = max(0.0, math.sin(t * 2.4 * math.pi)) if t < 2.45 else 0.0
    sq = 1 + 0.18 * heave if t < 2.45 else 1 + 0.12 * math.exp(-(t - 2.45) * 6) * math.cos((t - 2.45) * 25)
    rig(HOUSE_DOOR, 0, "prone", sq=sq, arms=((30, 40), (30, 40)), legs=(0, 0), mouth="wide" if heave > 0.3 else "o", eye=1.2,
        brows=16, nod=-55)
    fire_line(t, heave, fall)
    cam((DX + 3.6, -4.5, 2.3), (DX, -2.0, 0.7), 24, t=t)


def a11(t, T):  # So they bring out the big saw.
    night(T)
    truck_lights(T, True)
    FLAP.rotation_euler = (R(85), 0, 0)
    rig(HOUSE_DOOR, 0, "prone", arms=((20, 30), (20, 30)), legs=kick(t, 1.5, 15), mouth="frown", eye=0.8, brows=-10, nod=-55)
    walk = ease(t / 1.0)
    st = math.sin(t * 11) * (1 - walk)
    c = FIRE[0]
    c.pose(loc=(lerp(DX + 2.4, DX + 1.25, walk), -1.95, FZ0), face=R(lerp(-60, 10, walk)), arms=((70, 12), (70, -12)),
           legs=(25 * st, -25 * st), mouth="wide", eye=0.75, brows=-20, look=(-0.3, 0))
    hp = (hand_pos(c, 0) + hand_pos(c, 1)) / 2
    rev = bob(t, 9, 0.015) if t > 1.1 else 0
    SAW.location = (hp.x, hp.y - 0.15, hp.z - 0.22 + rev)
    SAW.rotation_euler = (0, 0, R(lerp(-60, 10, walk)))
    sparks(T, (hp.x + 0.2, hp.y - 0.3, hp.z - 0.1), on=t > 1.3, spread=0.5)
    for i in range(1, 3):
        FIRE[i].pose(loc=(DX + 2.4 + i * 0.7, -2.6 - i * 0.2, FZ0), face=R(-30), arms=((10, 8), (10, 8)), mouth="smile", eye=1.0)
    cam((DX + 1.0, -4.6, 1.35), (DX + 0.9, -1.6, 1.0), 26, shake=0.03 if t > 1.1 else 0, t=t)


def a12(t, T):  # They cut the whole door out, with you still in it.
    night(T)
    truck_lights(T, True)
    p = ease(t / 2.3)
    tip = cutline(p)
    pop = ease((t - 2.4) / 0.35)
    base = (DX, 0.1 - 0.35 * pop, FZ0)
    FLAP.rotation_euler = (R(85), 0, 0)
    rig(base, 0, "prone", droll=-6 * pop, arms=((30, 30), (30, 30)), legs=kick(t, 3, 30), mouth="wide" if pop > 0 else "o",
        eye=1.25, brows=18, nod=-55)
    c = FIRE[0]
    hz = tip[2]
    c.pose(loc=(tip[0] + 0.5, -1.25, FZ0), face=R(40), arms=((lerp(60, 150, clamp((hz - 0.4) / 1.8)), 0), (lerp(60, 150, clamp((hz - 0.4) / 1.8)), 0)),
           mouth="wide", eye=0.8, brows=-18)
    SAW.location = (tip[0] + 0.15, tip[1] - 0.25, tip[2])
    SAW.rotation_euler = (0, R(90), R(90))
    sparks(T, tip, on=p < 1, spread=0.9)
    cam((DX - 1.7, -4.7, 1.9), (DX + 0.1, -0.3, 1.2), 22, shake=0.04 if p < 1 else (0.2 if 2.4 < t < 2.7 else 0), t=t)


TURTLE = (DX - 0.4, -1.6, FZ0)


def a13(t, T):  # Now you're stuck in your door like a turtle.
    night(T)
    truck_lights(T, True)
    FLAP.rotation_euler = (R(85), 0, 0)
    pd = math.sin(t * 2.6 * math.tau)
    rig(TURTLE, 90, "back", arms=((90 + 50 * pd, 30), (90 - 50 * pd, 30)), legs=(50 - 40 * pd, 50 + 40 * pd), mouth="wide",
        eye=1.2, brows=16, nod=-10)
    for i, (x, y, f) in enumerate([(DX + 1.9, -0.7, -120), (DX + 2.4, -2.5, -60)]):
        FIRE[i + 1].pose(loc=(x, y, FZ0), face=R(f), arms=((10, 8), (160, -30)) if i == 0 else ((60, 10), (60, -10)),
                         nod=20, mouth="o", eye=1.0, brows=10, look=(0, -0.6))
    cam((DX + 1.0, -4.3, 3.0), (DX + 0.45, -1.6, 0.6), 30, t=t)


def a14(t, T):  # So they hook you onto the fire ladder.
    night(T)
    truck_lights(T, True)
    FLAP.rotation_euler = (R(85), 0, 0)
    top = (TURTLE[0], TURTLE[1], TURTLE[2] + 2.2)
    tgt = (top[0], top[1], top[2] + 0.7)
    yaw, el, L = ladder_aim(tgt)
    a = ease(t / 1.4)
    tip = ladder_set(lerp(180, yaw, a), lerp(4, el, a), lerp(5.5, L, a))
    lift = ease((t - 1.6) / 0.6) * 0.5
    base = (TURTLE[0], TURTLE[1], TURTLE[2] + lift)
    pd = math.sin(t * 2.6 * math.tau)
    rig(base, 90, "back", arms=((90 + 50 * pd, 30), (90 - 50 * pd, 30)), legs=(50 - 40 * pd, 50 + 40 * pd), mouth="o" if t > 1.6 else "wide",
        eye=1.2, brows=16, nod=-10)
    if t > 1.3:
        set_line(ROPE, tip, (base[0], base[1], base[2] + 2.2), 0.02)
    cam((DX - 3.0, -9.5, 5.5), (DX + 0.6, -2.6, 1.6), 24, t=t)


def hang(t, T, yaw, el, L, gyaw=90.0):
    tip = ladder_set(yaw, el, L)
    base = (tip[0], tip[1], tip[2] - 0.7 - 2.2)
    pd = math.sin(t * 2.0 * math.tau)
    rig(base, gyaw, "back", arms=((90 + 60 * pd, 40), (90 - 60 * pd, 40)), legs=(40 - 40 * pd, 40 + 40 * pd), mouth="wide",
        eye=1.25, brows=18, nod=-20)
    set_line(ROPE, tip, (base[0], base[1], base[2] + 2.2), 0.02)
    return tip, base


def lad_hi(t):
    top = (TURTLE[0], TURTLE[1], TURTLE[2] + 2.2 + 0.5 + 0.7)
    yaw0, el0, L0 = ladder_aim(top)
    s1 = ease(t / 0.8)
    s2 = ease((t - 1.0) / 0.8)
    return yaw0, lerp(el0, 28, s1) + (48 - 28) * s2, lerp(L0, 8.0, s1) + (10.0 - 8.0) * s2


def a15(t, T):  # Higher. And higher.
    night(T)
    truck_lights(T, True)
    yaw, el, L = lad_hi(t)
    tip, base = hang(t, T, yaw, el, L)
    cam((DX - 4.5, -9.5, 1.5), (lerp(DX + 0.5, tip[0], 0.8), lerp(-2.0, tip[1], 0.8), lerp(3.0, tip[2] - 1.6, ease(t / 1.9))), 24, t=t)


WIN_BASE = (BW[0], -0.05, BW[1] - 0.75)


def a16(t, T):  # Then the ladder swings, and you fly through your bedroom window.
    night(T)
    truck_lights(T, True)
    yaw0, el, L = lad_hi(5)
    rel = 0.9
    if t < rel:
        s = ease(t / rel)
        yaw = yaw0 - 40 * s
        tip, base = hang(t, T, yaw, el, L, gyaw=lerp(90, 40, s))
    else:
        tip0 = ladder_set(yaw0 - 40, el, L)
        k = clamp((t - rel) / 0.9)
        ladder_set(yaw0 - 40 + 15 * ease((t - rel) / 0.4), el, L)
        start = (tip0[0], tip0[1], tip0[2] - 2.9)
        base = lerp3(start, WIN_BASE, ease(k))
        base = (base[0], base[1], base[2] + math.sin(math.pi * k) * 1.2)
        if k < 1:
            pd = math.sin(t * 3 * math.tau)
            rig(base, lerp(40, 0, k), "back", arms=((160, 30), (160, 30)), legs=(10 + 20 * pd, 10 - 20 * pd), mouth="wide",
                eye=1.3, brows=20, nod=-20)
        else:
            DOOR.location = (0, 0, -50)
        crash = t - rel - 0.9
        if crash > 0:
            BWG.hide_render = True
            for o in BWBARS:
                o.hide_render = True
            for o in BWHOLE:
                o.hide_render = False
            shards(crash, (BW[0], -0.2, BW[1]), -2.0, floor=FZ0)
    cam((2.2, -13.0, 4.2), (1.0, -1.5, 5.2), 26, shake=0.25 if 1.8 < t < 2.1 else 0, t=t)


BEDBASE = (150.0, 1.0, 0.5)


def a16b(t, T):  # bedroom crash-in
    night(T)
    k = ease(t / 1.1)
    start = (150.0, -4.2, 1.6)
    base = lerp3(start, BEDBASE, k)
    base = (base[0], base[1], base[2] + math.sin(math.pi * k) * 0.9)
    for o in BRG:
        o.hide_render = True
    shards(t, (150.0, -3.0, 1.9), 3.5, floor=0.02)
    if t < 1.1:
        rig(base, 0, "back", arms=((160, 30), (160, 30)), legs=(20, -10), mouth="wide", eye=1.3, brows=20, nod=-20)
    else:
        q = t - 1.1
        bz = 0.25 * math.exp(-q * 5) * abs(math.sin(q * 14))
        rig((BEDBASE[0], BEDBASE[1], BEDBASE[2] + bz), 0, "back", arms=((30, 40), (30, 40)), legs=(5, -5), mouth="o", eye=1.2,
            brows=14, nod=-10)
    cam((152.6, 2.6, 1.9), (150.0, -1.5, 1.2), 24, shake=0.2 if t < 0.25 else 0, t=t)


def a17(t, T):  # You land perfectly in your bed.
    night(T)
    for o in BRG:
        o.hide_render = True
    shards(3.0, (150.0, -3.0, 1.9), 3.5, floor=0.02)
    smile = ease((t - 0.4) / 0.4)
    rig(BEDBASE, 0, "back", arms=((lerp(30, 10, smile), 40), (lerp(30, 10, smile), 40)), legs=(5, -5),
        mouth="wide" if smile > 0.5 else "o", eye=lerp(1.2, 0.5, smile), brows=lerp(14, -8, smile), nod=-10, htilt=0)
    cam((153.0, 2.0 - t * 0.05, 1.7), (150.0, 0.8, 0.8), 28, t=t)


def a18(t, T):  # The firefighters clap. The street is filming.
    night(T)
    truck_lights(T, True)
    BWG.hide_render = True
    for o in BWBARS:
        o.hide_render = True
    for o in BWHOLE:
        o.hide_render = False
    DOOR.location = (0, 0, -50)
    if t < 1.6:
        for i, c in enumerate(FIRE):
            x = DX - 1.4 + i * 0.72
            y = -2.2 - 0.35 * (i % 2)
            cl = math.sin((t * 3.2 + i * 0.3) * math.tau)
            c.pose(loc=(x, y, FZ0), face=R(180 + lerp(-15, 15, i / 5)), arms=((80, 8 + 14 * cl), (80, 8 + 14 * cl)), mouth="wide", eye=0.85,
                   brows=-3, nod=-15, look=(0, 0.6))
        cam((DX + 0.9, -0.55, 1.9), (DX + 0.9, -3.0, 1.55), 26, t=t)
    else:
        k = t - 1.6
        phones(True)
        for i, c in enumerate(QUEUE[1:]):
            x = -2.5 + i * 0.75 + (hsh(i, 21) - 0.5) * 0.3
            y = -3.6 - (i % 3) * 0.55
            c.pose(loc=(x, y, 0.0), face=R(180 + (hsh(i, 22) - 0.5) * 30), arms=((10, 8), (125, -10)), nod=-25, mouth="o",
                   eye=1.0, look=(0, 0.7))
        NB.pose(loc=(6.4, -0.45, 3.05), face=R(-60), arms=((10, 8), (110, -10)), mouth="wide", eye=1.0)
        cam((-3.8, -8.6, 1.6), (0.8, -1.0, 4.0), 24, t=t)


def a19(t, T):  # By sunrise, the video has 10 million views.
    morning(lerp(0.8, 0.3, ease(t / 3.3)))
    BWG.hide_render = True
    for o in BWBARS:
        o.hide_render = True
    for o in BWHOLE:
        o.hide_render = False
    DOOR.location = (0, 0, -50)
    cam((0.2, -15.0 + t * 0.5, 3.4), (0.0, 0.0, 3.4), 26, t=t)


def a20(t, T):  # Everybody calls you the Door Guy.
    morning(0.0)
    BWG.hide_render = True
    for o in BWBARS:
        o.hide_render = True
    for o in BWHOLE:
        o.hide_render = False
    DOOR.location = (0, 0, -50)
    phones(True, [0, 2, 4, 6])
    for i, c in enumerate(QUEUE[1:]):
        x = -2.4 + i * 0.68 + (hsh(i, 31) - 0.5) * 0.3
        y = -2.2 - (i % 2) * 0.6
        j = abs(math.sin((t * 1.8 + hsh(i, 32)) * math.pi))
        up = i in (0, 2, 4, 6)
        c.pose(loc=(x, y, FZ0 + 0.18 * j), face=R(180 + (hsh(i, 33) - 0.5) * 50),
               arms=((10, 8), (130, -10)) if up else ((150, 25), (150, 25)), mouth="wide", eye=0.9, nod=-10)
    c = QUEUE[3]
    hp = (hand_pos(c, 0) + hand_pos(c, 1)) / 2
    c.pose(loc=(0.6, -3.1, FZ0), face=0, arms=((165, 8), (165, 8)), mouth="wide", eye=1.0)
    hp = (hand_pos(c, 0) + hand_pos(c, 1)) / 2
    SIGN.location = (hp.x, hp.y - 0.1, hp.z - 0.1 + 0.05 * bob(t, 2))
    SIGN.rotation_euler = (0, R(bob(t, 1, 5)), 0)
    cam((0.6, -7.8, 1.9), (0.5, -2.4, 2.0), 28, t=t)


def bed_gary(t, **kw):
    for o in BRG:
        o.hide_render = True
    shards(3.0, (150.0, -3.0, 1.9), 3.5, floor=0.02)
    rig(BEDBASE, 0, "back", **kw)


KEYREST = (150.5, 1.22, 0.74)


def a21(t, T):  # Then something falls out of your hood.
    morning(0.0)
    w = math.sin(t * 5) * 12 if t < 1.0 else 0
    bed_gary(t, arms=((20, 40 + w), (20, 40 - w)), legs=(10 + w, -10), mouth="line" if t < 1.0 else "o", eye=0.5 if t < 1.0 else 1.1,
             brows=-6 if t < 1.0 else 12, nod=-10, htilt=w * 0.5)
    f = clamp((t - 1.1) / 0.45)
    p0 = (150.3, 0.95, 1.05)
    pos = lerp3(p0, KEYREST, f)
    pos = (pos[0], pos[1], lerp(p0[2], KEYREST[2], f * f) + (0.03 * math.exp(-(t - 1.55) * 9) * abs(math.sin((t - 1.55) * 20)) if t > 1.55 else 0))
    KEYS.location = pos
    KEYS.rotation_euler = (R(90 * f), R(20), R(30 + 200 * (1 - f)))
    cam((153.0, 0.9, 1.75), (150.25, 1.0, 0.85), 32, t=t)


def a22(t, T):  # Your fucking keys.
    morning(0.0)
    bed_gary(t, arms=((20, 40), (20, 40)), legs=(10, -10), mouth="o", eye=1.3, brows=20, nod=-10, look=(0.9, 0), turn=-15)
    KEYS.location = KEYREST
    KEYS.rotation_euler = (R(90), R(20), R(30))
    g = back((t - 0.3) / 0.25) * (1 - ease((t - 0.8) / 0.3))
    GLINT.location = (KEYREST[0] + 0.05, KEYREST[1] - 0.12, KEYREST[2] + 0.12)
    GLINT.scale = (0.06 * g + 0.001, 0.01, 0.06 * g + 0.001)
    cam((150.95, 0.85, 1.2), (150.45, 1.2, 0.8), 40, t=t)


def a23(t, T):  # They were there the whole time.
    morning(0.0)
    tw = 0.25 if int(t * 6) % 3 == 0 and t > 0.6 else 0.45
    bed_gary(t, arms=((20, 40), (20, 40)), legs=(10, -10), mouth="frown", eye=tw, brows=-22, nod=-10, look=(0.5, 0))
    KEYS.location = KEYREST
    KEYS.rotation_euler = (R(90), R(20), R(30))
    cam((151.2 - 0.08 * t, 1.6, 1.75 - 0.08 * t), (150.0, 1.4, 0.9), 34, t=t)


def a24(t, T):  # Great. Now you have your keys, but no door.
    morning(0.0)
    BWG.hide_render = True
    for o in BWBARS:
        o.hide_render = True
    for o in BWHOLE:
        o.hide_render = False
    DOOR.location = (0, 0, -50)
    HALL.data.energy = 40
    look = ease((t - 2.2) / 0.4)
    shrug = ease((t - 3.0) / 0.3)
    up = ease(t / 0.4)
    GARY.pose(loc=(DX + 0.25, -1.3, FZ0), face=R(lerp(0, 25, look)), turn=lerp(0, 50, look) * (1 - shrug),
              arms=((lerp(10, 45, shrug), lerp(8, 60, shrug)), (lerp(lerp(10, 120, up), 45, shrug), lerp(-10, 60, shrug))),
              mouth="wide" if t < 2.2 else ("o" if t < 3.0 else "frown"), eye=lerp(0.8, 1.15, look), brows=lerp(-5, 18, look),
              htilt=10 * shrug, look=(lerp(0, 0.9, look) * (1 - shrug), 0))
    KEYS.location = hand_pos(GARY, 1, (0, -0.05, 0.08))
    KEYS.rotation_euler = (R(90), 0, R(bob(t, 1.2, 15)))
    KEYS.scale = (3.0, 3.0, 3.0)
    cam((DX + 0.6, -6.6 + t * 0.15, 1.15), (DX + 0.1, -0.8, 1.45), 30, t=t)


SHOTS = [(0.0, a1), (4.6, a2), (7.7, a3), (9.6, a4), (12.15, a5), (15.5, a6), (18.7, a7), (22.1, a8), (25.1, a9),
         (27.0, a10), (30.3, a11), (32.85, a12), (36.0, a13), (38.8, a14), (41.0, a15), (42.95, a16), (45.2, a16b),
         (46.5, a17), (48.6, a18), (51.8, a19), (55.2, a20), (57.3, a21), (59.65, a22), (61.3, a23), (63.75, a24)]


def frame_at(T):
    for c in CHARS:
        c.reset()
    CAT.pose(visible=False)
    DOG.pose(visible=False)
    phones(False)
    TRUCK.location = (3.5, -6.2, 0) if 27.0 <= T < 51.8 else (3.5, -6.2, -100)
    truck_lights(T, False)
    ladder_set(180, 4, 5.5)
    KEYS.scale = (1.4, 1.4, 1.4)
    for o in (LEASH, ROPE, SAW, GLINT, KEYS, SIGN):
        o.location = (0, 0, -50)
    LEASH.hide_render = ROPE.hide_render = True
    for o in CUTL:
        o.location = (0, 0, -50)
    sparks(T, (0, 0, 0), on=False)
    shards(0, (0, 0, 0), 0, on=False)
    DOOR.location = HOUSE_DOOR
    DOOR.rotation_euler = (0, 0, 0)
    FLAP.rotation_euler = (0, 0, 0)
    HALL.data.energy = 130
    BWG.hide_render = False
    for o in BWBARS:
        o.hide_render = False
    for o in BWHOLE:
        o.hide_render = True
    for o in BRG:
        o.hide_render = False
    idx = max(i for i, (s, _) in enumerate(SHOTS) if s <= T + 1e-6)
    s, fn = SHOTS[idx]
    fn(T - s, T)
    if T >= 36.0 and fn in (a18, a19, a20, a24):
        DOOR.location = (0, 0, -50)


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
