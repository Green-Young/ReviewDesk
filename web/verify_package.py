"""Standard-library, read-only verifier for a Public Beta or legacy private distribution bundle."""
import argparse
import hashlib
from html import unescape
from html.parser import HTMLParser
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
from urllib.parse import unquote, urlsplit
import zipfile

ALLOWED = frozenset({
    "index.html", "开始使用.html", "START_EN.html", "README.txt", "SOURCES.md",
    "sample/01_original.mp4", "sample/01_original.srt", "sample/02_revision.mp4",
    "sample/02_revision.srt", "sample/preview.png", "sample/example_review.zip",
    "sample/complete_report.html", "sample/customer_review.html",
    "README.md", "README.zh-CN.md", "CONTRIBUTING.md", "SECURITY.md",
    "RIGHTS_AND_RELEASE.md", "requirements-dev.txt", "verify_package.py",
    "smoke_reviewdesk.py", "MANIFEST.json", "PRD.md",
    "media/reviewdesk-proof.gif", "media/reviewdesk-proof-en.gif",
    "media/workflow-demo.mp4", "media/workflow-demo-en.mp4", "media/preflight-r59.png",
    ".github/ISSUE_TEMPLATE/bug_report.md", ".github/ISSUE_TEMPLATE/workflow_request.md"
})
SCHEMA = "ReviewDesk-private-release-staging-v1"
STATUS = "private-staging-not-released"
LICENSE_STATUS = "pending-owner-decision-no-redistribution-grant"
PUBLIC_ALLOWED = frozenset((ALLOWED - {"media/preflight-r59.png"}) | {"LICENSE"})
PUBLIC_SCHEMA, PUBLIC_STATUS, PUBLIC_LICENSE = "ReviewDesk-public-beta-v1", "public-beta", "MIT"
MIT_SHA = '820eef7fc4afff421ae55367cf4b38c5721c019c591df92798b6122bdb8a96de'
PROFILES = {(SCHEMA, STATUS, LICENSE_STATUS): ALLOWED,
            (PUBLIC_SCHEMA, PUBLIC_STATUS, PUBLIC_LICENSE): PUBLIC_ALLOWED}
MAX_FILE, MAX_TOTAL = 8 * 1024**2, 16 * 1024**2

# The few literal external references are attribution/documentation or an inert example.
# This is a conservative text check, not proof that arbitrary content is safe or authorized.
HTTPS = "https" + "://"
EXPECTED_LINKS = {
    "SOURCES.md": {
        HTTPS+"www.nps.gov/media/video/view.htm?id=14E3D80F-155D-451F-676BF3AD738C2247",
        HTTPS+"www.nps.gov/media/video/view.htm?id=477EFE90-155D-451F-679E808CF560D0D1",
        HTTPS+"www.nps.gov/media/video/view.htm?id=48A14C8B-155D-451F-67B2FBA768C5226F",
    },
    "RIGHTS_AND_RELEASE.md": {
        HTTPS+"docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes",
        HTTPS+"docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository",
    },
    "index.html": {HTTPS+"…/v1/chat/completions"},
}
TEXT_SUFFIXES={".html",".md",".txt",".py",".json",".srt",".csv",".xml"}
URL_PATTERN=re.compile(r"https?://[^\s'\"<>)\\]+")
PATH_PATTERN=re.compile(r"(?i)(?:\b[a-z]:[\\/]+(?:users|documents|desktop|downloads|appdata|program files|workspace)[\\/]+[\w.%-]{2,}(?:[\\/]|['\"\s]|$)|(?<![\w:/])/(?:home|Users|workspace|mnt|tmp|var/tmp)/[\w.%-]{2,}(?:/|['\"\s]|$))")
TOKEN_PATTERN=re.compile(r"(?i)(?:\bsk-[a-z0-9_\-]{25,}|\bgh[pousr]_[a-z0-9]{25,}|\bAKIA[A-Z0-9]{16}\b|\bBearer\s+[A-Za-z0-9_\-.]{32,})")

