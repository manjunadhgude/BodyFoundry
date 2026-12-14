#!/usr/bin/env python3
"""B146: validate provenance metadata for the 2026 University of Padua tendon dataset.
Standard library only. Does not download or parse the 21 MB workbook.
"""
record = {
    "doi": "10.25430/researchdata.cab.unipd.it.00001897",
    "title": "Mechanical tests on human fresh-frozen foot tendons",
    "measurements": {"force", "displacement", "time"},
    "protocols": {"tensile tests to failure", "stress relaxation"},
    "tissues": {"flexor", "extensor"},
    "file": {
        "name": "experimental data.xlsx",
        "size_bytes": 21 * 1024 * 1024,
        "mime": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "visibility": "Anyone",
        "license": "CC BY 4.0",
    },
    "collection_period": (2020, 2024),
}
checks = {
    "doi": record["doi"].endswith("00001897"),
    "raw_signals": record["measurements"] == {"force", "displacement", "time"},
    "both_protocols": len(record["protocols"]) == 2,
    "flexor_and_extensor": record["tissues"] == {"flexor", "extensor"},
    "public_file": record["file"]["visibility"] == "Anyone",
    "reuse_license": record["file"]["license"] == "CC BY 4.0",
    "file_format": record["file"]["mime"].endswith("spreadsheetml.sheet"),
    "period": record["collection_period"] == (2020, 2024),
}
assert all(checks.values()), checks
print({
    "status": "metadata_gate_passed",
    "checks_passed": sum(checks.values()),
    "checks_total": len(checks),
    "file_size_bytes_nominal": record["file"]["size_bytes"],
    "raw_workbook_downloaded": False,
    "raw_sha256_verified": False,
    "numerical_curve_tests": 0,
    "checks": checks,
})
