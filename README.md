Unity City Kit (Blender Add-on)

Procedural city generation toolkit for Blender 4.x with Unity-friendly export. Generates roads, buildings (with LODs), obstacles (with colliders), validates scene, and exports FBX + glTF with correct axes and lightmap UVs.

Install
1. In Blender: Edit > Preferences > Add-ons > Install...
2. Select unity_city_kit.zip (or the unity_city_kit folder).
3. Enable "Unity City Kit".

Quickstart
- Open 3D Viewport > N-Panel > City Kit.
- Use panels: Roads, Buildings, Obstacles, Export.
- Click "Generate Demo Scene" to create a full sample.
- Click "Validate" to ensure zero errors.
- Click "Export FBX + glTF" to export per-collection files into //exports/<timestamp>/.

Unity Notes
- Units: meters, scale 1.0. FBX axes: Forward -Z, Up Y.
- Lightmap UVs: stored on UV2 for all generated meshes.
- LODs: named BLD_###_LOD0/1/2. Unity can assemble LODGroups by name.
- Colliders: suffixed with _COL and exported as separate meshes.

Script API
from unity_city_kit.ops_roads import generate_roads
from unity_city_kit.ops_buildings import generate_buildings
from unity_city_kit.ops_obstacles import generate_obstacles
from unity_city_kit.ops_export import export_city

roads = generate_roads({"area":500, "block":40, "var":0.2, "width":6, "sidewalk_w":1.5, "seed":42, "mode":"GRID"})
buildings = generate_buildings({"count":60, "floors_min":3, "floors_max":10, "seed":43})
obstacles = generate_obstacles({"count":220, "lowpoly":True, "seed":44})
report = export_city({"base_dir": bpy.path.abspath("//")})

New: Artistic Styles and Parameters
- Style selector: Dubai Futuristic, Cyberpunk, European Medieval, Neo-Brutalist.
- Chaos & density: Height Chaos, Silhouette Random, Neon Density, Cable Density, Prop Density.
- Buildings: grid-aligned plots from road Area/Block, per-floor facade depth, optional setbacks/top stacks.
- Windows emission: random emissive windows based on style.
- Roof equipment: HVAC, tanks, ducts, neon signs (style-driven), placed safely from edges.
- Intersections: zebra crosswalks, street lamps, simple traffic light poles.
- Metadata: objects store custom props (style, floors, type) for Unity.
- LOD: LOD0 detailed facade, LOD1 decimated, LOD2 simple (auto-generated).

Presets
- Provided in styles and default parameters. Example directions:
  - "Dubai Night Futuristic Dense"
  - "Cyberpunk Vertical Chaos"
  - "European Medieval Town"
  - "Neo-Brutalist Corporate Block"

Film/GAME Quality Tracks
- Quality Mode: LOW (preview), GAME (FBX/glTF), FILM (USD/Alembic).
- FILM adds: higher-detail facades, roof kits, lighting rigs, fog volume, optional USD/Alembic export.

New Panels and Operators
- Atmospherics: Day/Golden/Night lighting presets, fog density, camera path generator.
- Destruction: Apply Damage to selection (profiles), auto-create _RBD proxy.
- Export: separate GAME (FBX/glTF) and FILM (USD/ABC) buttons with per-run export folders and JSON report.

Destruction & Weathering (Basics in this version)
- Damage profiles (light stub) modify facade edges; RBD proxy meshes generated with _RBD suffix.
- Wear Age and Night Mode influence emission and mood.

Examples
- examples/create_demo_scene.py generates and validates a demo scene.

Limitations / Tips
- Organic and curve-based roads are simplified. Grid mode is optimized for performance.
- Materials are simple node setups; replace with your studio materials if needed.
- For very large scenes, consider splitting exports per district collection.


