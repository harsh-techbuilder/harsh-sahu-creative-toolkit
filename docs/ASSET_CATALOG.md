# Creator asset catalog

The following are independent creator releases. The archive identification and licensing inventory are recorded in [assets.json](../manifest/assets.json). A free price does **not** imply blanket permission for all embedded artwork and data.

| Add-on | Version / Blender min | Creator | Purpose | Distribution |
|---|---|---|---|---|
| [WildGrass Free](https://www.patreon.com/jakubivanco3d/posts/wildgrass-free-179463094) | 1.0.0 / 4.2 | Darksteady Studio / Jakub Ivanco | Procedural grass, moss and vegetation | Official link only |
| [WildFog Free](https://www.patreon.com/jakubivanco3d/posts/wildfog-free-fog-179464508) | 1.1.0 / 4.2 | Darksteady Studio / Jakub Ivanco | Procedural atmospheric mist, fog and lighting | Official link only |
| [WildWater Free](https://www.patreon.com/jakubivanco3d/posts/wildwater-free-179464834) | 1.0.0 / 4.2 | Darksteady Studio / Jakub Ivanco | Procedural ponds, pools, local flooding and animated water level | Official link only |
| [WildClouds Free](https://www.patreon.com/jakubivanco3d/posts/wildclouds-free-179465207) | 1.0.0 / 5.1 | Darksteady Studio / Jakub Ivanco | Procedural volumetric clouds and growth | Official link only |
| [Paint System](https://extensions.blender.org/add-ons/paint-system/versions/?page=1) | 2.1.19 / 4.2 | Tawan Sunflower and Blender Authors | Layer-based texture painting | [Exact approved archive](../assets/vendor/paint-system/add-on-paint-system-v2.1.19.zip), also available upstream |

## License findings

The four Wild packages all contain Python source and declare GPL-3.0-or-later. They also contain Archivo font files with the separate SIL Open Font License 1.1 and an original license/attribution to the Archivo Project Authors (2020; https://github.com/Omnibus-Type/Archivo). Each package includes other artwork or data, including dial/mood illustrations and in some cases embedded Blender libraries or NPZ data. A separate explicit redistribution grant for that non-code data could not be confirmed. These complete packages are therefore not mirrored here. Obtain them from the creator.

Paint System 2.1.19 is a Blender Extensions approved release listing GPL-3.0-or-later. The official platform's [terms of service](https://extensions.blender.org/terms-of-service/) require GPL-compliant add-ons and CC0 included binary/artwork assets. The submitted manifest and package carry the author and adapted Blender operator copyright attribution, and full GPLv3 text. The approved release checksum and our inspected archive match; the archive is unmodified and the license text is also preserved in its vendor folder. See the separate [attribution](../assets/vendor/paint-system/ATTRIBUTION.md).

## Install

Download packages from their official links (or use the included, verified Paint System archive). Verify the checksum against the manifest; use the official publisher's published checksum where available. Blender Preferences > Get Extensions > Install from Disk. Do not unzip the extension unless the publisher directs you to. Verify actual compatibility and test a small disposable sample scene before project use. The skill installer does not install these extensions or make account changes.

No paid or full editions, third-party model weights, private reference assets or personal downloads/receipts are included. Original authors retain their rights and licenses.

## Additional catalog references (link only)

These are public listings and reported license categories, not verified downloaded packages. Review the exact item license when acquiring it. CC0-listed entries still require checking any separate third-party rights; no raw assets are imported here.

| Item and source | Creator | Listed license | Purpose |
|---|---|---|---|
| [Comic Shader (Blender 5.3+)](https://tawansunflower.gumroad.com/l/comic) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Stylized cel-shaded comic/anime rendering. |
| [Painterly Grass](https://tawansunflower.gumroad.com/l/painterly_grass) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | PBR-based stylized grass under dynamic lighting. |
| [Grass — Do It with Me Project File](https://tawansunflower.gumroad.com/l/grass_youtube) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Animated grass geometry-node tutorial file. |
| [Oklab Color Mixing](https://tawansunflower.gumroad.com/l/oklab) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Perceptual color interpolation node group for shaders. |
| [View Culling](https://tawansunflower.gumroad.com/l/view) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Camera-aware geometry-node culling to accelerate crowded scenes. |
| [Painterly Clouds](https://tawansunflower.gumroad.com/l/cloud) | Tawan Sunflower | Royalty Free (creator's project-use statement) | Painted cloud node group for stylized skies. |
| [Rain and Splashes — Do It with Me Project File](https://tawansunflower.gumroad.com/l/rain) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Stylized animated rain and wet-surface splashes. |
| [Tree — Do It with Me Project File](https://tawansunflower.gumroad.com/l/tree-tutorial) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Tutorial project for artist-authored stylized trees. |
| [Painterly Planes V2](https://tawansunflower.gumroad.com/l/blender-painterly-geo) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Painterly strokes on geometry, width/length controls and frame-stepped animation. |
| [Alpha Trees](https://www.blendkit.com/asset-gallery-detail/45f8b2c9-08d1-4d0d-b3c5-80713c5b12fd/) | EB Adventure Photoscans | CC0-1.0 | Distant low-poly/alpha fir woodland; 10.8 MiB package. |
| [Rock (Photoscanned)](https://www.blendkit.com/asset-gallery-detail/d861c1f2-958f-4a21-b713-a1e820db3c7b/) | Nik Kottmann | CC0-1.0 | Rugged landscape rock; 9.2 MiB, 19,347 polygons. |
| [Mossy Rock](https://www.blendkit.com/asset-gallery-detail/387828ea-9cc8-419a-9e81-9d0ba32efd74/) | PBRPX | CC0-1.0 | Detailed mossy stone for foreground temple/forest; 156.8 MiB, use reduced textures for laptop. |
| [Wood Procedural](https://www.blendkit.com/asset-gallery-detail/8fde31f6-9031-46ec-95ac-52c9174c7dd2/) | NOVA Studio | CC0-1.0 | Small adjustable node-based wood, 74.2 KiB. |
| [Scan tree](https://www.blendkit.com/asset-gallery-detail/3346f551-7ce6-493b-9635-9ab00d34d343/) | Blendkit contributor (see asset page) | CC0-1.0 | Textured tree scan for realistic scenery; 25.1 MiB. |
| [Forest](https://www.blendkit.com/asset-gallery-detail/d06c289b-b77e-4c99-bf11-32c22acc7bb0/) | Free poly | CC0-1.0 | Forest environment lighting; 96 MiB. |
| [CliffWall02](https://www.blendkit.com/asset-gallery-detail/052dc46a-b9ac-4de3-8701-1a8cb40e64f6/) | Piyalak Nuchim | Royalty Free | Cliff wall texture for rocky river/mountains; 20.5 MiB. |
| [Ledger Stone Wall Texture, Mixed Gray](https://www.poliigon.com/texture/ledger-stone-wall-texture-mixed-gray/7000) | Poliigon | Poliigon Free License | Rugged grey rock wall for temples and masonry. |
| [Soil with Weeds Texture](https://www.poliigon.com/texture/soil-with-weeds-texture/6987) | Poliigon | Poliigon Free License | Terrain dirt and sparse greenery. |
| [Poplar Bark Texture](https://www.poliigon.com/texture/poplar-bark-texture/2985) | Poliigon | Poliigon Free License | Natural tree-bark detail. |
| [Hazy Horizon Sunset Outdoor Sky HDRI, Pink & Orange](https://www.poliigon.com/hdri/hazy-horizon-sunset-outdoor-sky-hdri-pink-orange/3537) | Poliigon | Poliigon Free License | Warm sunset lighting for cinematic clouds/landscapes. |
| [Heavily Corroded Metal Texture](https://www.poliigon.com/texture/heavily-corroded-metal-texture/3219) | Poliigon | Poliigon Free License | Decayed industrial horror props and doors. |
| [Reclaimed Dutch Bond Brick Wall Texture](https://www.poliigon.com/texture/reclaimed-dutch-bond-brick-wall-texture/8320) | Poliigon | Poliigon Free License | Weathered bricks for abandoned structures. |
| [Small Rocks on Dirt Texture](https://www.poliigon.com/texture/small-rocks-on-dirt-texture/7006) | Poliigon | Poliigon Free License | Pebbles and dirt for paths and riverbanks. |
| [Monstera Deliciosa Plant Potted Plant Model](https://www.poliigon.com/model/monstera-deliciosa-plant-potted-plant-model/4452) | Poliigon | Poliigon Free License | Indoor foliage in school and architecture. |
