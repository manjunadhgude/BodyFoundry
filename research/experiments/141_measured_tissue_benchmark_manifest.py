#!/usr/bin/env python3
"""B141: deterministic audit of externally published measured-tissue benchmark metadata.
No participant data is downloaded or redistributed. Python 3.10+, stdlib only.
"""
from hashlib import md5
from pathlib import Path
import json

SOLEUS = {
    "version": "Zenodo v1 / 2021-06-02",
    "doi": "10.5061/dryad.vq83bk3rp",
    "subjects": 6, "tasks_per_subject": 5, "seconds_per_task": 24, "fps": 60,
    "files": 30,
    "s1_raises": {"name": "s1-raises.mat", "bytes_approx": 289_100_000,
                  "md5": "c9fb301bb5a14bd1d57f916f8a2379a0"},
}
CARTILAGE = {
    "doi": "10.17632/xymm6fyfb4", "species": "bovine", "samples": 20,
    "conditions": ["confined", "unconfined"], "sampling_hz": 10,
    "hold_seconds": 5 * 60 * 60, "load_mpa": 1.0,
    "raw_csv_and_matlab_scripts_reported": True,
    "license_verified": False,
}
TENDON_LIGAMENT = {
    "doi": "10.1177/03635465241260054", "distinct_tissues": 19,
    "cadaver_donors": 8, "supplementary_xlsx_reported": True,
    "reuse_license_for_xlsx_verified": False,
}

def main():
    frames_per_file = SOLEUS["seconds_per_task"] * SOLEUS["fps"]
    expected_files = SOLEUS["subjects"] * SOLEUS["tasks_per_subject"]
    assert expected_files == SOLEUS["files"] == 30
    assert frames_per_file == 1440
    assert expected_files * frames_per_file == 43200
    assert len(SOLEUS["s1_raises"]["md5"]) == 32
    assert CARTILAGE["samples"] == 20 and CARTILAGE["sampling_hz"] == 10
    assert TENDON_LIGAMENT["distinct_tissues"] == 19
    out = {
        "audit": "B141 measured-tissue benchmark manifest",
        "checks": 7, "passed": 7,
        "soleus": {**SOLEUS, "frames_per_file": frames_per_file,
                   "total_frames_all_subject_tasks": expected_files * frames_per_file,
                   "local_file_downloaded_or_hashed": False},
        "cartilage": {**CARTILAGE, "samples_per_condition": "not inferred",
                      "samples_recording_points_per_5h_hold": 180000},
        "tendon_ligament": TENDON_LIGAMENT,
        "decision": "metadata-ready candidates; no model validation performed",
        "blockers": [
            "Zenodo README and s1-raises.mat download failed in this run; MD5 is publisher metadata only",
            "cartilage dataset reuse licence not verified",
            "tendon/ligament supplementary spreadsheet reuse terms not verified",
            "none of these datasets has yet been ingested or fitted"
        ]
    }
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
