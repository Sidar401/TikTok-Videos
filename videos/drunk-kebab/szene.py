"""3D-Probevideo „You're drunk and you're starving“ (Blender/bpy, Cycles CPU).

  python3 szene.py <ausgabe-ordner> [start end] [--still T ...]
Frames 540×960, 24 fps. Jede Szene ist eine Funktion der Zeit (keine Keyframes).
"""
import math
import sys

import bpy

FPS = 24
DAUER = 67.5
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
                 mustache=False, scale=1.0, cheeks=False):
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
        if cop:
            a(obj(cyl, "badge", (0.14, -0.215, 0.5), (0.05, 0.05, 0.01), (R(90), 0, 0), parent=self.torso))
            a(obj(cube, "black", (0, 0, 0.04), (0.32, 0.22, 0.04), parent=self.torso, bevel=0.02))
        # Beine
        self.legs = []
        for sx in (-1, 1):
            p = empty(f"{name}_leg{sx}", (0.15 * sx, 0, 0.72), r)
            a(obj(cyl, pants, (0, 0, -0.34), (0.11, 0.11, 0.34), parent=p))
            a(obj(sph, "shoe" if not cop else "black", (0, -0.06, -0.69), (0.13, 0.19, 0.08), parent=p))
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

    def pose(self, loc=(0, 0, 0), face=0.0, lean=0.0, tilt=0.0, nod=0.0, turn=0.0, htilt=0.0,
             arms=((0, 8), (0, 8)), legs=(0, 0), mouth="smile", brows=0.0, look=(0, 0), eye=1.0,
             skin=None, squash=1.0, hat=None, kebab=None, kebab_bite=0.0, visible=True, hip_z=0.72, sit=False):
        r = self.root
        r.location = loc
        r.rotation_euler = (0, tilt, face)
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


# ---------------------------------------------------------------- Straße (Nacht + Morgen)
obj(cube, "asphalt", (0, -9, -0.05), (60, 6, 0.05), smooth=False)
for x in range(-30, 31, 4):
    obj(cube, "line", (x, -8.5, 0.002), (1.2, 0.07, 0.01), smooth=False)
obj(cube, "walk", (0, -1.5, 0.06), (60, 1.5, 0.06), smooth=False)
obj(cube, "walk", (0, -3.0, 0.05), (60, 0.08, 0.07), smooth=False)

# Kebab-Laden
obj(cube, "shop", (0, 2.5, 2.6), (3.2, 2.5, 2.6), smooth=False)
obj(cube, "roof", (0, 2.5, 5.23), (3.25, 2.55, 0.03), smooth=False)
for (x, y, sx, sy) in [(0, 0.0, 3.25, 0.08), (0, 5.0, 3.25, 0.08), (-3.2, 2.5, 0.08, 2.55), (3.2, 2.5, 0.08, 2.55)]:
    obj(cube, "shop", (x, y, 5.38), (sx, sy, 0.15), smooth=False)
obj(cube, "brick", (1.6, 2.6, 5.9), (0.42, 0.42, 0.75), smooth=False)
obj(cube, "darksteel", (1.6, 2.6, 6.66), (0.47, 0.47, 0.05), smooth=False)
obj(cube, "black", (1.6, 2.6, 6.69), (0.34, 0.34, 0.04), smooth=False)
CHIMNEY_TOP = (1.6, 2.6, 6.7)
# Rollladen
shutter = empty("shutter", (-0.3, -0.03, 0))
for i in range(13):
    obj(cube, "shutter" if i % 2 else "shutterL", (0, 0, 0.1 + i * 0.2), (1.9, 0.04, 0.1), smooth=False, parent=shutter)
obj(cube, "darksteel", (-0.3, -0.06, 2.75), (2.0, 0.1, 0.15), smooth=False)
obj(cube, "darksteel", (-0.3, 0.01, 1.3), (1.9, 0.02, 1.3), smooth=False)  # dunkle Öffnung dahinter
inside_light = obj(cube, "winOn", (-0.3, 0.6, 1.3), (1.8, 0.02, 1.2), smooth=False)
closed = [obj(cube, "white", (-0.3, -0.12, 1.45), (0.7, 0.02, 0.22), smooth=False, parent=None),
          text("CLOSED", "closedTxt", (-0.3, -0.15, 1.45), 0.32)]
for o in closed:
    o.parent = shutter
    o.location.x -= -0.3
    o.location.x = 0
# Schild
obj(cube, "signBg", (-0.3, -0.12, 3.35), (2.1, 0.1, 0.42), smooth=False, bevel=0.03)
text("KEBAB", "signTxt", (-0.3, -0.24, 3.33), 0.62, extrude=0.04)
# Fenster oben + Tür
for x in (-2.0, -0.3, 1.4):
    obj(cube, "shopWin", (x, -0.02, 4.3), (0.45, 0.03, 0.4), smooth=False)
obj(cube, "pipe", (-2.0, -0.15, 3.86), (0.55, 0.15, 0.03), smooth=False)   # Fensterbank
obj(cube, "pipe", (-3.35, -0.3, 3.5), (0.22, 0.22, 0.03), smooth=False)    # Katzen-Sims
# Balkon Nachbar
obj(cube, "walk", (5.6, -0.45, 3.0), (0.7, 0.45, 0.05), smooth=False)
obj(cube, "pole", (5.6, -0.88, 3.3), (0.7, 0.02, 0.3), smooth=False)
obj(cube, "door", (2.4, -0.03, 1.1), (0.45, 0.04, 1.1), smooth=False, bevel=0.02)
# Fallrohr links
obj(cyl, "pipe", (-3.35, -0.12, 2.7), (0.07, 0.07, 2.7))
obj(cyl, "pipe", (-3.35, -0.12, 5.45), (0.12, 0.12, 0.08))
for z in (1.0, 2.2, 3.4, 4.6):
    obj(cube, "pipe", (-3.35, -0.05, z), (0.1, 0.07, 0.03), smooth=False)

