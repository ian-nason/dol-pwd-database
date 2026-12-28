#!/usr/bin/env python3
"""Write evidence/source-manifest.json (source identities for the release manifest)."""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def main() -> int:
    lock = json.loads((HERE / "locks" / "source-lock.json").read_text())
    manifest = {
        "edition": "DOL OFLC public disclosure files, FY2026 Q4 + FY2025 Q4 (PW determinations, "
                   "PW Appendix A worksites, LCA worksites; FY-cumulative Q4 releases)",
        "dataset_page": "https://www.dol.gov/agencies/eta/foreign-labor/performance",
        "access_note": "All files served HTTP 200 to a plain client on 2026-12-23; sizes matched "
                       "Content-Length headers exactly before hashing. The six workbooks fetched again on "
                       "2026-12-28 had the same sizes and SHA-256 values.",
        "lock": {
            "path": "locks/source-lock.json",
            "derived_from": lock["derived_from"],
            "file_count": lock["file_count"],
            "total_bytes": lock["total_bytes"],
        },
        "source_files": lock["files"],
        "coverage": {"data_date_range": "FY2025-FY2026 (2024-10-01..2026-09-30; two FY-cumulative "
                                        "Q4 editions kept separately)"},
    }
    out = HERE / "evidence" / "source-manifest.json"
    out.write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    main()
