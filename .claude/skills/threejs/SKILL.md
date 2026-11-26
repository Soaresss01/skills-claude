---
name: threejs
description: "Local reference copy of three.js r187 (mrdoob/three.js @ 940edbc, version 0.187.0): the library source, the addons (examples/jsm), the 620 official examples, the API docs as Markdown, the manual and the TSL guide. Load when writing, reviewing or debugging three.js code — WebGLRenderer or WebGPURenderer, TSL / node materials, geometry, materials, lights, shadows, loaders (GLTF, FBX, OBJ...), controls, post-processing, animation, instancing — when building a 3D scene for a HyperFrames video or a website, or whenever an API name, signature, import path or default value must be checked against the real source instead of memory. [3d, webgl, webgpu, tsl, shader, gltf, orbitcontrols, postprocessing, bloom, scene, camera, mesh]"
metadata:
  internal: true
---

# three.js r187 — local reference

A copy of the useful text of https://github.com/mrdoob/three.js at commit `940edbc`
(package version `0.187.0`). three.js is MIT-licensed: keep `references/LICENSE` with
this copy. The API moves fast between releases, so when memory and these files
disagree, these files win.

## Read first

`references/docs/llms.txt` — the three.js team's own instructions for code generators
(import maps instead of old CDN `<script>` tags, which renderer to pick, common
mistakes). Short; read it before writing any three.js code.

## Where to look

| Need | Look in |
| --- | --- |
| What a class is, its constructor, properties and defaults | `references/docs/pages/<ClassName>.html.md` (e.g. `MeshStandardMaterial.html.md`, `WebGPURenderer.html.md`, `OrbitControls.html.md`) |
| The whole documentation in one file (incl. TSL) | `references/docs/llms-full.txt` |
| How an official demo does something | `references/examples/<name>.html` — 620 demos; grep by feature (`bloom`, `instancing`, `shadowmap`, `gltf`, `morph`, `particles`...). `webgl_*` use WebGLRenderer, `webgpu_*` use WebGPURenderer + TSL |
| Addon source: loaders, controls, post-processing, helpers, geometries | `references/examples/jsm/...` (imported as `three/addons/...`) |
| Exact behaviour or a default inside the core | `references/src/...` |
| Concepts and how-to guides (cameras, shadows, textures, cleanup, color management...) | `references/manual/pages/*.html` (index: `references/manual/list.json`) |
| TSL, the node shading language of WebGPURenderer | `references/tsl/content/Guide.md` |

## Imports in r187

Exports in `package.json`: `three`, `three/webgpu`, `three/tsl`, `three/addons/*`.
The official examples use these import maps:

```html
<!-- WebGLRenderer -->
<script type="importmap">
{ "imports": {
  "three": "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js",
  "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.187.0/examples/jsm/"
} }
</script>

<!-- WebGPURenderer + TSL -->
<script type="importmap">
{ "imports": {
  "three": "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.webgpu.js",
  "three/webgpu": "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.webgpu.js",
  "three/tsl": "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.tsl.js",
  "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.187.0/examples/jsm/"
} }
</script>
```

In a project with a bundler, install the same version (`npm i three@0.187.0`) and keep
the same specifiers. Pin the version: a different release can rename or remove APIs.

## Not in this copy

Only text was copied. Left out on purpose (they are what makes the full repository
hundreds of MB): the examples' binary assets (`examples/models`, `textures`, `fonts`,
`sounds`, `luts`, `ies`, `materialx`, `screenshots`), the Draco/Basis `.wasm` decoders
and minified libs in `examples/jsm/libs`, the HTML versions of the docs (the `.md`
versions are here), `manual/examples` and `manual/resources`, `build/`, `test/`,
`editor/`, `devtools/`, `utils/` and `.github/`. A demo that loads a model or texture
needs that file from the project or from `https://threejs.org/examples/...`; a page
that needs Draco or KTX2 decoding loads the decoder from the CDN
(`.../three@0.187.0/examples/jsm/libs/draco/` or `.../libs/basis/`).

## In HyperFrames

A three.js scene inside a HyperFrames composition must be a pure function of the
timeline time: drive the camera, objects and uniforms from the GSAP timeline (or a
setter driven by it) and render one frame per seek — no `requestAnimationFrame`
clock, no `Clock.getDelta()`, no unseeded randomness. See the `/hyperframes`
skill (`references/runtimes.md`) for the 3D runtime rules.

## Updating this copy

Clone the new release with `--filter=blob:none --sparse`, check out the same paths
listed above (`llms.txt`, `LICENSE`, `README.md`, `package.json`, `docs/llms*.txt`,
`docs/pages/*.md`, `manual/pages/`, `manual/list.json`, `tsl/content/`, `src/`,
`examples/jsm/` without `libs/**/*.wasm` and `*.min.js`, `examples/*.html`), replace
`references/`, and update the commit and version at the top of this file.
