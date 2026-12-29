"""Structural and disclosure checks for the toolkit (Python 3, stdlib)."""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAMES = ["blender-production-toolkit","cinematic-action-animation","multiplayer-game-prototyping","cinematic-script-and-storyboard","2d-animation-production","facial-animation-and-lip-sync","motion-capture-and-retargeting","vfx-and-compositing","realistic-character-production","sound-design-and-voiceover-editing","blender-render-optimization","game-xr-asset-optimization", "code-motion-design-direction", "reel-retention-and-growth"]
ALLOWED = {".md", ".yaml", ".json", ".ps1", ".py"}
VENDOR_PREFIX = "assets/vendor/paint-system/"
VENDOR_ZIP = VENDOR_PREFIX + "add-on-paint-system-v2.1.19.zip"
VENDOR_LICENSE = VENDOR_PREFIX + "LICENSE.txt"
VENDOR_DIGEST = "6c97bdea5913a134af5da7844cfc425e6ca0fbe9fa2f370904da17c008eb5ab2"
CC0_FILES = {'assets/vendor/blendkit-cc0/alpha-trees_1K_74659ede-ba2a-4421-af02-e7ec79cc161b.blend': ('9fadb0744003aeae2e96773e7fdf47d9e917df8f04a000e8beddafc02b26a8e2', 2424495, '45f8b2c9-08d1-4d0d-b3c5-80713c5b12fd', '13ba2cc0-5228-475f-a92b-b58ac00d1b0e'), 'assets/vendor/blendkit-cc0/rock-photoscanned_1K_c7224681-64de-499a-ab00-83eed882c0e7.blend': ('1f952c52bd6143472abebb9e9fea5c259fd0fba9f578e9587ec006a66679352b', 1410918, 'd861c1f2-958f-4a21-b713-a1e820db3c7b', '100a3f74-3c1b-49b4-aaf3-662ba5b7dd1d'), 'assets/vendor/blendkit-cc0/mossy-rock_1K_fcccc20c-c4d7-4799-af20-eb8bf99f4a7d.blend': ('489fb1b3ef20df0be02502a233bb1d27af8bd8f4f4452bcbaf349e803c4d29aa', 3008516, '387828ea-9cc8-419a-9e81-9d0ba32efd74', 'f67e3213-183d-4c52-abbe-d28596d05d36'), 'assets/vendor/blendkit-cc0/wood-procedural_3cf10131-e5ce-4b3f-9dcf-3946adecad63.blend': ('0cdd8e7ca32739097b52d6a7cb1ff6bd87d4ecce46a5030121e7c114913cf6da', 76022, '8fde31f6-9031-46ec-95ac-52c9174c7dd2', '5bab3d71-2eb8-4f33-aa4f-b498306ca3e1'), 'assets/vendor/blendkit-cc0/scan-tree_1K_a95c0f06-46ed-41cb-a1a6-935f191b2718.blend': ('10711d733eaa68cf7b71f2e16b3f6a608faefad9b2bdb8cf44ce5964d265cd99', 5105901, '3346f551-7ce6-493b-9635-9ab00d34d343', 'd196ac70-a678-41d3-966c-157de5d0c549'), 'assets/vendor/blendkit-cc0/forest_1K_2b2b59b2-0adb-4347-8226-731ea7a49e67.exr': ('3ac7a8273029c39528ec2f33aa012dbfe4778e2a400f4a68452b59ab89858115', 775766, 'd06c289b-b77e-4c99-bf11-32c22acc7bb0', '4af53336-5c7c-4c78-8860-3ff2cd6422f3')}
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
    all_entries = assets["assets"] + assets["additional_catalog"]
    vendors = [asset for asset in all_entries if asset.get("distribution") == "unmodified-official-archive"]
    if len(assets["assets"]) != 5 or len(vendors) != 1:
        errors.append("Incorrect reviewed archive inventory.")
    else:
        verify_vendor(vendors[0], errors)
    actual_cc0 = [a for a in all_entries if a.get("distribution") == "unmodified-cc0-asset"]
    if len(actual_cc0) != 6 or {a.get("repo_path") for a in actual_cc0} != set(CC0_FILES):
        errors.append("Unexpected CC0 asset inventory.")
    for asset in actual_cc0:
        path = asset.get("repo_path")
        if path not in CC0_FILES:
            continue
        digest, size, base_id, version_id = CC0_FILES[path]
        file = ROOT / path
        if (
            (asset.get("sha256"), asset.get("bytes"), asset.get("asset_base_id"), asset.get("asset_version_id"))
            != (digest, size, base_id, version_id)
            or asset.get("license_listing") != "CC0-1.0"
            or asset.get("source") != f"https://www.blendkit.com/asset-gallery-detail/{base_id}/"
            or not file.is_file()
            or file.stat().st_size != size
            or hashlib.sha256(file.read_bytes()).hexdigest() != digest
        ):
            errors.append(f"CC0 asset manifest or hash mismatch: {path}")
    for asset in all_entries:
        if not asset.get("source", "").startswith("https://"):
            errors.append(f"Missing public source for asset: {asset.get('name')}")
        if asset.get("distribution") not in {"link-only", "unmodified-official-archive", "unmodified-cc0-asset"}:
            errors.append(f"Unexpected distribution status: {asset.get('name')}")
        if asset.get("distribution") == "link-only" and asset.get("repo_path"):
            errors.append(f"Link-only item unexpectedly points to a local asset: {asset.get('name')}")
    for path in ROOT.rglob("*"):
        if ".git" in path.relative_to(ROOT).parts or not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if path.stat().st_size >= 100_000_000:
            errors.append(f"File exceeds 100 MB: {rel}")
        if rel.as_posix() == VENDOR_ZIP or rel.as_posix() in CC0_FILES:
            continue  # Exact upstream binary files are hash-pinned and verified above.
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
    print("One exact upstream archive, six CC0 binary files, licenses, CRC/hash, file limits and common disclosure checks passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
