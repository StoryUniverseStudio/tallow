# Tallow: notes for AI agents

Tallow candle fat for Blender and Cycles: dull, yellowish and slightly see-through. There's beeswax and a cotton wick too. There are no models here. `README.md` explains it to people. This file covers what you need to use or change it.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Tallow.blend", link=True, relative=False) as (src, dst):
    dst.materials = ['Tallow', 'New tallow', 'Beeswax', 'Wick']
material = dst.materials[0]
```

## What to rely on

- **Materials:** **Tallow**, **New tallow**, **Beeswax**, **Wick**.
- **No UVs needed:** it uses object coordinates, in metres. Apply the scale of the object first.
- **Optional point attributes, 0 to 1:** `soot`, `grime`.
- **Light passes through it** (subsurface scattering), at real size. Keep models at real size too.

## Change it

1. Edit `source/build.py`. It makes every file here, so don't edit the `.blend` files by hand.
2. Rebuild:
   ```
   blender -b --factory-startup --python-exit-code 1 -P source/build.py
   ```
3. Test it on a model, close up and from a few metres away.

- Keep the material and attribute names the same, because other scenes use them by name.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
