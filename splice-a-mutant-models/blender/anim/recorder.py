"""
Records, for every primitive a kit builder emits, the chain of sam helper calls that made it.

Each primitive (an object in Builder.parts) gets ob["rec"] = index into Recorder.stacks, where a stack is a
list of Call (outermost first): the body / trait function, then the helpers it called (leg, _seg_leg,
_dragon_wing ...). Builder methods in core.py are left out. Calls are told apart by a serial number, so all
primitives of one leg() call share the same Call.
"""
import os
import sys

from mathutils import Vector

ARG_NAMES = ("hip", "knee", "foot", "ankle", "ball", "pts", "root", "base", "wrist", "sx", "ang", "uvw",
             "r0", "c", "f", "p", "loc", "a", "side", "main", "cy", "knee_", "tip")


class Call:
    __slots__ = ("fn", "mod", "serial", "args")

    def __init__(self, fn, mod, serial, args):
        self.fn, self.mod, self.serial, self.args = fn, mod, serial, args

    def __repr__(self):
        return "%s#%d" % (self.fn, self.serial)


def _snap(v):
    if isinstance(v, Vector):
        return tuple(round(x, 4) for x in v)
    if isinstance(v, (int, float, bool, str)) or v is None:
        return v
    if isinstance(v, (list, tuple)) and len(v) <= 12:
        out = []
        for x in v:
            s = _snap(x)
            if s is _SKIP:
                return _SKIP
            out.append(s)
        return tuple(out)
    return _SKIP


_SKIP = object()


class Recorder:
    def __init__(self, core):
        self.core = core
        self.sam_dir = os.path.dirname(os.path.abspath(core.__file__))
        self.core_file = os.path.abspath(core.__file__)
        self.frames = {}      # id(frame) -> (frame, Call)   (frames kept alive so ids stay unique)
        self.serial = 0
        self.stacks = []      # per primitive: [Call, ...] outermost first
        self.lines = []       # per primitive: the line each of those frames was on
        self._orig = None

    def _stack(self):
        f = sys._getframe(2)
        chain, lines = [], []
        while f is not None:
            fn = os.path.abspath(f.f_code.co_filename)
            if fn.startswith(self.sam_dir) and fn != self.core_file:
                k = id(f)
                hit = self.frames.get(k)
                if hit is None or hit[0] is not f:
                    self.serial += 1
                    args = {}
                    for nm in ARG_NAMES:
                        if nm in f.f_locals:
                            s = _snap(f.f_locals[nm])
                            if s is not _SKIP:
                                args[nm] = s
                    hit = (f, Call(f.f_code.co_name, os.path.basename(fn)[:-3], self.serial, args))
                    self.frames[k] = hit
                chain.append(hit[1])
                lines.append(f.f_lineno)
            f = f.f_back
        chain.reverse()
        lines.reverse()
        return chain, lines

    def __enter__(self):
        rec = self
        B = self.core.Builder
        self._orig = B._emit

        def _emit(bself, *a, **kw):
            ob = rec._orig(bself, *a, **kw)
            chain, lines = rec._stack()
            rec.stacks.append(chain)
            rec.lines.append(lines)
            ob["rec"] = len(rec.stacks) - 1
            return ob

        B._emit = _emit
        return self

    def __exit__(self, *exc):
        self.core.Builder._emit = self._orig
        self.frames.clear()
        return False
