#!/usr/bin/env python3
"""Render starplot-art sky fields containing the proposed Badger asterism.

The three Badger files in ./data use the same per-constellation layout as
starplot-art's own data:

    badger.json         constellation lines + 3 image anchors
    badger-stars.json   the eight HIP stars (J2000)
    badger.png          640x464 RGBA illustration

Two images are produced:

    badger_field.png    wide field: Badger + complete Orion and Gemini
    badger_only.png     close-up: only the Badger, its lines and 5-degree field

The script temporarily copies the three files into a starplot-art checkout,
adds "Bad": "badger" to its catalog, renders, then restores the catalog.
Pass --keep-data to leave the Badger files and catalog entry in the checkout.

PNG export uses StarPlot's Cairo backend. On macOS with Homebrew cairo:

    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib \
      python3 starplot-art/render_badger_field.py

Without cairo the script still writes the SVG versions.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
FILES = ("badger.json", "badger-stars.json", "badger.png")


def parse_args() -> argparse.Namespace:
    default_home = Path.home() / "Documents" / "GitHub" / "starplot-art"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--starplot-art",
        default=str(default_home),
        help="Path to a starplot-art checkout (default: %(default)s)",
    )
    parser.add_argument(
        "--out",
        default=str(HERE / "badger_field.png"),
        help="Wide-field PNG (a matching .svg is written too)",
    )
    parser.add_argument(
        "--out-solo",
        default=str(HERE / "badger_only.png"),
        help="Badger-only PNG (a matching .svg is written too)",
    )
    parser.add_argument(
        "--keep-data",
        action="store_true",
        help="Leave the three Badger files and catalog entry in the checkout",
    )
    return parser.parse_args()


def install_data(home: Path) -> tuple[Path, bytes]:
    data_dir = home / "src" / "starplot_art" / "data"
    if not (home / "constellation_art.py").exists() or not data_dir.exists():
        raise SystemExit(f"Not a starplot-art checkout: {home}")

    for name in FILES:
        source = DATA / name
        if not source.exists():
            raise SystemExit(f"Missing kit file: {source}")
        shutil.copy2(source, data_dir / name)

    catalog = data_dir / "catalog.json"
    original = catalog.read_bytes()
    mapping = json.loads(original)
    mapping["Bad"] = "badger"
    catalog.write_text(json.dumps(mapping, indent=2, ensure_ascii=False) + "\n")
    return catalog, original


def load_badger_polylines() -> list[list[tuple[float, float]]]:
    meta = json.loads((DATA / "badger.json").read_text(encoding="utf-8"))
    stars = {
        star["hip"]: (star["ra"], star["dec"])
        for star in json.loads(
            (DATA / "badger-stars.json").read_text(encoding="utf-8")
        )["stars"]
    }
    return [[stars[hip] for hip in line] for line in meta["lines"]]


def add_badger_lines(plot, polylines, width: float) -> None:
    from starplot.styles.elements import LineStyle, PathStyle

    style = PathStyle(
        line=LineStyle(
            width=width,
            stroke="#8a4a10",
            dash_array="solid",
            opacity=1.0,
            zorder=6,
        )
    )
    for coords in polylines:
        plot.line(coordinates=coords, style=style)


def add_badger_stars(plot, polylines, size: float) -> None:
    from starplot.styles.elements import MarkerStyle, ObjectStyle

    style = ObjectStyle(
        marker=MarkerStyle(
            fill="#f0c069",
            stroke="#5b3510",
            stroke_width=1.3,
            symbol="circle",
            size=size,
            opacity=1.0,
            zorder=8,
        )
    )
    seen = set()
    for line in polylines:
        for ra, dec in line:
            key = (round(ra, 8), round(dec, 8))
            if key in seen:
                continue
            seen.add(key)
            plot.marker(ra, dec, style=style)


def small_circle(ra0: float, dec0: float, radius: float, n: int = 180):
    """Approximate a small circle on the sky, for the 5-degree field."""
    points = []
    for i in range(n + 1):
        t = 2 * math.pi * i / n
        dec = dec0 + radius * math.sin(t)
        ra = ra0 + radius * math.cos(t) / math.cos(math.radians(dec0))
        points.append((ra, dec))
    return points


def export(plot, png_path: Path) -> None:
    png_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path = png_path.with_suffix(".svg")
    try:
        plot.export(str(png_path))
        print(f"wrote {png_path}")
    except OSError as exc:
        print(f"PNG export unavailable ({exc}); writing SVG only", file=sys.stderr)
    plot.export(str(svg_path))
    print(f"wrote {svg_path}")


def base_style():
    from starplot.styles import PlotStyle, extensions

    style = PlotStyle().extend(extensions.BLUE_MEDIUM, extensions.MAP)
    style.figure.padding = 40
    return style


def render_wide(home: Path, png_path: Path, polylines) -> None:
    from starplot import Miller, _
    from starplot.styles.elements import LabelStyle
    from constellation_art import ArtConfig, MapPlot

    plot = MapPlot(
        projection=Miller(),
        ra_min=54,
        ra_max=117,
        dec_min=-15.2,
        dec_max=26,
        style=base_style(),
        resolution=3200,
        autoscale=True,
        art=ArtConfig(
            constellations=("Bad",),
            color="#7a4a1e",
            opacity=0.86,
        ),
    )

    plot.gridlines()
    # Monoceros is deliberately omitted: the Badger replaces its modern figure.
    plot.constellations(where=[_.iau_id != "mon"])
    plot.constellation_borders()
    add_badger_lines(plot, polylines, width=8.0)
    plot.stars(
        where=[_.magnitude < 8],
        bayer_labels=True,
        where_labels=[_.magnitude < 5],
    )
    add_badger_stars(plot, polylines, size=26)
    plot.open_clusters(
        where=[(_.magnitude < 9) | (_.magnitude.isnull())],
        where_labels=[False],
        where_true_size=[_.size > 1],
    )
    plot.nebula(where=[(_.magnitude < 9) | (_.magnitude.isnull())])
    plot.constellation_labels()
    plot.text(
        "BADGER",
        ra=100.4,
        dec=11.0,
        style=LabelStyle(
            font_size=40,
            fill="#6b3f16",
            anchor_point="center",
        ),
    )
    plot.milky_way()
    plot.ecliptic()
    export(plot, png_path)


def render_solo(home: Path, png_path: Path, polylines) -> None:
    from starplot import Miller, _
    from starplot.styles.elements import LabelStyle, LineStyle, PathStyle
    from constellation_art import ArtConfig, MapPlot

    plot = MapPlot(
        projection=Miller(),
        ra_min=96.2,
        ra_max=103.8,
        dec_min=4.6,
        dec_max=11.4,
        style=base_style(),
        resolution=2400,
        autoscale=True,
        art=ArtConfig(
            constellations=("Bad",),
            color="#7a4a1e",
            opacity=0.9,
        ),
    )

    plot.gridlines()
    add_badger_lines(plot, polylines, width=7.0)
    plot.stars(where=[_.magnitude < 9], where_labels=[False])
    add_badger_stars(plot, polylines, size=38)
    plot.open_clusters(
        where=[(_.magnitude < 10) | (_.magnitude.isnull())],
        where_labels=[False],
        where_true_size=[_.size > 1],
    )
    plot.nebula(where=[(_.magnitude < 10) | (_.magnitude.isnull())])
    plot.line(
        coordinates=small_circle(100.0, 8.0, 2.5),
        style=PathStyle(
            line=LineStyle(
                width=1.4,
                stroke="#1c6f7d",
                dash_array="dashed",
                opacity=0.55,
            )
        ),
    )
    plot.text(
        "BADGER",
        ra=100.4,
        dec=10.75,
        style=LabelStyle(
            font_size=80,
            fill="#6b3f16",
            anchor_point="center",
        ),
    )
    plot.milky_way()
    export(plot, png_path)


def main() -> None:
    args = parse_args()
    home = Path(args.starplot_art).expanduser().resolve()
    out_path = Path(args.out).expanduser().resolve()
    solo_path = Path(args.out_solo).expanduser().resolve()

    # StarPlot downloads its big-sky catalogs into the current directory.
    # Keep them in a local cache instead of the project root.
    cache_dir = HERE / ".cache"
    cache_dir.mkdir(exist_ok=True)
    os.chdir(cache_dir)

    catalog, original = install_data(home)
    try:
        sys.path.insert(0, str(home))
        polylines = load_badger_polylines()
        render_wide(home, out_path, polylines)
        render_solo(home, solo_path, polylines)
    finally:
        if not args.keep_data:
            catalog.write_bytes(original)
            for name in FILES:
                (home / "src" / "starplot_art" / "data" / name).unlink(missing_ok=True)


if __name__ == "__main__":
    main()
