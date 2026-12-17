# Mutant kits: moved

Since v0.4 the kits ship **rigged**: `../../Walk_Animations/2_Rigged_Kits/Kit_<Body>.fbx`, one for each of the
64 bodies. Those are the kits the game uses. After `Walk_Animations/4_Tools/RigSetup.lua` has run, they have
the same parts and part names as the old unrigged kits (`Body`, `BodySlot_<slot>`, `Trait_<Id>`, `Aura_<Id>`,
`Element_<Id>`, `Mutation_<Id>`, `Feral`), plus the joints.

The unrigged copies are no longer kept here: they would duplicate the same geometry, about 200 MB. If you need
one, build it from `blender/`:

```
blender -b -P build.py -- --modules mutants --only Kit_Wolf --out OUT_DIR
```

Each kit's size, triangle count and part list are still in `../../manifest.json` (category `MutantKits`).
