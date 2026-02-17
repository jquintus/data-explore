#!/usr/bin/env python3
from __future__ import annotations

import argparse
import datetime as _dt
import re
import shutil
from pathlib import Path


def _slugify(name: str) -> str:
    name = name.strip().lower()
    name = re.sub(r"[\s_]+", "-", name)
    name = re.sub(r"[^a-z0-9-]+", "", name)
    name = re.sub(r"-{2,}", "-", name).strip("-")
    if not name:
        raise ValueError("Folder name became empty after sanitizing. Pick a name with letters/numbers.")
    return name


def _repo_root() -> Path:
    # repo_root/scripts/new_csv_analysis.py -> repo_root
    return Path(__file__).resolve().parents[1]


def _unique_dir(base: Path) -> Path:
    if not base.exists():
        return base
    i = 2
    while True:
        candidate = Path(f"{base}-{i:02d}")
        if not candidate.exists():
            return candidate
        i += 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a new CSV analysis folder from the notebook template."
    )
    parser.add_argument(
        "name",
        help='Folder "topic" name (e.g. "warehouse-errors"). Date prefix is added automatically.',
    )
    parser.add_argument(
        "--dest-root",
        default="analyses",
        help='Destination root under repo (default: "analyses").',
    )
    parser.add_argument(
        "--template-dir",
        default="templates/csv-explore",
        help='Template directory under repo (default: "templates/csv-explore").',
    )
    parser.add_argument(
        "--date",
        default=None,
        help='Override date prefix (format: YYYY-MM). Default: today.',
    )
    args = parser.parse_args()

    repo = _repo_root()
    template_dir = (repo / args.template_dir).resolve()
    dest_root = (repo / args.dest_root).resolve()

    if args.date is None:
        date_prefix = _dt.date.today().strftime("%Y-%m")
    else:
        if not re.fullmatch(r"\d{4}-\d{2}", args.date):
            raise SystemExit('Invalid --date. Expected format "YYYY-MM".')
        date_prefix = args.date

    slug = _slugify(args.name)
    dest_dir = _unique_dir(dest_root / f"{date_prefix}-{slug}")

    if not template_dir.exists():
        raise SystemExit(f"Template dir not found: {template_dir}")

    notebook_src = template_dir / "explore.ipynb"
    csv_src = template_dir / "data.csv"
    if not notebook_src.exists():
        raise SystemExit(f"Missing template notebook: {notebook_src}")
    if not csv_src.exists():
        raise SystemExit(f"Missing template CSV: {csv_src}")

    dest_dir.mkdir(parents=True, exist_ok=False)
    shutil.copy2(notebook_src, dest_dir / "explore.ipynb")
    shutil.copy2(csv_src, dest_dir / "data.csv")

    print(f"Created: {dest_dir.relative_to(repo)}")
    print("")
    print("Next:")
    print(f'- Replace "{(dest_dir / "data.csv").relative_to(repo)}" with your export')
    print(f'- Open "{(dest_dir / "explore.ipynb").relative_to(repo)}" and Run All')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
