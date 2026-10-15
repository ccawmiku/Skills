"""Validate the complete delivery: image metadata, shared CSVs, limits, reproducibility."""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import tempfile

from PIL import Image
import numpy as np
import pandas as pd
from make_data import generate

ROOT=Path(__file__).resolve().parents[1]

def main():
    data=json.loads((ROOT/'data/datasets.json').read_text());manifest=json.loads((ROOT/'examples/manifest.json').read_text())
    assert data['synthetic'] and data['seed']==20261015
    datasets=data['datasets'];assert len(datasets)==24
    assert set(Counter(d['kind'] for d in datasets).values())=={3}
    records=manifest['figures'];assert len(records)==144
    assert Counter(r['style'] for r in records)=={f'{i:02d}':24 for i in range(1,7)}
    assert len({(r['style'],r['dataset']) for r in records})==144
    grouped=defaultdict(list)
    for r in records:
        p=ROOT/r['path'];assert p.exists()
        with Image.open(p) as im:
            assert im.format=='JPEG' and im.mode=='RGB'
            assert im.size==(3000,2280) and im.info['dpi']==(600,600)
            im.verify()
        d=next(d for d in datasets if d['id']==r['dataset'])
        assert hashlib.sha256((ROOT/'data'/d['file']).read_bytes()).hexdigest()==r['csv_sha256']
        assert r['quality']==90 and r['synthetic']
        grouped[r['dataset']].append(r)
    for key,rs in grouped.items():
        assert len(rs)==6 and len({r['csv_sha256'] for r in rs})==1
        for r in rs[1:]:
            assert np.allclose(r['limits']['x'],rs[0]['limits']['x'],rtol=0,atol=1e-12),key
            assert np.allclose(r['limits']['y'],rs[0]['limits']['y'],rtol=0,atol=1e-12),key
    with tempfile.TemporaryDirectory() as tmp:
        generate(Path(tmp))
        for p in (ROOT/'data').iterdir():
            assert p.read_bytes()==(Path(tmp)/'data'/p.name).read_bytes(),f'Nonreproducible {p.name}'
    # Check source values, density support and declared sample sizes.
    for d in datasets:
        df=pd.read_csv(ROOT/'data'/d['file'])
        assert np.isfinite(df.select_dtypes(include='number').to_numpy()).all(),d['id']
        if d['kind']=='line':assert set(df.groupby(['group','x']).size())=={d['n']}
        elif d['kind']=='bar':assert set(df.groupby(['group','category']).size())=={d['n']}
        elif d['kind']!='heatmap':assert set(df.groupby('group').size())=={d['n']}
        if d['kind']=='bar':assert all(r['limits']['y'][0]==0 for r in grouped[d['id']])
        if d['kind']=='histogram':
            assert len(d['bin_edges'])==21
            for _,z in df.groupby('group'):
                h,e=np.histogram(z.value,bins=d['bin_edges'],density=True)
                assert np.isclose(np.sum(h*np.diff(e)),1)
    previews=list((ROOT/'previews').glob('*.jpg'));assert len(previews)==8
    for p in previews:
        with Image.open(p) as im:assert im.format=='JPEG';im.verify()
    # Verify relative Markdown links that point to delivered local files.
    import re
    for p in ROOT.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if '://' not in link and not link.startswith('#'):
                target=(p.parent/link.split('#')[0]).resolve()
                if target==(ROOT/'examples/validation.json').resolve(): continue  # this run writes the report below
                assert target.exists(),f'Broken link: {p}: {link}'
    report=dict(status='passed',figures=144,previews=8,shared_datasets=24,
        checks=['JPEG encoding/RGB/3000x2280/600dpi','all dataset hashes match','six styles share exact axis limits',
                'fixed-seed data regenerate byte for byte','sample counts and finite inputs','zero bar baselines','normalized histograms','local documentation links'],
        fonts={k:v['actual'] for k,v in manifest['fonts'].items()})
    (ROOT/'examples/validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
