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

## Verified local setup results

WildFog, WildWater, WildClouds and Paint System passed clean-start registration and functional Blender 5.3 smoke tests. See the [manifest](../manifest/assets.json) for the specific test limits, including WildClouds draft creation without rendering. WildGrass meadow/moss and growth keys also passed. Nine Gumroad products were acquired through the authorized creator route, but their files remain link-only because raw redistribution permission is not established; the exact creator Comic Shader successfully rendered a sample in Blender 5.3.

## Additional catalog

Six exact Blendkit CC0 releases are included unmodified. Creator, public source, version, resolution, size and SHA-256 are recorded in the [manifest](../manifest/assets.json); review [their separate attribution](../assets/vendor/blendkit-cc0/ATTRIBUTION.md). Use native Blender append/import workflows where appropriate. These packages were tested for opening and external dependencies; this is not a guarantee of suitability or fitness for a particular scene. The nine Gumroad products, CliffWall02 and the other licensed listings remain links only. Check current license and any separate rights when acquiring them.

| Item and source | Creator | Listed license | Purpose | Distribution |
|---|---|---|---|---|---|
| [Comic Shader (Blender 5.3+)](https://tawansunflower.gumroad.com/l/comic) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Stylized cel-shaded comic/anime rendering. | Creator download verified; link only |
| [Painterly Grass](https://tawansunflower.gumroad.com/l/painterly_grass) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | PBR-based stylized grass under dynamic lighting. | Creator download verified; link only |
| [Grass — Do It with Me Project File](https://tawansunflower.gumroad.com/l/grass_youtube) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Animated grass geometry-node tutorial file. | Creator download verified; link only |
| [Oklab Color Mixing](https://tawansunflower.gumroad.com/l/oklab) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Perceptual color interpolation node group for shaders. | Creator download verified; link only |
| [View Culling](https://tawansunflower.gumroad.com/l/view) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Camera-aware geometry-node culling to accelerate crowded scenes. | Creator download verified; link only |
| [Painterly Clouds](https://tawansunflower.gumroad.com/l/cloud) | Tawan Sunflower | Royalty Free (creator's project-use statement) | Painted cloud node group for stylized skies. | Creator download verified; link only |
| [Rain and Splashes — Do It with Me Project File](https://tawansunflower.gumroad.com/l/rain) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Stylized animated rain and wet-surface splashes. | Creator download verified; link only |
| [Tree — Do It with Me Project File](https://tawansunflower.gumroad.com/l/tree-tutorial) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Tutorial project for artist-authored stylized trees. | Creator download verified; link only |
| [Painterly Planes V2](https://tawansunflower.gumroad.com/l/blender-painterly-geo) | Tawan Sunflower | Free download; exact downstream rights not stated on public listing. | Painterly strokes on geometry, width/length controls and frame-stepped animation. | Creator download verified; link only |
| [Alpha Trees](https://www.blendkit.com/asset-gallery-detail/45f8b2c9-08d1-4d0d-b3c5-80713c5b12fd/) | EB Adventure Photoscans | CC0-1.0 | Distant woodland with alpha foliage. | [Exact CC0 file](../assets/vendor/blendkit-cc0/alpha-trees_1K_74659ede-ba2a-4421-af02-e7ec79cc161b.blend) |
| [Rock (Photoscanned)](https://www.blendkit.com/asset-gallery-detail/d861c1f2-958f-4a21-b713-a1e820db3c7b/) | Nik Kottmann | CC0-1.0 | Photoscanned landscape rock. | [Exact CC0 file](../assets/vendor/blendkit-cc0/rock-photoscanned_1K_c7224681-64de-499a-ab00-83eed882c0e7.blend) |
| [Mossy Rock](https://www.blendkit.com/asset-gallery-detail/387828ea-9cc8-419a-9e81-9d0ba32efd74/) | PBRPX | CC0-1.0 | Mossy foreground stone. | [Exact CC0 file](../assets/vendor/blendkit-cc0/mossy-rock_1K_fcccc20c-c4d7-4799-af20-eb8bf99f4a7d.blend) |
| [Wood Procedural](https://www.blendkit.com/asset-gallery-detail/8fde31f6-9031-46ec-95ac-52c9174c7dd2/) | NOVA Studio | CC0-1.0 | Node-based wood material. | [Exact CC0 file](../assets/vendor/blendkit-cc0/wood-procedural_3cf10131-e5ce-4b3f-9dcf-3946adecad63.blend) |
| [Scan tree](https://www.blendkit.com/asset-gallery-detail/3346f551-7ce6-493b-9635-9ab00d34d343/) | Blendkit contributor (see asset page) | CC0-1.0 | Textured tree scan. | [Exact CC0 file](../assets/vendor/blendkit-cc0/scan-tree_1K_a95c0f06-46ed-41cb-a1a6-935f191b2718.blend) |
| [Forest](https://www.blendkit.com/asset-gallery-detail/d06c289b-b77e-4c99-bf11-32c22acc7bb0/) | Free poly | CC0-1.0 | Forest environment lighting. | [Exact CC0 file](../assets/vendor/blendkit-cc0/forest_1K_2b2b59b2-0adb-4347-8226-731ea7a49e67.exr) |
| [CliffWall02](https://www.blendkit.com/asset-gallery-detail/052dc46a-b9ac-4de3-8701-1a8cb40e64f6/) | Piyalak Nuchim | Royalty Free | Cliff wall texture for rocky river/mountains; 20.5 MiB. | Royalty Free; link only |
| [Ledger Stone Wall Texture, Mixed Gray](https://www.poliigon.com/texture/ledger-stone-wall-texture-mixed-gray/7000) | Poliigon | Poliigon Free License | Rugged grey rock wall for temples and masonry. | Link only |
| [Soil with Weeds Texture](https://www.poliigon.com/texture/soil-with-weeds-texture/6987) | Poliigon | Poliigon Free License | Terrain dirt and sparse greenery. | Link only |
| [Poplar Bark Texture](https://www.poliigon.com/texture/poplar-bark-texture/2985) | Poliigon | Poliigon Free License | Natural tree-bark detail. | Link only |
| [Hazy Horizon Sunset Outdoor Sky HDRI, Pink & Orange](https://www.poliigon.com/hdri/hazy-horizon-sunset-outdoor-sky-hdri-pink-orange/3537) | Poliigon | Poliigon Free License | Warm sunset lighting for cinematic clouds/landscapes. | Link only |
| [Heavily Corroded Metal Texture](https://www.poliigon.com/texture/heavily-corroded-metal-texture/3219) | Poliigon | Poliigon Free License | Decayed industrial horror props and doors. | Link only |
| [Reclaimed Dutch Bond Brick Wall Texture](https://www.poliigon.com/texture/reclaimed-dutch-bond-brick-wall-texture/8320) | Poliigon | Poliigon Free License | Weathered bricks for abandoned structures. | Link only |
| [Small Rocks on Dirt Texture](https://www.poliigon.com/texture/small-rocks-on-dirt-texture/7006) | Poliigon | Poliigon Free License | Pebbles and dirt for paths and riverbanks. | Link only |
| [Monstera Deliciosa Plant Potted Plant Model](https://www.poliigon.com/model/monstera-deliciosa-plant-potted-plant-model/4452) | Poliigon | Poliigon Free License | Indoor foliage in school and architecture. | Link only |

## Poly Haven: verified CC0 assets

Four assets, comprising eleven exact 1K files (14,741,240 bytes), are included unchanged. The [Poly Haven asset license](https://polyhaven.com/license) permits commercial use and redistribution under CC0. The [official API](https://polyhaven.com/our-api) provides file sizes and MD5; the [manifest](../manifest/assets.json) pins each MD5, SHA-256, byte size, and official download URL. Use the repository folder structure intact to keep Blender relative image links working. Open downloaded Blend files with auto-run disabled. The rock set preserves a dormant upstream glTF-export script; it need not be executed. Two Blend files, textures and both HDRIs opened successfully in Blender 5.3.

| Asset | Author | Purpose | Local files |
|---|---|---|---|
| [Mossy Forest HDRI](https://polyhaven.com/a/mossy_forest) | Greg Zaal | Soft woodland environmental lighting. | [1 files](../assets/vendor/polyhaven-cc0/mossy_forest/mossy_forest_1k.hdr) |
| [Mossy Rock PBR](https://polyhaven.com/a/mossy_rock) | Rob Tuytel | Weathered rock, moss and natural stone PBR material. | [5 files](../assets/vendor/polyhaven-cc0/mossy_rock/mossy_rock_1k.blend) |
| [Rock Moss Set 01](https://polyhaven.com/a/rock_moss_set_01) | Kless Gyzen | Six weathered forest rock meshes for landscape scenes. | [4 files](../assets/vendor/polyhaven-cc0/rock_moss_set_01/rock_moss_set_01_1k.blend) |
| [Monk's Forest HDRI](https://polyhaven.com/a/monks_forest) | Greg Zaal | Forest environmental lighting and original Rock Moss Set 01 world dependency. | [1 files](../assets/vendor/polyhaven-cc0/textures/monks_forest_1k.hdr) |

See [attribution and dependency details](../assets/vendor/polyhaven-cc0/ATTRIBUTION.md).
