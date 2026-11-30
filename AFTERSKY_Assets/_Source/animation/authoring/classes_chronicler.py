"""Chronicler class skills (GDD 7, Chronicler, hidden class). Weapons: tome, quill, ink lantern.
Props: tome (left hand). FORMAT.md has no quill prop, so the right hand pantomimes the quill (pinched fingers) and
the quill is a VFX attachment; the ink lantern uses the lantern prop (Rewrite)."""
from classes_common import *

C = ClassDef(
    "Chronicler", "tome for nearly every skill (the quill is pantomimed by the right hand), lantern (ink lantern) "
    "for Rewrite",
    style_text="A writer at a lectern that isn't there. The chronicler stands upright and narrow with the tome open "
    "on the left forearm and the quill hand poised above the page. Everything is a hand gesture: precise small "
    "strokes for edits (Redact, Rewrite), big calligraphic sweeps of the whole arm for summons (Write: Dragon), "
    "and decisive punctuation (a clap of the closing book, a full stop stabbed into the page). The head reads "
    "the page, then looks up at what it wrote.",
    rhythm="Write, write, write - LOOK UP. Quick even scribbles build into a single release beat; the release is "
    "always a flick, a tear or a slam.",
    silhouettes="Open tome with the quill hand hovering; the horizontal strike-through line (Redact, Strike the "
    "Line); the tome slammed shut at arm's length (Chapter Break); the tome thrown open overhead (Living Library, "
    "Final Draft).",
    palette="Ink and starlight: black ink strokes with silver-blue starlight edges and drifting paper ash. No blood.")

BOOK = reach((-0.45, 0.05, -0.95), hint="L+D", t="F+.3R", u="U+.5B")
QUILL = reach((0.0, 0.45, -1.05), hint="R+D", t="F+.4U")
STAND = P(root=(-0.15, 0, 0, 0), chest=(-4, 6, 0), look=(0, -18), R=QUILL, L=BOOK, feet="narrow")
UP = dict(chest=(-4, 6, 0), look=(0, -18), R=QUILL, L=BOOK)


def scribble(a, t0, n, dt, up=True, base=None):
    """n quill strokes on the page (alternating points), returns the end time."""
    base = base or P(UP)
    pts = [(-0.25, 0.35, -1.05), (0.15, 0.4, -1.0), (-0.1, 0.3, -1.15), (0.2, 0.32, -1.05)]
    for i in range(n):
        a.key(t0 + i * dt, P(base, R=reach(pts[i % 4], hint="R+D", t="F+.4U")), "io")
    return t0 + (n - 1) * dt


def idle():
    idle_loop(C, "Chronicler_Stance_Idle", "tome", P(UP), dict(chest=(-2, 4, 0), look=(4, -14),
              R=reach((0.05, 0.5, -1.0), hint="R+D", t="F+.5U")), length=3.0,
              desc="Class style idle (upper body): tome open on the left forearm, the quill hand poised above the "
              "page, head bowed to read. Every breath the head lifts slightly as if hearing the next line.",
              vfx="a drop of ink beads on the quill tip and falls as ash", sfx="page rustle")


def write_knight():
    a = C.add(Anim("Chronicler", "Chronicler_Write_Knight", 1.2, "tome", "medium", mask="upper", style="Fable",
                   desc="Write: Knight (Prose skill): three quick quill strokes on the page, then the right hand "
                   "flicks the written line off the page toward the ground ahead, where the ink knight stands up "
                   "(Release).", vfx="the words lift off the page as ink and pour into a knight-shaped silhouette "
                   "with silver-blue edges", sfx="scratching quill, a page flick, ink splash", cam="none",
                   skill="Write: Knight"))
    a.key(0.0, P(UP), "out")
    t = scribble(a, 0.08, 3, 0.07)
    a.key(0.32, P(UP, look=(0, 0), chest=(-2, -10, 0), R=arm("F+.4D+.2R", "U", 10, "F")), "out").release(0.32)
    a.vfx_(0.32, "InkKnight")
    a.key(1.2, P(UP), "io")


