#!/usr/bin/env python3
"""Build only explicitly allowlisted skill/source files; never recurse the workspace."""
import hashlib
import importlib.util
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VERSION = "1.0.0"
spec = importlib.util.spec_from_file_location("installer", ROOT / "career-workflow/scripts/install.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)
SKILL_FILES = ["career-workflow/" + name for name in installer.FILES]
SOURCE_FILES = SKILL_FILES + ["README.md", "LICENSE", "VERIFICATION.md", "build_release.py",
                              "tests/test_workspace.py", "tests/ui_fixture.py", "tests/ui-test.mjs"]


def check(files):
    for name in files:
        path = ROOT / name
        if not path.is_file() or path.is_symlink(): raise ValueError("Missing/nonregular release file: " + name)
        if path.resolve() != path.absolute(): raise ValueError("Release file resolves outside its literal source path")
        text = path.read_text(encoding="utf-8")
        # Reject concrete email addresses and machine-specific Windows user paths.
        if re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", text) or re.search(r"\b[A-Z]:[\\/]Users[\\/](?!Public\b|Default\b|USERNAME\b|YOUR_USERNAME\b)[^\\/\s\"]+", text, re.I):
            raise ValueError("Potential private email/machine path found: " + name)
        for target in re.findall(r"\]\(([^)]+)\)", text) if path.suffix == ".md" else []:
            if "://" in target or target.startswith("#"): continue
            if target in {"PRIVATE_FOLDER", "path"}: continue
            destination = (path.parent / target.split("#")[0]).resolve()
            if not destination.exists(): raise ValueError("Broken relative documentation link: " + name + " -> " + target)


def archive(output, files):
    # Bytes are constructed first. Existing different output is never silently overwritten.
    import io
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name in sorted(files):
            info=zipfile.ZipInfo(name,date_time=(2026,12,7,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o100644 << 16
            z.writestr(info,(ROOT/name).read_bytes())
    value=buffer.getvalue()
    if output.exists() and output.read_bytes()!=value: raise ValueError("Different existing release: increment version or preserve it before rebuilding " + str(output))
    output.write_bytes(value)
    return dict(file=output.name,sha256=hashlib.sha256(value).hexdigest(),bytes=len(value),entries=len(files))


def main():
    check(SOURCE_FILES)
    output=ROOT / "releases" / VERSION
    output.mkdir(parents=True,exist_ok=True)
    results=[archive(output/"career-workflow.skill.zip",SKILL_FILES),archive(output/"career-workflow-source.zip",SOURCE_FILES)]
    manifest=json.dumps(dict(version=VERSION,privacy="Explicit allowlist; no applicant data, test workspaces, browser profiles, caches or validation dependencies",files=results),indent=2)+"\n"
    path=output/"manifest.json"
    if path.exists() and path.read_text(encoding="utf-8")!=manifest: raise ValueError("Different existing manifest; preserve old release")
    path.write_text(manifest,encoding="utf-8")
    (output/"SHA256SUMS.txt").write_text("\n".join(f"{r['sha256']}  {r['file']}" for r in results)+"\n",encoding="utf-8")
    print(manifest)

if __name__=="__main__": main()
