"""Copy a dataset folder from this repository to Hugging Face and Zenodo.

MODE=check      Test both sign-ins and list the Zenodo records. Changes nothing.
MODE=rehearse   Do every step of the job except the last one, then undo it.
MODE=publish    Do the job, then download each file again and compare it.

JOB is JSON:
{"hf": {"repo": "us-airport-parking-rates", "summary": "January 2027 rates",
        "readme": "full README text, optional",
        "files": {"us-airport-parking-rates/us-airport-parking-rates.csv": "us-airport-parking-rates.csv"}},
 "zenodo": {"record": "25610651", "version": "2027.01", "date": "2027-01-27",
        "description": "<p>HTML, optional</p>",
        "links": [{"identifier": "https://...", "relation": "isdocumentedby"}],
        "files": {"us-airport-parking-rates/us-airport-parking-rates.csv": "us-airport-parking-rates.csv"}}}
"""
import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import sys
import time

import requests

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "winsparking"
ZEN = os.environ.get("ZENODO_URL", "https://zenodo.org")
WAIT = int(os.environ.get("ZENODO_WAIT", "8"))
MIN_DAYS = 25  # shortest gap between two Zenodo versions of one record


def stop(msg):
    print("STOPPED:", msg)
    sys.exit(1)


def load(files):
    if not isinstance(files, dict) or not files:
        stop("no files in the job")
    out = {}
    for src, dst in files.items():
        p = (ROOT / src).resolve()
        if ROOT not in p.parents or ".git" in p.parts or not p.is_file():
            stop(f"not a file in this repository: {src}")
        if not re.fullmatch(r"[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*", dst) or ".." in dst:
            stop(f"bad target name: {dst}")
        out[dst] = p.read_bytes()
        if not out[dst]:
            stop(f"empty file: {src}")
    return out


def md5(b):
    return hashlib.md5(b).hexdigest()


# ---------- Hugging Face ----------
def hf_api():
    from huggingface_hub import HfApi
    return HfApi(token=os.environ["HF_TOKEN"].strip())


def hf_check():
    if not os.environ.get("HF_TOKEN"):
        print("Hugging Face: HF_TOKEN is not set")
        return False
    try:
        w = hf_api().whoami()
    except Exception as e:
        print("Hugging Face: token refused:", type(e).__name__)
        return False
    role = ((w.get("auth") or {}).get("accessToken") or {}).get("role")
    print(f"Hugging Face: signed in as {w.get('name')}, token role {role}")
    return w.get("name") == OWNER and role in ("write", "fineGrained")


def hf_run(job, mode):
    from huggingface_hub import CommitOperationAdd, hf_hub_download
    repo = job["repo"]
    if not re.fullmatch(r"[a-z0-9-]+", repo):
        stop("bad dataset name")
    rid = f"{OWNER}/{repo}"
    files = load(job["files"])
    if job.get("readme"):
        if not job["readme"].startswith("---"):
            stop("the Hugging Face README must keep its front matter")
        files["README.md"] = job["readme"].encode()
    elif "README.md" in files and not files["README.md"].startswith(b"---"):
        stop("the Hugging Face README must keep its front matter")
    api = hf_api()
    before = api.dataset_info(rid)  # fails if the dataset does not exist
    names = {s.rfilename for s in before.siblings}
    new = [n for n in files if n not in names]
    if new and not job.get("allow_new"):
        stop(f"new file names on Hugging Face, set allow_new if intended: {new}")
    if mode == "rehearse":
        # A real write on a short-lived branch, which is removed again. The public files stay as they are.
        api.create_branch(rid, repo_type="dataset", branch="write-test", exist_ok=True)
        try:
            n = next(iter(files))
            b = files[n] + b"\n"
            c = api.create_commit(rid, repo_type="dataset", revision="write-test", commit_message="Write test",
                                  operations=[CommitOperationAdd(n, b)])
            got = open(hf_hub_download(rid, n, repo_type="dataset", revision=c.oid), "rb").read()
            if c.oid == before.sha or md5(got) != md5(b):
                stop("Hugging Face write test failed")
        finally:
            api.delete_branch(rid, repo_type="dataset", branch="write-test")
        if api.dataset_info(rid).sha != before.sha:
            stop("Hugging Face main branch changed during the test")
        print("Hugging Face: real upload written, read back and removed; public files unchanged")
        return
    api.create_commit(rid, repo_type="dataset", commit_message=job.get("summary") or "Update data",
                      operations=[CommitOperationAdd(n, b) for n, b in files.items()])
    rev = api.dataset_info(rid).sha
    for n, b in files.items():
        got = open(hf_hub_download(rid, n, repo_type="dataset", revision=rev), "rb").read()
        if md5(got) != md5(b):
            stop(f"Hugging Face copy differs: {n}")
    print(f"Hugging Face: {len(files)} files published and verified, https://huggingface.co/datasets/{rid}")


# ---------- Zenodo ----------
def zen(method, path, ok=(200, 201, 202, 204), tries=4, **kw):
    h = {"Authorization": "Bearer " + os.environ["ZENODO_TOKEN"].strip(),
         "Accept": "application/json" if "/files" in path else "application/vnd.inveniordm.v1+json"}
    h.update(kw.pop("headers", {}))
    for i in range(tries):
        r = requests.request(method, ZEN + path, headers=h, timeout=120, **kw)
        if r.status_code not in (429, 502, 503, 504) or method == "POST" or i == tries - 1:
            break
        time.sleep(15 * (i + 1))
    if r.status_code not in ok:
        raise RuntimeError(f"Zenodo {method} {path}: {r.status_code} {r.text[:300]}")
    return r


