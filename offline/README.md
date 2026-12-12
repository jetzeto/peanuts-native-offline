# Peanuts Native Offline

Offline-first distribution of [Peanuts Native](https://github.com/igawa6/peanuts-native),
maintained at [jetzeto/peanuts-native-offline](https://github.com/jetzeto/peanuts-native-offline).
The original README, licenses and credits are retained unchanged.

## Build and updates

The `offline` branch tracks stable upstream releases. The Offline bundled release
workflow runs daily at 10:41 UTC and supports manual dispatch with a force rebuild.
It merges the latest release without resetting fork changes; a conflict stops the
workflow for manual resolution. A single concurrency group serializes synchronization
and publishing. Failed builds do not publish APKs or advance the completed-release
marker, so the next scheduled run retries. Each published release records the upstream
tag/commit and preserves source, source-only kits, checksums, notices and signed APK.
All builds remain prereleases until physical validation is recorded.

Build flags: `nxApp=peanuts`, `nxAppId=peanutsoffline`, `nxKits=bundled`,
`nxModKits=true`, `nxNextendo=false`, `nxPackEngine=native` with the stage produced
by upstream's `peanuts/scripts/ondevice-stage.sh`. The default `nxGames` list is
used without filtering. Mod kits are conversion recipes, not the user's mod files.
Generating standalone kits uses the fake engine only for that data-only Gradle task;
the APK build explicitly requires the real native engine and audits its libraries.

Android package `dev.nxnative.android.peanutsoffline` is separate from upstream.
Version code is 1000000000 plus this workflow's run number. Keep this workflow's
identity and signing secrets across maintenance; if it must be recreated, choose a
version-code base above the highest published code. Never uninstall to update.
Secrets `PEANUTS_KEYSTORE` (base64 PKCS12) and `PEANUTS_SIGN_PASS` hold the release key;
alias `peanutsoffline`. `signing-sha256.txt` is the public certificate fingerprint.
The owner must retain a separate private backup: GitHub secrets cannot be exported.
Do not rotate or regenerate the key for an ordinary update.

## Offline boundaries and validation

Bundled game/profile data, mod recipes, Python and native conversion tools are local.
Manual kit import is retained; network kit downloads are opt-in. Upstream's built-in
APK updater does not activate for this separate package; updates are downloaded from
this fork's releases. Optional companion catalogs, online multiplayer and optional
new kit downloads still use their configured services. Internet permission remains
for those optional features and local network play.

The app does not supply games, keys, firmware or mod payloads. Users must supply their
own lawful files locally. An available profile is not a promise every update/version
of that game works. Android ARM64, minimum API 31, plus upstream's game-specific
Android/Vulkan requirements apply. Native libraries and ZIP alignment are checked
for 16 KB pages before publication.

An APK audit and kit regression tests do not verify a real game conversion. On a
Galaxy S26 Ultra: install the signed APK, provide local lawful files, enable airplane
mode with Wi-Fi/mobile data off, perform a fresh conversion (not an existing pack),
then launch, play, save, restart and reload. Test manual kit import offline separately.
Record Android version, page size, GPU/driver, game revision and results without
publishing game data or keys. No physical-device success is claimed yet.

Root source is MIT; the full APK is a GPL-3.0-or-later aggregate. See `android/NOTICE.md`
and component licenses. Original developer credits and notices are unchanged.

## Public-source build differences

Upstream release builds require private captured prewarm seeds. This fork adds one
Gradle property, `nxRequireReleaseSeeds=false`, which permits an empty cache when
those private inputs are absent, as upstream already does for development builds.
It does not disable release signing or use a fake converter. Available seeds still
must match upstream's digest. Cold-start performance may differ from official APKs.
The original strict default remains unchanged for builds that omit the property.

Kit regression failures are recorded without preventing a diagnostic APK attempt.
Such failures block automatic release publication; inspect the run's artifacts for
the attempted APK and logs. No broken test is silently reclassified as passing.

The kit regression suite runs in an isolated Linux network namespace with no
network interfaces other than the namespace's inactive loopback. These synthetic
tests exercise kit handling without a network; they do not replace the Android
airplane-mode conversion and gameplay test described above.
