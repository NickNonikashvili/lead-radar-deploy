# AFTERSKY world layout (shared by all location design pictures)

Map coordinates are in studs. **x = east, y = north**, and the origin is the Lantern of Kindle. Every location
picture must agree with this layout. For example, what you see on the horizon depends on which way the camera faces.

```
                         N
        FROSTBOUND REACH           THE WOUND            GLASSLANDS
     (snow mountains, peak     (glowing crater, the    (glass desert,
      observatory, sky-ship)    Skyfall Isles float     mirrored dunes)
       (-4500, 6500)            above it; the Endless    (4500, 6000)
                                Descent goes down
                                below it) (0, 7500)
  ASH
  SEA      OLD BABEL                                     THE ROOTWILD
 (grey,  (sunken megacity in a        KINDLE  *         (forest over a city,
  west)   drowned bay, tilted         (0, 0) on a        World Tree at
         towers) (-3500, 1200)        ridge, +120        (4200, 1200))
                                                         (3800, 800)
  DROWNED COAST
  (flooded suburbs, lighthouse,    GRAVEYARD OF TRUCKS
   broadcast tower on hills)       (spawn valley south of Kindle)
   (-6500, -500)                   (0, -1800)
                         S
THE UNDERWAY: metro lines under everything, with stations under Kindle, Old Babel, the Coast, the Rootwild,
the Glasslands, the Frostbound pass, and the Wound's rim.
STARFALL RIFTS: tears in the air that can open anywhere.
```

## Rules for horizons and the sky
- **Night is the default.** The sky is black with NO stars, except a single Living-Sky star where the story calls for one.
- **The broken moon** is three fragments drifting apart. It always hangs in the **east-south-east**, at an
  elevation of about 25–35°. In Blender, use `Environment/Sky/Sky_Broken_Moon_Fragment_A/B/C`, placed far away and large.
- **North horizon:** from every region, a faint white-gold glow comes off **the Wound** to the north, with the
  dark silhouettes of the **Skyfall Isles** floating above it.
- **Kindle's Lantern** is the only steady warm light in the south. You can see it from the Graveyard, looking north
  up at the ridge, and from Old Babel and the Rootwild as a tiny amber point.
- **Old Babel's tilted towers** are visible from the Drowned Coast, to the north-east, and from Kindle, to the west-north-west.
- **The Ash Sea** is the whole western edge: grey water and drifting ash.
- **Colour:** the world is desaturated (greys, rust, bone, faded paint). Colour comes only from light:
  - lanterns and fire: amber
  - Fable things: silver-blue
  - the Wound and stars: white-gold
  - rifts and anything ???: black void with a white edge

## Region facts from the GDD
| Region | Levels / PvP | Key features |
|---|---|---|
| Graveyard of Trucks | 1–15, off | Thousands of rusted trucks, buses and trains stacked like fallen dominoes; the Lantern on the ridge above |
| Kindle | haven, off | Built around the Lantern; Star Shop, Ozzie's Forge, Hall of Classes, Lamplighters' hall, Colosseum of Ash, noodle stall, bounty board |
| Old Babel | 15–80, on | Sunken megacity, tilted skyscrapers, flooded lower floors, rooftops linked by fallen cranes and cables |
| The Rootwild | 40–150, on | Forest over a city, trees taller than towers, a highway in the branches 200 studs up, the World Tree |
| The Drowned Coast | 60–200, on | Flooded suburbs, half-sunk houses, a lighthouse that turns but casts no light, a broadcast tower on the hills, the grey Ash Sea |
| The Underway | 100–300, on | The old metro: dark, fast, full of Forgotten |
| The Glasslands | 150–400, on | Desert turned to glass by falling stars: mirrored dunes, mirages, glass rain, sandstorms |
| The Frostbound Reach | 250–600, on | Frozen mountains, a crashed sky-ship, a narrow pass full of frozen helmets, an abandoned observatory on the highest peak |
| The Wound | 500–1,200, deadzone | The crater where the first star fell; still glows; monsters spawn thick |
| The Skyfall Isles | 900–2,000, deadzone | Debris islands floating above the Wound, reached by updraft columns and grapple |
| The Endless Descent | 1,500+, deadzone | An infinite tower going down beneath the Wound |
| Starfall Rifts | any, on | Tears in the air that open anywhere |
