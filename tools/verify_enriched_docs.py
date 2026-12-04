"""Offline checks for authored model guides; never contacts an Integrator service."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        assert key not in result, f'Duplicate JSON key: {key}'
        result[key] = value
    return result


def verify():
    summary = json.loads((ROOT / 'data/enrichment-summary.json').read_text(encoding='utf-8'))
    source_pages = sorted((ROOT / 'data/model-pages').glob('*.md'))
    updated = set(summary['updatedModelCodes'])
    assert len(updated) == summary['updatedModelCount'] and 8 not in updated
    assert {int(p.name[:3]) for p in source_pages} == updated | {8}
    blocks = links = field_rows = 0
    combined = (ROOT / 'docs/ALL-MODELS.md').read_text(encoding='utf-8')
    for source in source_pages:
        output = ROOT / 'docs/models' / source.name
        text = source.read_text(encoding='utf-8')
        assert output.read_text(encoding='utf-8') == text, f'Stale page: {output}'
        assert '\ufffd' not in text, source
        assert '.txt' not in text and 'yerel örnek' not in text.lower(), source
        assert not re.search(r'(?:E:|E%3A)[/\\]', text, re.I), source
        assert not re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', text.replace('25.4.1.0', '')), source
        for guid in re.findall(r'\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b', text, re.I):
            assert guid == '00000000-0000-0000-0000-000000000000', (source, 'Concrete GUID')
        assert f'<a id="model-{int(source.name[:3])}"></a>' in text, source
        assert 'Giriş / çıkış alanları' in text, source
        field_section = text.split('Giriş / çıkış alanları', 1)[1]
        field_rows += sum(row.startswith('|') for row in field_section.splitlines())
        for block in re.findall(r'```json\s*\n(.*?)\n```', text, re.S):
            json.loads(block, object_pairs_hook=unique_keys)
            blocks += 1
        for link in re.findall(r'\]\(([^)]+)\)', text):
            if link.startswith(('http:', 'https:', '#')):
                continue
            path, _, anchor = link.partition('#')
            target = output.parent / path
            assert target.is_file(), (source, link)
            if anchor.startswith('t-'):
                assert f'id="{anchor}"' in target.read_text(encoding='utf-8'), (source, link)
            links += 1
        body = text.split('\n', 1)[1].replace('](../', '](')
        if re.search(r'^# ', body, flags=re.M):
            body = re.sub(r'^(#{1,5}) ', r'\1# ', body, flags=re.M)
        assert body in combined, f'Missing combined guide content: {source}'
    excluded = ROOT / 'docs/models/008-InvoiceR.md'
    assert hashlib.sha256(excluded.read_bytes()).hexdigest() == summary['excludedModel8Sha256']
    report = dict(passed=True, updatedModelPages=len(updated), authoredPagesChecked=len(source_pages),
                  jsonBlocksChecked=blocks, localLinksChecked=links, fieldTableRows=field_rows,
                  excludedModel8Unchanged=True, sourceReferencesAbsent=True, liveRequestsSent=False,
                  scope='Offline JSON, publication consistency, links, anonymization and excluded-model checks; not live business validation')
    (ROOT / 'docs/enrichment-validation.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    verify()