# Nachbarhäuser
for bi, (x, w, h, m) in enumerate([(-8.5, 2.6, 9, "wallB"), (-14.5, 3.0, 12, "wallA"), (7.2, 2.8, 8, "wallC"),
                                   (13.0, 2.8, 14, "wallB"), (-20.5, 2.8, 10, "wallC"), (19.0, 3.0, 11, "wallA")]):
    obj(cube, m, (x, 3.0, h / 2), (w, 3.0, h / 2), smooth=False)
    nx = max(2, int(w * 2 / 1.3))
    for ix in range(nx):
        for iz in range(int((h - 1.5) / 1.6)):
            wx = x - w + (ix + 0.5) * (2 * w / nx)
            on = hsh(bi, ix, iz) > 0.45
            obj(cube, "winOn" if on else "winOff", (wx, -0.02, 1.4 + iz * 1.6), (0.35, 0.03, 0.42), smooth=False)
WINON = M("winOn").node_tree.nodes["Principled BSDF"]
# Hochhaus hinten
obj(cube, "wallB", (4, 30, 18), (5, 4, 18), smooth=False)
for ix in range(8):
    for iz in range(20):
        if hsh(9, ix, iz) > 0.35:
            obj(cube, "winOn", (4 - 4.3 + ix * 1.23, 25.95, 2 + iz * 1.7), (0.4, 0.03, 0.5), smooth=False)
# Laternen
LAMPS = []
for x in (-6.6, 5.5):
    obj(cyl, "pole", (x, -2.6, 2.2), (0.06, 0.06, 2.2))
    obj(cube, "pole", (x, -2.3, 4.42), (0.04, 0.35, 0.04), smooth=False)
    obj(sph, "lamp", (x, -2.0, 4.32), (0.16, 0.16, 0.1))
    bpy.ops.object.light_add(type="POINT", location=(x, -2.0, 4.1))
    L = bpy.context.object
    L.data.energy = 350
    L.data.color = (1.0, 0.78, 0.5)
    L.data.shadow_soft_size = 0.4
    LAMPS.append(L)
bpy.ops.object.light_add(type="AREA", location=(-0.3, -1.6, 3.0), rotation=(R(-60), 0, 0))
SIGNL = bpy.context.object
SIGNL.data.energy = 60
SIGNL.data.color = (1.0, 0.6, 0.3)
SIGNL.data.size = 3
moon = obj(sph, "moon", (-25, 70, 40), (3, 3, 3))
trees = []
for x in (-11.5, 10.2):
    obj(cyl, "door", (x, -2.2, 0.9), (0.12, 0.12, 0.9))
    obj(sph, "leaf", (x, -2.2, 2.4), (1.0, 1.0, 1.1))

SMOKE = [obj(sph, "smoke", (0, 0, -50), (0.3, 0.3, 0.3), segments=16, ring_count=8) for _ in range(9)]

# ---------------------------------------------------------------- Küche (bei x=100)
K = (100.0, 0.0, 0.0)


def kp(x, y, z):
    return (K[0] + x, K[1] + y, K[2] + z)


