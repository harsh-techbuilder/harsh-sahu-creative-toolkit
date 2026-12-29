"""Structural and disclosure checks for the toolkit (Python 3, stdlib)."""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
import sys
import zipfile
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
NAMES = ["blender-production-toolkit","cinematic-action-animation","multiplayer-game-prototyping","cinematic-script-and-storyboard","2d-animation-production","facial-animation-and-lip-sync","motion-capture-and-retargeting","vfx-and-compositing","realistic-character-production","sound-design-and-voiceover-editing","blender-render-optimization","game-xr-asset-optimization", "code-motion-design-direction", "reel-retention-and-growth"]
ALLOWED = {".md", ".yaml", ".json", ".ps1", ".py"}
VENDOR_PREFIX = "assets/vendor/paint-system/"
VENDOR_ZIP = VENDOR_PREFIX + "add-on-paint-system-v2.1.19.zip"
VENDOR_LICENSE = VENDOR_PREFIX + "LICENSE.txt"
VENDOR_DIGEST = "6c97bdea5913a134af5da7844cfc425e6ca0fbe9fa2f370904da17c008eb5ab2"
CC0_FILES = {'assets/vendor/blendkit-cc0/alpha-trees_1K_74659ede-ba2a-4421-af02-e7ec79cc161b.blend': ('9fadb0744003aeae2e96773e7fdf47d9e917df8f04a000e8beddafc02b26a8e2', 2424495, '45f8b2c9-08d1-4d0d-b3c5-80713c5b12fd', '13ba2cc0-5228-475f-a92b-b58ac00d1b0e'), 'assets/vendor/blendkit-cc0/rock-photoscanned_1K_c7224681-64de-499a-ab00-83eed882c0e7.blend': ('1f952c52bd6143472abebb9e9fea5c259fd0fba9f578e9587ec006a66679352b', 1410918, 'd861c1f2-958f-4a21-b713-a1e820db3c7b', '100a3f74-3c1b-49b4-aaf3-662ba5b7dd1d'), 'assets/vendor/blendkit-cc0/mossy-rock_1K_fcccc20c-c4d7-4799-af20-eb8bf99f4a7d.blend': ('489fb1b3ef20df0be02502a233bb1d27af8bd8f4f4452bcbaf349e803c4d29aa', 3008516, '387828ea-9cc8-419a-9e81-9d0ba32efd74', 'f67e3213-183d-4c52-abbe-d28596d05d36'), 'assets/vendor/blendkit-cc0/wood-procedural_3cf10131-e5ce-4b3f-9dcf-3946adecad63.blend': ('0cdd8e7ca32739097b52d6a7cb1ff6bd87d4ecce46a5030121e7c114913cf6da', 76022, '8fde31f6-9031-46ec-95ac-52c9174c7dd2', '5bab3d71-2eb8-4f33-aa4f-b498306ca3e1'), 'assets/vendor/blendkit-cc0/scan-tree_1K_a95c0f06-46ed-41cb-a1a6-935f191b2718.blend': ('10711d733eaa68cf7b71f2e16b3f6a608faefad9b2bdb8cf44ce5964d265cd99', 5105901, '3346f551-7ce6-493b-9635-9ab00d34d343', 'd196ac70-a678-41d3-966c-157de5d0c549'), 'assets/vendor/blendkit-cc0/forest_1K_2b2b59b2-0adb-4347-8226-731ea7a49e67.exr': ('3ac7a8273029c39528ec2f33aa012dbfe4778e2a400f4a68452b59ab89858115', 775766, 'd06c289b-b77e-4c99-bf11-32c22acc7bb0', '4af53336-5c7c-4c78-8860-3ff2cd6422f3')}
POLYHAVEN_CC0_FILES = {
    'assets/vendor/polyhaven-cc0/mossy_forest/mossy_forest_1k.hdr': ('bd67c263fe6aa7264ecbede9d4078f0d4dff26b2fb4bed1815c471635da4c323', 1928894, '6fe9187425e83905a00f32a75a4690db', 'mossy_forest', 'https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/1k/mossy_forest_1k.hdr'),
    'assets/vendor/polyhaven-cc0/mossy_rock/mossy_rock_1k.blend': ('184a24d157be961e077035cc6ce3e2d2b6416d0b723f17eb0e5ed8b8e2462c4b', 216137, '326bf11d9b56d61e960a025e5430aeb1', 'mossy_rock', 'https://dl.polyhaven.org/file/ph-assets/Textures/blend/1k/mossy_rock/mossy_rock_1k.blend'),
    'assets/vendor/polyhaven-cc0/mossy_rock/textures/mossy_rock_diff_1k.jpg': ('4dbf37f1b0465c9c8914213163923be159716f5b97fb6946437b6c5e143ef540', 1124438, 'a57fbbf55269eb64f8d40708fe3af26c', 'mossy_rock', 'https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/mossy_rock/mossy_rock_diff_1k.jpg'),
    'assets/vendor/polyhaven-cc0/mossy_rock/textures/mossy_rock_disp_1k.png': ('fa0d663a55bd984bfc91426b2466a6cdac2b60756abe74b31129b35abd65462e', 1848751, '117f7a728bd4909adcf730206047c672', 'mossy_rock', 'https://dl.polyhaven.org/file/ph-assets/Textures/png/1k/mossy_rock/mossy_rock_disp_1k.png'),
    'assets/vendor/polyhaven-cc0/mossy_rock/textures/mossy_rock_nor_gl_1k.exr': ('d942cc9b391a8ee3c4a4d05f092c568c8eb7e356b707440d7396320c6096840c', 2114642, '4f319fdbd26955130924573d2256ee2f', 'mossy_rock', 'https://dl.polyhaven.org/file/ph-assets/Textures/exr/1k/mossy_rock/mossy_rock_nor_gl_1k.exr'),
    'assets/vendor/polyhaven-cc0/mossy_rock/textures/mossy_rock_rough_1k.exr': ('653463a87417e152db836106303b0d5b24f7d96065b04c60cd77e94a7bfabb2c', 1059402, 'c513b9747d2fc01aa2eca82d1d0d3787', 'mossy_rock', 'https://dl.polyhaven.org/file/ph-assets/Textures/exr/1k/mossy_rock/mossy_rock_rough_1k.exr'),
    'assets/vendor/polyhaven-cc0/rock_moss_set_01/rock_moss_set_01_1k.blend': ('ca584d6e9b00405666d2ada80ab9065b3f84a52f22de1972fb9da46fe9bbc9f3', 2697968, '8e45da22c52aa6d1f2cc685d56591065', 'rock_moss_set_01', 'https://dl.polyhaven.org/file/ph-assets/Models/blend/1k/rock_moss_set_01/rock_moss_set_01_1k.blend'),
    'assets/vendor/polyhaven-cc0/rock_moss_set_01/textures/rock_moss_set_01_diff_1k.jpg': ('40cea65d8aa4ee73a93b04af19963834d061eee9779c3fc2c1cba76eef812ccc', 168099, 'b8742301e6b4bc5683d2de712e83f772', 'rock_moss_set_01', 'https://dl.polyhaven.org/file/ph-assets/Models/jpg/1k/rock_moss_set_01/rock_moss_set_01_diff_1k.jpg'),
    'assets/vendor/polyhaven-cc0/rock_moss_set_01/textures/rock_moss_set_01_nor_gl_1k.exr': ('d86555deabb910ed82b2b770d852ba5aa931d373689ff7ae028574c7b310be99', 1571891, '6dc88738e972c3fbbaf1ccb3480b96cb', 'rock_moss_set_01', 'https://dl.polyhaven.org/file/ph-assets/Models/exr/1k/rock_moss_set_01/rock_moss_set_01_nor_gl_1k.exr'),
    'assets/vendor/polyhaven-cc0/rock_moss_set_01/textures/rock_moss_set_01_rough_1k.jpg': ('4d6ec46623abd8e2cdb855f59c7ce31873ad61b36b60e4de579e9e776a497c6b', 82624, 'ed9d8a2c863262f76f881346e8047c6a', 'rock_moss_set_01', 'https://dl.polyhaven.org/file/ph-assets/Models/jpg/1k/rock_moss_set_01/rock_moss_set_01_rough_1k.jpg'),
    'assets/vendor/polyhaven-cc0/textures/monks_forest_1k.hdr': ('366a42c7ef9a68175ddd388845fca5431af8ee0459e86f429a92d0b33f44de7f', 1928394, 'ee0aa7afd992a39d9cf71993f5713167', 'monks_forest', 'https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/1k/monks_forest_1k.hdr'),
}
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

