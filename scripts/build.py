#!/usr/bin/env python3
"""Validate and package independent skills; no network or publication actions."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import yaml

ROOT = Path(__file__).resolve().parents[1]
FIXED_TIME = (2026, 1, 1, 0, 0, 0)
ALLOWED_EXTENSIONS = {'.md', '.txt', '.yaml', '.yml', '.svg', ''}
EXPLICIT_RULE = 'Use only when'
PRODUCT_NAMES = re.compile(r'\b(?:ChatGPT|OpenAI|Codex|Claude|Anthropic|Gemini|Copilot|Cursor)\b')
SECRET_PATTERNS = [
    re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----'),
    re.compile(r'\b(?:ghp_|gho_|ghu_|ghs_|ghr_|github_pat_|sk-proj-|sk-ant-)[A-Za-z0-9_-]{20,}'),
    re.compile(r'\bAKIA[0-9A-Z]{16}\b'),
    re.compile(r'\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b'),
]


def frontmatter(text: str) -> dict:
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n', text, re.S)
    if not match:
        raise ValueError('missing YAML frontmatter')
    metadata = yaml.safe_load(match.group(1))
    if not isinstance(metadata, dict) or set(metadata) != {'name', 'description'}:
        raise ValueError('frontmatter must contain exactly name and description')
    return metadata


def validate(root: Path) -> list[dict]:
    rows = json.loads((root / 'catalogue.json').read_text(encoding='utf-8'))
    ids = [row['id'] for row in rows]
    if not ids or len(ids) != len(set(ids)):
        raise ValueError('empty catalogue or duplicate skill identity')
    directories = {p.name for p in (root / 'skills').iterdir() if p.is_dir()}
    if set(ids) != directories:
        raise ValueError(f'catalogue/skill-directory mismatch: {set(ids) ^ directories}')
    icon_hashes = set()
    for row in rows:
        name = row['id']
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64:
            raise ValueError(f'invalid name: {name}')
        d = root / 'skills' / name
        for required in ['SKILL.md', 'assets/icon.svg', row['provenance'], 'LICENSING.md']:
            if not (d / required).is_file():
                raise ValueError(f'{name}: missing {required}')
        skill_text = (d / 'SKILL.md').read_text(encoding='utf-8')
        metadata = frontmatter(skill_text)
        desc = metadata['description']
        if metadata['name'] != name or not isinstance(desc, str) or not desc.strip() or len(desc) > 1024 or '<' in desc or '>' in desc:
            raise ValueError(f'{name}: invalid name/description')
        product = PRODUCT_NAMES.search(skill_text)
        if product:
            raise ValueError(f'{name}: SKILL.md names a specific AI product ({product.group(0)}); keep instructions tool-neutral')
        # Every tool reads the description, so an explicit-only rule must be stated there.
        activation = row.get('activation')
        if activation not in {'automatic', 'explicit'}:
            raise ValueError(f'{name}: catalogue activation must be automatic or explicit')
        if activation == 'explicit' and EXPLICIT_RULE not in desc:
            raise ValueError(f'{name}: explicit-only skill must say "{EXPLICIT_RULE}" in its description')
        # Optional display metadata for OpenAI tools. Other tools ignore it; no skill may depend on it.
        openai_yaml = d / 'agents/openai.yaml'
        if openai_yaml.is_file():
            config = yaml.safe_load(openai_yaml.read_text(encoding='utf-8'))
            if not isinstance(config.get('interface'), dict) or not config['interface'].get('display_name'):
                raise ValueError(f'{name}: missing display name')
            if config.get('policy') != {'allow_implicit_invocation': activation == 'automatic'}:
                raise ValueError(f'{name}: OpenAI policy disagrees with catalogue activation')
            for key in ['icon_small', 'icon_large']:
                icon = (d / config['interface'][key]).resolve()
                if not icon.is_relative_to(d.resolve()) or not icon.is_file():
                    raise ValueError(f'{name}: missing or external icon')
        icon_path = d / 'assets/icon.svg'
        icon = icon_path.read_bytes()
        digest = hashlib.sha256(icon).hexdigest()
        if digest in icon_hashes:
            raise ValueError(f'{name}: duplicate icon')
        icon_hashes.add(digest)
        tree = ET.fromstring(icon)
        for element in tree.iter():
            tag = element.tag.rsplit('}', 1)[-1]
            if tag not in {'svg', 'path', 'rect', 'circle', 'line', 'polyline', 'polygon', 'g'}:
                raise ValueError(f'{name}: unexpected SVG element {tag}')
            if any(k.lower().startswith('on') or 'href' in k.lower() or 'url(' in v.lower() for k,v in element.attrib.items()):
                raise ValueError(f'{name}: active/external SVG content')
        for p in d.rglob('*'):
            if p.is_symlink():
                raise ValueError(f'{name}: symlink {p.relative_to(d)}')
            if not p.is_file():
                continue
            if p.suffix.lower() not in ALLOWED_EXTENSIONS or (not p.suffix and p.name != 'LICENSE'):
                raise ValueError(f'{name}: unexpected file type {p.relative_to(d)}')
            t = p.read_text(encoding='utf-8')
            if any(pattern.search(t) for pattern in SECRET_PATTERNS):
                raise ValueError(f'{name}: potential secret in {p.relative_to(d)}')
            if p.suffix == '.md':
                # Resolve literal Markdown links to bundled Markdown and other relative files.
                for target in re.findall(r'\]\(([^)\s]+)\)', t):
                    if re.match(r'^[A-Za-z][A-Za-z0-9+.-]*:', target) or target.startswith('#'):
                        continue
                    local = target.split('#', 1)[0]
                    if not local or '<' in local or '>' in local:
                        continue
                    dest = (p.parent / local).resolve()
                    if not dest.is_relative_to(d.resolve()) or not dest.exists():
                        raise ValueError(f'{name}: unresolved local link {p.relative_to(d)} -> {target}')
                if p.name == 'SKILL.md':
                    for target in re.findall(r'`(references/[A-Za-z0-9._/-]+\.md)`', t):
                        if not (d / target).is_file():
                            raise ValueError(f'{name}: missing reference {target}')
        print(f'PASS {name}')
    return rows


def zip_bytes(z: zipfile.ZipFile, name: str, data: bytes) -> None:
    info = zipfile.ZipInfo(name, FIXED_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o100644 << 16
    z.writestr(info, data)


def build(root: Path, out: Path, rows: list[dict]) -> None:
    # Refuse ambiguous or unsafe output directories rather than delete arbitrary paths.
    if out != (root / 'dist').resolve():
        raise ValueError('output directory must be the repository dist directory')
    packages = out / 'skills'
    release = out / 'release'
    packages.mkdir(parents=True, exist_ok=True)
    release.mkdir(parents=True, exist_ok=True)
    expected = set()
    for row in rows:
        name = row['id']
        skill_dir = root / 'skills' / name
        dest = packages / name / 'skill.zip'
        dest.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(dest, 'w') as z:
            for p in sorted(skill_dir.rglob('*')):
                if p.is_file():
                    zip_bytes(z, f'{name}/{p.relative_to(skill_dir).as_posix()}', p.read_bytes())
        with zipfile.ZipFile(dest) as z:
            assert z.testzip() is None and f'{name}/SKILL.md' in z.namelist()
            assert {p.split('/')[0] for p in z.namelist()} == {name}
        named = release / f'{name}.zip'
        shutil.copyfile(dest, named)
        expected.add(named.name)
    collection = release / 'knowledge-work-skills-individual-zips.zip'
    with zipfile.ZipFile(collection, 'w') as z:
        zip_bytes(z, 'README.txt', b'Extract this archive; each skill folder contains one independent skill.zip. Review licence status before distribution. Do not upload the collection archive as one skill.\n')
        for row in rows:
            name = row['id']
            zip_bytes(z, f'{name}/skill.zip', (packages / name / 'skill.zip').read_bytes())
    with zipfile.ZipFile(collection) as z:
        assert z.testzip() is None
    expected.add(collection.name)
    stale = {p.name for p in release.glob('*.zip')} - expected
    if stale:
        raise ValueError(f'remove stale output archives before releasing: {sorted(stale)}')
    checksums = release / 'SHA256SUMS.txt'
    checksums.write_text(''.join(f'{hashlib.sha256((release/name).read_bytes()).hexdigest()}  {name}\n' for name in sorted(expected)), encoding='utf-8')
    print(f'Packaged {len(rows)} skills + collection; checksums in {checksums.relative_to(root)}')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--validate-only', action='store_true')
    args = parser.parse_args()
    try:
        rows = validate(ROOT)
        if not args.validate_only:
            build(ROOT, (ROOT / 'dist').resolve(), rows)
    except (ValueError, OSError, yaml.YAMLError, AssertionError, ET.ParseError) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
