import bpy, glob, os
A="/workspace/lead-radar-deploy/AFTERSKY_Assets/"
names = sys_names = [
 "Environment/Kindle/Star_Shop","Environment/Kindle/Ozzie_Forge","Environment/Kindle/Noodle_Stall","Environment/Kindle/Barrel_Burn",
 "Environment/Kindle/Lamp_Post_Pipe","Environment/Kindle/Lamp_Post_Traffic","Environment/Kindle/Shanty_Wall_Window","Environment/Kindle/Shanty_Wall_Door",
 "Environment/Kindle/Lamplighters_Hall","Environment/Kindle/Hall_of_Classes","Environment/Kindle/Market_Stall_Tarp","Environment/Kindle/Market_Stall_Hood",
 "Environment/Kindle/Bounty_Board","Environment/Kindle/Crate_Stack","Environment/Kindle/Barrel_Cluster","Environment/Kindle/Shanty_Roof","Environment/Kindle/Shanty_Deck",
 "Environment/Kindle/Fence_Scrap","Environment/Kindle/Ledger_Lectern",
 "Environment/Sky/Sky_Broken_Moon_Fragment_A","Environment/Sky/Sky_Broken_Moon_Fragment_B","Environment/Sky/Sky_Broken_Moon_Fragment_C",
 "NPCs/Wren","NPCs/The_Collector",
 "Environment/Graveyard_of_Trucks/Domino_Cabovers","Environment/Graveyard_of_Trucks/Domino_Container_Stack","Environment/Graveyard_of_Trucks/Bus_On_Side",
 "Environment/Graveyard_of_Trucks/Tyre_Heap","Environment/Graveyard_of_Trucks/Truck_Cab_On_Side","Environment/Graveyard_of_Trucks/Domino_Trailers","Environment/Graveyard_of_Trucks/Train_Boxcar_Derailed",
 "Environment/Graveyard_of_Trucks/Crushed_Car_Block","Environment/Graveyard_of_Trucks/Truck_Cab_Cabover_Tilted","Environment/Graveyard_of_Trucks/Wheel_Axle_Pile",
 "Environment/Starfall_Rifts/Starfall_Rift_Tear","Environment/Starfall_Rifts/Starfall_Rift_Debris_Cluster",
 "Monsters/Graveyard_of_Trucks/Hollowed_Scavenger","Monsters/Factions/Hollowed_Husk_A","Monsters/Graveyard_of_Trucks/Glass_Crow",
]
for n in names:
    base=os.path.basename(n)
    f=A+n+"/"+base+".fbx"
    if not os.path.exists(f):
        print("MISSING", f); continue
    before=set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=f)
    new=[o for o in bpy.data.objects if o not in before]
    main=[o for o in new if o.type=='MESH' and o.name==base] or [o for o in new if o.type=='MESH']
    o=main[0]
    import mathutils
    pts=[o.matrix_world @ mathutils.Vector(c) for c in o.bound_box]
    mn=[min(p[i] for p in pts) for i in range(3)]; mx=[max(p[i] for p in pts) for i in range(3)]
    print("DIM", base, [round(x,1) for x in mn], [round(x,1) for x in mx], "glows:", [ (g.name, g.data.materials[0].name if g.data.materials else '') for g in new if 'Glow' in g.name])
    for ob in new: bpy.data.objects.remove(ob, do_unlink=True)
