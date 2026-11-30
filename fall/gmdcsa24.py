"""GMDCSA24 fall dataset: download the videos and read the per-video falling intervals.

GMDCSA24 (MIT license) has 4 subjects acting falls and daily activities (ADL) indoors.
Each Subject folder has Fall/ and ADL/ videos plus Fall.csv / ADL.csv whose last column
lists labelled segments such as "Falling (SW)[3.4 to 6]; Sitting[0 to 3.4]".
https://github.com/ekramalam/GMDCSA24-A-Dataset-for-Human-Fall-Detection-in-Videos
"""
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

REPO = 'ekramalam/GMDCSA24-A-Dataset-for-Human-Fall-Detection-in-Videos'
# Pinned so the training set cannot silently change.
COMMIT = '5abac7693229900cf80f722e878fbb119211fc1c'
RAW = f'https://raw.githubusercontent.com/{REPO}/{COMMIT}'
ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data' / 'gmdcsa24'
SUBJECTS = (1, 2, 3, 4)
CATEGORIES = ('Fall', 'ADL')
SEGMENT = re.compile(r'\[\s*([\d.]+)\s*to\s*([\d.]+)\s*\]')


def parse_segments(line):
    """Return [(name, start, end)] for every "Name[a to b]" segment in one CSV row."""
    segments = []
    previous = 0
    for match in SEGMENT.finditer(line):
        name = re.split(r'[;,]', line[previous:match.start()])[-1].strip(' :')
        segments.append((name, float(match.group(1)), float(match.group(2))))
        previous = match.end()
    return segments


def falling_intervals(line):
    """Falling segments of one row; ADL rows have none."""
    return [(start, end) for name, start, end in parse_segments(line) if 'fall' in name.lower()]


def read_labels(subject, category, text):
    rows = {}
    for line in text.splitlines():
        if not line.strip() or line.startswith('File'):
            continue
        file_name = line.split(',', 1)[0].strip()
        if not file_name.endswith('.mp4'):
            continue
        rows[file_name] = {
            'id': f'S{subject}_{category}_{file_name[:-4]}', 'subject': subject, 'category': category,
            'file': f'Subject {subject}/{category}/{file_name}',
            'falls': falling_intervals(line) if category == 'Fall' else [],
            'segments': parse_segments(line),
        }
    return rows


def _get(url):
    with urllib.request.urlopen(url, timeout=120) as response:
        return response.read()


def download():
    """Download all videos and write data/gmdcsa24/index.json; skips files already present."""
    index = []
    for subject in SUBJECTS:
        for category in CATEGORIES:
            folder = f'Subject {subject}/{category}'
            text = _get(f'{RAW}/{urllib.parse.quote(folder)}.csv').decode('utf-8-sig')
            for row in read_labels(subject, category, text).values():
                target = DATA / row['file']
                if not target.is_file():
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(_get(f'{RAW}/{urllib.parse.quote(row["file"])}'))
                index.append(row)
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / 'index.json').write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding='utf-8')
    return index


def load_index():
    return json.loads((DATA / 'index.json').read_text(encoding='utf-8'))


if __name__ == '__main__':
    rows = download()
    falls = sum(r['category'] == 'Fall' for r in rows)
    print(f'{len(rows)} videos ({falls} Fall, {len(rows) - falls} ADL) in {DATA}')
