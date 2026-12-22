"""Update 3: weapon list (names from DESIGN_DECISIONS.md) and their effect colours. Art data only, no stats."""

RARITIES = ["Common", "Uncommon", "Rare", "Epic", "Legendary"]
RARITY_COLOURS = {"Common": "#9EA3B8", "Uncommon": "#5CC23A", "Rare": "#4FA8FF", "Epic": "#A27BFF",
                  "Legendary": "#FFB020"}

STANDS = [
    dict(id="Sword1", kind="Sword", label="Sword Stand 1", place="Island 1 · Crystal Field", accent="#96E1FF"),
    dict(id="Sword2", kind="Sword", label="Sword Stand 2", place="Island 4 · Frozen Mine", accent="#AAE1FF"),
    dict(id="Sword3", kind="Sword", label="Sword Stand 3", place="Island 7 · Thunder Peak", accent="#FFDE46"),
    dict(id="Sword4", kind="Sword", label="Sword Stand 4", place="Island 10 · Coral Kingdom", accent="#FF8A76"),
    dict(id="Sword5", kind="Sword", label="Sword Stand 5", place="Island 12 · Black Hole", accent="#FFB040"),
    dict(id="Pistol1", kind="Pistol", label="Pistol Stand 1", place="Feral Wild I · Feral Wilds", accent="#86FF3D"),
    dict(id="Pistol2", kind="Pistol", label="Pistol Stand 2", place="Feral Wild II · Frozen Wild", accent="#9ADFFF"),
    dict(id="Pistol3", kind="Pistol", label="Pistol Stand 3", place="Feral Wild III · Abyss Wild", accent="#B04DFF"),
]

