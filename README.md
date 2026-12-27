# RunCat Runners

[繁體中文](README.zh-Hant.md)

Original animated animals for the macOS menu bar, made for [RunCat Neo](https://github.com/runcat-dev/RunCatNeo).

## American Woodcock

Inspired by the American woodcock's characteristic rocking walk: alternate steps, plant the foot, lower and shift the body, then rise again. No jumping.

**Start with Classic Smooth or Rounded** for a smoother walk, or choose Pixel/Storybook for the longer very-slow cycle.

| Preview | Edition | Download |
| --- | --- | --- |
| ![Classic smooth woodcock](runners/american-woodcock/previews/american-woodcock-classic-smooth.gif) | Classic · Smooth (16 frames) | [ZIP](runners/american-woodcock/downloads/american-woodcock-classic-smooth.zip?raw=true) |
| ![Rounded woodcock](runners/american-woodcock/previews/american-woodcock-rounded.gif) | Rounded · Gallery (16 frames) | [ZIP](runners/american-woodcock/downloads/american-woodcock-rounded.zip?raw=true) |
| ![Pixel woodcock](runners/american-woodcock/previews/american-woodcock-pixel.gif) | Pixel art · Very slow (24 frames) | [ZIP](runners/american-woodcock/downloads/american-woodcock-pixel.zip?raw=true) |
| ![Storybook woodcock](runners/american-woodcock/previews/american-woodcock-storybook.gif) | Storybook · Very slow (24 frames) | [ZIP](runners/american-woodcock/downloads/american-woodcock-storybook.zip?raw=true) |

The previews are enlarged 4× and run at fixed demonstration speeds. Actual playback in RunCat Neo depends on CPU usage and app behavior.

## Installation

1. Download a runner ZIP from the table (do not unzip it).
2. Open RunCat Neo and find its custom runner import control.
3. Select the downloaded ZIP, then select the imported runner.

This collection is made for RunCat Neo's custom-runner ZIP format. It does not modify the app itself.

## Animation specs

- Transparent, non-interlaced PNG frames: 68 × 36 px for Rounded (the official Gallery version); 66 × 36 px for the other editions.
- Classic Smooth and Rounded have 16 distinct poses per cycle (eight per leg).
- Pixel and Storybook retain eight original poses, repeated three times for a 24-frame cycle.
- The 16-frame editions add intermediate rocking poses; the pixel edition uses a 33 × 18 logical pixel grid at 2× scale.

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
