#!/usr/bin/env python3
"""Render an OniBlends vertical Short from a JSON manifest using FFmpeg.

Supported scene assets: still images and video files. No third-party Python packages.
The script never publishes content.
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def die(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def run(command: list[str]) -> None:
    print("+", subprocess.list2cmdline(command))
    subprocess.run(command, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, help="Short JSON manifest")
    parser.add_argument("--output", help="Output MP4 path (default: produccion/salidas/<id>.mp4)")
    args = parser.parse_args()

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        die("ffmpeg was not found on PATH. Open a new CMD after configuring FFmpeg.")
    manifest_path = Path(args.manifest).resolve()
    if not manifest_path.is_file():
        die(f"Manifest not found: {manifest_path}")
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        die(f"Could not read manifest: {exc}")

    fmt = data.get("format", {})
    width, height = fmt.get("width", 1080), fmt.get("height", 1920)
    fps = fmt.get("fps", 30)
    if (width, height) != (1080, 1920):
        die("This first renderer supports only 1080x1920 vertical output.")
    scenes = data.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        die("Manifest must contain a non-empty scenes array.")

    output = Path(args.output) if args.output else Path("produccion/salidas") / f"{data.get('id', 'short')}.mp4"
    if not output.is_absolute():
        output = (Path.cwd() / output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    voice = data.get("voice", {}).get("audio_file")
    music = data.get("music", {}).get("audio_file")
    subtitles = data.get("subtitles", {}).get("file")
    for label, value in (("voice audio", voice), ("music audio", music), ("subtitle file", subtitles)):
        if value and not (manifest_path.parent / value).is_file() and not Path(value).is_file():
            die(f"{label} not found: {value}")

    resolved_scenes = []
    for number, scene in enumerate(scenes, start=1):
        asset = scene.get("visual_asset")
        if not asset:
            die(f"Scene {number} has no visual_asset. Add an image or video path to the manifest.")
        asset_path = Path(asset)
        if not asset_path.is_absolute():
            asset_path = (manifest_path.parent / asset_path).resolve()
        if not asset_path.is_file():
            die(f"Scene {number} asset not found: {asset_path}")
        try:
            duration = float(scene["duration_seconds"])
        except (KeyError, TypeError, ValueError):
            die(f"Scene {number} has an invalid duration_seconds.")
        if duration <= 0:
            die(f"Scene {number} duration must be greater than zero.")
        resolved_scenes.append((asset_path, duration))

    with tempfile.TemporaryDirectory(prefix="oniblends_") as temp_dir:
        temp = Path(temp_dir)
        segments = []
        for index, (asset, duration) in enumerate(resolved_scenes, start=1):
            segment = temp / f"scene_{index:03d}.mp4"
            is_image = asset.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
            cmd = [ffmpeg, "-y"]
            if is_image:
                cmd += ["-loop", "1", "-framerate", str(fps), "-i", str(asset)]
            else:
                cmd += ["-stream_loop", "-1", "-i", str(asset)]
            vf = (
                f"scale={width}:{height}:force_original_aspect_ratio=increase,"
                f"crop={width}:{height},fps={fps},setsar=1,format=yuv420p"
            )
            cmd += ["-t", f"{duration:.3f}", "-vf", vf, "-an",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-movflags", "+faststart", str(segment)]
            run(cmd)
            segments.append(segment)

        concat_file = temp / "concat.txt"
        concat_file.write_text(
            "".join(f"file '{p.as_posix()}'\n" for p in segments), encoding="utf-8"
        )
        silent_video = temp / "video.mp4"
        run([ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
             "-c", "copy", str(silent_video)])

        cmd = [ffmpeg, "-y", "-i", str(silent_video)]
        voice_path = None
        if voice:
            voice_path = Path(voice)
            if not voice_path.is_absolute():
                candidate = (manifest_path.parent / voice_path).resolve()
                voice_path = candidate if candidate.is_file() else voice_path.resolve()
            cmd += ["-i", str(voice_path)]
        music_path = None
        if music:
            music_path = Path(music)
            if not music_path.is_absolute():
                candidate = (manifest_path.parent / music_path).resolve()
                music_path = candidate if candidate.is_file() else music_path.resolve()
            cmd += ["-stream_loop", "-1", "-i", str(music_path)]

        audio_inputs = []
        if voice:
            audio_inputs.append("[1:a]volume=1.0[voice]")
        if music:
            music_index = 2 if voice else 1
            audio_inputs.append(f"[{music_index}:a]volume=0.12[music]")
        if voice and music:
            filter_complex = ";".join(audio_inputs) + ";[voice][music]amix=inputs=2:duration=first:dropout_transition=2[aout]"
            cmd += ["-filter_complex", filter_complex, "-map", "0:v:0", "-map", "[aout]"]
        elif voice:
            cmd += ["-map", "0:v:0", "-map", "1:a:0"]
        elif music:
            cmd += ["-map", "0:v:0", "-map", "1:a:0"]
        else:
            cmd += ["-map", "0:v:0"]

        if subtitles:
            subtitle_path = Path(subtitles)
            if not subtitle_path.is_absolute():
                candidate = (manifest_path.parent / subtitle_path).resolve()
                subtitle_path = candidate if candidate.is_file() else subtitle_path.resolve()
            # Escape Windows drive colon and backslashes for FFmpeg's subtitles filter.
            escaped = str(subtitle_path).replace("\\", "/").replace(":", r"\:")
            cmd += ["-vf", f"subtitles='{escaped}'"]
        cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", "-shortest", str(output)]
        run(cmd)

    print(f"\nOK: rendered {output}")
    print("Review the MP4 manually before publishing. This script does not publish.")


if __name__ == "__main__":
    main()
