"""
Knees for the stepping legs.

A rigid one-piece leg cannot keep its foot planted while the body walks over it unless the hip slides around
inside the body (tenths of a stud on most of the roster). So every stepping limb is cut at its knee into
two bones, <Leg> (hip to knee) and Shin<sfx> / Hand<sfx> (knee to foot), and walks.py drives the pair with
two-bone IK: the hip stays on the body and the foot stays on the ground.

The knee is, in order: the 'knee' argument of the helper that drew the leg (_leg, leg, _dleg ...), the joint
of the leg's path (rigs.py or the helper's points) farthest from the hip-foot line, or the point of the leg's
mesh farthest from that line. Pieces wholly on one side of the knee go to that bone. A long piece running
through the knee (a single tube for the whole leg) is cut in two at the knee, each half reaching a little past
the cut so that no gap opens when the knee bends; the cut ends are capped.
"""
import bmesh
from mathutils import Vector

STEP_FAMILIES = {"quad", "sprawl", "insect6", "insect4", "arach8", "biped", "bird", "march", "flapwalk", "ape"}
OPTIONAL = ("Trait_", "Aura_", "Element_", "Feral", "Mutation_")


def shape_prims(prims):
    """The pieces every mutant of the body has (Body and BodySlot): joints, knees, feet and the Ouroboros roll
    are measured on these, so a kit exported with every trait walks the same as a bare one."""
    core = [ob for ob in prims if not ob.get("sam_group", "Body").split("__")[0].startswith(OPTIONAL)]
    return core or list(prims)


def lowest(prims, band=0.06):
    zs = [v.co.copy() for ob in prims for v in ob.data.vertices]
    if not zs:
        return None
    mz = min(v.z for v in zs)
    pts = [v for v in zs if v.z < mz + band]
    return sum(pts, Vector()) / len(pts)


def _perp(v, u):
    return v - u * v.dot(u)


