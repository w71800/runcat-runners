# RunCat Runners

[繁體中文](README.zh-Hant.md)

Original animated animals for the macOS menu bar, made for [RunCat Neo](https://github.com/runcat-dev/RunCatNeo).

## American Woodcock

Inspired by the American woodcock's characteristic rocking walk: alternate steps, plant the foot, lower and shift the body, then rise again. No jumping.

**Choose your favorite illustration style.** Classic, Rounded Ground, Pixel and Storybook feature synchronized moving ground; Rounded Gallery preserves the original official animation.

| Preview | Edition | Download |
| --- | --- | --- |
| ![Classic smooth woodcock](runners/american-woodcock/previews/american-woodcock-classic-smooth.gif) | Classic · Ground (16 frames) | [ZIP](runners/american-woodcock/downloads/american-woodcock-classic-smooth.zip?raw=true) |
| ![Rounded woodcock](runners/american-woodcock/previews/american-woodcock-rounded.gif) | Rounded · Gallery (16 frames) | [ZIP](runners/american-woodcock/downloads/american-woodcock-rounded.zip?raw=true) |
| ![Rounded woodcock with moving ground](runners/american-woodcock/previews/american-woodcock-rounded-ground.gif) | Rounded · Ground (16 frames) | [ZIP](runners/american-woodcock/downloads/american-woodcock-rounded-ground.zip?raw=true) |
| ![Pixel woodcock](runners/american-woodcock/previews/american-woodcock-pixel.gif) | Pixel art · Ground (16 frames) | [ZIP](runners/american-woodcock/downloads/american-woodcock-pixel.zip?raw=true) |
| ![Storybook woodcock](runners/american-woodcock/previews/american-woodcock-storybook.gif) | Storybook · Ground (16 frames) | [ZIP](runners/american-woodcock/downloads/american-woodcock-storybook.zip?raw=true) |

The previews are enlarged 4× and run at fixed demonstration speeds. Actual playback in RunCat Neo depends on CPU usage and app behavior.

## Installation

1. Download a runner ZIP from the table (do not unzip it).
2. Open RunCat Neo and find its custom runner import control.
3. Select the downloaded ZIP, then select the imported runner.

This collection is made for RunCat Neo's custom-runner ZIP format. It does not modify the app itself.

## Animation specs

- Transparent, non-interlaced PNGs: Classic 65 × 36, Pixel 62 × 36, Storybook 65 × 36, both Rounded editions 68 × 36 px.
- All five editions use 16 distinct poses per cycle (eight per leg).
- Classic, Rounded Ground, Pixel and Storybook use moving ground synchronized with planted feet.
- Pixel uses a 31 × 18 logical pixel grid at 2× scale.

## Source and development

The individual SVG drawings and final PNG poses are in [source/](runners/american-woodcock/source/). The PNGs are the canonical packaging inputs. The configuration lives in [runner.json](runners/american-woodcock/runner.json).

Build the downloadable archives and matching GIF previews:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/build.py
python scripts/build.py --check
```

See [PUBLISHING.md](PUBLISHING.md) for release and maintenance instructions (Traditional Chinese).

## Credits and license

Motion concept, creative direction and iterative feedback by the project maintainer; artwork and packaging developed with ChatGPT assistance. The animation is an original illustrated interpretation of the bird's gait, not extracted video frames.

Distributed under the [Apache License 2.0](LICENSE).
Unofficial third-party runner collection; not affiliated with the RunCat development team.
