#!/usr/bin/env python3
"""Build and validate RunCat Neo runner ZIPs and looping README GIFs.

Source pose PNGs are canonical; SVG companions are editable artwork.
Builds do not regenerate or resample the actual runner sprites.
"""
import argparse
import io
import json
import re
import zipfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = {"en", "de", "es", "fr", "ja", "ko", "ru", "vi", "zh-Hans", "zh-Hant"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_pose(path, size):
    data = path.read_bytes()
    require(data[:8] == b"\x89PNG\r\n\x1a\n" and data[28] == 0, f"{path}: expected non-interlaced PNG")
    with Image.open(io.BytesIO(data)) as im:
        im.load()
        require(im.format == "PNG" and im.size == size and im.mode == "RGBA",
                f"{path}: expected {size[0]}×{size[1]} RGBA PNG")
        require(im.getchannel("A").getextrema() == (0, 255), f"{path}: missing transparent or opaque pixels")
    return data


def preview_images(poses, size):
    result = []
    for data in poses:
        with Image.open(io.BytesIO(data)) as image:
            rgba = image.convert("RGBA").resize((size[0] * 4, size[1] * 4), Image.Resampling.NEAREST)
            bg = Image.new("RGBA", rgba.size, "#F6F2EA")
            result.append(Image.alpha_composite(bg, rgba).convert("RGB"))
    return result


def write_zip(path, members):
    # Fixed entry order, timestamps and permissions for repeatable builds.
    with zipfile.ZipFile(path, "w") as archive:
        for name, payload in members.items():
            entry = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, payload, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def validate_zip(path, members):
    with zipfile.ZipFile(path) as archive:
        require(archive.testzip() is None, f"{path}: CRC check failed")
        require(archive.namelist() == list(members), f"{path}: unexpected ZIP members or order")
        for name, payload in members.items():
            require(archive.read(name) == payload, f"{path}: {name} differs from source")


def validate_gif(path, size, count, delay):
    with Image.open(path) as im:
        require(im.format == "GIF" and im.size == (size[0] * 4, size[1] * 4),
                f"{path}: wrong preview format or dimensions")
        require(im.n_frames == count and im.info.get("loop") == 0, f"{path}: wrong frame count or loop")
        for i in range(count):
            im.seek(i)
            im.load()
            require(im.info.get("duration") == delay, f"{path}: wrong duration at frame {i}")


def process(config_path, check_only):
    folder = config_path.parent
    config = json.loads(config_path.read_text(encoding="utf-8"))
    require(config["id"] == folder.name and SLUG.fullmatch(config["id"]), f"{config_path}: invalid id")
    require(isinstance(config["author"], str) and config["author"].strip(), f"{config_path}: missing author")
    require(config["type"] == "color", f"{config_path}: this builder expects color runners")
    size = (config["width"], config["height"])
    require(10 <= size[0] <= 100 and size[1] == 36, f"{config_path}: invalid dimensions")
    count = config["unique_poses"]
    seen = set()
    downloads = folder / "downloads"
    previews = folder / "previews"
    if not check_only:
        downloads.mkdir(exist_ok=True)
        previews.mkdir(exist_ok=True)
    for edition in config["editions"]:
        size = (edition.get("width", config["width"]), config["height"])
        require(10 <= size[0] <= 100 and size[1] == 36, f"{config_path}: invalid edition dimensions")
        count = edition.get("unique_poses", config["unique_poses"])
        slug, style, repeat = edition["id"], edition["style"], edition["repeat"]
        require(SLUG.fullmatch(slug) and slug not in seen and SLUG.fullmatch(style),
                f"{config_path}: invalid or duplicate edition")
        seen.add(slug)
        require(isinstance(repeat, int) and repeat >= 1 and 2 <= count * repeat <= 30,
                f"{slug}: frame count must be between 2 and 30")
        require(set(edition["displayName"]) == LANGUAGES and all(edition["displayName"].values()),
                f"{slug}: missing localized names")
        poses = [read_pose(folder / "source" / style / f"pose-{i}.png", size) for i in range(count)]
        require(len(set(poses)) == count, f"{slug}: expected distinct source poses")
        meta = {"author": config["author"], "displayName": edition["displayName"],
                "type": config["type"], "tags": config["tags"]}
        members = {"metadata.json": (json.dumps(meta, ensure_ascii=False, indent=2) + "\n").encode("utf-8")}
        for i in range(count * repeat):
            members[f"frames/{slug}-frame-{i}.png"] = poses[i // repeat]
        zip_path = downloads / f"{slug}.zip"
        gif_path = previews / f"{slug}.gif"
        delay = edition.get("preview_slot_ms", config["preview_slot_ms"]) * repeat
        require(delay > 0 and delay % 10 == 0, f"{slug}: GIF delay must be a multiple of 10 ms")
        if not check_only:
            write_zip(zip_path, members)
            frames = preview_images(poses, size)
            frames[0].save(gif_path, save_all=True, append_images=frames[1:],
                           duration=delay, loop=0, disposal=2, optimize=False)
        validate_zip(zip_path, members)
        validate_gif(gif_path, size, count, delay)
        print(f"OK {slug}: {count * repeat} PNG slots; {count} poses; {size[0]}×{size[1]}; preview {delay} ms/pose")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate existing ZIPs/GIFs without rewriting them.")
    args = parser.parse_args()
    configs = sorted((ROOT / "runners").glob("*/runner.json"))
    require(bool(configs), "No runners found")
    for config_path in configs:
        process(config_path, args.check)


if __name__ == "__main__":
    main()
