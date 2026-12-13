# LuxeImage downloads

LuxeImage is a photo editor for Android and Windows from [LuxeSoft](https://luxesoft.co/luxeimage.html).

| Platform | Download |
| --- | --- |
| Android | [LuxeImage.apk](https://github.com/gatosolis/luxeimage-releases/raw/main/LuxeImage.apk) |
| Windows 10/11 (64-bit) | [LuxeImage-Setup.exe](https://github.com/gatosolis/luxeimage-releases/raw/main/LuxeImage-Setup.exe) |

**Android:** open the APK and allow installs from your browser when asked.
**Windows:** if SmartScreen says "Windows protected your PC", click **More info**, then **Run anyway**.

Checksums are in [SHA256SUMS.txt](SHA256SUMS.txt). Questions: see [luxesoft.co](https://luxesoft.co).

## Updates

LuxeImage keeps itself up to date; nothing needs uninstalling.

- **Windows:** LuxeImage 1.8.0 and newer download a new version quietly and install it when you close the app, so the next launch is the new version (Settings › General › "Install updates automatically" turns this off; then it asks first). You can also install and update it with winget: `winget install LuxeSoft.LuxeImage`, then `winget upgrade LuxeSoft.LuxeImage`.
- **Android:** 1.8.0 and newer update their app content by themselves, like a web app: the new version downloads on Wi-Fi (on mobile data it asks first) and starts the next time you open LuxeImage. Only releases that change the Android app itself still show **Update**, which opens Android's installer.

Every download is checked against the SHA-256 in [latest.json](latest.json) and only ever comes from this repository.

## Publishing a release

1. Replace `LuxeImage.apk` and `LuxeImage-Setup.exe`, and add the web bundle the Android build makes as `web/luxeimage-web-<version>.zip`.
2. `python3 tools/update-feed.py <version> --notes "What's new" --web web/luxeimage-web-<version>.zip` (add `--shell-changed` when the Android Java side changed).
3. Commit everything together, then tag it: `git tag v<version> && git push origin v<version>`.
4. `python3 tools/winget.py <version> --notes "What's new"` writes the winget manifests under `winget/`; submit that folder to microsoft/winget-pkgs.
