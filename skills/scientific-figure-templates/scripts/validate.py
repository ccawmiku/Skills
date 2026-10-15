"""Validate data, figure files, visible bar observations, statistics, and documentation."""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import tempfile
import re
import numpy as np
import pandas as pd
from PIL import Image
import matplotlib.pyplot as plt
from matplotlib.collections import PathCollection
from matplotlib import font_manager as fm
from make_data import generate
from render import ROOT,STYLES,setup_fonts
from palettes import PALETTES,resolve,sample_plan
from layouts import make_figure,inspect_figure


def audit_statistics(d,df,style):
    fig,axes,_=make_figure(d,df,style);fig.set_size_inches(np.round(fig.get_size_inches(),2));fig.canvas.draw();inspect_figure(fig,axes)
    if d['kind']=='line':
        curves=[(np.asarray(line.get_xdata()),np.asarray(line.get_ydata())) for a in axes for line in a.lines]
        for g in d['groups']:
            z=df[df.group==g].groupby('x').y.mean();expected=z.to_numpy()
            assert any(x.shape==z.index.shape and y.shape==expected.shape and np.allclose(x.astype(float),z.index.to_numpy(),rtol=0,atol=1e-10) and np.allclose(y.astype(float),expected,rtol=0,atol=1e-10) for x,y in curves),f'Missing mean curve: {g}'
    elif d['kind']=='bar':
        horizontal=style.get('horizontal',False);visible=[];means=[]
        for a in axes:
            xx=sorted(a.get_xlim());yy=sorted(a.get_ylim())
            for collection in a.collections:
                if isinstance(collection,PathCollection):
                    xy=np.asarray(collection.get_offsets())
                    legend=a.get_legend()
                    if legend:
                        box=legend.get_window_extent(fig.canvas.get_renderer())
                        points=a.transData.transform(xy)
                        assert not any(box.contains(*point) for point in points),f'Legend hides raw observations: {style["layout"]}'
                    mask=(xy[:,0]>=xx[0])&(xy[:,0]<=xx[1])&(xy[:,1]>=yy[0])&(xy[:,1]<=yy[1])
                    visible.extend(xy[mask,0 if horizontal else 1].tolist())
            if a.get_ylabel().startswith('标准差'):continue
            for patch in a.patches:
                x=patch.get_x()+patch.get_width()/2;y=patch.get_y()+patch.get_height()/2
                if xx[0]<=x<=xx[1] and yy[0]<=y<=yy[1]:means.append(patch.get_width() if horizontal else patch.get_height())
        assert len(visible)==len(df),f'{style["layout"]}: visible observations {len(visible)} != {len(df)}'
        assert np.allclose(sorted(visible),sorted(df.value),rtol=0,atol=1e-9)
        expected=df.groupby(['group','category']).value.mean().to_numpy()
        assert len(means)==len(expected) and np.allclose(sorted(means),sorted(expected),rtol=0,atol=1e-10),f'Changed bar statistics: {style["layout"]}'
    plt.close(fig)


