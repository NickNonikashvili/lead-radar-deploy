import bpy, sys
A="/workspace/lead-radar-deploy/AFTERSKY_Assets/"
for p in ["Environment/Kindle/The_Lantern/The_Lantern.fbx","NPCs/Lamplighter_Female/Lamplighter_Female.fbx"]:
    before=set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=A+p)
    new=[o for o in bpy.data.objects if o not in before]
    for o in new:
        print("OBJ", o.name, o.type, tuple(round(d,2) for d in o.dimensions), [m.name for m in getattr(o.data,'materials',[]) or []])
        for m in (getattr(o.data,'materials',[]) or []):
            if m and m.use_nodes:
                print("   nodes", [n.type for n in m.node_tree.nodes], [ (n.image.name if n.type=='TEX_IMAGE' and n.image else '') for n in m.node_tree.nodes])
