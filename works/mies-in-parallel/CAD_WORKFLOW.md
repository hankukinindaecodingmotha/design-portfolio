# CAD / Blender → Mies Spatial Atlas

- Reference priorities: surveyed dimensions first, then drawings and photographs; never equate conceptual or approximate geometry with a survey. See the exhibition's credits for each asset and its permitted use.
- Model authoring: Blender 4.5 LTS, metre units, Z-up and named parts. Core, furniture and facade parts stay separate in the editable Farnsworth file. The browser uses glTF Y-up. Camera presets are in `public/demos/mies-in-parallel/atlas.js`.
- Regenerate from the repository root: `blender --background --factory-startup --disable-autoexec --python-exit-code 1 -P works/mies-in-parallel/spatial_atlas.py -- /absolute/path/to/staging`. Use an empty output directory before replacing checked-in assets.
- Open GLB/BLEND in Blender. Open the 2D metre-unit DXF in a compatible CAD editor such as [FreeCAD](https://www.freecad.org/features/). The three DXFs are diagrams projected from the 3D geometry, not the HABS scans.
- Web viewer: [Three.js r184](https://github.com/mrdoob/three.js/tree/r184), MIT, vendored runtime with OrbitControls and GLTFLoader. No local WebSocket, external modeling agent, camera, or browser extension is needed.
- Validate: GLB container and triangle counts, unit/scene checks, DXF line entities and units, source metadata, and Chrome viewport controls. Run the [official Khronos validator](https://github.com/KhronosGroup/glTF-Validator) for glTF format checks and review interior screenshots after camera changes.

For the photographic-style studies, run `blender --background --factory-startup --disable-autoexec --python-exit-code 1 -P works/mies-in-parallel/interior_panoramas.py -- /absolute/path/to/staging`. Cycles renders full equirectangular JPEGs. Set MIES_DEVICE=CPU when Metal is unavailable. Review these as interpretations, not on-site 360° footage.

The Farnsworth entry film uses an eye-level camera path from the lower stair to the living room. The scroll viewer maps look-through progress to an MP4 time and does not play automatically. Keep a short keyframe interval and a fast-start MP4. The companion perspective-render source is in `entry_film.py`.
