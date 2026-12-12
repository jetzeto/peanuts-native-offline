"""Fail closed if a release lacks bundled profiles, recipes or the native engine."""
import hashlib
import io
import json
import struct
import sys
import zipfile
from pathlib import Path

apk = Path(sys.argv[1])
props = Path('android/app/gradle.properties').read_text()
games = next(line.split('=', 1)[1].split(',') for line in props.splitlines() if line.startswith('nxGames='))
with zipfile.ZipFile(apk) as z:
    assert z.testzip() is None, 'Corrupt APK'
    names = z.namelist()
    tools_name = next(n for n in names if n.endswith('/tools.zip'))
    with zipfile.ZipFile(io.BytesIO(z.read(tools_name))) as tools:
        missing = [g for g in games if not any('dm/games/' + g + '/' in n for n in tools.namelist())]
        assert not missing, 'Missing bundled game data: ' + repr(missing)
    assert all('assets/profiles/' + g + '.profile.bin' in names for g in games), 'Missing runtime profiles'
    with zipfile.ZipFile(io.BytesIO(z.read('assets/pack/python.zip'))) as python_home:
        assert 'bin/nxpack_worker' in python_home.namelist(), 'Missing native conversion worker'
        embedded = {n: python_home.read(n) for n in python_home.namelist() if n.endswith('.so') or n == 'bin/nxpack_worker'}
    required = ['libpython3.14.so', 'libnxpack.so', 'libdmsh_xlate.so', 'libSPIRV-Tools-shared.so', 'libzbicdec.so', 'libcra.so', 'libdmsh_spvn.so', 'libdmsh_rwspin.so', 'libunoodle.so']
    for lib in required:
        assert 'lib/arm64-v8a/' + lib in names, 'Missing native converter ' + lib
    mods = [n for n in names if n.startswith('assets/kits/mods/') and n.endswith('.zip')]
    assert mods, 'No bundled mod recipes'
    bad_alignment = []
    elf_files = {n: z.read(n) for n in names if n.endswith('.so')}
    elf_files.update({'python.zip/' + n: data for n, data in embedded.items()})
    for name, data in elf_files.items():
        if data[:5] != b'\x7fELF\x02':
            continue
        phoff = struct.unpack_from('<Q', data, 32)[0]
        entsize, count = struct.unpack_from('<HH', data, 54)
        for i in range(count):
            off = phoff + i * entsize
            if struct.unpack_from('<I', data, off)[0] == 1 and struct.unpack_from('<Q', data, off + 48)[0] < 16384:
                bad_alignment.append(name)
    assert not bad_alignment, 'ELF libraries lack 16 KB support: ' + repr(sorted(set(bad_alignment)))
print(json.dumps({'apk': apk.name, 'sha256': hashlib.sha256(apk.read_bytes()).hexdigest(), 'bundled_games': len(games), 'bundled_mod_recipes': len(mods), 'native_converter': required, 'elf_16kb_alignment': True, 'embedded_python_elf_files': len(embedded), 'physical_device_conversion_tested': False}, indent=2))
