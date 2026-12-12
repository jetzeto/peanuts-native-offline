import os
from pathlib import Path

print('Offline-first bundled build of Peanuts Native.\n')
print('Upstream tag: ' + os.environ['UPSTREAM_TAG'])
print('Upstream commit: ' + os.environ['UPSTREAM_COMMIT'])
print('''
Includes every game profile selected by upstream's default nxGames list,
available bundled mod-kit recipes, and the real native on-device conversion engine.
Manual kit importing remains available. Kit downloads remain opt-in.
No game files, console keys, firmware or game-derived conversion output are included.
Some game versions, GPU drivers and mods may have their own compatibility limits.

Package: dev.nxnative.android.peanutsoffline (ARM64). Updates use the fork's persistent key.
This package coexists with upstream; upstream app data is not automatically migrated.
Install future fork APKs over this package to retain its saves and settings.

Prerelease: packaging checks are automated; real offline conversion, gameplay and
Samsung Galaxy S26 Ultra operation have NOT been physically verified.
Optional companion catalogs, app/kit updates and online multiplayer can use external
services; they are not required for supported local conversion or local gameplay.

Preservation assets contain source-only build/mod kits, notices and corresponding
fork source. Historical releases are retained. CI artifacts expire after 90 days;
published release archives do not have that artifact expiration.

Credits: igawa6, davdxpx, Banana Native and all contributors named in the upstream
source and android/NOTICE.md. Root source is MIT; the complete APK is a GPL-3.0-or-later
aggregate with additional third-party notices. Preserve those licenses when sharing.
''')
