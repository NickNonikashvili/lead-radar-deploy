"""
Cut a mutant kit into rigid bone pieces (see rigs.py for the rig spec).

build_rig(core, mm, body, coll) builds Kit_<body> with every trait / aura / element, works out the bones and
which bone every primitive rides on, and returns a Rig. rig.apply() renames the primitive groups to
<group>@<Bone> (so the joined parts come out as Body@LegL1, Trait_Horns@Head, Body@Head__Neon_NeonCyan ...)
and rig.add_markers() adds the Rig_<Bone>@<Parent> joint markers. Then b.finalize() as usual.
"""
import inspect
import math
import re

from mathutils import Vector

from common import build_kit, centroid, bounds
from knees import shape_prims, split_knees
from recorder import Recorder
from rigs import RIGS

AUTO_LEG = {"leg", "_leg", "_dleg", "_seg_leg", "_insect_leg"}
AUTO_WING = {"_griffin_wing", "_dragon_wing", "_feather_wing", "_moth_wing", "_wing_membrane"}
AUTO_TENT = {"_kraken_tentacle"}
AUTO_CLAW = {"_crab_claw"}
AUTO_TAIL = {"_fox_tail"}

HEAD_GROUPS = {"Feral", "Trait_Horns", "Trait_ExtraEyes", "Trait_Halo", "Trait_Crown", "Trait_UnicornHorn",
               "Trait_DemonHorns", "Trait_Pumpkin", "Trait_Flame", "Trait_Void", "Trait_Cosmic",
               "BodySlot_horns", "BodySlot_hat", "BodySlot_halo", "BodySlot_forehead", "BodySlot_eyes"}
TAIL_GROUPS = {"Trait_Tail", "Trait_DevilTail", "Trait_FoxTails", "BodySlot_tail"}
WING_GROUPS = {"Trait_Wings", "Trait_DragonWings", "Trait_AngelWings", "BodySlot_wings"}
ROOT_GROUPS = {"Trait_Cloud", "Trait_Tentacles", "BodySlot_ground"}
MAIN_GROUPS = {"BodySlot_orbit"}
# v0.4: the 16 new traits say which part they follow (traits_v04.TRAIT_RIG: head, body or wings)
def _trait_rig_v04():
    """TRAIT_RIG read from sam/traits_v04.py as plain data (importing it here would bind it to an old core)."""
    import ast
    import os
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sam", "traits_v04.py")
    if not os.path.exists(p):
        return {}
    for node in ast.parse(open(p).read()).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "TRAIT_RIG" for t in node.targets):
            v = node.value
            if isinstance(v, ast.Call):        # dict(Antennae="head", ...)
                return {k.arg: ast.literal_eval(k.value) for k in v.keywords}
            return ast.literal_eval(v)
    return {}


_TR = _trait_rig_v04()
for _t, _g in _TR.items():
    {"head": HEAD_GROUPS, "wings": WING_GROUPS, "body": MAIN_GROUPS, "tail": TAIL_GROUPS,
     "root": ROOT_GROUPS}[_g].add("Trait_" + _t)
HEAD_GROUPS |= {"BodySlot_face", "BodySlot_jaw", "BodySlot_neck"}
MAIN_GROUPS |= {"BodySlot_shoulders"}
GROUND_Z = 0.15          # an unclaimed body piece lying flat on the ground stays on the Root


def _seg_dist(p, a, b):
    ab = b - a
    t = 0.0 if ab.length_squared < 1e-12 else max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
    return (p - (a + ab * t)).length


def path_dist(p, paths):
    best = 1e9
    for pl in paths:
        if len(pl) == 1:
            best = min(best, (p - pl[0]).length)
        for a, b in zip(pl[:-1], pl[1:]):
            best = min(best, _seg_dist(p, a, b))
    return best