def screen_text_member(name,data,allowed):
    if name != "LICENSE" and PurePosixPath(name).suffix.lower() not in TEXT_SUFFIXES:return
    text=data.decode("utf-8-sig")
    # Scan the original and one level of common escaping. Heuristic, not comprehensive DLP.
    for view in (text,unescape(text),unquote(unescape(text))):
        need(not PATH_PATTERN.search(view) and not TOKEN_PATTERN.search(view), "Possible private path or credential in package text.")
        actual=set(URL_PATTERN.findall(view))
        need(actual <= allowed, "Unexpected literal external URL in package text.")

class PackageError(ValueError):
    pass

def need(condition, message):
    if not condition:
        raise PackageError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def safe_name(name):
    p = PurePosixPath(name)
    return (bool(name) and "\\" not in name and ":" not in name and
            not name.startswith("/") and p.as_posix() == name and
            all(s not in ("", ".", "..") for s in p.parts))

def inspect_zip(z, max_entries, max_bytes, max_member):
    infos = z.infolist()
    names = [i.filename for i in infos]
    need(0 < len(infos) <= max_entries, "Unexpected number of archive members.")
    need(len(names) == len(set(names)) and len(names) == len({n.casefold() for n in names}),
         "Duplicate archive member.")
    for i in infos:
        need(safe_name(i.filename) and not i.is_dir(), "Unsafe or directory archive member.")
        mode = stat.S_IFMT(i.external_attr >> 16)
        need(mode in (0, stat.S_IFREG), "Non-regular archive member.")
        need(not i.flag_bits & 1, "Encrypted member unsupported.")
        need(0 <= i.file_size <= max_member, "Archive member exceeds size limit.")
    need(sum(i.file_size for i in infos) <= max_bytes, "Archive exceeds expanded size limit.")
    need(z.testzip() is None, "Archive CRC check failed.")
    return set(names)

def read_directory(root):
    root = Path(root)
    need(root.is_dir() and not root.is_symlink(), "Expected a real extracted directory.")
    names = set()
    root = root.resolve()
    for path, dirs, files in os.walk(root, followlinks=False):
        for d in dirs:
            q = Path(path) / d
            need(not q.is_symlink(), "Symbolic-link directory is not allowed.")
            rel = q.relative_to(root).as_posix()
            need(rel in {"sample","media",".github",".github/ISSUE_TEMPLATE"}, "Unexpected package directory.")
        for n in files:
            q = Path(path) / n
            need(q.is_file() and not q.is_symlink(), "Non-regular file is not allowed.")
            rel = q.relative_to(root).as_posix()
            need(safe_name(rel), "Unsafe package path.")
            names.add(rel)
    need(names in (ALLOWED, PUBLIC_ALLOWED), "Package has missing or unexpected members.")
    sizes = {n: (root / n).stat().st_size for n in names}
    need(max(sizes.values()) <= MAX_FILE and sum(sizes.values()) <= MAX_TOTAL, "Package size exceeds limits.")
    return {n: (root / n).read_bytes() for n in names}

class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.tags = []
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag,attrs))
        for key, value in attrs:
            if key in ("href", "src") and value:
                self.links.append(value)

