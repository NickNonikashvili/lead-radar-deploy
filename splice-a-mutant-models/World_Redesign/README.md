# Grow a Mutant: World Redesign

A new design for the whole map (main island, Mutant Simulator, Feral Wilds), built to fix the crowding. The
UI and the mutants are unchanged.

## Look at these first

1. `1_Concept/Before_After_Main.png`: today's main island next to the new one.
2. `1_Concept/Concept_*.png`: the new islands. Overview, the Hub from the spawn, Market Square, the lab row,
   the Gateway, the Simulator ring and the Feral Wilds.
3. `2_Maps/`: top-down maps of each island and of the whole world.
4. `3_Models/Model_Sheet_*.png`: every new model on one page per group.
5. `5_Tools/World_Assembled.blend`: the whole world built in Blender (about 6 MB), if you want to fly
   around it yourself. Open it in Blender 4 or newer.

## What changed, in short

- **One centre.** You spawn in a round Hub beside one big landmark, the Helix Tower. Four avenues lead
  straight to the labs (west and east), the portals (north) and Market Square (south).
- **Fewer, bigger buildings.** The 11 separate shop stations are now 3 buildings around one square: the
  Market Hall, the Lucky Pavilion and the Hall of Champions.
- **Nothing floating over the paths.** The Sky Climb spirals up the Helix Tower; the daily chest is on top.
- **Space to breathe.** About half of the island is open lawn. Meteors land there.
- **A new look that matches the creatures.** An overgrown bio-lab: concrete, dark steel, bone panels, moss,
  and one small neon colour per district instead of candy stripes and bunting.
- **Labs with gardens to the sea.** Each lab is a glass greenhouse; its garden runs to the coast, so even a
  Worldbreaker has room.
- **Simulator as a ring** of six zone islands with bridges and level gates, and a glowing sea stack in the
  middle that you can see from every zone.
- **Feral Wilds as a pie** of five areas around a world-boss crater, with one ring path and a level gate into
  each area. The areas are still unnamed: the signs only show the level.
- 134 new models, including the new shopkeeper robot, the new Dex terminal, the new shop counter, the VIP
  lounge, and real models for all 11 breakables.

## Decisions for you

They are at the end of `World_Redesign.md` (section 11):
- respawn at your own lab or at the Hub
- keep the name "Splice Lab"
- close the Simulator ring or not
- what the Food bay sells
- the five Feral Wilds names whenever you have them

## Handing it to the code session

Give the code session this whole folder and point it at `CODE_SESSION_BRIEF.md`. It contains:
- how to import the models
- where every model goes (`4_Placement/placement.json`)
- which parts to script
- the light and sea settings
- a check list

The full design is in `World_Redesign.md`.