floor = obj(bpy.ops.mesh.primitive_plane_add, "tile", kp(0, 0, 0), (6, 5, 1), smooth=False)
fm = bpy.data.materials.new("checker")
fm.use_nodes = True
nt = fm.node_tree
ch = nt.nodes.new("ShaderNodeTexChecker")
ch.inputs["Scale"].default_value = 12
ch.inputs["Color1"].default_value = (0.85, 0.85, 0.82, 1)
ch.inputs["Color2"].default_value = (0.18, 0.2, 0.25, 1)
nt.links.new(ch.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
nt.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.35
floor.data.materials[0] = fm
obj(cube, "tile", kp(0, 3.2, 3.5), (6, 0.1, 3.5), smooth=False)   # Rückwand
obj(cube, "tile", kp(4.6, 0, 3.5), (0.1, 5, 3.5), smooth=False)   # rechte Wand
obj(cube, "red", kp(0, 3.08, 1.25), (6, 0.03, 0.06), smooth=False)
# Tür in der rechten Wand
obj(cube, "darksteel", kp(4.5, -1.0, 1.1), (0.02, 0.55, 1.12), smooth=False)
door_h = empty("doorH", kp(4.47, -1.5, 0))
obj(cube, "door", (0, 0.5, 1.1), (0.04, 0.5, 1.1), smooth=False, parent=door_h, bevel=0.02)
obj(sph, "steel", (-0.06, 0.85, 1.05), (0.05, 0.05, 0.05), parent=door_h)
# Grill
obj(cube, "darksteel", kp(0, 2.55, 0.44), (0.95, 0.5, 0.44), smooth=False, bevel=0.03)
obj(cube, "steel", kp(0, 2.55, 0.9), (0.95, 0.5, 0.03), smooth=False)
for i in range(9):
    obj(cube, "black", kp(-0.8 + i * 0.2, 2.55, 0.935), (0.02, 0.46, 0.01), smooth=False)
FLAMES = [obj(cone, "flame", kp(-0.7 + i * 0.35, 2.3 + (i % 2) * 0.4, 0.95), (0.12, 0.12, 0.3)) for i in range(5)]
# Dönerspieß
obj(cyl, "steel", kp(-2.1, 2.6, 0.9), (0.03, 0.03, 0.9))
obj(cone, "meat", kp(-2.1, 2.6, 1.25), (0.36, 0.36, 0.55), (R(180), 0, 0), radius1=1, radius2=0.6)
obj(cube, "darksteel", kp(-2.1, 2.95, 1.2), (0.5, 0.06, 0.7), smooth=False)
obj(cube, "steel", kp(-2.1, 2.6, 0.32), (0.5, 0.4, 0.32), smooth=False)
# Menütafel
obj(cube, "menu", kp(1.5, 3.08, 2.6), (0.9, 0.03, 0.5), smooth=False)
text("KEBAB  $5", "menuTxt", kp(1.5, 3.03, 2.75), 0.22)
text("FRIES  $3", "menuTxt", kp(1.5, 3.03, 2.42), 0.22)
# Gefriertruhe
FZ = kp(2.9, 1.6, 0)
obj(cube, "fridge", (FZ[0], FZ[1], 0.05), (0.75, 0.5, 0.05), smooth=False)
for (x, y, sx, sy) in [(0, -0.47, 0.75, 0.03), (0, 0.47, 0.75, 0.03), (-0.72, 0, 0.03, 0.5), (0.72, 0, 0.03, 0.5)]:
    obj(cube, "fridge", (FZ[0] + x, FZ[1] + y, 0.45), (sx, sy, 0.45), smooth=False, bevel=0.01)
lid = empty("lid", (FZ[0], FZ[1] + 0.5, 0.9))
obj(cube, "fridge", (0, -0.5, 0.03), (0.76, 0.5, 0.03), smooth=False, parent=lid, bevel=0.01)
lid.rotation_euler = (R(100), 0, 0)
ICE = []
for i in range(6):
    ICE.append(obj(cube, "ice", (FZ[0] + (-0.55 if i % 2 else 0.55), FZ[1] - 0.3 + (i // 2) * 0.3, 0.82), (0.1, 0.1, 0.1),
                   (R(20 * i), R(13 * i), 0), smooth=False, bevel=0.02))
bpy.ops.object.light_add(type="POINT", location=(FZ[0], FZ[1], 0.6))
FZL = bpy.context.object
FZL.data.energy = 60
FZL.data.color = (0.5, 0.75, 1.0)
# Theke (links)
obj(cube, "wood", kp(-3.4, 0.2, 0.98), (0.4, 2.1, 0.04), smooth=False, bevel=0.02)
obj(cube, "red", kp(-3.4, 0.2, 0.47), (0.36, 2.05, 0.47), smooth=False)
for i in range(4):
    obj(cyl, "pita", kp(-3.3, -1.2 + i * 0.25, 1.07), (0.09, 0.09, 0.05))
# Küchenlicht
bpy.ops.object.light_add(type="AREA", location=kp(0, 0, 4.5))
KL = bpy.context.object
KL.data.energy = 380
KL.data.size = 5
KL.data.color = (1.0, 0.93, 0.82)
bpy.ops.object.light_add(type="AREA", location=kp(-2, -4, 2.8), rotation=(R(65), 0, R(-20)))
KF = bpy.context.object
KF.data.energy = 110
KF.data.size = 3

# ---------------------------------------------------------------- Sonne / Mond
bpy.ops.object.light_add(type="SUN", rotation=(R(55), R(10), R(-35)))
SUN = bpy.context.object
SUN.data.angle = R(6)

# ---------------------------------------------------------------- Figuren bauen
GARY = Char("gary", (0.93, 0.66, 0.5), "hoodie", "pantsG", hair="ginger", cheeks=True)
COP = Char("cop", (0.62, 0.42, 0.3), "navy", "navy", cop=True, mustache=True)
OWNER = Char("owner", (0.85, 0.6, 0.45), "white", "pantsG", hair="none", apron=True, mustache=True, scale=1.05)
for o in OWNER.objs:
    if o.data and o.data.materials and o.data.materials[0] == M("white") and o.parent == OWNER.torso and o.scale.x < 0.3:
        o.data.materials[0] = M("apron")
QUEUE = []
SHIRTS = [(0.2, 0.5, 0.85), (0.85, 0.2, 0.3), (0.2, 0.65, 0.35), (0.55, 0.3, 0.75), (0.95, 0.5, 0.2), (0.15, 0.6, 0.65),
          (0.9, 0.85, 0.3), (0.35, 0.35, 0.4), (0.85, 0.4, 0.6), (0.3, 0.45, 0.2)]
SKINS = [(0.93, 0.7, 0.55), (0.55, 0.36, 0.24), (0.8, 0.58, 0.42), (0.35, 0.22, 0.15), (0.95, 0.75, 0.6)]
HAIRS = [(0.08, 0.05, 0.03), (0.45, 0.28, 0.1), (0.9, 0.75, 0.35), (0.2, 0.2, 0.2), (0.6, 0.15, 0.05)]
for i in range(10):
    mat(f"q{i}_shirt", SHIRTS[i])
    mat(f"q{i}_hair", HAIRS[i % 5])
    QUEUE.append(Char(f"q{i}", SKINS[i % 5], f"q{i}_shirt", "pantsG" if i % 2 else "navy",
                      hair="short" if i % 3 else "none", hair_m=f"q{i}_hair", scale=0.92 + 0.1 * hsh(i, 3)))

COPS2 = [Char(f"cop{i}", SKINS[(i + 1) % 5], "navy", "navy", cop=True, mustache=i % 2 == 0, scale=0.95 + 0.08 * hsh(i, 5))
         for i in range(4)]
PHONES = [obj(cube, "black", (0, -0.05, 0.05), (0.035, 0.03, 0.1), parent=QUEUE[2].hands[1]),
          obj(cube, "black", (0, -0.05, 0.05), (0.04, 0.035, 0.11), parent=COP.hands[1])]
PARTY = []
for i, pos in enumerate([(-1.5, -0.5, 3.2), (1.8, 0.8, 3.2), (0.2, -2.0, 2.8)]):
    bpy.ops.object.light_add(type="POINT", location=kp(*pos))
    L = bpy.context.object
    L.data.energy = 0
    L.data.shadow_soft_size = 0.6
    PARTY.append(L)
PCOL = [(1.0, 0.1, 0.6), (0.1, 0.6, 1.0), (0.3, 1.0, 0.2), (1.0, 0.8, 0.1), (0.6, 0.2, 1.0)]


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


CAT = Cat()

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


# ---------------------------------------------------------------- Licht-Stimmungen
def night():
    BG.inputs[0].default_value = (0.03, 0.06, 0.18, 1)
    BG.inputs[1].default_value = 1.0
    SUN.data.energy = 0.35
    SUN.data.color = (0.55, 0.65, 1.0)
    for L in LAMPS:
        L.data.energy = 350
    SIGNL.data.energy = 60
    WINON.inputs["Emission Strength"].default_value = 3.0
    M("lamp").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 12
    M("signTxt").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6
    moon.hide_render = False
    inside_light.hide_render = True


def morning():
    BG.inputs[0].default_value = (0.45, 0.68, 1.0, 1)
    BG.inputs[1].default_value = 0.9
    SUN.data.energy = 3.5
    SUN.data.color = (1.0, 0.92, 0.8)
    for L in LAMPS:
        L.data.energy = 0
    SIGNL.data.energy = 0
    WINON.inputs["Emission Strength"].default_value = 0.0
    M("lamp").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0
    M("signTxt").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.5
    moon.hide_render = True
    inside_light.hide_render = False


def party(t, on):
    KL.data.energy = 70 if on else 380
    KF.data.energy = 30 if on else 110
    for i, L in enumerate(PARTY):
        L.data.energy = 450 if on else 0
        L.data.color = PCOL[int(hsh(math.floor(t * 3.3), i) * len(PCOL))]


def shop_party(t, on):
    b = M("shopWin").node_tree.nodes["Principled BSDF"]
    c = PCOL[int(hsh(math.floor(t * 3.3), 9) * len(PCOL))]
    b.inputs["Emission Color"].default_value = (*c, 1)
    b.inputs["Emission Strength"].default_value = 6.0 if on else 0.0001


def dance(c, t, ph=0.0, hat=None, **kw):
    b = t * 2.2 + ph
    up = math.sin(b * math.pi)
    c.pose(loc=kw.pop("loc"), face=kw.pop("face", 0), tilt=R(8 * up), lean=5,
           arms=((150 + 20 * up, 25), (150 - 20 * up, 25)) if int(b) % 2 == 0 else ((60 + 40 * up, 60), (60 - 40 * up, 60)),
           legs=(20 * max(0, up), 20 * max(0, -up)), mouth=kw.pop("mouth", "wide"), eye=kw.pop("eye", 0.7),
           brows=-5, nod=10 * up, htilt=10 * up, hat=hat, **kw)
    c.root.location.z += 0.08 * abs(up)


def kitchen(day=False):
    BG.inputs[0].default_value = (0.02, 0.025, 0.05, 1) if not day else (0.45, 0.68, 1.0, 1)
    BG.inputs[1].default_value = 1.0
    SUN.data.energy = 0.2 if not day else 2.0
    for L in LAMPS:
        L.data.energy = 0
    SIGNL.data.energy = 0


# ---------------------------------------------------------------- Effekte
def smoke(t, base, rate=0.45, rise=2.6, size=0.35, spread=0.35):
    for i, s in enumerate(SMOKE):
        ph = (t * rate + i / len(SMOKE)) % 1.0
        x = base[0] + math.sin(ph * 5 + i) * spread * ph
        z = base[2] + ph * rise
        sz = size * (0.5 + ph * 1.4) * (1 if ph < 0.85 else (1 - ph) / 0.15)
        s.location = (x, base[1] + math.cos(i) * 0.1, z)
        s.scale = (sz, sz, sz)


def no_smoke():
    for s in SMOKE:
        s.location = (0, 0, -50)


def flames(t, on, hot=1.0):
    for i, f in enumerate(FLAMES):
        fl = hsh(math.floor(t * 14), i)
        f.hide_render = not on
        f.scale = (0.12, 0.12, (0.18 + 0.25 * fl) * hot)


def bob(t, f=1.6, a=1.0):
    return math.sin(t * f * math.tau) * a


def talk(t, rate=9):
    return "open" if hsh(math.floor(t * rate), 7) > 0.45 else "o"


DRUNK = dict(eye=0.6, brows=-8)

GSK = (0.93, 0.66, 0.5)
RED = (1.0, 0.22, 0.12)
FROZEN = (0.62, 0.8, 1.0)


# ---------------------------------------------------------------- Szenen  (t = lokale Zeit, T = global)
def s1(t, T):  # You're drunk, 3 AM, starving
    night()
    sway = bob(t, 0.45, 7)
    GARY.pose(loc=(-0.4 + bob(t, 0.3, 0.12), -1.9, 0.12), face=R(bob(t, 0.25, 10)), tilt=R(sway * 0.6),
              lean=6, nod=-6 + bob(t, 0.5, 4), htilt=bob(t, 0.35, 10), turn=bob(t, 0.2, 8),
              arms=((35, 18), (45 + bob(t, 2.2, 8), -12)), mouth="o" if 1.6 < t < 3.2 else "smile",
              look=(bob(t, 0.7, 0.8), 0.2), **DRUNK)
    cam((0.4, -7.0 + t * 0.35, 1.55), (-0.35, -1.9, 1.45), 30, t=t)


def s2(t, T):  # kebab shop is closed
    night()
    slump = ease((t - 0.6) / 0.6)
    GARY.pose(loc=(-0.6, -1.2, 0.12), face=R(180 + 8), lean=lerp(4, 18, slump), nod=lerp(-15, 22, slump),
              arms=((lerp(30, 4, slump), 10), (lerp(30, 4, slump), 10)), mouth="frown", brows=14, eye=0.75,
              tilt=R(bob(t, 0.4, 3)))
    cam((-1.4, -4.4, 1.75), (-0.3, -0.1, 1.45 + 0.05 * t), 34, t=t)


def s3(t, T):  # Wait. smell from chimney
    night()
    smoke(T, CHIMNEY_TOP)
    up = ease((t - 0.7) / 1.8)
    GARY.pose(loc=(-0.6, -1.4, 0.12), face=R(lerp(180, 160, up)), lean=lerp(10, -10, up), nod=lerp(10, -40, up),
              arms=((10, 10), (10, 10)), mouth="o", brows=lerp(0, 18, up), eye=lerp(0.8, 1.2, up))
    cam((2.6, -9.0, 1.6), lerp3((-0.6, -1.4, 1.7), (1.4, 2.4, 6.4), up), lerp(30, 30, up), t=t)


def s4(t, T):  # climb drainpipe like a ninja
    night()
    smoke(T, CHIMNEY_TOP)
    p = ease(t / 2.8)
    z = lerp(0.1, 1.2, p)
    c = math.sin(t * 9)
    GARY.pose(loc=(-3.35, -0.42, z), face=R(180), lean=8, nod=-30,
              arms=((150 + c * 25, 18), (150 - c * 25, 18)), legs=(35 - c * 30, 35 + c * 30), mouth="line", brows=-14,
              eye=0.9)
    cam((-7.2, -5.6, z + 0.6), (-3.3, -0.3, z + 1.1), 30, t=t)


def s5(t, T):  # jump into chimney
    night()
    smoke(T, CHIMNEY_TOP)
    j = clamp((t - 0.45) / 0.9)
    start, top = (-1.2, 2.6, 5.23), (1.6, 2.6, 7.6)
    if j <= 0:
        crouch = ease(t / 0.45)
        GARY.pose(loc=start, face=R(90), squash=lerp(1, 0.82, crouch), lean=20 * crouch, nod=-10,
                  arms=((-30 * crouch, 10), (-30 * crouch, 10)), mouth="wide", brows=-10, eye=1.1)
    else:
        x = lerp(start[0], top[0], ease(min(1, j * 1.4)))
        z = start[2] + (top[2] - start[2] + 1.0) * math.sin(math.pi * min(1, j * 0.85)) * (1 if j < 0.6 else 1) - max(0, j - 0.6) * 6
        z = lerp(start[2], top[2], eout(j / 0.5)) if j < 0.5 else top[2] - ((j - 0.5) / 0.5) ** 2 * 3.2
        GARY.pose(loc=(x, 2.6, z), face=R(90), tilt=R(lerp(0, 160, ease((j - 0.3) / 0.5))), squash=1.08,
                  arms=((170, 5), (170, 5)), legs=(0, 0), mouth="wide", brows=-10, eye=1.2)
    cam((-4.5, -2.6, 7.0), (0.6, 2.5, 6.2), 28, t=t)


def s6(t, T):  # land right on the grill
    kitchen()
    flames(T, False)
    land = 1.05
    if t < land:
        z = lerp(4.8, 0.95, (t / land) ** 2)
        GARY.pose(loc=kp(0, 2.45, z), face=0, sit=True, legs=(90, 90), hip_z=0.15, arms=((160, 25), (160, 25)),
                  mouth="o", eye=1.25, brows=15)
        sq = 1.0
    else:
        k = t - land
        sq = 1 - 0.3 * math.exp(-k * 9) * math.cos(k * 25)
        GARY.pose(loc=kp(0, 2.45, 0.95), face=0, legs=(90, 85), hip_z=0.12, squash=sq, arms=((20, 40), (20, 40)),
                  mouth="line", eye=1.1, brows=5, look=(0, -0.5))
    cam(kp(0.3, -3.6, 1.6), kp(0, 2.4, 1.35), 30, shake=0.15 if land < t < land + 0.25 else 0, t=t)


def s7(t, T):  # grill still hot
    kitchen()
    heat = ease(t / 1.0)
    flames(T, True, lerp(0.6, 1.6, heat))
    smoke(T, kp(0.75, 2.75, 1.0), rate=1.2, rise=1.8, size=0.16, spread=0.25)
    jump = clamp((t - 1.15) / 0.4)
    z = 0.95 + 4.5 * jump ** 2
    GARY.pose(loc=kp(0, 2.45, z), face=0, legs=(90 - 60 * jump, 85 - 70 * jump), hip_z=0.12,
              arms=((lerp(20, 170, jump), 40), (lerp(20, 170, jump), 40)), mouth="open" if t > 0.5 else "line",
              eye=lerp(1.0, 1.3, heat), brows=lerp(5, 22, heat), skin=lerp3(GSK, RED, heat),
              squash=1 + 0.15 * jump, look=(0, 0.3))
    cam(kp(0.0, -0.9, 1.75), kp(0, 2.45, 1.55), 42, shake=0.05 * heat, t=t)


def s8(t, T):  # dive into freezer
    kitchen()
    flames(T, True, 0.8)
    no_smoke()
    p = clamp(t / 1.05)
    start, end = kp(0.6, 1.0, 0.0), (FZ[0], FZ[1], 0.4)
    x = lerp(start[0], end[0], p)
    y = lerp(start[1], end[1], p)
    z = lerp(0.0, 0.4, p) + math.sin(math.pi * p) * 1.4
    if p >= 1:
        z = lerp(0.4, -1.2, clamp((t - 1.05) / 0.25))
    GARY.pose(loc=(x, y, z), face=R(90), tilt=R(lerp(0, 100, ease(p * 1.3))), arms=((175, 6), (175, 6)),
              legs=(-10, 10), mouth="wide", eye=1.2, brows=10, skin=lerp3(RED, GSK, p))
    cam(kp(1.6, -2.4, 1.9), kp(2.2, 1.3, 1.0), 30, t=t)


def s9(t, T):  # Perfect. Cold, calm, holding a kebab
    kitchen()
    flames(T, False)
    no_smoke()
    cold = ease(t / 1.5)
    GARY.pose(loc=(FZ[0], FZ[1] - 0.05, 0.0), face=R(-10), legs=(0, 0), hip_z=0.22, lean=-10, nod=bob(t, 0.5, 4),
              arms=((25, 30), (lerp(20, 60, ease((t - 1.3) / 0.5)), lerp(8, -25, ease((t - 1.3) / 0.5)))), mouth="smile" if t < 1.2 else "wide",
              eye=lerp(1.0, 0.55, cold), brows=lerp(0, -12, cold), skin=lerp3(GSK, FROZEN, cold), kebab=t > 1.3,
              htilt=8 * cold)
    cam((FZ[0] - 0.1, FZ[1] - 1.7, 2.75), (FZ[0], FZ[1], 1.15), 34, t=t)


def s10(t, T):  # cop walks in and asks
    kitchen()
    flames(T, False)
    door_h.rotation_euler = (0, 0, R(-85 * ease(t / 0.45)))
    walk = clamp((t - 0.3) / 1.2)
    cx, cy = lerp(5.0, 3.9, ease(walk)), lerp(-1.0, 0.2, ease(walk))
    st = math.sin(t * 11) * (1 - ease((walk - 0.85) / 0.15))
    COP.pose(loc=kp(cx, cy, 0), face=R(160), arms=((25 * st if walk < 1 else 70, 8), (-25 * st, 8 if walk < 1 else 30)),
             legs=(25 * st, -25 * st), mouth=talk(t) if t > 1.1 else "line", brows=-16, eye=1.0, look=(-0.6, -0.4))
    GARY.pose(loc=(FZ[0], FZ[1] - 0.05, lerp(-0.15, 0.2, ease((t - 0.8) / 0.4))), face=R(60), legs=(0, 0), hip_z=0.22,
              arms=((10, 30), (60, -5)), mouth="o", eye=1.2, brows=14, skin=FROZEN, kebab=True, look=(0.6, 0))
    cam(kp(1.5, -2.9, 1.8), kp(3.3, 0.9, 1.2), 30, t=t)


def s11(t, T):  # hand him a kebab
    kitchen()
    door_h.rotation_euler = (0, 0, R(-85))
    give = ease((t - 0.3) / 0.6)
    GARY.pose(loc=kp(1.6, 0.6, 0), face=R(90), arms=((10, 10), (lerp(40, 85, give), -5)), mouth="smile", eye=0.75,
              brows=-6, skin=lerp3(FROZEN, GSK, ease(t / 1.2)), kebab=give < 0.95, nod=bob(t, 0.6, 3))
    COP.pose(loc=kp(2.75, 0.6, 0), face=R(-90), arms=((10, 8), (lerp(20, 80, give), -5)), mouth="line", brows=-16 + 16 * give,
             eye=lerp(1.0, 1.2, give), kebab=give >= 0.95, look=(0, -0.4))
    cam(kp(2.15, -2.9, 1.55), kp(2.15, 0.6, 1.4), 34, t=t)


def s12(t, T):  # He takes a bite. Now he's on your team
    kitchen()
    bite = clamp((t - 0.25) / 1.0)
    chew = math.floor(bite * 3) / 3
    team = t > 1.5
    pop = back((t - 1.5) / 0.3)
    COP.pose(loc=kp(2.75, 0.6, 0), face=R(-90 + 30 * ease((t - 1.4) / 0.3)),
             arms=((10, 8) if not team else (lerp(10, 150, ease((t - 1.6) / 0.3)), 15),
                   (lerp(80, 120, ease(bite * 3)) if not team else 20, -5)),
             mouth=("open" if (bite * 9) % 3 < 1.2 else "o") if bite < 1 else "wide", eye=0.5 if bite < 1 else 1.0,
             brows=8, kebab=not team, kebab_bite=chew, hat=team)
    GARY.pose(loc=kp(1.6, 0.6, 0), face=R(90 - 30 * ease((t - 1.4) / 0.3)),
              arms=((10, 10), (10, 10)) if not team else ((lerp(10, 150, ease((t - 1.65) / 0.3)), 15), (10, 10)),
              mouth="smile" if not team else "wide", eye=0.8, brows=-4, hat=team)
    for c in (COP, GARY):
        if team:
            for o in c.hat:
                o.scale = tuple(v * max(0.01, pop) for v in ((0.24, 0.24, 0.12) if o is c.hat[0] else (0.33, 0.33, 0.2)))
    cam(kp(2.15, -2.6, 1.6), kp(2.15, 0.6, 1.45), 32, t=t)


def s13(t, T):  # morning, owner unlocks the door
    morning()
    no_smoke()
    up = ease((t - 0.9) / 1.2)
    roll(up)
    turn = math.sin(t * 14) * 15 if t < 0.9 else 0
    OWNER.pose(loc=(-1.2, -0.75, 0.12), face=R(180), arms=((70 + turn * 0.3, -10), (lerp(80, 150, up), 15)), nod=-5,
               mouth="smile", brows=0, eye=0.9)
    cam((-0.2, -7.5, 1.5), (-0.6, -0.5, 1.6), 30, t=t)


def s14(t, T):  # fifty people waiting
    morning()
    roll(1)
    shock = back((t - 0.35) / 0.4)
    OWNER.pose(loc=(-1.2, -0.75 + 0.25 * shock, 0.12), face=R(lerp(180, 360 - 20, ease(t / 0.35))), lean=-12 * shock,
               arms=((lerp(10, 40, shock), lerp(8, 70, shock)), (lerp(10, 40, shock), lerp(8, 70, shock))),
               mouth="open", brows=20 * shock, eye=lerp(0.9, 1.35, shock))
    for i, q in enumerate(QUEUE):
        qx = 0.6 + i * 1.0 + (hsh(i, 1) - 0.5) * 0.3
        qy = -1.7 - (i % 2) * 0.35
        q.pose(loc=(qx, qy, 0.12), face=R(-90 + (hsh(i, 2) - 0.5) * 40), nod=bob(t + i, 0.4, 4),
               arms=((10, 8), (10 + 50 * (i % 3 == 0) * ease((t - 0.6) / 0.3), 8)),
               mouth="smile" if i % 2 else "o", brows=0, eye=1.0, look=(-0.8, 0))
    cam((7.5, -6.5, 2.0), (2.8, -1.4, 1.3), 30, t=t)


COUNTER_CUST = [QUEUE[0], QUEUE[3], QUEUE[5], QUEUE[1]]


def s15(t, T):  # you and the cop sell 312 kebabs
    kitchen(day=True)
    flames(T, True, 0.6)
    door_h.rotation_euler = (0, 0, 0)
    beat = t * 2.2
    k = math.floor(beat)
    f = beat - k
    hand = math.sin(f * math.pi)
    GARY.pose(loc=kp(-2.55, 0.9, 0), face=R(-90), arms=((10, 10), (lerp(20, 80, hand) if k % 2 == 0 else 20, -5)),
              mouth="wide", eye=0.9, brows=-4, hat=True, kebab=k % 2 == 0 and f < 0.6, nod=bob(t, 2.2, 4))
    COP.pose(loc=kp(-2.55, -0.5, 0), face=R(-90), arms=((10, 10), (lerp(20, 80, hand) if k % 2 == 1 else 20, -5)),
             mouth="wide", eye=0.9, brows=-4, hat=True, kebab=k % 2 == 1 and f < 0.6, nod=bob(t + 0.3, 2.2, 4))
    for i, q in enumerate(COUNTER_CUST[:2]):
        reach = hand if k % 2 == i else 0
        q.pose(loc=kp(-4.35, 2.1 if i == 0 else -1.7, 0), face=R(90 + (-25 if i == 0 else 25)),
               arms=((10, 8), (lerp(15, 75, reach), -5)), mouth="wide" if reach > 0.5 else "smile",
               eye=1.0, look=(0.6, 0.3), kebab=reach > 0.6, nod=bob(t + i, 1.5, 3))
    cam(kp(-6.6, 0.2, 1.95), kp(-2.7, 0.2, 1.35), 30, t=t)


def s16(t, T):  # owner hires you both
    kitchen(day=True)
    flames(T, False)
    shake = math.sin(t * 16) * 12 * ease((t - 0.3) / 0.2)
    OWNER.pose(loc=kp(0.9, 0.2, 0), face=R(-90), arms=((10, 8), (70 + shake, -10)), mouth="wide", eye=1.0, brows=6)
    GARY.pose(loc=kp(-0.1, 0.2, 0), face=R(90), arms=((10, 8), (70 - shake, -10)), mouth="wide", eye=0.9, brows=-3,
              hat=True)
    COP.pose(loc=kp(-0.8, 0.9, 0), face=R(30), arms=((150, 20), (10, 8)), mouth="wide", eye=0.9, brows=-3, hat=True)
    for i, c in enumerate(COPS2[:2]):
        c.pose(loc=kp(1.7 + i * 0.6, 1.6 - i * 0.2, 0), face=R(-20), arms=((10, 8), (150, 20)), mouth="wide", eye=0.85)
    cam(kp(0.1, -3.4, 1.6), kp(0.0, 0.5, 1.4), 32, t=t)


def s17(t, T):  # still don't know where you live
    morning()
    roll(1)
    lk = 0 if t < 0.5 else (-60 if t < 1.1 else (60 if t < 1.7 else 0))
    shrug = ease((t - 1.8) / 0.3)
    GARY.pose(loc=(1.0, -2.3, 0.12), face=0, turn=lk * 0.8, look=(lk / 60, 0),
              arms=((lerp(10, 40, shrug), lerp(8, 55, shrug)), (lerp(10, 40, shrug), lerp(8, 55, shrug))),
              mouth="o" if t < 1.8 else "frown", brows=lerp(0, 18, shrug), eye=lerp(1.0, 1.15, shrug), hat=True,
              htilt=12 * shrug, kebab=t < 1.8)
    q = back((t - 2.0) / 0.35)
    QM.hide_render = t < 2.0
    QM.location = (1.0, -2.3, 2.75 + 0.05 * bob(t, 1.5))
    QM.scale = (max(0.01, q),) * 3
    cam((1.2, -7.0 + t * 0.3, 1.6), (1.0, -2.3, 1.55), 32, t=t)


CAT_SIT = (-3.35, -0.3, 3.53)
GARY_BLOCK = (-3.35, -0.42, 1.2)


def c1(t, T):  # Halfway up, a cat blocks the pipe
    night()
    bump = clamp((t - 0.35) / 0.25)
    GARY.pose(loc=(GARY_BLOCK[0], GARY_BLOCK[1], 1.2 + 0.12 * math.sin(math.pi * bump)), face=R(lerp(180, 130, ease((t - 0.8) / 0.4))),
              nod=lerp(-30, -45, ease((t - 0.8) / 0.4)), arms=((150, 18), (150, 18)), legs=(35, 35), mouth="o" if t > 0.6 else "line",
              brows=lerp(-14, 12, ease((t - 0.6) / 0.3)), eye=1.15 if t > 0.6 else 0.9, squash=1 - 0.1 * math.sin(math.pi * bump))
    CAT.pose(loc=CAT_SIT, face=R(30), tail=bob(t, 0.8, 30), nod=20)
    cam((-6.2, -3.8, 2.7), (-3.35, -0.4, 3.0), 30, t=t)


def c2(t, T):  # You stare at the cat. The cat stares at you.
    night()
    GARY.pose(loc=GARY_BLOCK, face=R(50), nod=-35, arms=((150, 18), (25, 12)), legs=(35, 35), mouth="line",
              brows=-18, eye=lerp(1.0, 0.38, ease((t - 0.3) / 0.6)), look=(0, 0.6))
    CAT.pose(loc=CAT_SIT, face=R(50), squint=lerp(1.0, 0.3, ease((t - 1.8) / 0.6)), tail=bob(t, 0.6, 25), nod=25)
    if t < 1.55:
        cam((-1.9, -2.3, 2.9), (-3.35, -0.42, 2.95), 38, t=t)
    else:
        cam((-2.55, -1.35, 3.8), (-3.35, -0.3, 4.05), 55, t=t)


def c3(t, T):  # The cat moves. Respect.
    night()
    j = ease(t / 0.45)
    cx = lerp(CAT_SIT[0], -2.0, j)
    cz = lerp(CAT_SIT[2], 3.89, j) + math.sin(math.pi * j) * 0.4
    CAT.pose(loc=(cx, lerp(CAT_SIT[1], -0.15, j), cz), face=R(lerp(50, -20, j)), tail=bob(t, 0.6, 25), nod=10)
    p = ease((t - 0.5) / 1.6)
    z = lerp(1.2, 4.15, p)
    c = math.sin(t * 9) * (1 if p < 1 else 0)
    resp = ease((t - 1.3) / 0.3)
    GARY.pose(loc=(-3.35, -0.42, z), face=R(lerp(180, 140, resp)), lean=8, nod=lerp(-30, 15, resp),
              arms=((150 + c * 25, 18), (150 - c * 25, 18)), legs=(35 - c * 30, 35 + c * 30), mouth="line", brows=-6,
              eye=0.8, turn=0)
    cam((-6.4, -4.4, z + 0.8), (-3.0, -0.3, z + 1.0), 30, t=t)


def k_squad(t, T):  # He calls his whole squad
    kitchen()
    PHONES[1].hide_render = False
    COP.pose(loc=kp(2.4, 0.5, 0), face=R(-25), arms=((10, 8), (150, -45)), mouth=talk(t), brows=-14, eye=1.0, hat=True,
             htilt=-10, look=(0.4, 0))
    GARY.pose(loc=kp(1.4, 0.9, 0), face=R(40), arms=((10, 8), (10, 8)), mouth="wide", eye=0.75, brows=-6, hat=True,
              look=(0.8, 0))
    cam(kp(2.0, -1.9, 1.75), kp(2.25, 0.5, 1.6), 40, t=t)


SQUAD_POS = [(-1.4, 0.0), (-0.4, 1.0), (0.7, -0.5), (1.6, 0.9)]


def k_drop(t, T):  # Four more cops slide down the chimney
    kitchen()
    for i, c in enumerate(COPS2):
        t0 = 0.25 + i * 0.4
        k = t - t0
        x, y = SQUAD_POS[i]
        if k < 0:
            continue
        if k < 0.45:
            c.pose(loc=kp(x, y, lerp(5.5, 0, (k / 0.45) ** 2)), face=R(-10 + 20 * i), arms=((170, 20), (170, 20)),
                   mouth="o", eye=1.2, brows=10)
        else:
            q = k - 0.45
            sq = 1 - 0.3 * math.exp(-q * 9) * math.cos(q * 25)
            c.pose(loc=kp(x, y, 0), face=R(-10 + 20 * i), squash=sq, arms=((40, 40), (40, 40)), mouth="wide", eye=1.0,
                   brows=-4, look=(0, 0))
    COP.pose(loc=kp(3.2, 1.3, 0), face=R(-40), arms=((150, 20), (10, 8)), mouth="wide", eye=1.0, hat=True)
    GARY.pose(loc=kp(2.6, 2.0, 0), face=R(-30), arms=((10, 8), (10, 8)), mouth="o", eye=1.2, brows=14, hat=True)
    cam(kp(0.4, -5.6, 2.6), kp(0.6, 0.6, 1.2), 27, shake=0.12 if any(0.45 < t - (0.25 + i * 0.4) < 0.6 for i in range(4)) else 0, t=t)


def k_party(t, T, cam_on=True):
    kitchen()
    party(T, True)
    for i, c in enumerate(COPS2):
        x, y = SQUAD_POS[i]
        dance(c, t, ph=i * 0.5, loc=kp(x, y, 0), face=R(-10 + 15 * i))
    dance(GARY, t, ph=0.3, loc=kp(0.3, -0.5, 0), hat=True, face=0, eye=0.55)
    dance(COP, t, ph=1.1, loc=kp(2.2, 0.2, 0), hat=True, face=R(-20))
    if cam_on:
        cam(kp(0.3 + bob(t, 0.25, 0.6), -5.0, 2.1), kp(0.3, 0.2, 1.2), 26, shake=0.06, t=t)


def n_call(t, T):  # The neighbors call the police
    night()
    shop_party(T, True)
    PHONES[0].hide_render = False
    QUEUE[2].pose(loc=(5.6, -0.45, 3.05), face=R(-30), arms=((10, 8), (150, -45)), mouth=talk(t, 11), brows=-20, eye=1.1,
                  look=(-0.6, 0), lean=-5)
    cam((3.0, -7.8, 3.3), (4.0, -0.4, 3.7), 32, t=t)


def k_already(t, T):  # The police are already here
    k_party(t + 3.0, T, cam_on=False)
    PHONES[1].hide_render = False
    shrug = ease((t - 0.9) / 0.3)
    COP.pose(loc=kp(1.4, -1.6, 0), face=R(-10), arms=((lerp(10, 40, shrug), lerp(8, 55, shrug)), (150, -45) if t < 0.9 else
             (40, 55)), mouth=talk(t) if t < 0.9 else "wide", brows=lerp(-6, 16, shrug), eye=0.8, hat=True, htilt=10 * shrug)
    if t > 0.9:
        PHONES[1].hide_render = True
    cam(kp(1.75, -3.6, 1.75), kp(1.4, -1.6, 1.6), 42, t=t)


def k_sleep(t, T):  # Five cops are asleep on the floor
    kitchen(day=True)
    for i, c in enumerate(COPS2 + [COP]):
        x, y = (SQUAD_POS + [(2.2, 0.0)])[i]
        br = bob(t + i * 0.7, 0.35, 1)
        c.pose(loc=kp(x, y, 0.22), face=R(20 + 70 * i), tilt=R(90 if i % 2 else -90), eye=0.08, mouth="o",
               arms=((10, 50), (10, 50)), legs=(10, -10), hat=c is COP, squash=1 + 0.03 * br)
    GARY.pose(loc=kp(0, 1.75, 0), hip_z=0.2, legs=(90, 90), nod=25, eye=0.08, mouth="o", hat=True, arms=((10, 20), (10, 20)),
              lean=-10)
    cam(kp(0.6, -4.8 + t * 0.2, 4.6), kp(0.3, 0.5, 0.3), 26, t=t)


QM = text("?", "qmark", (0, 0, -50), 0.8, extrude=0.08)
QM.hide_render = True

SHOTS = [(0.0, s1), (4.2, s2), (6.7, s3), (10.2, s4), (13.25, c1), (15.85, c2), (19.0, c3), (21.6, s5), (23.6, s6),
         (25.35, s7), (27.3, s8), (29.0, s9), (32.5, s10), (35.55, s11), (37.2, s12), (40.2, k_squad), (42.2, k_drop),
         (44.65, k_party), (46.8, n_call), (48.65, k_already), (50.65, s13), (53.35, k_sleep), (55.8, s14), (58.5, s15),
         (61.8, s16), (63.85, s17)]


def roll(up):
    shutter.location = (-0.3, -0.03, 2.4 * up)
    shutter.scale = (1, 1, max(0.05, 1 - 0.9 * up))
    for o in closed:
        o.hide_render = up > 0.25


def frame_at(T):
    for c in CHARS:
        c.reset()
    no_smoke()
    flames(T, False)
    QM.hide_render = True
    CAT.pose(visible=False)
    for ph in PHONES:
        ph.hide_render = True
    party(T, False)
    shop_party(T, False)
    door_h.rotation_euler = (0, 0, 0)
    roll(0)
    idx = max(i for i, (s, _) in enumerate(SHOTS) if s <= T + 1e-6)
    s, fn = SHOTS[idx]
    fn(T - s, T)


if "--avatar" in sys.argv:
    for c in CHARS:
        c.reset()
    night()
    big = "--big" in sys.argv
    sc.render.resolution_x = sc.render.resolution_y = 1080 if big else 512
    sc.cycles.samples = 64 if big else 24
    bpy.ops.mesh.primitive_plane_add(location=(50.0, 3.0, 1.5), rotation=(R(90), 0, 0))
    bg = bpy.context.object
    bg.scale = (6, 6, 1)
    bg.data.materials.append(mat("avbg", (1.0, 0.72, 0.1), emit=0.5))
    bpy.ops.object.light_add(type="AREA", location=(50.0, -4.0, 2.6), rotation=(R(70), 0, 0))
    bpy.context.object.data.energy = 110
    bpy.context.object.data.size = 3
    GARY.pose(loc=(50.0, 0.0, 0.0), face=0, mouth="open", eye=1.05, brows=-4, arms=((10, 25), (10, 25)), htilt=6)
    cam((50.0, -3.2, 1.85), (50.0, 0.0, 1.62), 85)
    sc.render.filepath = "../../renders/profilbild-gary.png" if big else "assets/avatar.png"
    bpy.ops.render.render(write_still=True)
    sys.exit(0)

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