def check_local_links(files):
    count = 0
    markdown = ["README.md", "README.zh-CN.md", "CONTRIBUTING.md", "RIGHTS_AND_RELEASE.md", "SECURITY.md", "PRD.md"]
    for name in markdown + ["START_EN.html", "开始使用.html"]:
        text = files[name].decode("utf-8")
        if name.endswith(".html"):
            p = LinkParser()
            p.feed(text)
            refs = p.links
        else:
            refs = re.findall(r"\]\(([^)]+)\)", text)
            raw=LinkParser();raw.feed(text)
            need(not any(tag in {"script","iframe","object","embed","form","base","meta","link","style"} or
                         any(key.startswith("on") for key,_ in attrs) for tag,attrs in raw.tags),
                 "Unexpected active raw HTML in Markdown guide.")
            refs+=raw.links
        for ref in refs:
            u = urlsplit(ref.strip())
            if u.scheme in ("http", "https"):
                # Documented upstream references: do not fetch them in an offline verifier.
                continue
            if not u.path and u.fragment:
                continue
            need(not u.scheme and not u.netloc, "Unexpected link scheme in guide.")
            dest = unquote(u.path)
            need(safe_name(dest) and dest in files, f"Missing or unsafe local guide link in {name}.")
            count += 1
    need(count > 10, "No meaningful local guide links found.")
    return count

def check_application_version(files, manifest, public=False):
    """A version label is consistency metadata, never a signature."""
    html=files["index.html"].decode("utf-8-sig")
    class VersionParser(LinkParser):
        def __init__(self):
            super().__init__();self.titles=[];self.in_title=False
        def handle_starttag(self,tag,attrs):
            super().handle_starttag(tag,attrs)
            if tag=="title":self.titles.append("");self.in_title=True
        def handle_endtag(self,tag):
            if tag=="title":self.in_title=False
        def handle_data(self,data):
            if self.in_title:self.titles[-1]+=data
    p=VersionParser();p.feed(html)
    versions=[]
    for tag,attrs in p.tags:
        if tag=="meta" and any(k=="name" and (v or "").lower()=="reviewdesk-version" for k,v in attrs):
            values=[v for k,v in attrs if k=="content"]
            need(len(values)==1, "Invalid application version metadata.")
            versions.extend(values)
    has_label="application_version" in manifest
    if not has_label:
        need(not public and not versions, "Versioned application requires manifest version.")
        return None
    version=manifest["application_version"]
    need(isinstance(version,str) and re.fullmatch(r"R[1-9][0-9]{0,3}",version) is not None,
         "Invalid manifest application version.")
    need(versions==[version], "Manifest/application version mismatch.")
    need(p.titles==["审片台 · "+version], "Application title version mismatch.")
    need(re.findall(r'<span class="app-version"[^>]*>(R[1-9][0-9]{0,3})</span>',html)==[version],
         "Application brand version mismatch.")
    label = "公开 Beta" if public else "私人候选"
    need(re.findall(r'<div class="support-entry"><strong>(R[1-9][0-9]{0,3}) · '+label+r'</strong>',html)==[version] and
         re.findall(r'<p><strong>(R[1-9][0-9]{0,3}) · '+label+r'</strong> · 版本标签',html)==[version],
         "Application help version mismatch.")
    need(re.findall(r"const SUPPORT_VERSION='(R[1-9][0-9]{0,3})';",html)==[version],
         "Support payload version mismatch.")
    patterns = [("README.md",r"^\*\*Public Beta: (R[1-9][0-9]{0,3})\.\*\*$"),
                     ("README.zh-CN.md",r"^\*\*公开 Beta：(R[1-9][0-9]{0,3})。\*\*$")] if public else [("README.md",r"^\*\*Current private candidate: (R[1-9][0-9]{0,3})\.\*\*$"),
                     ("README.zh-CN.md",r"^\*\*当前私人候选：(R[1-9][0-9]{0,3})。\*\*$")]
    for name,pat in patterns:
        values=re.findall(pat,files[name].decode("utf-8"),re.MULTILINE)
        need(values==[version],"README application version mismatch.")
    return version

def unique_json_pairs(pairs):
    result = {}
    for key, value in pairs:
        need(key not in result, "Duplicate manifest key.")
        result[key] = value
    return result

