#!/usr/bin/env python3
"""Publish dol_pwd.duckdb to Nason/dol-pwd-database (registry id: dol-pwd).

Uses datapond-build ``publish_release``: fail-closed physical inventory,
both-reader (Python + R) checks on the exact file before upload, data +
dictionary + release manifest in one commit, card pinned to that immutable
revision, every uploaded file content-verified at the final revision. The
release-manifest dataset id is exactly ``dol-pwd`` (enforced by card.yaml and
datapond-build's repo-style-id rejection).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, "/home/inason/datapond-maintenance/datapond-build/src")
import datapond_build.publish as pub  # noqa: E402


def main() -> int:
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--db", default=str(here / "data" / "dol_pwd.duckdb"))
    ap.add_argument("--out", default=str(here), help="the --out directory of the build")
    args = ap.parse_args()
    out = Path(args.out)
    spec = pub.load_card_spec(here / "card.yaml")
    source_manifest = json.loads((here / "evidence" / "source-manifest.json").read_text())
    build_receipt = json.loads((out / "evidence" / "build-receipt.json").read_text())
    result = pub.publish_release(
        args.db, spec,
        dictionary_path=out / "DICTIONARY.md",
        dataset_id="dol-pwd",
        sources=source_manifest,
        coverage=source_manifest["coverage"],
        build=build_receipt,
        changelog_path=here / "CHANGELOG.md",
        builder_dir=here,
        manifest_out=out / "evidence" / "release-manifest.json",
    )
    print(f"verified revision: {result.revision}")
    print(f"data revision:     {result.data_revision}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