def redact():
    a = C.add(Anim("Chronicler", "Chronicler_Redact", 0.65, "tome", "light", mask="upper", style="Fable",
                   desc="Redact (Redaction skill): one fast horizontal strike-through in the air toward the enemy; a "
                   "black bar slams across them and silences their constellation for 2 s (+0.2 s per rank).",
                   vfx="a solid black ink bar with a thin white edge crosses the target", sfx="sharp felt-tip "
                   "squeak", cam="none", skill="Redact"))
    a.key(0.0, P(UP), "out")
    a.key(0.1, P(UP, look=(0, 0), chest=(-2, 18, 0), R=reach((-0.6, 0.9, -0.9), hint="R+D", t="F+.3U")), "in")
    a.key(0.17, P(UP, look=(0, 0), chest=(-2, -18, 0), R=arm("F+.8R+.1U", "U", 5, "F+.3R")), "out").release(0.16)
    a.vfx_(0.16, "BlackBar")
    a.key(0.65, P(UP), "io")


def chapter_break():
    a = C.add(Anim("Chronicler", "Chronicler_Chapter_Break", 1.0, "tome", "medium", mask="upper", style="Fable",
                   desc="Chapter Break (Epilogue skill): the tome is swung out to arm's length and slammed shut with "
                   "the right hand (a clap); a 3 s zone where all damage is paused, then released at half strength.",
                   vfx="a giant faint page-edge seals around the zone; numbers of paused damage hang as ink",
                   sfx="a heavy book clap echoing", cam="none", skill="Chapter Break"))
    a.key(0.0, P(UP), "out")
    out_ = P(UP, look=(0, 0), chest=(2, 10, 0), L=arm("F+.2L+.1U", "U", 10, "F", "U"), R=arm("R+.4F+.3U", "U", 30))
    a.key(0.2, out_, "in")
    clap = P(out_, chest=(-4, 0, 0), L=arm("F+.15L+.1U", "U", 10, "F", "R"), R=arm("F+.2L+.15U", "U", 15))
    a.key(0.28, clap, "out").release(0.28).vfx_(0.28, "ChapterSeal").sfx_(0.28, "Clap")
    a.hold(0.6, "io")
    a.key(1.0, P(UP), "io")


def write_dragon():
    a = C.add(Anim("Chronicler", "Chronicler_Write_Dragon", 1.7, "tome", "heavy", style="Fable", feet="narrow",
                   desc="Write: Dragon (Prose skill): the quill leaves the page and draws one huge S-curve in the air "
                   "with the whole arm (the dragon's body), then the tome is thrust up and the paper dragon unfolds "
                   "from it on Release, breathing ink.", vfx="a glowing ink line hangs where the S was drawn, then "
                   "folds into a paper dragon with silver-blue starlit edges", sfx="long brush sweep, paper folding, "
                   "a paper roar", cam="tilt up with the dragon", skill="Write: Dragon"))
    a.key(0.0, STAND, "out")
    s1 = P(STAND, root=(-0.25, 2, 20, 0), chest=(4, 15, 0), look=(10, 15), R=arm("U+.5R+.3F", "B", 15, "U"))
    s2 = P(STAND, root=(-0.35, 0, 0, 0), chest=(0, 0, 0), look=(0, 0), R=arm("F+.3R", "U", 15, "F"))
    s3 = P(STAND, root=(-0.3, 2, -20, 0), chest=(2, -15, 0), look=(-10, 10), R=arm("F+.5L+.4U", "U", 20, "F+.5L"))
    a.key(0.16, s1, "io").key(0.3, s2, "io").key(0.42, s3, "in")
    thrust = P(STAND, root=(-0.1, 6, 0, 0), chest=(10, 0, 0), look=(0, 30), L=arm("U+.2F+.1L", "B", 10, "B", "F"),
               R=arm("D+.3R+.2F", "F", 20))
    a.key(0.54, thrust, "out").release(0.5).vfx_(0.16, "AirInk").vfx_(0.5, "PaperDragon")
    a.hold(1.1, "io")
    a.key(1.7, STAND, "io")