# (id, name, stand, rarity, colours...)
_S = [
    ("RustyBlade", "Rusty Blade", "Sword1", ("#D08A55", "#7A4A2E"), "#FFC58A"),
    ("BoneKnife", "Bone Knife", "Sword1", ("#F3EBD6", "#B8AC8E"), "#FFF4DC"),
    ("SlimeSaber", "Slime Saber", "Sword1", ("#9DF26B", "#39FF88"), "#C2F9DF"),
    ("ToxicKatana", "Toxic Katana", "Sword1", ("#86FF3D", "#3FA81E"), "#D6FF9E"),
    ("MutantCleaver", "Mutant Cleaver", "Sword1", ("#B04DFF", "#39FF88"), "#E0B3FF"),
    ("IronSword", "Iron Sword", "Sword2", ("#D3DCE6", "#7F8E9E"), "#FFFFFF"),
    ("SporeBlade", "Spore Blade", "Sword2", ("#C79BFF", "#A8FF7A"), "#E8DAFF"),
    ("CrystalEdge", "Crystal Edge", "Sword2", ("#7FF0FF", "#39C3E6"), "#DDF6FF"),
    ("VenomFang", "Venom Fang", "Sword2", ("#FF00D4", "#B04DFF"), "#FF9BEA"),
    ("GeneSplitter", "Gene Splitter", "Sword2", ("#2EF2FF", "#FF7AD9"), "#BDF9FF"),
    ("MagmaBrand", "Magma Brand", "Sword3", ("#FF7A1A", "#FF2846"), "#FFD23F"),
    ("ObsidianEdge", "Obsidian Edge", "Sword3", ("#6C5592", "#17151C"), "#C7A6F7"),
    ("FrostRapier", "Frost Rapier", "Sword3", ("#DDF6FF", "#9ADFFF"), "#FFFFFF"),
    ("PlasmaSaber", "Plasma Saber", "Sword3", ("#FF4FA0", "#FF00D4"), "#FFC6E6"),
    ("DNAHelixBlade", "DNA Helix Blade", "Sword3", ("#FFC93D", "#FF7AD9"), "#FFF3A6"),
    ("StormBlade", "Storm Blade", "Sword4", ("#FFE83D", "#3D7BFF"), "#FFFFFF"),
    ("VoidCutter", "Void Cutter", "Sword4", ("#4B2380", "#B04DFF"), "#C79BFF"),
    ("NeonKatana", "Neon Katana", "Sword4", ("#FF3DB8", "#2EF2FF"), "#FFD1EE"),
    ("Dragonbone", "Dragonbone", "Sword4", ("#FF9C3E", "#DF4A1B"), "#FFE58A"),
    ("CelestialSword", "Celestial Sword", "Sword4", ("#FFF3A6", "#8FE3FF"), "#FFFFFF"),
    ("CosmicEdge", "Cosmic Edge", "Sword5", ("#3E58B8", "#F4F7FF"), "#AEE3FF"),
    ("NebulaSaber", "Nebula Saber", "Sword5", ("#6A2DB8", "#FF8DB6"), "#E8DAFF"),
    ("StarSplitter", "Star Splitter", "Sword5", ("#FFE83D", "#FFC93D"), "#FFF3A6"),
    ("BlackHoleBlade", "Black Hole Blade", "Sword5", ("#FF7A1A", "#B04DFF"), "#FFC93D"),
    ("OmegaMutantBlade", "Omega Mutant Blade", "Sword5", ("#00F0FF", "#FF00D4"), "#FFFFFF"),
]
_P = [
    ("SlimePistol", "Slime Pistol", "Pistol1", "#9DF26B", ("#C2F9DF", "#9DF26B"), "#9DF26B"),
    ("SporeShooter", "Spore Shooter", "Pistol1", "#C79BFF", ("#A8FF7A", "#C79BFF"), "#A8FF7A"),
    ("AcidBlaster", "Acid Blaster", "Pistol1", "#86FF3D", ("#D6FF9E", "#86FF3D"), "#86FF3D"),
    ("ToxinRevolver", "Toxin Revolver", "Pistol1", "#39FF88", ("#B5F23D", "#39FF88"), "#3DFFB5"),
    ("GeneGun", "Gene Gun", "Pistol1", "#2EF2FF", ("#2EF2FF", "#FF7AD9"), "#FF7AD9"),
    ("FrostPistol", "Frost Pistol", "Pistol2", "#AEE3FF", ("#F7FCFF", "#9ADFFF"), "#DDF6FF"),
    ("IcicleLauncher", "Icicle Launcher", "Pistol2", "#DDF6FF", ("#FFFFFF", "#7FF0FF"), "#DDF6FF"),
    ("BlizzardBlaster", "Blizzard Blaster", "Pistol2", "#F7FCFF", ("#F7FCFF", "#AEE3FF"), "#FFFFFF"),
    ("CryoRevolver", "Cryo Revolver", "Pistol2", "#2EF2FF", ("#DDF6FF", "#2EF2FF"), "#7FF0FF"),
    ("AbsoluteZero", "Absolute Zero", "Pistol2", "#F4F7FF", ("#FFFFFF", "#2EF2FF"), "#2EF2FF"),
    ("BubbleGun", "Bubble Gun", "Pistol3", "#AEE3FF", ("#D6F7FF", "#FF9DB5"), "#D6F7FF"),
    ("CoralShooter", "Coral Shooter", "Pistol3", "#FF8B6A", ("#FFD3B4", "#FF8B6A"), "#FF8B6A"),
    ("TideBlaster", "Tide Blaster", "Pistol3", "#6CCBFF", ("#D6F7FF", "#3D7BFF"), "#6CCBFF"),
    ("AbyssRevolver", "Abyss Revolver", "Pistol3", "#B04DFF", ("#2EF2FF", "#B04DFF"), "#9D5CBA"),
    ("LeviathanCannon", "Leviathan Cannon", "Pistol3", "#2EF2FF", ("#2EF2FF", "#3E58B8"), "#2EF2FF"),
]

WEAPONS = []
for i, (k, name, stand, trail, hit) in enumerate(_S):
    WEAPONS.append(dict(id="Sword_" + k, name=name, kind="Sword", stand=stand, rarity=RARITIES[i % 5],
                        trail=list(trail), hit=hit))
for i, (k, name, stand, muzzle, tracer, hit) in enumerate(_P):
    WEAPONS.append(dict(id="Pistol_" + k, name=name, kind="Pistol", stand=stand, rarity=RARITIES[i % 5],
                        muzzle=muzzle, tracer=list(tracer), hit=hit))
