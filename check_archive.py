"""Check packaged file integrity and internal links without running any research."""
import gzip
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def file(name):
    path = ROOT / name
    require(path.is_file() and path.resolve().is_relative_to(ROOT), f'Missing or invalid file {name}')
    return path


def rows(table):
    with file(f'tables/{table}.tsv').open(encoding='utf-8') as stream:
        header = next(stream).rstrip('\n').split('\t')
        for number, line in enumerate(stream, 2):
            values = line.rstrip('\n').split('\t')
            require(len(header) == len(values), f'{table}.tsv row {number} has the wrong column count')
            yield dict(zip(header, values))


def dataset(name):
    text = file(name).read_text(encoding='utf-8')
    marker = '<script id="dataset" type="application/json">'
    return json.loads(text.split(marker, 1)[1].split('</script>', 1)[0])


def main():
    hashes = {}
    for item in rows('files'):
        name = item['path']
        require(name not in hashes, f'Duplicate file name {name}')
        contents = file(name).read_bytes()
        sha = hashlib.sha256(contents).hexdigest()
        require(sha == item['sha256'] and len(contents) == int(item['bytes']), f'File changed {name}')
        if name.endswith('.gz'):
            gzip.decompress(contents)
        hashes[name] = sha
    print(f'{len(hashes):,} indexed files match their sizes and SHA-256 digests.')
    index = dataset('index.html')
    inventory = dataset('files.html')
    require({r[1] for r in inventory} == set(hashes), 'File search differs from inventory')
    for name, _, _, expected in index['tables']:
        require(sum(1 for _ in rows(name)) == expected, f'Row count mismatch in {name}')
    for _, _, _, _, links in index['guide']:
        for _, target in links:
            file(target)
    for page in ('INDEX.md', 'README.md'):
        for link in re.findall(r'\]\(([^)]+)\)', file(page).read_text(encoding='utf-8')):
            if not link.startswith(('#', 'https://', 'http://')):
                name = unquote(link.split('#')[0])
                if name.endswith('/'):
                    require((ROOT / name).is_dir(), f'Missing directory {name}')
                else:
                    file(name)
    for row in rows('supplementary-posts'):
        capture = file(row['file'])
        if row['line']:
            lines = capture.read_text(encoding='utf-8').splitlines()
            require(0 < int(row['line']) <= len(lines), f'Bad line for {capture}')
            json.loads(lines[int(row['line']) - 1])
    for row in rows('complete'):
        file(row['local_post'])
        file(row['evidence'])
    for tag, key in [('readings', 'reading_id'), ('source-links', 'source_id')]:
        for row in rows(tag):
            require(row['evidence'] in hashes, f'Missing export for {row[key]}')
            file(row['local_post'])
    pointers = {}
    for row in rows('evidence'):
        key = (row['id'], row['associated_with'], row['record_id'], row['library_export'])
        pointers[key] = pointers.get(key, 0) + 1
    post_count = reading_count = source_count = evidence_count = 0
    for row in rows('posts'):
        post = json.loads(file(row['local_post']).read_bytes())
        post_count += 1
        linked = index['posts'][row['path']]
        require(post['id'] == row['id'] == linked[0], f"Post ID mismatch for {row['path']}")
        require(post['path'] == row['path'], f"Post path mismatch for {row['id']}")
        if row['early_record']:
            file(row['early_record'])
        for field, tag, column in [('decodings', 'reading', 5), ('sourceMatches', 'source', 6)]:
            require(len(post[field]) == len(linked[column]), f"Index mismatch for {row['id']}")
            for item in post[field]:
                reading_count += int(tag == 'reading')
                source_count += int(tag == 'source')
                for ev in item['evidence']:
                    path = ev['href']
                    require(hashes.get(path) == ev['exportedSha256'], f'Export mismatch for {path}')
                    key = (row['id'], tag, item['id'], path)
                    require(pointers.get(key, 0) > 0, f'Missing table pointer {key}')
                    pointers[key] -= 1
                    evidence_count += 1
                for part in item.get('segments', []):
                    if part.get('href'):
                        file(part['href'])
    require(not any(pointers.values()), 'Orphaned evidence references')
    counts = (post_count, reading_count, source_count, evidence_count)
    require(counts == (10327, 1168, 2405, 8394), f'Unexpected totals {counts}')
    print(f'{post_count:,} posts, {reading_count:,} readings, {source_count:,} source connections '
          f'and {evidence_count:,} evidence pointers agree across the index and archive.')


if __name__ == '__main__':
    main()
