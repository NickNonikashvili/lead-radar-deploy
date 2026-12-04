"""Turn a base + variant into clips (tap, charge loop, release; or M1 hits / awakening)."""
from powers_v3_lib import make_clip, make_charge, REST
from powers_v3_bases import BASES, m1_beats


def release_beats(base):
    tap = base["tap"]
    i = base.get("release_at")
    if i is None:
        i = next(k for k, b in enumerate(tap) if b.role == "snap")
    return tap[i:]


def power_clips(group, prefix, base_id, var, notes, with_hold=True):
    """Tap clip, plus the hold pair (Charge loop + Release) when the move has a hold version."""
    b = BASES[base_id]
    out = [make_clip(group, prefix, b, var, b["tap"], notes + " | TAP", flags=b["flags"])]
    if with_hold and b.get("charge"):
        out.append(make_charge(group, prefix + "_Charge", b, var,
                               notes + " | HOLD: loop while the key is held (charging pose, trembling)."))
        out.append(make_clip(group, prefix + "_Release", b, var, release_beats(b),
                             notes + " | HOLD: play on key release, straight from the Charge pose.",
                             start=b["poses"][b["charge"]], flags=b["flags"]))
    return out


def m1_clips(group, prefix, base_id, var, hits, notes):
    b = BASES[base_id]
    out = []
    for i in range(1, hits + 1):
        last = i == hits
        k = i if (i < 4 or last) else 3
        if last and hits < 4:
            k = 4                       # short strings still end on the big finisher
        if hits == 5 and last:
            k = 5
        if hits == 5 and i == 4:
            k = 4
        out.append(make_clip(group, "%s_M1_%d" % (prefix, i), b, var, m1_beats(k, last),
                             notes + " | M1 hit %d of %d%s" % (i, hits, " (finisher)" if last else ""),
                             flags={"damaging": True}))
    return out


def awaken_clip(group, prefix, var, notes):
    b = BASES["AWAKEN"]
    return [make_clip(group, prefix + "_Awaken", b, var, b["tap"], notes)]