def validate(files):
    need(set(files) in (ALLOWED, PUBLIC_ALLOWED), "Package has missing or unexpected members.")
    need(len(files["MANIFEST.json"]) <= 65536, "Manifest exceeds size limit.")
    manifest = json.loads(files["MANIFEST.json"].decode("utf-8"), object_pairs_hook=unique_json_pairs)
    need(isinstance(manifest,dict), "Invalid manifest object.")
    fields={"schema", "status", "license", "application_sha256", "entries"}
    need(set(manifest) in (fields,fields|{"application_version"}), "Invalid manifest fields.")
    need(all(isinstance(manifest[k],str) for k in ("schema","status","license")), "Invalid profile fields.")
    key = (manifest["schema"],manifest["status"],manifest["license"])
    allowed = PROFILES.get(key)
    need(allowed is not None, "Unexpected release or permission status.")
    need(set(files)==allowed, "Package has missing or unexpected profile members.")
    public = key[0]==PUBLIC_SCHEMA
    if public:
        need("application_version" in manifest and sha(files["LICENSE"])==MIT_SHA, "Invalid public MIT license or absent version.")
    expected = manifest["application_sha256"]
    need(isinstance(expected, str) and re.fullmatch(r"[0-9a-f]{64}", expected) is not None, "Invalid app SHA format.")
    need(sha(files["index.html"]) == expected, "Application SHA mismatch.")
    entries = manifest["entries"]
    need(isinstance(entries, list) and len(entries) == len(allowed) - 1, "Manifest entry count mismatch.")
    seen = set()
    for entry in entries:
        need(isinstance(entry, dict) and set(entry) == {"path", "size", "sha256"}, "Invalid manifest entry.")
        n = entry["path"]
        need(isinstance(n, str) and n in allowed - {"MANIFEST.json"} and n not in seen, "Unexpected manifest path.")
        need(type(entry["size"]) is int and entry["size"] == len(files[n]), f"Size mismatch: {n}")
        need(entry["sha256"] == sha(files[n]), f"SHA mismatch: {n}")
        seen.add(n)
    need(seen == allowed - {"MANIFEST.json"}, "Incomplete manifest.")
    for name,data in files.items():
        screen_text_member(name,data,EXPECTED_LINKS.get(name,set()))
    with zipfile.ZipFile(io.BytesIO(files["sample/example_review.zip"])) as nested:
        members = inspect_zip(nested, 300, 64 * 1024**2, 8 * 1024**2)
        need(not any(n.lower().endswith((".mp4", ".mov", ".mkv", ".wav", ".mp3")) for n in members),
             "Unexpected media inside sample backup.")
        need("project.json" in members, "Sample backup metadata not found.")
        for member in members:
            screen_text_member(member,nested.read(member),set())

    version=check_application_version(files,manifest,public)
    links = check_local_links(files)
    if version:print(f"Application version {version} matches metadata/title/README; label is not a signature.")
    else:print("Legacy package: no version label; SHA remains independently checked.")
    print(f"PASS — {len(allowed)} allowed files; {links} local guide links; app SHA-256 {expected}")
    print("Public Beta / MIT profile." if public else "Legacy private profile / no distribution license.")
    print("Manifest, CRC and conservative text checks are not signatures, exhaustive privacy review, or release permission.")
    return expected

def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group()
    g.add_argument("--archive", type=Path, help="Check the staging ZIP without extracting.")
    g.add_argument("--directory", type=Path, default=Path(__file__).parent, help="Check the extracted staging folder.")
    args = p.parse_args()
    try:
        if args.archive:
            with zipfile.ZipFile(args.archive) as z:
                names = inspect_zip(z, len(ALLOWED), MAX_TOTAL, MAX_FILE)
                need(names in (ALLOWED, PUBLIC_ALLOWED), "ZIP has missing or unexpected members.")
                files = {n: z.read(n) for n in names}
        else:
            files = read_directory(args.directory)
        validate(files)
    except (OSError, PackageError, ValueError, TypeError, KeyError, zipfile.BadZipFile) as e:
        print(f"FAIL — {e}")
        raise SystemExit(1)

if __name__ == "__main__":
    main()
