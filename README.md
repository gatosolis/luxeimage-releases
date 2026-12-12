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

LuxeImage 1.1.0 and newer read [latest.json](latest.json) when they start and offer "Update" when it names a newer version. Nothing needs uninstalling: Android installs the new APK over the old app after you tap **Update**, and Windows installs and reopens LuxeImage by itself.

To publish a new build: replace `LuxeImage.apk` and `LuxeImage-Setup.exe`, run `python3 tools/update-feed.py <version> --notes "What's new"`, and commit all the changed files together.
