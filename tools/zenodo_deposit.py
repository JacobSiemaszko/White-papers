#!/usr/bin/env python3
"""Deposit one note of this repository on Zenodo as its own record.

A release tag  <archive>-<class>-<slug>-v<version>  (for example
math-CO-four-colour-degree-five-v0.1) belongs to the folder
<archive>/<class>/<slug>/.  That folder must contain zenodo.json with the
metadata of the note.  The script zips the folder, and

  * creates a new Zenodo record if the note has none yet, or
  * creates a new version of the note's own record if it has one.

So every note has its own record, its own DOI and its own version history.
The record of a note is found among the depositions of the token's owner by
the keyword  wp-id:<archive>-<class>-<slug>  (added automatically), or by the
field "record" in zenodo.json (any record id or concept id of the series; used
for records that existed before this script).

By default the deposit is left as a DRAFT on Zenodo, to be checked and
published by hand.  With --publish it is published; that cannot be undone.

Standard library only.  Token: environment variable ZENODO_TOKEN
(scopes deposit:write and deposit:actions).
"""
import argparse, datetime, json, os, re, sys, urllib.error, urllib.parse, urllib.request, zipfile

UA = "white-papers-zenodo-deposit/1.0 (+https://github.com/JacobSiemaszko/White-papers)"


class Api:
    def __init__(self, base, token):
        self.base, self.token = base.rstrip("/"), token

    def call(self, method, url, body=None, raw=None, ctype="application/json", ok=(200, 201, 202, 204)):
        if not url.startswith("http"):
            url = self.base + url
        data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("Authorization", "Bearer " + self.token)
        req.add_header("User-Agent", UA)
        if data is not None:
            req.add_header("Content-Type", ctype)
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                txt = r.read().decode("utf-8", "replace")
                code = r.status
        except urllib.error.HTTPError as e:
            txt = e.read().decode("utf-8", "replace")
            sys.exit(f"Zenodo answered {e.code} to {method} {url.split('?')[0]}:\n{txt[:2000]}")
        if code not in ok:
            sys.exit(f"Unexpected status {code} from {method} {url}")
        return json.loads(txt) if txt.strip() else {}


def parse_tag(tag):
    m = re.fullmatch(r"([A-Za-z-]+?)-([A-Za-z]{2})-(.+)-v(\d[\w.]*)", tag)
    if not m:
        sys.exit(f"Tag '{tag}' does not have the form <archive>-<class>-<slug>-v<version>")
    archive, cls, slug, version = m.groups()
    return f"{archive}/{cls}/{slug}", f"{archive}-{cls}-{slug}", version


def build_zip(src_root, folder, out_path, top):
    base = os.path.join(src_root, folder)
    n = 0
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        for d, _, files in sorted(os.walk(base)):
            for f in sorted(files):
                full = os.path.join(d, f)
                z.write(full, os.path.join(top, os.path.relpath(full, base)))
                n += 1
    return n


