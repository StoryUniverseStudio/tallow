# Tallow: notes for AI agents

Tallow candle fat for Blender and Cycles: dull, yellowish and slightly see-through. There's beeswax and a cotton wick too. There are no models here. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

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

The script is `tallow/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Look at it close up and from a few metres away.
