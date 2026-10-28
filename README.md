<div align="center">

# PBL5 · Speed Perception

### Exploring how visual environments shape the feeling of speed.

![BeamNG.drive](https://img.shields.io/badge/Simulator-BeamNG.drive-F97316?style=for-the-badge)
![Blender](https://img.shields.io/badge/Modeling-Blender-E87D0D?style=for-the-badge)
![Python](https://img.shields.io/badge/Telemetry-Python-3776AB?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Research_Prototype-8B5CF6?style=for-the-badge)

**Visual perception · Driving simulation · Environmental cues · Speed telemetry**

[Overview](#overview) · [Gallery](#gallery) · [Visual Design](#visual-design) · [Project Files](#project-files) · [Getting Started](#getting-started) · [Roadmap](#roadmap)

<img src="docs/images/284160_16.jpg" alt="Driving speed perception study: in-game instructions at the experiment entrance" width="100%">

*An experimental driving environment built with BeamNG.drive, custom Blender assets, and Python telemetry.*

</div>

---

<a id="overview"></a>
## 🧠 Overview

**How does a change in the visual environment affect how fast we feel we are moving?**

This PBL5 project explores driving speed perception using a custom environment developed on BeamNG.drive’s Smallgrid map.

The project brings together:

- **Custom environments** — walls, floors, corridors, and tunnel sections.
- **Visual stimuli** — line patterns, orientation variants, grayscale materials, and gradient experiments.
- **In-world guidance** — arrows, entrance markers, tunnel labels, and driving instructions.
- **Speed recording** — a Python tool that receives vehicle telemetry and generates speed logs and plots.

The displayed driving task asks participants to drive through the tunnel at what they believe is **50 km/h**. This is a perceived-speed target, not an automatically enforced vehicle speed.

> [!NOTE]
> This repository contains a research prototype and its development assets. It is not yet a verified, standalone, drag-and-drop map release. The screenshots document a previous working scene; the stored map still needs the checks listed below.

<a id="gallery"></a>
## 🎮 Gallery

### The experimental environment

![Overview of the experimental driving environment](docs/images/284160_15.jpg)

*An overview of the custom driving environment built on Smallgrid.*

### The driver’s perspective

![Driver view showing study instructions](docs/images/284160_16.jpg)

*In-world instructions introduce the driving task before entering the experiment.*

<a id="visual-design"></a>
## 👁️ Visual Design

The design focuses on visual cues that may influence perceived motion and speed.

| Variable | What changes? | Current project context |
| :--- | :--- | :--- |
| **Orientation · θ** | Direction of the wall lines | The asset collection contains 0°, 45°, and 90°-named variants. Their role in each trial still needs a condition map. |
| **Contrast · C** | Difference between lines and background | Black, white, gray, and stepped grayscale materials are included. Displayed contrast has not been calibrated. |
| **Density · D** | Spacing and frequency of visual elements | A design parameter to document and control; not a verified runtime setting. |
| **Gradient** | Gradual changes in visual intensity | Gradient textures and model variants are included. Their use in the active scene needs verification. |
| **Pattern type** | Solid lines, dashed lines, or dots | Current assets focus on line-based patterns. Dashed and dot conditions are possible extensions. |
| **Environment** | Fog, lighting, camera, and surroundings | Scene settings are present and should be documented for reproducible trials. |

**These are experimental design variables, not established findings.** This repository does not claim that a particular pattern has already been proven to increase or decrease perceived speed.

## 🔄 How the Components Connect

```mermaid
flowchart TD
    Design["Design visual stimuli"] --> Blender["Create and edit models in Blender"]
    Blender --> Assets["Export DAE models and configure materials"]
    Assets --> Scene["Arrange the environment in BeamNG.drive"]
    Scene --> Drive["Drive through the experimental route"]
    Drive --> UDP["Receive OutGauge telemetry over UDP"]
    UDP --> Python["Record speed with Python"]
    Python --> CSV["CSV speed log"]
    Python --> Figures["PNG and PDF plots"]
    CSV --> Review["Review speed traces and experimental conditions"]
    Figures --> Review
```

*This diagram describes the workflow. Scene preparation, condition selection, and trial management are not fully automated.*

<a id="project-files"></a>
## 📁 Project Files

```text
PBL5_speedPerception/
├── docs/
│   └── images/                      Project screenshots
├── mod/
│   └── levels/
│       └── smallgrid/
│           ├── art/                 Models, materials, textures, particle settings
│           ├── main/                Scene layout, environment, and spawn objects
│           ├── terrain*.ter         Terrain binaries
│           ├── terrain*.terrain.json
│           ├── main.decals.json
│           └── dynamicAudioEmitters/
├── source/
│   └── blender/                     Editable modeling sources
├── tools/
│   └── beamng_test.py               OutGauge speed logger
├── .gitignore
└── README.md
```

| Location | Purpose |
| :--- | :--- |
| [`docs/images/`](docs/images/) | Screenshots for presenting the environment and driving task. |
| [`source/blender/`](source/blender/) | Editable `.blend` files for developing the custom assets. |
| [`mod/levels/smallgrid/art/shapes/wallLines/`](mod/levels/smallgrid/art/shapes/wallLines/) | Exported `.dae` models, including walls, line patterns, floors, and tutorial text. |
| [`mod/levels/smallgrid/art/main.materials.json`](mod/levels/smallgrid/art/main.materials.json) | Definitions for grayscale steps, tutorial text, and wall colors. |
| [`mod/levels/smallgrid/art/material/`](mod/levels/smallgrid/art/material/) | Additional material definitions and a gradient texture. |
| [`mod/levels/smallgrid/main/`](mod/levels/smallgrid/main/) | Object positions, rotations, scene groups, environment settings, and spawn information. |
| [`tools/beamng_test.py`](tools/beamng_test.py) | Receives speed data and saves logs and visualizations. |

<details>
<summary><b>🧩 Blender files, DAE models, and materials — what is the difference?</b></summary>

### `.blend` — editable sources

These files preserve the modeling work for editing in Blender.

### `.dae` — exported models

These files provide model geometry used by the game. Uploading a `.blend` file alone does not replace the DAE model referenced by a scene.

### `main.materials.json` — appearance

These files define how the exported models appear, including material names, colors, and other rendering properties.

### `items.level.json` — placement and scene settings

These files describe the objects in the environment, including their positions, rotations, model references, and visibility settings.

**A working scene needs the model files, matching materials, and scene layout together.**

</details>

<details>
<summary><b>🏗️ Asset families included in the project</b></summary>

| Family | Examples |
| :--- | :--- |
| Line-pattern walls | `wall_lines_0_new.dae`, `wall_lines_45(newnew).dae`, `wall_lines_3.dae` |
| Reverse and ceiling patterns | `wall_lines_45_reverse(new).dae`, `wall_lines_45_ceiling(new).dae` |
| Gradient experiments | `wall_lines_0_gradient_new.dae`, `line_gradient.color.png`, `line_gradient2.color.png` |
| Structural surfaces | `floor.dae`, `wall.dae`, `wall(normal).dae`, `wall(large).dae` |
| Colored walls | `wall(gray).dae`, `wall_purple.dae` |
| Driver guidance | `tutorial_text(welcome).dae`, `tutorial_text(plsdrive50).dae`, `tutorial_text(slowdown).dae` |
| Navigation and labels | `tutorial_text(arrow).dae`, `tutorial_door.dae`, `tutorial_text(tunnelA).dae`, `tutorial_text(tunnelB).dae`, `tutorial_text(tunnelC).dae` |

The inspected source archive contains **36 DAE models in the map’s wallLines directory**. Its saved scene directly references **24 distinct models across 69 TSStatic instances**.

Some other models are development variants rather than active scene dependencies. Similar names do not guarantee identical geometry or experimental conditions.

</details>

## 📊 Speed Recording

[`beamng_test.py`](tools/beamng_test.py) listens for BeamNG OutGauge packets and extracts vehicle speed.

| Setting | Current implementation |
| :--- | :--- |
| Connection | UDP |
| Listening address | `127.0.0.1` |
| Port | `4445` |
| Start sequence | Wait for a valid packet, then count down for 5 seconds |
| Stop recording | `Ctrl + C` after recording starts |
| Speed conversion | `speed_kmh = speed_mps × 3.6` |
| Timing | Elapsed time measured on the receiving computer |
| Summary | Recording duration and arithmetic mean of received speed samples |

### Generated outputs

```text
speedLogN.csv
speedGraphN.png
speedGraphN.pdf
```

The script chooses a number based on available CSV and PNG filenames in its working directory. Avoid keeping only an old PDF with the same number, because that PDF is not checked when choosing the next filename.

### CSV format

```csv
elapsed_time_s,speed_mps,speed_kmh
```

| Column | Meaning |
| :--- | :--- |
| `elapsed_time_s` | Elapsed recording time in seconds. |
| `speed_mps` | Vehicle speed in meters per second. |
| `speed_kmh` | Vehicle speed in kilometers per hour. |

The generated plots show the speed trace, mean speed, and recording duration.

> [!IMPORTANT]
> The logger does not automatically record participant identity, visual condition, tunnel section, or trial order. These require a separate experiment record. A speed trace alone is not a complete experimental dataset.

<a id="getting-started"></a>
## 🚀 Getting Started

### 1. Requirements

| Component | Needed for |
| :--- | :--- |
| A compatible BeamNG.drive installation | Running and inspecting the environment. |
| Python 3 | Running the telemetry script. |
| Matplotlib | Producing the speed plots. |
| Blender | Editing the modeling sources; not required just to run an exported model in the game. |

Exact tested versions still need to be documented. The logger uses Python’s standard library plus Matplotlib; it does **not** use BeamNGpy.

### 2. Prepare the map for testing

The map is stored under `mod/levels/smallgrid/` and still references the original Smallgrid namespace.

Before testing:

1. Back up any existing user modifications to Smallgrid.
2. Use a separate test user folder or profile.
3. Check the object visibility and material dependencies described below.
4. Verify the spawn point, route, wall appearance, and collision behavior in the target game version.

**Do not rename the `smallgrid` directory without updating its internal references.**

For a future installable ZIP, `levels/` should be at the ZIP root. The repository’s outer `mod/` directory is an organizational folder, not the first directory inside the game package.

See the [official BeamNG packaging guide](https://documentation.beamng.com/modding/mod-support/mod_packing/).

### 3. Configure OutGauge

In BeamNG, open:

**Options → Other → Protocols → OutGauge UDP protocol**

Enable output and configure it to match the script:

```text
Destination address: 127.0.0.1
Destination port:    4445
```

This configuration assumes that the game and logger run on the **same computer**. For separate computers, both the destination address and the script’s listening configuration need adjustment.

See the [official OutGauge documentation](https://documentation.beamng.com/modding/protocols/).

### 4. Run the logger

Install Matplotlib in your chosen Python environment:

```bash
python -m pip install matplotlib
```

Create a private output directory inside the repository:

```text
data/private/
```

Add this line to the root `.gitignore` before recording:

```gitignore
/data/private/
```

From the repository root, run:

```bash
cd data/private
python ../../tools/beamng_test.py
```

If your Python command is `python3`, use it in place of `python`.

The program waits for telemetry, performs its countdown, and starts recording. Press **Ctrl + C** during recording to save the plots and summary.

Outputs are written to the **current working directory**, which is why the example runs from `data/private/`.

## 🛠️ Current Limitations

| Area | What still needs attention |
| :--- | :--- |
| **Object visibility** | All 69 TSStatic instances in the inspected scene explicitly have `isRenderEnabled: false`. Restore and verify the intended visibility before testing. |
| **Standalone packaging** | Independent map metadata and a verified installation package have not yet been prepared. |
| **Smallgrid dependencies** | Ground planes reference `sg_grid`, `sg_grid_dark`, `sg_grid_original`, and `sg_grid_glow`, whose definitions are absent from the uploaded source archive. |
| **Environment resources** | Sky and particle settings reference game-provided resources. Availability must be checked against the target game version. |
| **Terrain files** | Four terrain descriptions reference heightmap images absent from the archive. Their `.ter` binaries are present, and the inspected scene has no TerrainBlock, so their runtime necessity remains unverified. |
| **Material mappings** | Some unused model variants lack matching material definitions. Two definitions also share the same `wall_color` mapping. |
| **Gradient use** | Having gradient images in the folder does not prove the active scene uses them. Their material connections need verification. |
| **Recording start** | The logger does not read packets during its countdown, which can leave buffered telemetry to process afterward. Start timing needs validation. |
| **Reproducibility** | Game version, vehicle, camera/FOV, display setup, sampling settings, and condition-to-asset mapping need documentation. |

<details>
<summary><b>🔎 A note about the Blender import/export workflow</b></summary>

The original development archive included two Blender helper scripts:

- `simpleDAEExporter.py`
- `simple_collada_importer.py`

They contain external author credits, and their licenses were not included in the archive. The importer also contains a syntax error in its metadata section.

They should not be treated as verified project-owned dependencies. Record their upstream sources, permissions, and tested Blender compatibility before including them in a reproducible authoring workflow.

</details>

## 🔐 Research Data & Attribution

Raw participant records, identifying filenames, and participant-to-trial mappings should remain outside a public release.

When sharing data, review:

- Participant consent and the intended sharing scope.
- Filenames, timestamps, and document metadata.
- Links between numbered recordings and identifiable participants.
- Whether a synthetic example can demonstrate the format instead.

BeamNG.drive is a separate product and is not included in this repository. Game assets and third-party tools retain their respective rights.

Licensing and attribution for project assets should be confirmed before a public release. A public repository should not be assumed to grant an open-source license to every included file.

See the [BeamNG Modding Guidelines](https://beamng.com/game/support/policies/modding-guidelines/).

<a id="roadmap"></a>
## 🧭 Roadmap

- [x] Develop custom environment assets.
- [x] Build a Smallgrid-based experimental scene.
- [x] Implement an OutGauge speed logger.
- [x] Generate speed logs and plots.
- [x] Organize modeling sources, runtime assets, screenshots, and tools.
- [ ] Restore and verify the saved scene’s intended visibility.
- [ ] Resolve material dependencies and remove unused release assets.
- [ ] Document experiment conditions and trial procedures.
- [ ] Validate recording timing and sampling behavior.
- [ ] Document tested software versions.
- [ ] Prepare an independent map namespace and metadata.
- [ ] Test an installable package in a clean user profile.
- [ ] Complete attribution and licensing review before public release.

---

<div align="center">

**PBL5 · Speed Perception**


Maintained by [Tomyforcoding](https://github.com/Tomyforcoding)

</div>