def all_depositions(api):
    out, page = [], 1
    while True:
        got = api.call("GET", f"/deposit/depositions?all_versions=true&size=100&page={page}&sort=mostrecent")
        if not isinstance(got, list) or not got:
            break
        out += got
        if len(got) < 100:
            break
        page += 1
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--src", default=".", help="checkout of the repository at the tag")
    ap.add_argument("--publish", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="build the files and print the plan; no call to Zenodo")
    ap.add_argument("--api", default=os.environ.get("ZENODO_API", "https://zenodo.org/api"))
    a = ap.parse_args()

    folder, wpid, version = parse_tag(a.tag)
    meta_path = os.path.join(a.src, folder, "zenodo.json")
    if not os.path.isfile(meta_path):
        sys.exit(f"{folder}/zenodo.json not found at tag {a.tag}: this note is not set up for Zenodo")
    cfg = json.load(open(meta_path, encoding="utf-8"))
    record_hint = str(cfg.pop("record", "") or "")
    meta = dict(cfg)
    marker = "wp-id:" + wpid
    meta["keywords"] = [k for k in meta.get("keywords", []) if not k.startswith("wp-id:")] + [marker]
    meta["version"] = version
    meta.setdefault("publication_date", datetime.date.today().isoformat())
    meta.setdefault("upload_type", "publication")
    if meta["upload_type"] == "publication":
        meta.setdefault("publication_type", "workingpaper")
    meta.setdefault("access_right", "open")
    meta.setdefault("license", "cc-by-4.0")
    rel = [r for r in meta.get("related_identifiers", []) if "github.com/JacobSiemaszko/White-papers/tree/" not in r.get("identifier", "")]
    rel.append({"relation": "isSupplementedBy", "identifier": f"https://github.com/JacobSiemaszko/White-papers/tree/{a.tag}/{folder}"})
    meta["related_identifiers"] = rel
    for k in ("title", "description", "creators"):
        if not meta.get(k):
            sys.exit(f"zenodo.json lacks the field '{k}'")

    slug = folder.split("/")[-1]
    zip_name = f"{slug}-v{version}.zip"
    n = build_zip(a.src, folder, zip_name, f"{slug}-v{version}")
    uploads = [zip_name]
    pdf = os.path.join(a.src, folder, "note.pdf")
    if os.path.isfile(pdf):
        uploads.append(pdf)
    print(f"note {folder}  version {version}  files in zip: {n}  uploads: {[os.path.basename(u) for u in uploads]}")

    if a.dry_run:
        print(json.dumps(meta, indent=1, ensure_ascii=False))
        print("dry run: nothing sent to Zenodo")
        return
    token = os.environ.get("ZENODO_TOKEN", "").strip()
    if not token:
        sys.exit("ZENODO_TOKEN is not set (repository secret missing?)")
    api = Api(a.api, token)

    deps = all_depositions(api)
    def in_family(d):
        kws = (d.get("metadata") or {}).get("keywords") or []
        return marker in kws or (record_hint and record_hint in (str(d.get("id")), str(d.get("conceptrecid")), str(d.get("record_id"))))
    fam = [d for d in deps if in_family(d)]
    concepts = {str(d.get("conceptrecid")) for d in fam if d.get("conceptrecid")}
    if len(concepts) > 1:
        sys.exit(f"More than one Zenodo record matches this note (concept ids {sorted(concepts)}); set \"record\" in zenodo.json")
    if concepts:
        c = concepts.pop()
        fam = [d for d in deps if str(d.get("conceptrecid")) == c]
    drafts = [d for d in fam if not d.get("submitted")]
    published = sorted((d for d in fam if d.get("submitted")), key=lambda d: int(d["id"]))
    if published and any((d.get("metadata") or {}).get("version") == version for d in published):
        sys.exit(f"Version {version} of this note is already published on Zenodo; nothing done")

    if drafts:
        draft = api.call("GET", f"/deposit/depositions/{drafts[0]['id']}")
        print(f"reusing the unpublished draft {draft['id']}")
    elif published:
        latest = published[-1]
        res = api.call("POST", f"/deposit/depositions/{latest['id']}/actions/newversion")
        draft = api.call("GET", res["links"]["latest_draft"])
        print(f"new version of record {latest['id']} (concept {latest.get('conceptrecid')}): draft {draft['id']}")
    else:
        if record_hint:
            sys.exit(f"zenodo.json names record {record_hint}, but the token's owner has no such deposition")
        draft = api.call("POST", "/deposit/depositions", body={})
        print(f"new record: draft {draft['id']}")

    did = draft["id"]
    for f in draft.get("files") or []:          # a new version inherits the old files
        api.call("DELETE", f"/deposit/depositions/{did}/files/{f['id']}")
    bucket = draft["links"]["bucket"]
    for path in uploads:
        with open(path, "rb") as fh:
            api.call("PUT", bucket + "/" + urllib.parse.quote(os.path.basename(path)), raw=fh.read(), ctype="application/octet-stream")
    api.call("PUT", f"/deposit/depositions/{did}", body={"metadata": meta})
    html = (draft.get("links") or {}).get("html", f"https://zenodo.org/uploads/{did}")
    if a.publish:
        done = api.call("POST", f"/deposit/depositions/{did}/actions/publish")
        print(f"PUBLISHED: doi {done.get('doi')}  {(done.get('links') or {}).get('html', html)}")
    else:
        print(f"DRAFT ready, not published. Check it and press Publish: {html}")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as s:
            s.write(f"Zenodo deposit for `{a.tag}`: {'published' if a.publish else 'draft, not published'} — {html}\n")


if __name__ == "__main__":
    main()
