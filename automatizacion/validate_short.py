#!/usr/bin/env python3
"""Validate an OniBlends Short manifest using only the Python standard library."""
import argparse
import json
import sys
from pathlib import Path

REQUIRED_TOP = ("id", "title", "language", "format", "scenes")
REQUIRED_SCENE = ("duration_seconds", "narration", "visual_description")


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True, help="Path to a Short JSON manifest")
    args = parser.parse_args()

    path = Path(args.manifest)
    if not path.is_file():
        fail(f"Manifest not found: {path}")

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"Could not read valid JSON: {exc}")

    for key in REQUIRED_TOP:
        if key not in data:
            fail(f"Missing top-level field: {key}")

    if not isinstance(data["format"], dict):
        fail("'format' must be an object")
    if data["format"].get("aspect_ratio") != "9:16":
        fail("Short format must use aspect_ratio 9:16")
    if data["format"].get("width") != 1080 or data["format"].get("height") != 1920:
        fail("Master resolution must be 1080x1920")

    scenes = data["scenes"]
    if not isinstance(scenes, list) or not scenes:
        fail("'scenes' must be a non-empty array")

    total = 0.0
    for index, scene in enumerate(scenes, start=1):
        if not isinstance(scene, dict):
            fail(f"Scene {index} must be an object")
        for key in REQUIRED_SCENE:
            if not scene.get(key):
                fail(f"Scene {index} is missing '{key}'")
        try:
            duration = float(scene["duration_seconds"])
        except (TypeError, ValueError):
            fail(f"Scene {index} duration_seconds must be numeric")
        if duration <= 0:
            fail(f"Scene {index} duration_seconds must be greater than zero")
        total += duration

    print(f"OK: {data['id']} — {data['title']}")
    print(f"Scenes: {len(scenes)} | Planned duration: {total:.1f}s")
    print("Manifest structure is valid. Media rendering is not performed by this check.")


if __name__ == "__main__":
    main()
