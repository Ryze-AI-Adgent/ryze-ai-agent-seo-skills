"""Render the comparison GIF with a local Chromium browser and Pillow."""

import argparse
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "assets/features/skill-and-ryze.html"
OUTPUT = SOURCE.with_suffix(".gif")
STATES = [(0, 500), (0.6, 1600), (2.2, 1600), (3.8, 1600), (5.4, 1700), (7.1, 3200)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", required=True, help="Path to Chrome, Edge, or Chromium.")
    parser.add_argument("--work-dir", required=True, type=Path, help="Directory for temporary screenshots.")
    parser.add_argument("--browser-arg", action="append", default=[], help="Extra browser flag. Repeat as needed.")
    args = parser.parse_args()
    args.work_dir.mkdir(parents=True, exist_ok=True)

    frames = []
    with TemporaryDirectory(dir=args.work_dir.resolve()) as directory:
        work = Path(directory)
        for index, (time, _) in enumerate(STATES):
            screenshot = work / f"{index:03d}.png"
            subprocess.run(
                [
                    args.browser, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--disable-background-networking", "--no-first-run", "--no-default-browser-check",
                    f"--user-data-dir={work / 'browser'}", "--window-size=1280,640",
                    *args.browser_arg,
                    f"--screenshot={screenshot}", f"{SOURCE.as_uri()}?frame={index}#t={time}",
                ],
                check=True,
                timeout=30,
            )
            with Image.open(screenshot) as frame:
                if frame.size != (1280, 640):
                    raise ValueError(f"Unexpected screenshot size: {frame.size}")
                frames.append(frame.convert("RGB"))

    palette = frames[-1].quantize(colors=255)
    gif_frames = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
    gif_frames[0].save(
        OUTPUT,
        save_all=True,
        append_images=gif_frames[1:],
        duration=[duration for _, duration in STATES],
        loop=0,
        optimize=True,
    )


if __name__ == "__main__":
    main()