class Bone:
    def __init__(self, name, parent, pivot=None, paths=None, sec=(), near=True, tags=(), bias=0.0, side=0):
        self.name, self.parent = name, parent
        self.pivot = Vector(pivot) if pivot is not None else None
        self.paths = [[Vector(p) for p in pl] for pl in paths] if paths else None
        self.sec = tuple(sec)
        self.near = near
        self.tags = set(tags)
        self.bias = bias
        self.side = side          # +1 = left (x >= 0), -1 = right, 0 = middle (used when there is no path)
        self.prims = []
        self.auto = None

    def dist(self, p):
        if self.paths:
            return path_dist(p, self.paths) - self.bias
        if self.side:
            return 0.0 if (p.x >= 0) == (self.side > 0) else 50.0
        if self.pivot is not None:
            return (p - self.pivot).length - self.bias
        return 1.0

    def __repr__(self):
        return "Bone(%s<-%s @%s, %d prims)" % (self.name, self.parent, tuple(round(x, 2) for x in self.pivot or ()),
                                              len(self.prims))


def _mirror_pt(p):
    return (-p[0], p[1], p[2])


def expand_spec(spec):
    """rigs.py bones -> [Bone], mirrors expanded."""
    out = []
    for d in spec["bones"]:
        paths = d["path"]
        near = d["near"] if d["near"] is not None else (bool(paths) and "leg" not in d["tags"])
        if d["mirror"]:
            for side, sfx in ((1, "L"), (-1, "R")):
                nm = d["name"]
                nm = re.sub(r"L(\d)$", sfx + r"\1", nm) if re.search(r"L\d$", nm) else nm + sfx
                f = (lambda p: tuple(p)) if side > 0 else _mirror_pt
                pv = f(d["pivot"]) if d["pivot"] is not None else None
                ps = [[f(p) for p in pl] for pl in paths] if paths else None
                out.append(Bone(nm, d["parent"], pv, ps, d["sec"], near, d["tags"], d["bias"], side=side))
        else:
            out.append(Bone(d["name"], d["parent"], d["pivot"], paths, d["sec"], near, d["tags"], d["bias"]))
    return out


def sections_of(fn):
    """[(start, end, text)] for the 4-space comment sections of a body function (absolute line numbers)."""
    src, start = inspect.getsourcelines(fn)
    heads = []
    for i, line in enumerate(src):
        if re.match(r"^ {4}# ", line):
            heads.append((start + i, line.strip()))
    out = []
    for k, (ln, txt) in enumerate(heads):
        end = heads[k + 1][0] - 1 if k + 1 < len(heads) else start + len(src) - 1
        out.append((ln, end, txt))
    return out


class Rig:
    def __init__(self, body, b, ctx, rec, bones, prim_bone, family, spec):
        self.body, self.b, self.ctx, self.rec = body, b, ctx, rec
        self.bones = bones            # name -> Bone (ordered parents first)
        self.prim_bone = prim_bone    # primitive object name -> bone name
        self.family = family
        self.spec = spec

    def apply(self):
        for ob in self.b.parts:
            ob["sam_group"] = "%s@%s" % (ob["sam_group"], self.prim_bone[ob.name])

    def add_markers(self, size=0.06):
        """Tiny cubes: Rig_Root at the origin, Rig_<Bone>@<Parent> at each joint, Rig_Front@Root 1 stud ahead,
        Rig_Left@Root 1 stud to the left."""
        b = self.b
        made = []
        b.set_group("Rig_Root")
        made.append(b.box((0, 0, 0), (size, size, size), "Black"))
        for bn in self.bones.values():
            b.set_group("Rig_%s@%s" % (bn.name, bn.parent))
            made.append(b.box(tuple(bn.pivot), (size, size, size), "Black"))
        b.set_group("Rig_Front@Root")                  # 1 stud ahead of the creature
        made.append(b.box((0, -1.0, 0), (size, size, size), "Black"))
        b.set_group("Rig_Left@Root")                   # 1 stud to the creature's left (mirror check)
        made.append(b.box((1.0, 0, 0), (size, size, size), "Black"))
        for ob in made:
            ob["rig_marker"] = 1
        return made

    def summary(self):
        lines = []
        for bn in self.bones.values():
            lines.append("%-8s <- %-7s pivot=(%5.2f %5.2f %5.2f) prims=%3d %s" % (
                bn.name, bn.parent, *bn.pivot, len(bn.prims), ",".join(sorted(bn.tags))))
        return "\n".join(lines)


