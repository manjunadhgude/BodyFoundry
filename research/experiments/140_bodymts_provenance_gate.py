#!/usr/bin/env python3
"""B140 metadata-only provenance gate for BodyMTS; no video data downloaded."""
import json

repo = {
    "name": "Privcy/mts-squats-deadlifts",
    "commit": "ac6835a5759c7ae46d8861e29dd41deaa3dbb7c4",
    "commit_date": "2026-10-07T07:40:15Z",
    "public": True,
    "github_license_spdx": None,
    "requirements_txt": False,
    "raw_video_files_in_inspected_data_tree": 0,
    "data_tree": ["data/rtmpose/DS/.DS_Store"],
    "reported_repetitions": 1905,
    "reported_participants": 14,
    "reported_exercise_variants": 5,
    "reported_reviewers": 2,
    "reported_reviewer_qualification": "licensed physical therapists (README claim)",
    "reported_cohens_kappa": 0.694,
    "reported_raw_agreement": 0.85,
    "reported_split": [0.80, 0.10, 0.10],
    "subject_grouped_split_documented": False,
    "raw_video_access_path_documented": False,
}
checks = {
    "repository_public": repo["public"],
    "license_identified": repo["github_license_spdx"] is not None,
    "dependency_lock_or_requirements_present": repo["requirements_txt"],
    "raw_videos_present_in_inspected_data_tree": repo["raw_video_files_in_inspected_data_tree"] > 0,
    "subject_independent_split_documented": repo["subject_grouped_split_documented"],
    "raw_video_download_path_documented": repo["raw_video_access_path_documented"],
    "two_reviewer_claim_present": repo["reported_reviewers"] == 2,
    "interrater_statistic_present": repo["reported_cohens_kappa"] is not None,
}
result = {
    "audit": "B140 BodyMTS metadata and reproducibility gate",
    "scope": "Repository metadata, README claims and inspected data directory only; no raw participant video downloaded or evaluated.",
    "repository": repo,
    "checks": checks,
    "passed": sum(checks.values()),
    "failed_or_unverified": [k for k,v in checks.items() if not v],
    "decision": "NOT CLEARED for BodyFoundry data ingestion or model benchmarking. Public source code does not establish dataset redistribution rights; no GitHub licence, raw videos in inspected data tree, dependency lock, or subject-grouped split evidence.",
}
assert result["passed"] == 3, result
assert len(result["failed_or_unverified"]) == 5
print(json.dumps(result, indent=2))
