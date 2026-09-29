import hashlib
import json
from collections import Counter
from pathlib import Path
import re
import zipfile

root=Path(__file__).resolve().parent
bundle=json.loads((root/"evidence.json").read_text())
papers=bundle["primary_studies"]
datasets=bundle["dataset_resources"]
extra=bundle["other_screening_records"]
pids={p["id"] for p in papers}
dids={d["id"] for d in datasets}
all_ids=[p["id"] for p in papers]+[d["id"] for d in datasets]+[r["id"] for r in extra]
assert len(all_ids)==len(set(all_ids)), "Duplicate IDs"
for p in papers:
    assert set(p["dataset_ids"]) <= dids
    for did in p["dataset_ids"]:
        assert p["id"] in next(d for d in datasets if d["id"]==did)["included_study_ids"]
for d in datasets:
    assert d["included_study_ids"] and set(d["included_study_ids"]) <= pids
bib=(root/"primary_studies.bib").read_text()
assert set(re.findall(r"@misc\{(P\d+),",bib))==pids
manifest=json.loads((root/"download_manifest.json").read_text())
assert len(manifest)==13
for f in manifest:
    assert f["status"]=="downloaded", f
    data=(root/f["file"]).read_bytes()
    assert data.startswith(b"%PDF-")
    assert len(data)==f["bytes"]
    assert hashlib.sha256(data).hexdigest()==f["sha256"]
assert all(not d["raw_data_downloaded"] for d in datasets)
result={"checked_on":"2026-09-27","primary_studies":len(papers),"dataset_resources":len(datasets),
        "other_decisions":dict(Counter(r["decision"] for r in extra)),
        "public_pdfs":len(manifest),"bidirectional_paper_dataset_links":"pass",
        "unique_ids":"pass","bibtex_keys":"pass","pdf_signatures_sizes_sha256":"pass",
        "limits":"Structural checks only; not independent review or experiment reproduction"}
(root/"VALIDATION.json").write_text(json.dumps(result,indent=2)+"\n")
archive=root.parent/"P1_Literature_and_Dataset_Evidence_Pack.zip"
with zipfile.ZipFile(archive,"w",compression=zipfile.ZIP_DEFLATED) as z:
    for path in sorted(root.rglob("*")):
        if path.is_file():
            z.write(path,Path("P1_evidence")/path.relative_to(root))
print(json.dumps(result,indent=2))
print("Archive:",archive)
print("Archive bytes:",archive.stat().st_size)