def build_rig(core, mm, body, coll, traits=True):
    spec = RIGS[body]
    with Recorder(core) as rec:
        b, ctx = build_kit(core, mm, body, coll, traits=traits)
    from sam.models_mutants import BODIES
    body_fn = BODIES[body]
    body_name = body_fn.__name__
    secs = sections_of(body_fn)

    bones = expand_spec(spec)
    main = spec.get("main", "Body")
    byname = {bn.name: bn for bn in bones}

    def sec_index(anchor):
        hits = [k for k, (_, _, txt) in enumerate(secs) if txt.startswith(anchor)]
        if len(hits) != 1:
            raise ValueError("%s: section anchor %r matches %d sections" % (body, anchor, len(hits)))
        return hits[0]

    claims = {}           # section index -> [Bone]
    for bn in bones:
        for a in bn.sec:
            claims.setdefault(sec_index(a), []).append(bn)
    root_claims = {sec_index(a) for a in spec.get("root_sec", ())}

    def sec_of_line(ln):
        for k, (s0, s1, _) in enumerate(secs):
            if s0 <= ln <= s1:
                return k
        return None

    # ---- units: primitives of one helper call made directly by the body function share one unit
    units = {}            # key -> dict(prims, owner, call, line)
    for ob in b.parts:
        chain, lines = rec.stacks[ob["rec"]], rec.lines[ob["rec"]]
        owner = chain[0] if chain else None
        call = chain[1] if len(chain) > 1 else None
        key = ("call", call.serial) if call is not None else ("prim", ob.name)
        u = units.setdefault(key, dict(prims=[], owner=owner, call=call, line=lines[0] if lines else None,
                                       group=ob["sam_group"]))
        u["prims"].append(ob)

    def unit_stats(u):
        n, s = 0, Vector((0, 0, 0))
        mn = Vector((1e9, 1e9, 1e9))
        mx = -mn
        for ob in u["prims"]:
            for v in ob.data.vertices:
                c = v.co
                s += c
                n += 1
                mn = Vector((min(mn.x, c.x), min(mn.y, c.y), min(mn.z, c.z)))
                mx = Vector((max(mx.x, c.x), max(mx.y, c.y), max(mx.z, c.z)))
        u["c"] = s / max(n, 1)
        u["mn"], u["mx"] = mn, mx

    for u in units.values():
        unit_stats(u)

    has_tag = lambda t: any(t in bn.tags for bn in bones)
    has_name = lambda pre: any(bn.name.startswith(pre) for bn in bones)

    # ---- automatic limb bones
    auto_units = {}       # unit key -> bone name
    legs = []
    wings = {1: [], -1: []}
    tents, claws, foxes = [], {1: [], -1: []}, []
    for key, u in units.items():
        call, owner = u["call"], u["owner"]
        if call is None or owner is None or owner.fn != body_name:
            continue
        fn = call.fn
        if fn in AUTO_LEG and not has_tag("leg") and u["mn"].z < 0.3:
            a = call.args
            hip = a.get("hip") or (a.get("pts")[0] if a.get("pts") else None)
            legs.append((key, Vector(hip) if hip else None))
        elif fn in AUTO_WING and not has_tag("wing"):
            wings[1 if u["c"].x >= 0 else -1].append(key)
        elif fn in AUTO_TENT:
            tents.append(key)
        elif fn in AUTO_CLAW and not has_name("Claw"):
            claws[1 if u["c"].x >= 0 else -1].append(key)
        elif fn in AUTO_TAIL and not has_tag("tail"):
            foxes.append(key)

    new = []
    for side, sfx in ((1, "L"), (-1, "R")):
        mine = [(k, h) for k, h in legs if (units[k]["c"].x >= 0) == (side > 0)]
        mine.sort(key=lambda kh: (kh[1].y if kh[1] is not None else units[kh[0]]["c"].y))
        for i, (k, h) in enumerate(mine, 1):
            a = units[k]["call"].args
            pts = a.get("pts") or [p for p in (a.get("hip"), a.get("knee"), a.get("ankle"), a.get("foot")) if p]
            bn = Bone("Leg%s%d" % (sfx, i), main, h, [pts] if pts else None, near=False, tags=("leg",), side=side)
            bn.auto = "leg"
            new.append(bn)
            auto_units[k] = bn.name
        if wings[side]:
            roots = [Vector(units[k]["call"].args["root"]) for k in wings[side] if "root" in units[k]["call"].args]
            pv = sum(roots, Vector()) / len(roots) if roots else None
            bn = Bone("Wing" + sfx, main, pv, None, near=False, tags=("wing",), side=side)
            bn.auto = "wing"
            new.append(bn)
            for k in wings[side]:
                auto_units[k] = bn.name
        if claws[side]:
            bn = Bone("Claw" + sfx, main, None, None, near=False, tags=("arm",), side=side)
            bn.auto = "claw"
            new.append(bn)
            for k in claws[side]:
                auto_units[k] = bn.name
    tents.sort(key=lambda k: math.atan2(units[k]["c"].x, -units[k]["c"].y))
    for i, k in enumerate(tents, 1):
        c = units[k]["c"]
        bn = Bone("Tent%d" % i, main, None, None, near=False, tags=("tentacle",))
        bn.auto = "tentacle"
        new.append(bn)
        auto_units[k] = bn.name
    foxes.sort(key=lambda k: units[k]["c"].x)
    for k, nm in zip(foxes, ("TailR", "TailM", "TailL") if len(foxes) == 3 else
                     ["Tail%d" % i for i in range(1, len(foxes) + 1)]):
        bn = Bone(nm, main, None, [[units[k]["c"]]], near=False, tags=("tail",))
        bn.auto = "tail"
        new.append(bn)
        auto_units[k] = bn.name
    bones += new

    # ---- holder bones so the head / tail / wing traits always have somewhere to ride
    if not any("head" in bn.tags for bn in bones):
        bones.append(Bone("Head", main, ctx.head_c, [[ctx.head_c]], near=False, tags=("head",)))
    if not any("tail" in bn.tags for bn in bones):
        t0 = Vector(ctx.tail[0])
        bones.append(Bone("Tail", main, t0, [[t0]], near=False, tags=("tail",)))
    if not any("wing" in bn.tags for bn in bones):
        w0 = Vector(ctx.wings[0])
        bones.append(Bone("WingL", main, w0, None, near=False, tags=("wing",), side=1))
        bones.append(Bone("WingR", main, w0, None, near=False, tags=("wing",), side=-1))
    byname = {bn.name: bn for bn in bones}
    root = Bone("Root", None, (0, 0, 0), None, near=False)

    # sections that hold automatic limbs: their loose pieces may go to those limbs too
    sec_auto = {}
    for k, nm in auto_units.items():
        s = sec_of_line(units[k]["line"])
        if s is not None:
            sec_auto.setdefault(s, set()).add(nm)

    near_bones = [bn for bn in bones if bn.near]
    tagged = lambda t: [bn for bn in bones if t in bn.tags]
    wing_bones = tagged("wing")

    def nearest(cands, p):
        return min(cands, key=lambda bn: bn.dist(p))

    def choose(key, u):
        g = u["group"]
        base = g.split("__")[0]
        c = u["c"]
        if key in auto_units:
            return byname[auto_units[key]]
        # pieces from a body-function section claimed in rigs.py go to the claiming bones
        s = sec_of_line(u["line"]) if u["owner"] is not None and u["owner"].fn == body_name else None
        if s is not None and s in root_claims:
            return root
        if s is not None and s in claims:
            return nearest(claims[s], c)
        if base.startswith("Aura_") or base in ROOT_GROUPS:
            return root
        if base.startswith("Element_"):
            return byname[spec.get("element_bone", "")] if spec.get("element_bone") else nearest(tagged("head"), c)
        if base == "Trait_Slime":
            return root if u["mx"].z < 0.25 else nearest(near_bones, c)
        if base in HEAD_GROUPS:
            return nearest(tagged("head"), c)
        if base in TAIL_GROUPS:
            return nearest(tagged("tail"), c)
        if base in WING_GROUPS:
            if abs(c.x) < 0.12 and main in byname:
                return byname[main]
            return nearest(wing_bones, c)
        if base in MAIN_GROUPS:
            return byname[main]
        if base.startswith("Trait_"):
            return nearest(near_bones, c)
        # other Body / BodySlot pieces made by the body function
        if u["mx"].z < GROUND_Z:
            return root
        cands = near_bones + [byname[n] for n in sec_auto.get(s, ())]
        return nearest(cands, c)

    prim_bone = {}
    mut_prims = []
    for key, u in units.items():
        if u["group"].split("__")[0].startswith("Mutation_"):
            mut_prims += u["prims"]          # placed below, one primitive at a time
            continue
        bn = choose(key, u)
        for ob in u["prims"]:
            prim_bone[ob.name] = bn.name
            bn.prims.append(ob)

    # ---- mutation looks: each primitive rides on the bone of the nearest body surface, so an icicle on a
    # foot moves with the foot and a crust on the back with the body (one helper call can span the whole body)
    if mut_prims:
        from mathutils.kdtree import KDTree
        allb = {bn.name: bn for bn in bones}
        allb["Root"] = root
        src = [(ob, allb[prim_bone[ob.name]]) for ob in b.parts
               if ob.name in prim_bone and (ob["sam_group"].split("__")[0] == "Body"
                                            or ob["sam_group"].startswith("BodySlot_"))]
        n = sum(len(ob.data.vertices) for ob, _ in src)
        kd, owner_of = KDTree(max(n, 1)), []
        for ob, bn in src:
            for v in ob.data.vertices:
                kd.insert(v.co, len(owner_of))
                owner_of.append(bn)
        kd.balance()
        for ob in mut_prims:
            vs = ob.data.vertices
            c = sum((v.co for v in vs), Vector((0, 0, 0))) / max(len(vs), 1)
            bn = allb[main]
            if owner_of:
                _, idx, dist = kd.find(c)
                bn = owner_of[idx]
                if dist > 0.3 and "head" not in bn.tags:   # floating bits (motes, orbit stars, voxel streams)
                    bn = allb[main]                        # ride on the body, not on a swinging leg
            prim_bone[ob.name] = bn.name
            bn.prims.append(ob)

    # ---- pivots that sit where a piece meets its parent
    def parent_paths(bn):
        par = byname.get(bn.parent)
        if par is None:
            return [[Vector((0, 0, 0))]]
        if par.paths:
            return par.paths
        return [[par.pivot]] if par.pivot is not None else [[Vector((0, 0, 1))]]

    order = []
    seen = {"Root"}
    pending = list(bones)
    while pending:
        progressed = False
        for bn in list(pending):
            if bn.parent in seen:
                order.append(bn)
                seen.add(bn.name)
                pending.remove(bn)
                progressed = True
        if not progressed:
            raise ValueError("%s: bad bone parents %s" % (body, [(x.name, x.parent) for x in pending]))
    for bn in order:
        if bn.pivot is None:
            pp = parent_paths(bn)
            best, bp = 1e9, None
            for ob in shape_prims(bn.prims):
                for v in ob.data.vertices:
                    d = path_dist(v.co, pp)
                    if d < best:
                        best, bp = d, v.co.copy()
            bn.pivot = bp if bp is not None else Vector(ctx.head_c)
        if bn.paths is None:
            bn.paths = [[bn.pivot]]
    bones_od = {bn.name: bn for bn in order}
    knee_log = []
    bones_od = split_knees(b, rec, bones_od, prim_bone, spec["family"], Bone, knee_log)
    rig = Rig(body, b, ctx, rec, bones_od, prim_bone, spec["family"], spec)
    rig.knee_log = knee_log
    return rig