def verify_recovery(errors):
    """Check the optional recovery snapshot for pinned official artifacts."""
    lock = json.loads((ROOT / "manifest/recovery-lock.json").read_text(encoding="utf-8"))
    expected = {"blender-5.3.0-win-x64", "whisper-runtime-b5907-win-x64", "whisper-tiny-multilingual",
                "mpfb", "sapling_tree_gen", "extra_mesh_objects", "grease_pencil_tools",
                "scatter_objects", "retarget", "looptools"}
    trusted = {"download.blender.org", "github.com", "huggingface.co", "extensions.blender.org"}
    ids, filenames = set(), set()
    for item in lock["automatic_artifacts"]:
        name, aid = item["filename"], item["id"]
        u = urlparse(item["url"])
        if (not name or name in filenames or aid in ids or PurePosixPath(name).name != name
            or "\\" in name or ":" in name or u.scheme != "https" or u.hostname not in trusted
            or u.username or u.password or u.query
            or not re.fullmatch(r"[a-f0-9]{64}", item["sha256"])
            or not isinstance(item["bytes"], int) or item["bytes"] <= 0
            or not item["integrity_source"].startswith("https://")
            or item["component"] not in {"Blender", "Whisper", "PublicAddons"}
            or item["action"] not in {"extract-portable", "copy-verified-model", "download-only"}):
            errors.append(f"Invalid recovery artifact: {aid}")
        ids.add(aid)
        filenames.add(name)
    if lock["schema_version"] != 1 or ids != expected:
        errors.append("Recovery lock inventory mismatch.")
    for item in lock["manual_tools"]:
        if not item.get("source", "").startswith("https://") or not item.get("tested_version") or not item.get("notes"):
            errors.append("Manual recovery reference incomplete.")
        if "observed_sha256" in item and not re.fullmatch(r"[a-f0-9]{64}", item["observed_sha256"]):
            errors.append("Invalid observed package hash.")
    hf = lock["hyperframes"]
    expected_paths = {"package_manifest": "recovery/hyperframes/package.json",
                      "package_lock": "recovery/hyperframes/package-lock.json"}
    for key, value in expected_paths.items():
        if hf[key] != value or hashlib.sha256((ROOT / value).read_text(encoding="utf-8-sig").encode("utf-8")).hexdigest() != hf[f"{key}_sha256"]:
            errors.append(f"HyperFrames recovery lock digest mismatch: {key}")
    package = json.loads((ROOT / expected_paths["package_manifest"]).read_text(encoding="utf-8"))
    npm = json.loads((ROOT / expected_paths["package_lock"]).read_text(encoding="utf-8"))
    if package["dependencies"] != {"hyperframes": hf["version"], "gsap": hf["gsap_version"]}:
        errors.append("HyperFrames direct dependency mismatch.")
    for name, item in npm["packages"].items():
        if not name:
            continue
        u = urlparse(item.get("resolved", ""))
        if u.scheme != "https" or u.hostname != "registry.npmjs.org" or u.query or u.username or u.password or not item.get("integrity", "").startswith("sha512-"):
            errors.append(f"Unpinned or non-public registry package: {name}")
    for name, ver, digest in (("hyperframes", hf["version"], hf["hyperframes_integrity"]), ("gsap", hf["gsap_version"], hf["gsap_integrity"])):
        entry = npm["packages"].get("node_modules/" + name, {})
        if entry.get("version") != ver or entry.get("integrity") != digest:
            errors.append(f"Direct npm dependency lock mismatch: {name}")
    req = json.loads((ROOT / "recovery/gnm/requirements-win-py312.json").read_text(encoding="utf-8"))["packages"]
    if len(req) != 62 or not all(re.fullmatch(r"[A-Za-z0-9_.-]+==[A-Za-z0-9_.+!-]+", x) for x in req):
        errors.append("Invalid GNM dated package-version snapshot.")
    compile((ROOT / "recovery/gnm/gnm_photo_export.py").read_text(encoding="utf-8"), "gnm_photo_export.py", "exec")


