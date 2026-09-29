"""Download public author manuscripts; never install or execute paper code."""
import concurrent.futures
import hashlib
import json
from pathlib import Path
import urllib.request

BASE = Path(__file__).resolve().parent
data = json.loads((BASE / "evidence.json").read_text())
out = BASE / "papers"
out.mkdir(exist_ok=True)
jobs = []
for p in data["primary_studies"]:
    url = "https://arxiv.org/pdf/" + p["arxiv_version"] if p["arxiv_version"] else p["fulltext_url"]
    jobs.append((p["id"], url))
jobs.append(("S01", "https://arxiv.org/pdf/2109.10114"))

def fetch(job):
    pid, url = job
    target = out / (pid + ".pdf")
    result = {"id": pid, "requested_url": url, "checked_on": "2026-09-27"}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "P1LiteratureCollection/1.0"})
        with urllib.request.urlopen(req, timeout=45) as response:
            content = response.read(30_000_001)
            result["resolved_url"] = response.url
        if not content.startswith(b"%PDF-"):
            raise ValueError("Response is not a PDF")
        if len(content) > 30_000_000:
            raise ValueError("Paper exceeds 30 MB download cap")
        target.write_bytes(content)
        result.update(status="downloaded", file="papers/" + target.name,
                      bytes=len(content), sha256=hashlib.sha256(content).hexdigest())
    except Exception as exc:
        result.update(status="not_downloaded", error=str(exc))
    return result

with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(fetch, jobs))
(BASE / "download_manifest.json").write_text(json.dumps(results, indent=2) + "\n")
for item in results:
    print(item["id"], item["status"], item.get("bytes", item.get("error")))

