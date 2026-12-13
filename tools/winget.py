#!/usr/bin/env python3
"""Write the winget manifests for a release (Windows Package Manager, `winget install LuxeSoft.LuxeImage`).

    python3 tools/winget.py 1.8.0 --notes "What's new"

winget needs an installer link that never changes, so it points at a fixed commit, not main: pass
--ref <commit sha> (the commit that added this LuxeImage-Setup.exe; it stays reachable through its pull
request even after a squash merge) or a tag (default v<version>, if you pushed one). The files
land in winget/manifests/l/LuxeSoft/LuxeImage/<version>/; copy that folder into a fork of
microsoft/winget-pkgs (same path) and open a pull request there, or run
`wingetcreate update LuxeSoft.LuxeImage -v <version> -u <url> --submit` on Windows.
"""
import argparse, datetime, hashlib, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "LuxeSoft.LuxeImage"
SCHEMA = "1.12.0"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def q(s):
    return "'" + s.replace("'", "''") + "'"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("version")
    ap.add_argument("--notes", default="")
    ap.add_argument("--ref", help="commit sha or tag holding this installer (default v<version>)")
    a = ap.parse_args()
    if not re.fullmatch(r"\d+(\.\d+){0,3}", a.version):
        sys.exit("version must look like 1.8.0")
    if a.ref and not re.fullmatch(r"[0-9A-Za-z._-]+", a.ref):
        sys.exit("--ref must be a commit sha or tag name")
    v = a.version
    url = f"https://github.com/gatosolis/luxeimage-releases/raw/{a.ref or 'v' + v}/LuxeImage-Setup.exe"
    digest = sha256(os.path.join(ROOT, "LuxeImage-Setup.exe"))
    out = os.path.join(ROOT, "winget", "manifests", "l", "LuxeSoft", "LuxeImage", v)
    os.makedirs(out, exist_ok=True)
    head = "# Created with tools/winget.py (gatosolis/luxeimage-releases)\n"
    files = {
        f"{ID}.yaml": f"""{head}# yaml-language-server: $schema=https://aka.ms/winget-manifest.version.{SCHEMA}.schema.json

PackageIdentifier: {ID}
PackageVersion: {v}
DefaultLocale: en-US
ManifestType: version
ManifestVersion: {SCHEMA}
""",
        f"{ID}.installer.yaml": f"""{head}# yaml-language-server: $schema=https://aka.ms/winget-manifest.installer.{SCHEMA}.schema.json

PackageIdentifier: {ID}
PackageVersion: {v}
InstallerType: nullsoft
Scope: user
InstallModes:
- interactive
- silent
UpgradeBehavior: install
ReleaseDate: {datetime.date.today().isoformat()}
AppsAndFeaturesEntries:
- DisplayName: LuxeImage
  Publisher: LuxeSoft
  DisplayVersion: {v}
Installers:
- Architecture: x64
  InstallerUrl: {url}
  InstallerSha256: {digest}
ManifestType: installer
ManifestVersion: {SCHEMA}
""",
        f"{ID}.locale.en-US.yaml": f"""{head}# yaml-language-server: $schema=https://aka.ms/winget-manifest.defaultLocale.{SCHEMA}.schema.json

PackageIdentifier: {ID}
PackageVersion: {v}
PackageLocale: en-US
Publisher: LuxeSoft
PublisherUrl: https://luxesoft.co
PackageName: LuxeImage
PackageUrl: https://luxesoft.co/luxeimage.html
License: MIT OR Apache-2.0
ShortDescription: A Lightroom-style photo editor for RAW and JPEG photos, with on-device AI tools.
Description: LuxeImage edits RAW, JPEG and HEIC photos with light, color, detail and effects sliders, masks, AI Erase, presets, batch edits and cloud sync. Based on LightCraft.
Moniker: luxeimage
Tags:
- photo
- photo-editor
- raw
- image-editor
- lightroom
ReleaseNotes: {q(a.notes) if a.notes else "''"}
ReleaseNotesUrl: https://github.com/gatosolis/luxeimage-releases
ManifestType: defaultLocale
ManifestVersion: {SCHEMA}
""",
    }
    for name, text in files.items():
        with open(os.path.join(out, name), "w") as f:
            f.write(text)
    print(out)


if __name__ == "__main__":
    main()
