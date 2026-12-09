"""Verify wheel RECORD integrity and compare portable package contents."""
import base64
import csv
import hashlib
import io
import sys
from pathlib import PurePosixPath
import zipfile


def members(archive):
    for name in archive.namelist():
        parts = name.rstrip('/').split('/')
        if any(part in ('', '.', '..') for part in parts) or '\\' in name or ':' in name or PurePosixPath(name).is_absolute():
            raise ValueError(f'Unsafe ZIP member: {name}')
    names = [n for n in archive.namelist() if not n.endswith('/')]
    if len(names) != len(set(names)):
        raise ValueError('Duplicate ZIP members')
    return {n: archive.read(n) for n in names}


def read_wheel(path):
    path = str(path)
    with zipfile.ZipFile(path) as outer:
        if path.endswith('.whl'):
            data = members(outer)
        else:
            names = [n for n in outer.namelist() if n.endswith('.whl')]
            if len(names) != 1:
                raise ValueError('Expected exactly one wheel')
            with zipfile.ZipFile(io.BytesIO(outer.read(names[0]))) as wheel:
                data = members(wheel)
    record, = [n for n in data if n.endswith('.dist-info/RECORD')]
    seen = set()
    for name, digest, size in csv.reader(io.StringIO(data[record].decode('utf-8'))):
        if name in seen or name not in data:
            raise ValueError(f'Invalid RECORD entry: {name}')
        seen.add(name)
        if name == record:
            if digest or size:
                raise ValueError('Invalid RECORD self-entry')
            continue
        expected = 'sha256=' + base64.urlsafe_b64encode(hashlib.sha256(data[name]).digest()).decode().rstrip('=')
        if digest != expected or size != str(len(data[name])):
            raise ValueError(f'Integrity failure: {name}')
    if seen != data.keys():
        raise ValueError('Unrecorded wheel members')
    del data[record]
    for name in data:
        if name.endswith(('.py', '.txt', '.svg', '/METADATA', '/WHEEL')):
            data[name] = data[name].replace(b'\r\n', b'\n')
    return data


def main(paths):
    if not paths:
        raise ValueError('Supply at least one wheel')
    baseline = read_wheel(paths[0])
    for path in paths[1:]:
        if read_wheel(path) != baseline:
            raise ValueError(f'Package contents differ: {path}')
    print(f'Verified {len(paths)} wheel(s), {len(baseline)} payload files each')


if __name__ == '__main__':
    main(sys.argv[1:])