def rewrite():
    a = C.add(Anim("Chronicler", "Chronicler_Rewrite", 1.1, "lantern", "medium", mask="upper", style="Fable",
                   desc="Rewrite (Redaction skill): the ink lantern is raised toward the ally and the free hand makes "
                   "small backward strokes (writing in reverse); the last 2 s of damage the ally took is undone on "
                   "Release.", vfx="the lantern's ink-light runs the ally's last two seconds backward as fading "
                   "ink ghosts", sfx="a tape-rewind whirr made of page flips", cam="none", skill="Rewrite"))
    base = P(chest=(-2, 6, 0), look=(0, -8), R=arm("D+.2F+.1R", "U", 50), L=arm("D+.2F+.1L", "U", 70))
    a.key(0.0, base, "out")
    raise_ = P(chest=(4, 12, 0), look=(15, 5), L=arm("F+.4U+.4L", "U", 20), R=reach((0.2, 0.6, -1.0), hint="R+D"))
    a.key(0.15, raise_, "io")
    a.key(0.2, P(raise_, R=reach((0.45, 0.5, -1.0), hint="R+D")), "io")
    a.key(0.25, P(raise_, R=reach((0.15, 0.65, -1.0), hint="R+D")), "out").release(0.25).vfx_(0.25, "InkRewind")
    a.hold(0.7, "io")
    a.key(1.1, base, "io")


def foreshadow():
    a = C.add(Anim("Chronicler", "Chronicler_Foreshadow", 1.1, "tome", "medium", mask="upper", style="Fable",
                   desc="Foreshadow (Epilogue skill): the quill points at a spot on the ground and writes a short "
                   "word in the air (Release: the spot is marked); 3 s later a pillar of ink erupts there (gameplay "
                   "timer, VFX only).", vfx="a small ink glyph sinks into the floor and pulses; later an ink pillar",
                   sfx="three crisp strokes, a low ticking until the eruption", cam="none", skill="Foreshadow"))
    a.key(0.0, P(UP), "out")
    pt = lambda x, y: P(UP, look=(0, -10), chest=(-6, -6, 0), R=arm(f"F+.6D+{x}R+{y}U", "U", 10, "F+.6D"))
    a.key(0.12, pt(0.0, 0.0), "io").key(0.2, pt(0.15, 0.1), "io").key(0.3, pt(-0.1, 0.0), "out").release(0.3)
    a.vfx_(0.3, "InkGlyph")
    a.hold(0.6, "io")
    a.key(1.1, P(UP), "io")


def strike_the_line():
    a = C.add(Anim("Chronicler", "Chronicler_Strike_The_Line", 0.7, "tome", "reaction", mask="upper",
                   priority="Action2", style="Fable",
                   desc="Strike the Line (Redaction capstone) proc overlay: when an enemy ultimate lands within 10 "
                   "studs, the chronicler snaps a violent strike-through across it in the air and the ultimate is "
                   "cancelled (once per 60 s).", vfx="a huge black strike-through line across the ultimate's VFX, "
                   "which tears like paper", sfx="a ripping page", cam="2-frame hit-stop", skill="Strike the Line"))
    a.key(0.0, P(UP), "out")
    a.key(0.05, P(UP, look=(0, 5), chest=(0, 22, 0), R=reach((-0.6, 1.2, -0.8), hint="R+D", t="F+.3U")), "out")
    a.release(0.06).vfx_(0.06, "StrikeThrough")
    a.key(0.14, P(UP, look=(0, 0), chest=(-4, -22, 0), R=arm("F+.9R+.1D", "U", 5, "F+.3R")), "out")
    a.key(0.7, P(UP), "io")


def the_end():
    a = C.add(Anim("Chronicler", "Chronicler_The_End", 0.8, "tome", "reaction", mask="upper", priority="Action2",
                   style="Fable",
                   desc="The End (Epilogue capstone) proc overlay: as an ally would die, the chronicler stabs a "
                   "single full stop into the page; the ally is written out and teleported to safety at 10% health "
                   "(once every 3 minutes).", vfx="a full stop of ink blooms on the page; the ally dissolves into "
                   "words and reappears", sfx="a single firm tap, a closing chord", cam="none", skill="The End"))
    a.key(0.0, P(UP), "out")
    a.key(0.06, P(UP, R=reach((0.0, 0.75, -1.0), hint="R+D", t="D+.3F")), "in")
    a.key(0.1, P(UP, chest=(-8, 6, 0), R=reach((-0.1, 0.25, -1.0), hint="R+D", t="D+.3F")), "out").release(0.1)
    a.vfx_(0.1, "FullStop")
    a.key(0.8, P(UP), "io")


