#!/usr/bin/env python3
"""Rewrite latest.json and SHA256SUMS.txt after replacing LuxeImage.apk / LuxeImage-Setup.exe.

    python3 tools/update-feed.py 1.2.0 --notes "AI Erase and masks"

LuxeImage (1.1.0 and newer) reads latest.json when it starts and offers the update when the version
here is newer than its own. The Android versionCode is read from the APK (needs aapt2 on PATH), or
pass --code. Commit and push all three files together.
"""
import argparse, hashlib, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://github.com/gatosolis/luxeimage-releases/raw/main/"
FILES = {"android": "LuxeImage.apk", "windows": "LuxeImage-Setup.exe"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def apk_version_code(path):
    if not shutil.which("aapt2"):
        return None
    out = subprocess.run(["aapt2", "dump", "badging", path], capture_output=True, text=True).stdout
    m = re.search(r"versionCode='(\d+)'", out)
    return int(m.group(1)) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("version", help="e.g. 1.2.0 (must match the builds)")
    ap.add_argument("--notes", default="", help="short 'What's new' text")
    ap.add_argument("--code", type=int, help="Android versionCode (default: read from the APK)")
    a = ap.parse_args()
    if not re.fullmatch(r"\d+(\.\d+){0,3}", a.version):
        sys.exit("version must look like 1.2.0")
    feed = {"app": "LuxeImage", "version": a.version, "notes": a.notes}
    sums = []
    for key, name in FILES.items():
        path = os.path.join(ROOT, name)
        digest = sha256(path)
        sums.append(f"{digest}  {name}")
        feed[key] = {"url": BASE + name, "sha256": digest}
    code = a.code or apk_version_code(os.path.join(ROOT, FILES["android"]))
    if not code:
        sys.exit("couldn't read the APK's versionCode: install aapt2 or pass --code")
    feed["android"]["versionCode"] = code
    with open(os.path.join(ROOT, "latest.json"), "w") as f:
        json.dump(feed, f, indent=2)
        f.write("\n")
    with open(os.path.join(ROOT, "SHA256SUMS.txt"), "w") as f:
        f.write("\n".join(sums) + "\n")
    print(json.dumps(feed, indent=2))


if __name__ == "__main__":
    main()
