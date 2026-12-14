#!/usr/bin/env python3
"""B145: reproducible Mendeley Data V2 file-manifest acquisition.

Standard library only. Resolves published dataset file UUIDs and publisher
checksums before any large download. Does not redistribute source data.
Run: python research/experiments/145_mendeley_manifest_acquisition.py
"""
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

DATASET = "xymm6fyfb4"
VERSION = 2
BASE = "https://api.data.mendeley.com"

def request_json(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.mendeley-public-dataset.1+json",
        "User-Agent": "BodyFoundry-research/1.0",
    })
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

def validate_file_record(record):
    required = ("id", "filename")
    missing = [k for k in required if not record.get(k)]
    details = record.get("content_details") or {}
    if not details.get("sha256_hash"):
        missing.append("content_details.sha256_hash")
    if not (details.get("size") or record.get("size")):
        missing.append("content_details.size")
    return missing

def main():
    qs = urllib.parse.urlencode({"version": VERSION, "$limit": 100, "$start": 0})
    files_url = f"{BASE}/datasets/{DATASET}/files?{qs}"
    dataset_url = f"{BASE}/datasets/{DATASET}?version={VERSION}"
    try:
        metadata = request_json(dataset_url)
        files = request_json(files_url)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(json.dumps({
            "status": "acquisition_blocked", "dataset": DATASET,
            "version": VERSION, "files_url": files_url,
            "dataset_url": dataset_url, "error": str(exc),
            "note": "No raw data or checksum was obtained."
        }, indent=2))
        return 2
    records = files if isinstance(files, list) else files.get("files", files.get("results", []))
    audit = []
    for item in records:
        missing = validate_file_record(item)
        audit.append({
            "filename": item.get("filename"), "file_uuid": item.get("id"),
            "size": (item.get("content_details") or {}).get("size", item.get("size")),
            "sha256": (item.get("content_details") or {}).get("sha256_hash"),
            "missing_fields": missing,
        })
    result = {
        "status": "manifest_resolved", "dataset": DATASET, "version": VERSION,
        "doi": metadata.get("doi"), "data_licence": metadata.get("data_licence"),
        "file_count": len(audit), "files": audit,
        "download_route_template": BASE + "/datasets/" + DATASET +
            "/files/{file_uuid}/file_downloaded?version=" + str(VERSION),
        "warning": "Download URLs may redirect and expire; hash downloaded bytes locally."
    }
    print(json.dumps(result, indent=2))
    return 0 if audit and all(not x["missing_fields"] for x in audit) else 3

if __name__ == "__main__":
    sys.exit(main())