def main():
    errors = []
    verify_recovery(errors)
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
    polyhaven = [a for a in all_entries if a.get("distribution") == "unmodified-polyhaven-cc0-asset"]
    expected_assets = {"mossy_forest", "mossy_rock", "rock_moss_set_01", "monks_forest"}
    if len(polyhaven) != 4 or {a.get("asset_id") for a in polyhaven} != expected_assets:
        errors.append("Unexpected Poly Haven CC0 asset inventory.")
    seen_polyhaven = set()
    for asset in polyhaven:
        slug = asset.get("asset_id")
        files = asset.get("files", [])
        if (asset.get("license_listing") != "CC0-1.0"
            or asset.get("source") != f"https://polyhaven.com/a/{slug}"
            or asset.get("files_api") != f"https://api.polyhaven.com/files/{slug}"
            or asset.get("license_evidence") != "https://polyhaven.com/license ; https://creativecommons.org/publicdomain/zero/1.0/"
            or asset.get("file_count") != len(files)
            or asset.get("total_bytes") != sum(x.get("bytes", 0) for x in files)):
            errors.append(f"Poly Haven manifest metadata mismatch: {slug}")
        for entry in files:
            path = entry.get("repo_path")
            if path in seen_polyhaven or path not in POLYHAVEN_CC0_FILES:
                errors.append(f"Unexpected or duplicate Poly Haven file: {path}")
                continue
            seen_polyhaven.add(path)
            digest, size, md5, expected_slug, url = POLYHAVEN_CC0_FILES[path]
            file = ROOT / path
            if ((entry.get("sha256"), entry.get("bytes"), entry.get("md5"), slug, entry.get("download_url")) != (digest, size, md5, expected_slug, url)
                or not file.is_file() or file.stat().st_size != size):
                errors.append(f"Poly Haven manifest/size mismatch: {path}")
                continue
            payload = file.read_bytes()
            if hashlib.sha256(payload).hexdigest() != digest or hashlib.md5(payload).hexdigest() != md5:
                errors.append(f"Poly Haven file hash mismatch: {path}")
    if seen_polyhaven != set(POLYHAVEN_CC0_FILES):
        errors.append("Incomplete Poly Haven CC0 file set.")
    for asset in all_entries:
        if not asset.get("source", "").startswith("https://"):
            errors.append(f"Missing public source for asset: {asset.get('name')}")
        if asset.get("distribution") not in {"link-only", "unmodified-official-archive", "unmodified-cc0-asset", "unmodified-polyhaven-cc0-asset"}:
            errors.append(f"Unexpected distribution status: {asset.get('name')}")
        if asset.get("distribution") == "link-only" and asset.get("repo_path"):
            errors.append(f"Link-only item unexpectedly points to a local asset: {asset.get('name')}")
    for path in ROOT.rglob("*"):
        if ".git" in path.relative_to(ROOT).parts or not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if path.stat().st_size >= 100_000_000:
            errors.append(f"File exceeds 100 MB: {rel}")
        if rel.as_posix() == VENDOR_ZIP or rel.as_posix() in CC0_FILES or rel.as_posix() in POLYHAVEN_CC0_FILES:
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
    print("One exact upstream archive, 17 CC0 binary files, licenses, CRC/hash, file limits and common disclosure checks passed.")
    print("Recovery lock, public source provenance, npm integrity and GNM version snapshot passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