def main():
    import argparse,os
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--font-dir',default=os.environ.get('SCIENTIFIC_FONTS_DIR'))
    args=parser.parse_args()
    metadata=json.loads((ROOT/'data/datasets.json').read_text());manifest=json.loads((ROOT/'examples/manifest.json').read_text())
    datasets=metadata['datasets'];assert len(datasets)==24 and metadata['synthetic']
    assert set(Counter(d['kind'] for d in datasets).values())=={3}
    records=manifest['figures'];default=[r for r in records if r['palette']=='default'];alternatives=[r for r in records if r['palette']!='default']
    assert len(default)==240 and len(alternatives)==60 and len(records)==300
    assert len({(r['style'],r['palette'],r['dataset']) for r in records})==300
    assert Counter(r['style'] for r in default)=={code:24 for code in STYLES}
    assert len(list((ROOT/'examples').rglob('*.jpg')))==300
    plan=sample_plan(STYLES)
    expected={(code,p,kind+'_01') for code in STYLES for p in plan[code] for kind in ['line','bar']}
    assert {(r['style'],r['palette'],r['dataset']) for r in alternatives}==expected
    grouped=defaultdict(list)
    for r in records:
        with Image.open(ROOT/r['path']) as im:
            assert im.format=='JPEG' and im.mode=='RGB' and im.info.get('dpi')==(600,600)
            assert im.size==(r['width'],r['height']) and min(im.getpixel((0,0)))>=248
            im.verify()
        d=next(d for d in datasets if d['id']==r['dataset'])
        assert hashlib.sha256((ROOT/'data'/d['file']).read_bytes()).hexdigest()==r['csv_sha256']
        assert r['quality']==90 and r['synthetic'] and r['layout']==STYLES[r['style']]['layout']
        grouped[r['dataset']].append(r)
        if d['kind']=='bar':
            for limits in r['panel_limits']:
                assert limits['x' if r['layout']=='horizontal' else 'y'][0]==0
    for key,rs in grouped.items():
        assert len({r['csv_sha256'] for r in rs})==1
        for r in rs[1:]:
            for axis in ['x','y']:assert np.allclose(r['global_limits'][axis],rs[0]['global_limits'][axis],rtol=0,atol=1e-10),key
    with tempfile.TemporaryDirectory() as tmp:
        generate(Path(tmp))
        for p in (ROOT/'data').iterdir():assert p.read_bytes()==(Path(tmp)/'data'/p.name).read_bytes(),p.name
    for d in datasets:
        df=pd.read_csv(ROOT/'data'/d['file'])
        assert np.isfinite(df.select_dtypes(include='number').to_numpy()).all()
        if d['kind']=='line':assert set(df.groupby(['group','x']).size())=={d['n']}
        elif d['kind']=='bar':assert set(df.groupby(['group','category']).size())=={d['n']}
        elif d['kind']!='heatmap':assert set(df.groupby('group').size())=={d['n']}
        if d['kind']=='histogram':
            for _,z in df.groupby('group'):
                counts,e=np.histogram(z.value,bins=d['bin_edges']);assert counts.sum()==len(z),'Histogram dropped endpoint observations'
                h,e=np.histogram(z.value,bins=d['bin_edges'],density=True);assert np.isclose(np.sum(h*np.diff(e)),1)
    fonts=setup_fonts(args.font_dir)
    font=fm.get_font([fonts['latin']['path'],fonts['chinese']['path']]);mapping=font._get_fontmap('中文ABC123')
    assert all(mapping[c].family_name==fonts['chinese']['actual'] for c in '中文')
    assert all(mapping[c].family_name==fonts['latin']['actual'] for c in 'ABC123')
    audits=0
    for d in datasets:
        if d['kind'] not in ['line','bar']:continue
        df=pd.read_csv(ROOT/'data'/d['file'],dtype={'category':str} if d['kind']=='bar' else None)
        for code in STYLES:
            audit_statistics(d,df,resolve(STYLES[code],'P01'));audits+=1
    previews=list((ROOT/'previews').glob('*.jpg'));assert len(previews)==27
    for p in previews:
        with Image.open(p) as im:assert im.format=='JPEG';im.verify()
    for p in ROOT.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if '://' not in link and not link.startswith('#'):
                target=(p.parent/link.split('#')[0]).resolve()
                if target==(ROOT/'examples/validation.json').resolve():continue
                assert target.exists(),f'Broken link: {p}: {link}'
    report=dict(status='passed',main_figures=240,palette_figures=60,previews=27,shared_datasets=24,alternative_palettes=len(PALETTES),
        statistical_render_audits=audits,
        checks=['all 300 JPEGs: RGB / recorded dimensions / 600 dpi / white background','shared CSV hashes and canonical data domains',
                '24 datasets reproduce byte for byte','sample counts / finite values','histogram endpoints retained and densities normalized',
                'zero bar baselines including horizontal and auxiliary panels','60 line/bar render audits: exact mean curves / exact visible raw samples / exact bar means',
                'all audited axes: closed frames / inward ticks / dashed grids / text bounds','Chinese/Latin glyph mapping','all local Markdown links'],
        fonts={k:v['actual'] for k,v in fonts.items()})
    (ROOT/'examples/validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