def zen_records():
    out, page = [], 1
    while True:
        hits = zen("GET", f"/api/user/records?size=50&page={page}&sort=newest").json()["hits"]["hits"]
        out += hits
        if len(hits) < 50:
            return out
        page += 1


def zen_check():
    if not os.environ.get("ZENODO_TOKEN"):
        print("Zenodo: ZENODO_TOKEN is not set")
        return False
    try:
        recs = zen_records()
    except Exception as e:
        print("Zenodo: token refused:", str(e)[:200])
        return False
    print(f"Zenodo: signed in, {len(recs)} records")
    for r in recs:
        m = r["metadata"]
        print(f"  {r['id']} | {r.get('status')} | {m.get('version')} | {m.get('publication_date')} | {m.get('title')}")
    return True


def zen_upload(new, k, b):
    """Upload one file. If Zenodo drops a step, clear the half-made file and start it again."""
    base, last = f"/api/records/{new}/draft/files", None
    for i in range(5):
        try:
            if i:
                zen("DELETE", f"{base}/{k}", ok=(200, 204, 400, 404))
            zen("POST", base, json=[{"key": k}])
            zen("PUT", f"{base}/{k}/content", tries=1, data=b,
                headers={"Content-Type": "application/octet-stream"})
            zen("POST", f"{base}/{k}/commit")
            got = {f["key"]: (f.get("checksum") or "").split(":")[-1]
                   for f in zen("GET", base).json()["entries"]}
            if got.get(k) == md5(b):
                return
            last = RuntimeError(f"Zenodo copy differs: {k}")
        except (RuntimeError, requests.RequestException) as e:
            last = e
        print(f"Zenodo: {k} did not go through, trying again ({i + 1})")
        time.sleep(WAIT * (i + 1))
    raise last


def zen_run(job, mode):
    rec = str(job["record"])
    if not rec.isdigit():
        stop("bad Zenodo record number")
    files = load(job["files"])
    old = zen("GET", f"/api/records/{rec}/versions/latest").json()
    rec = old["id"]
    had = {f["key"]: f["checksum"].split(":")[-1]
           for f in zen("GET", f"/api/records/{rec}/files").json()["entries"]}
    if mode == "publish":
        if {k: md5(v) for k, v in files.items()} == had:
            print("Zenodo: files are the same as the last version, nothing to publish")
            return
        age = (dt.date.today() - dt.date.fromisoformat(old["created"][:10])).days
        if age < MIN_DAYS and not job.get("allow_early"):
            stop(f"last Zenodo version is {age} days old, the shortest gap is {MIN_DAYS}")
    d = zen("POST", f"/api/records/{rec}/versions").json()
    new, done = d["id"], False
    try:
        if d.get("is_published"):
            raise RuntimeError("expected a draft")
        for f in zen("GET", f"/api/records/{new}/draft/files").json().get("entries", []):
            zen("DELETE", f"/api/records/{new}/draft/files/{f['key']}")
        for k, b in files.items():
            zen_upload(new, k, b)
        m = dict(old["metadata"])
        m["publication_date"] = job.get("date") or dt.date.today().isoformat()
        m["version"] = job["version"]
        if job.get("description"):
            m["description"] = job["description"]
        if job.get("links"):
            m["related_identifiers"] = [
                {"identifier": x["identifier"], "scheme": x.get("scheme", "url"),
                 "relation_type": {"id": x["relation"]}} for x in job["links"]]
        if m.get("rights"):
            m["rights"] = [{"id": x["id"]} if x.get("id") else x for x in m["rights"]]
        body = {"access": {"record": "public", "files": "public"}, "files": {"enabled": True}, "metadata": m}
        if old.get("custom_fields"):
            body["custom_fields"] = old["custom_fields"]
        saved = zen("PUT", f"/api/records/{new}/draft", json=body).json()
        if saved.get("errors"):
            raise RuntimeError(f"Zenodo rejected the details: {saved['errors']}")
        got = {f["key"]: f["checksum"].split(":")[-1]
               for f in zen("GET", f"/api/records/{new}/draft/files").json()["entries"]}
        if got != {k: md5(v) for k, v in files.items()}:
            raise RuntimeError("Zenodo copy differs from this repository")
        if mode == "publish":
            try:
                zen("POST", f"/api/records/{new}/draft/actions/publish")
            except (RuntimeError, requests.RequestException):
                time.sleep(20)  # the answer can get lost although the version went out
                zen("GET", f"/api/records/{new}")
            done = True
            print(f"Zenodo: version {job['version']} published and verified, {ZEN}/records/{new}")
        else:
            print(f"Zenodo: every step but publishing works for record {rec}")
    finally:
        if not done:
            zen("DELETE", f"/api/records/{new}/draft")
            print("Zenodo: draft removed, nothing published")


if __name__ == "__main__":
    mode = os.environ.get("MODE", "check")
    if mode == "check":
        a, b = hf_check(), zen_check()
        print("RESULT:", "Hugging Face", "ready" if a else "NOT READY", "| Zenodo", "ready" if b else "NOT READY")
        sys.exit(0)
    if mode not in ("rehearse", "publish"):
        stop("unknown mode")
    job = json.loads(os.environ.get("JOB") or "{}")
    if not (job.get("hf") or job.get("zenodo")):
        stop("empty job")
    if job.get("hf"):
        hf_run(job["hf"], mode)
    if job.get("zenodo"):
        zen_run(job["zenodo"], mode)
    print("RESULT: done")