def living_library():
    a = C.add(Anim("Chronicler", "Chronicler_Living_Library", 1.6, "tome", "heavy", style="Fable", feet="narrow",
                   desc="Living Library (Loremaster evolution skill): the tome is thrown open overhead in both hands "
                   "(the tell) and three pages tear out one after another, each becoming a fable echo for 10 s "
                   "(three Releases).", vfx="three glowing pages spiral out and unfold into silver-blue storybook "
                   "figures", sfx="three page rips, a music-box flourish", cam="none", skill="Living Library"))
    a.key(0.0, STAND, "out")
    up = P(STAND, root=(-0.05, 4, 0, 0), chest=(8, 0, 0), look=(0, 30), L=arm("U+.15F+.15L", "B", 15, "B", "F"),
           R=arm("U+.15F+.15R", "B", 15))
    a.key(0.4, up, "in")
    for i, (t, x) in enumerate(((0.45, "R"), (0.57, "F"), (0.69, "L"))):
        a.key(t, P(up, R=arm(f"U+.4{x}+.2F", "B", 25)), "out").release(t)
        if i < 2:
            a.key(t + 0.06, up, "in")
    a.vfx_(0.45, "FableEchoes")
    a.hold(1.1, "io")
    a.key(1.6, STAND, "io")


def plagiarize():
    a = C.add(Anim("Chronicler", "Chronicler_Plagiarize", 1.2, "tome", "medium", mask="upper", style="Fable",
                   desc="Plagiarize (Ghostwriter evolution skill): the quill points at the enemy (Release: their "
                   "class skill is copied for 10 s) and then traces the stolen line back into the open tome.",
                   vfx="a line of the enemy's skill glyph unspools as ink along the quill's path into the page",
                   sfx="a scratch, a slurp of ink, page snap", cam="none", skill="Plagiarize"))
    a.key(0.0, P(UP), "out")
    point = P(UP, look=(0, 0), chest=(-2, -12, 0), R=arm("F+.05U+.1L", "U", 5, "F"))
    a.key(0.28, point, "out").release(0.3).vfx_(0.3, "CopyLine")
    a.key(0.6, P(UP, R=reach((-0.2, 0.4, -1.1), hint="R+D", t="F+.4U")), "io").vfx_(0.6, "InkIntoPage")
    a.key(1.2, P(UP), "io")


def final_draft():
    a = C.add(Anim("Chronicler", "Chronicler_Final_Draft", 2.4, "tome", "ultimate", style="God Tier", feet="narrow",
                   desc="Final Draft (Starborn Art): the tome rises overhead in the left hand while every page "
                   "storms out around the chronicler (the long tell), the quill hand signs one enormous signature "
                   "stroke across the sky, then the book is slammed shut at the chest: every ally's cooldowns reset "
                   "and every enemy buff is erased on Release.", vfx="a vortex of pages; a giant signature in "
                   "starlit ink across the sky; on the slam every enemy buff icon is crossed out in ink and burns "
                   "to ash", sfx="roaring paper storm, one long nib scratch, a thunderous book slam",
                   cam="slow orbit during the storm, 3-frame hit-stop on the slam", skill="Final Draft"))
    a.key(0.0, STAND, "out")
    up = P(STAND, root=(0.0, 6, 0, 0), chest=(10, 0, 0), look=(0, 30), L=arm("U+.15F+.2L", "B", 15, "B", "F"),
           R=arm("R+.5U+.2F", "U", 30))
    a.key(0.4, up, "io")
    a.key(0.55, P(up, R=arm("U+.6R+.3F", "B", 20)), "io")
    a.key(0.8, P(up, chest=(8, 20, 0), R=arm("U+.4L+.4F", "U", 15)), "in")
    slam = P(STAND, root=(-0.45, -6, 0, 0), chest=(-8, 0, 0), look=(0, 0), L=arm("F+.3U+.1L", "U", 60, "F", "R"),
             R=arm("F+.3U+.1R", "U", 60))
    a.key(1.02, slam, "out").release(1.0).hit(1.0, 1.08).vfx_(0.2, "PageStorm").vfx_(0.55, "SkySignature")
    a.vfx_(1.0, "BuffsCrossedOut")
    a.hold(1.6, "io")
    a.key(2.4, STAND, "io")


def build():
    for f in (idle, write_knight, redact, chapter_break, write_dragon, rewrite, foreshadow, strike_the_line, the_end,
              living_library, plagiarize, final_draft):
        f()
    C.skip("Plot Armor (Prose capstone)", "passive summon protection")
    C.skip("Finisher", "the Chronicler has no execution in the GDD")
    return C


if __name__ == "__main__":
    write_class(build())
