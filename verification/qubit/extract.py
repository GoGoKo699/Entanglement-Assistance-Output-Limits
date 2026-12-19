"""Regenerate rational trial data. By default compare against the published table."""
import argparse
import gzip
import json
from pathlib import Path

from tiny import certify
from middle import check
from replay import coverage, verify


def generate():
    rows = []

    def emit(region, method, *data):
        rows.append([region, method, *data])

    certify.run(emit)
    check.run(emit)
    coverage(rows)
    for row in rows:
        verify(row)
    return [[str(x) for x in row] for row in rows]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='write a checked candidate to a new file')
    output = parser.parse_args().output
    rows = generate()
    if output:
        data = json.dumps(rows, separators=(',', ':')).encode()
        with output.open('xb') as stream:
            stream.write(gzip.compress(data, mtime=0))
        print('Verified and saved', len(rows), 'rows to', output)
    else:
        published = Path(__file__).with_name('witness.json.gz')
        if rows != json.loads(gzip.decompress(published.read_bytes())):
            raise SystemExit('Verified proposals differ from the published table. '
                             'Trial points can depend on the platform. Use --output to inspect.')
        print('Reproduced and verified all', len(rows), 'published rows.')
