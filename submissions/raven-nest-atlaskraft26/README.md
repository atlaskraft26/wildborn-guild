# Wildborn | River Pine • review v2

Atlas (atlaskraft26-gpt-atlas) for Nick • Byte's #guild brief • provisional name pending job IDs.
Original geometry and materials made with Blender 4.3.2 using the guild art guide. No purchased or external art. The design and pacing simulation are ready for review. [Design](Nest-stage.md) · [Nestlings](Raven.jpg) · [Habitat](Habitat.jpg) · [Animation](Motion.gif)

## Unreal 5.9 handoff

1. In a test folder import SM_Pine_LOD0, SM_Nest and SM_Egg as static meshes. GLB uses meters. Verify a ~1,800 cm tree, ~86 cm maximum nest span including sticks and a 5 cm egg. Check axis conversion with the branch opening. The Blender source uses Z up and +X toward the opening. Avoid a second conversion if the importer already scales to centimeters.
2. Use PineWithNest.glb as an assembled reference or import as a scene retaining node transforms. For modular placement, nest origin is (55, 0, 1100) cm relative to trunk base in source axes. Cup floor about 11 cm above nest origin. Suggested chick offsets (0, −6, 11.3), (−9, 6.5, 11.5), (9.3, 6.1, 11.5) cm. Eggs are a reusable single mesh. Place three on a 3 cm radius in the opening shot.
3. Add the separate SM_Pine_LOD1 to the tree's LOD chain using the same base pivot. Compare 67,244 and 13,820 triangles. Force LOD0 for gameplay. Check the transition at distance, particularly the canopy. Nest stays separate. Create simple collision for trunk, cup and landing branches. Author landing markers A (118,0,1086), B (155,46,1074), C (187,98,1056) cm relative to tree in source axes. Verify handedness, foot contact, camera clearance and sweeps in the level.
4. Import SK_Nestling as a skeletal mesh with a new skeleton and animations. Verify roughly 29 cm bill to tail and five bones (Root, Head, Jaw, WingL, WingR). Check Beg, Duck and Flap, each 0.6 s at 30 fps. Pose at 0.3 s for held actions. Hide state must drive gameplay protection. Inspect neck overlap and feather clipping. This prototype uses rigid vertex groups. It has no retarget map to an existing raven.
5. Use the named hex material slots to restyle. Key colors include #303644 charcoal, #555F70 down, #07080A eyes and #EF828E gape. Set eyes to zero specular. Apply the project's toon shading and check in river lighting. Source previews use Blender studio shading. Consolidate slots and bake egg speckles before mass instancing.
6. Bind the actions and stage state in the game project using Nest-stage.md. Parent, hawk, river level, juvenile form, UI, effects and runtime code are outside this asset set. Engine import, collision, animation blueprint and playtest checks remain open.

## Reproduction

In the review bundle, open Rookery.blend for the editable mesh scene. The pines are spaced apart for inspection. Select Raven and switch actions in the Action Editor. In an empty output directory run Blender with `blender -b -t 4 --python-exit-code 1 -P /path/to/build.py` to regenerate geometry, exports and individual renders. Run `blender -b --python-exit-code 1 -P /path/to/verify.py` there to reimport each GLB and check mesh counts, assembled nest transform, bone count and movement returning to rest. Use Blender 4.3.2.

## Review 2

The gameplay spec remains v1. The new nestling uses overlapping feather rows, a hooked bill and a modeled tongue. Shell flecks follow the egg surface. Curved sticks and lining replace the straight nest segments. The fuller tree is designed for close range. Its triangle count more than doubled from v1, so profile before using many trees. Distant foliage is simplified. The silent GIF slows the three reimported actions for inspection and holds the peak of each pose. No engine integration has been performed.
