"""Structural and disclosure checks for the toolkit (Python 3, stdlib)."""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAMES = ["blender-production-toolkit","cinematic-action-animation","multiplayer-game-prototyping","cinematic-script-and-storyboard","2d-animation-production","facial-animation-and-lip-sync","motion-capture-and-retargeting","vfx-and-compositing","realistic-character-production","sound-design-and-voiceover-editing","blender-render-optimization","game-xr-asset-optimization"]
ALLOWED = {".md", ".yaml", ".json", ".ps1", ".py"}
VENDOR_PREFIX = "assets/vendor/paint-system/"
VENDOR_ZIP = VENDOR_PREFIX + "add-on-paint-system-v2.1.19.zip"
VENDOR_LICENSE = VENDOR_PREFIX + "LICENSE.txt"
VENDOR_DIGEST = "6c97bdea5913a134af5da7844cfc425e6ca0fbe9fa2f370904da17c008eb5ab2"
PATTERNS = {
    "absolute Windows drive path": re.compile(r"(?i)\b[a-z]:[\\/]"),
    "email address": re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b"),
    "private account token": re.compile(r"(?i)\b(?:gh[pours]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|AIza[A-Za-z0-9_-]{30,})\b"),
    "private key marker": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "signed or credential URL": re.compile(r"(?i)(?:[?&](?:X-Amz-Signature|X-Goog-Signature|access_token|refresh_token|client_secret|api_key)=[^\s]+)"),
}

def verify_vendor(vendor, errors):
    path = ROOT / VENDOR_ZIP
    if (
        vendor.get("repo_path") != VENDOR_ZIP
        or vendor.get("sha256") != VENDOR_DIGEST
        or not path.is_file()
        or path.stat().st_size != 3841924
        or hashlib.sha256(path.read_bytes()).hexdigest() != VENDOR_DIGEST
    ):
        errors.append("Paint System ZIP missing or not the exact approved archive.")
        return
    with zipfile.ZipFile(path) as archive:
        entries = archive.infolist()
        if len(entries) != 100 or archive.testzip() is not None:
            errors.append("Paint System ZIP integrity or file count mismatch.")
        for entry in entries:
            member = PurePosixPath(entry.filename)
            if member.is_absolute() or ".." in member.parts or "\\" in entry.filename:
                errors.append("Unsafe archive member path.")
        if archive.read("LICENSE") != (ROOT / VENDOR_LICENSE).read_bytes():
            errors.append("Vendor license differs from the original archive.")
        # The archive is an exact, upstream-published source ZIP. Its public author
        # contact and copyright information are intentionally preserved unmodified.

def main():
    errors = []
    actual = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
    if actual != set(NAMES):
        errors.append(f"Skill inventory differs: {sorted(actual ^ set(NAMES))}")
    for name in NAMES:
        path = ROOT / "skills" / name / "SKILL.md"
        if not path.is_file():
            errors.append(f"Missing {name}")
            continue
        text = path.read_text(encoding="utf-8")
        if not text.startswith(f"---\nname: {name}\n") or "\ndescription:" not in text or "[TODO:" in text:
            errors.append(f"Invalid frontmatter or unfinished content: {name}")
        meta = path.parent / "agents" / "openai.yaml"
        if not meta.is_file() or f"${name}" not in meta.read_text(encoding="utf-8"):
            errors.append(f"Missing invocation metadata: {name}")
    manifest = json.loads((ROOT / "manifest" / "tools.json").read_text(encoding="utf-8"))
    for tool in manifest["tools"]:
        if not tool.get("source", "").startswith("https://") or not tool.get("license_note"):
            errors.append(f"Missing official HTTPS source or license note: {tool.get('name')}")
    assets = json.loads((ROOT / "manifest" / "assets.json").read_text(encoding="utf-8"))
    all_entries = assets["assets"] + assets["additional_link_only_catalog"]
    vendors = [asset for asset in all_entries if asset.get("distribution") != "link-only"]
    if len(assets["assets"]) != 5 or len(vendors) != 1:
        errors.append("Incorrect reviewed archive inventory.")
    else:
        verify_vendor(vendors[0], errors)
    for asset in all_entries:
        if not asset.get("source", "").startswith("https://"):
            errors.append(f"Missing public source for asset: {asset.get('name')}")
    for path in ROOT.rglob("*"):
        if ".git" in path.relative_to(ROOT).parts or not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if path.stat().st_size >= 100_000_000:
            errors.append(f"File exceeds 100 MB: {rel}")
        if rel.as_posix() == VENDOR_ZIP:
            continue  # The only archive, checked above by digest and CRC.
        if path.name != ".gitignore" and path.suffix not in ALLOWED and rel.as_posix() != VENDOR_LICENSE:
            errors.append(f"Unexpected file type: {rel}")
            continue
        if rel.as_posix() == "scripts/validate_toolkit.py":
            continue
        text = path.read_text(encoding="utf-8")
        for label, pattern in PATTERNS.items():
            if pattern.search(text):
                errors.append(f"{label} in {rel}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {len(NAMES)} skill folders, {len(manifest['tools'])} upstream tool links, and {len(all_entries)} asset catalog entries.")
    print("Single exact upstream archive, license, CRC/hash, file limits, and common disclosure checks passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