def find_knee(bn, rec, H, F):
    """(knee point, source) in Blender coordinates."""
    for ob in shape_prims(bn.prims):
        for c in reversed(rec.stacks[ob["rec"]]):
            kn = c.args.get("knee") if c.args else None
            if kn is not None:
                return Vector(kn), "arg"
    u = (F - H).normalized()
    L = (F - H).length
    pts = [Vector(p) for p in (bn.paths[0] if bn.paths else [])]
    if len(pts) >= 3:
        best = None
        for p in pts[1:-1]:
            s = (p - H).dot(u) / L
            if not 0.15 < s < 0.9:
                continue
            d = _perp(p - H, u).length
            if best is None or d > best[0]:
                best = (d, p)
        if best is not None:
            return best[1], "path"
    vs = [v.co for ob in shape_prims(bn.prims) for v in ob.data.vertices]
    mid = [v for v in vs if 0.3 < (v - H).dot(u) / L < 0.7]
    if mid:
        mid.sort(key=lambda v: -_perp(v - H, u).length)
        top = mid[:max(3, len(mid) // 12)]
        c = sum(top, Vector()) / len(top)
        s = (c - H).dot(u)
        return H + u * s + _perp(c - H, u) * 0.6, "mesh"       # pulled in from the skin toward the bone
    return (H + F) / 2, "mid"


def default_pole(family, bn, idx_front):
    """Bend direction for a leg that is straight at rest (Blender coordinates: -Y is the creature's front)."""
    fwd = Vector((0, -1, 0))
    if family == "bird":
        return -fwd                                  # bird legs fold back
    if family == "ape" and "arm" in bn.tags:
        return -fwd                                  # elbows back
    if family in ("quad", "sprawl") and not idx_front:
        return -fwd                                  # hind hocks back
    return fwd                                       # knees forward


def _cap_cut(ob, co, no, keep_negative):
    """Cut ob's mesh with the plane (co, no), drop one side and cap the hole."""
    me = ob.data
    bm = bmesh.new()
    bm.from_mesh(me)
    uvl = bm.loops.layers.uv.active
    uv = None
    if uvl is not None:
        for f in bm.faces:
            uv = f.loops[0][uvl].uv.copy()
            break
    geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(bm, geom=geom, plane_co=co, plane_no=no, dist=1e-5,
                           clear_outer=keep_negative, clear_inner=not keep_negative)
    old = set(bm.faces)
    edges = [e for e in bm.edges if e.is_boundary]
    if edges:
        bmesh.ops.holes_fill(bm, edges=edges, sides=0)
    for f in bm.faces:
        if f not in old:
            f.smooth = False
            if uvl is not None and uv is not None:
                for lp in f.loops:
                    lp[uvl].uv = uv
    bm.to_mesh(me)
    bm.free()
    me.update()
    return len(me.vertices) > 0


def split_knees(b, rec, bones, prim_bone, family, Bone, log=None):
    """bones: ordered {name: Bone}. Returns a new ordered dict with the shin / hand bones added."""
    if family not in STEP_FAMILIES:
        return bones
    out = {}
    legs = [bn for bn in bones.values() if bn.prims and
            ("leg" in bn.tags or (family == "ape" and "arm" in bn.tags))]
    fronts = {}
    for bn in legs:
        m = bn.name[-1]
        fronts[bn.name] = (not m.isdigit()) or m == "1"
    for name, bn in bones.items():
        out[name] = bn
        if bn not in legs:
            continue
        H = Vector(bn.pivot)
        F = lowest(shape_prims(bn.prims))
        if F is None or (F - H).length < 0.3:
            continue
        K, src = find_knee(bn, rec, H, F)
        u = (F - H).normalized()
        off = _perp(K - H, u)
        if off.length < 0.06 * (F - H).length:                 # straight at rest: bend it the usual way
            pole = _perp(default_pole(family, bn, fronts[bn.name] and family != "biped"), u).normalized()
            src += "+pole"
        else:
            pole = off.normalized()
        L1, L2 = (K - H).length, (F - K).length
        if L1 < 0.15 or L2 < 0.12:
            continue
        n = ((F - K).normalized() - (H - K).normalized())
        n = n.normalized() if n.length > 1e-6 else u
        lo_name = ("Hand" if "arm" in bn.tags else "Shin") + bn.name[len(bn.name.rstrip("LR0123456789")):]
        lower = Bone(lo_name, bn.name, K, [[K, F]], near=False, tags=("shin",), side=bn.side)
        lower.auto = "shin"
        upper_prims, cuts = [], 0
        for ob in list(bn.prims):
            vs = [v.co for v in ob.data.vertices]
            ss = [(v - K).dot(n) for v in vs]
            lo, hi = min(ss), max(ss)
            near = [_perp(v - K, n).length for v, s in zip(vs, ss) if abs(s) < 0.04]
            thick = max(near) if near else 0.0
            if lo < -0.12 and hi > 0.12 and min(-lo, hi) > 1.5 * max(thick, 0.05):
                ov = min(max(0.6 * thick, 0.03), 0.15)
                ob2 = ob.copy()
                ob2.data = ob.data.copy()
                for c in ob.users_collection:
                    c.objects.link(ob2)
                okU = _cap_cut(ob, K + n * ov, n, keep_negative=True)
                okL = _cap_cut(ob2, K - n * ov, n, keep_negative=False)
                b.parts.append(ob2)
                upper_prims.append(ob)
                lower.prims.append(ob2)
                prim_bone[ob2.name] = lo_name
                cuts += 1
                assert okU and okL, "empty cut piece in %s" % bn.name
            else:
                c = sum(vs, Vector()) / len(vs)
                if (c - K).dot(n) > 0:
                    lower.prims.append(ob)
                    prim_bone[ob.name] = lo_name
                else:
                    upper_prims.append(ob)
        if not lower.prims or not upper_prims:
            continue
        bn.prims = upper_prims
        bn.paths = [[H, K]]
        bn.ik = dict(knee=K, foot=F, pole=pole, lower=lo_name, src=src)
        out[lo_name] = lower
        # bones hanging off the leg below the knee ride on the shin
        for other in bones.values():
            if other.parent == bn.name and other.pivot is not None and (Vector(other.pivot) - K).dot(n) > 0:
                other.parent = lo_name
        if log is not None:
            log.append("%s: knee (%s) L1=%.2f L2=%.2f upper=%d lower=%d cut=%d" % (
                bn.name, src, L1, L2, len(upper_prims), len(lower.prims), cuts))
    # parents first
    order, seen, pending = {}, {"Root"}, list(out.values())
    while pending:
        moved = False
        for bn in list(pending):
            if bn.parent in seen:
                order[bn.name] = bn
                seen.add(bn.name)
                pending.remove(bn)
                moved = True
        if not moved:
            raise ValueError("bad parents after the knee split: %s" % [(x.name, x.parent) for x in pending])
    return order
