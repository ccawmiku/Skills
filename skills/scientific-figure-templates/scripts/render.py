"""Render ten restrained scientific styles from shared CSVs. Run with --help."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import warnings

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import LinearSegmentedColormap, Normalize, TwoSlopeNorm
from matplotlib.ticker import MaxNLocator, AutoMinorLocator
from matplotlib.text import Text
import numpy as np
import pandas as pd
from scipy.stats import t
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
KINDS=['line','bar','scatter','box','violin','histogram','heatmap','interval']
STYLES={
 '01':dict(name='蓝橙经典', colors=['#2864A0','#D47A32','#419789','#8B6D9C','#757575'],markers=['o','s','^','D'],lines=['-','-','-'],fill='solid',hatches=['','',''],width=1.65,band=.14,bins='stepfilled',cmap=['#F2F6FA','#9DBFD6','#245684']),
 '02':dict(name='冷色开放', colors=['#217F86','#5363A5','#4B93B7','#758C9B','#373E53'],markers=['o','D','s','^'],lines=['-','--','-.'],fill='open',hatches=['','',''],width=1.55,band=.07,bins='step',cmap=['#F1F7F7','#99CBCB','#28577F']),
 '03':dict(name='暖色细纹', colors=['#993F50','#B28235','#526B82','#A97058','#6E586F'],markers=['s','^','o','D'],lines=['-','--',':'],fill='light',hatches=['','//','..'],width=1.65,band=.09,bins='stepfilled',cmap=['#FBF7EF','#D9B785','#86505B']),
 '04':dict(name='黑白印刷', colors=['#202020','#666666','#999999','#B5B5B5','#444444'],markers=['o','s','^','D'],lines=['-','--','-.'],fill='open',hatches=['','///','xxx'],width=1.6,band=.08,bins='step',cmap=['#FAFAFA','#BDBDBD','#303030']),
 '05':dict(name='自然低饱和', colors=['#39735A','#A56D51','#637F96','#94815F','#64616E'],markers=['D','o','v','s'],lines=['-','-','--'],fill='soft',hatches=['','',''],width=1.9,band=.11,bins='stepfilled',cmap=['#F4F7F2','#A4C2AF','#315D4D']),
 '06':dict(name='紫青精确', colors=['#6C568D','#238B91','#B68B41','#5C7088','#8A6675'],markers=['^','s','o','D'],lines=['-','-.','--'],fill='outline',hatches=['','',''],width=1.45,band=.06,bins='step',cmap=['#F7F4FA','#B9ACD2','#514774']),
 '07':dict(name='墨线彩点', colors=['#254A68','#A84F45','#5E8269','#927243','#736280'],markers=['o','D','s','^'],lines=['-','--','-.'],fill='soft',hatches=['','',''],width=1.35,band=.07,bins='step',cmap=['#F4F7F9','#9BAFBE','#254A68'],neutral=True,bar_width=.16,marker_size=5.0),
 '08':dict(name='横向舒展', colors=['#3B6E85','#997047','#767A4C','#88617A','#536B65'],markers=['s','o','D','^'],lines=['-','--','-.'],fill='light',hatches=['','',''],width=1.5,band=0,bins='step',cmap=['#F5F8F8','#ADCAD2','#3B6E85'],horizontal=True,uncertainty='envelope',marker_every=1000),
 '09':dict(name='逐点区间', colors=['#415889','#9C654F','#4A837E','#947898','#7C8145'],markers=['o','^','s','D'],lines=['-','--','-.'],fill='outline',hatches=['','',''],width=1.4,band=0,bins='stepfilled',cmap=['#F5F6FA','#B2BFD6','#415889'],uncertainty='errorbar',raw_markers=True,bar_width=.19,box_width=.38,violin_width=.62),
 '10':dict(name='分面比较', colors=['#367473','#9B5D67','#8D7A45','#646B95','#64875E'],markers=['D','s','o','^'],lines=['-','--','-.'],fill='light',hatches=['','|','-'],width=1.8,band=.12,bins='stepfilled',cmap=['#F3F8F7','#A6C9C5','#367473'],facets=True,box_width=.42),

}

# Layout is independent of colour. 01 is retained as the comparison baseline.
STYLES['01'].update(name='标准叠加',layout='overlay')
STYLES['02'].update(name='纵向分面',layout='series_rows')
STYLES['03'].update(name='横向比较',layout='horizontal',horizontal=True,uncertainty='envelope',band=0)
STYLES['04'].update(name='单色分栏',layout='category_columns',monochrome=True,band=0,uncertainty='errorbar')
STYLES['05'].update(name='原始数据优先',layout='raw_overlay',raw_trajectories=True,split_distribution=True,bar_width=.24,bar_body=.45,bar_shift=-.05,raw_shift=.06)
STYLES['06'].update(name='区段对照',layout='window_columns')
STYLES['07'].update(name='直接标识',layout='direct_labels')
STYLES['08'].update(name='均值波动双层',layout='uncertainty_panel',horizontal=False,uncertainty='none')
STYLES['09'].update(name='汇总原始并列',layout='summary_raw',uncertainty='errorbar')
STYLES['10'].update(name='组别区段矩阵',layout='matrix')
from palettes import PALETTES, resolve, sample_plan

def setup_fonts(font_dir=None,allow_fallback=False):
    if font_dir:
        for p in sorted(Path(font_dir).glob('*')):
            if p.suffix.lower() in ('.ttf','.otf','.ttc'): fm.fontManager.addfont(str(p))
    actual={}
    for role,wanted,fallback in [('latin','Times New Roman','Liberation Serif'),('chinese','SimHei','Noto Sans CJK SC')]:
        try: path=fm.findfont(fm.FontProperties(family=wanted),fallback_to_default=False)
        except ValueError:
            if not allow_fallback: raise RuntimeError(f'Missing {wanted}; supply --font-dir with your locally available fonts, or explicitly use --allow-font-fallback.')
            path=fm.findfont(fm.FontProperties(family=fallback),fallback_to_default=False)
        actual[role]=dict(requested=wanted,actual=fm.FontProperties(fname=path).get_name(),path=path)
    plt.rcParams.update({'font.family':[actual['latin']['actual'],actual['chinese']['actual']],
       'font.size':10.0,'axes.labelsize':11,'xtick.labelsize':9.5,'ytick.labelsize':9.5,
       'legend.fontsize':8.4,'axes.unicode_minus':True,'axes.linewidth':1.4,
       'figure.facecolor':'white','axes.facecolor':'white','savefig.facecolor':'white',
       'text.color':'#202020','axes.labelcolor':'#202020','xtick.color':'#202020','ytick.color':'#202020'})
    return actual

def apply_axes(ax):
    for sp in ax.spines.values(): sp.set_visible(True);sp.set_linewidth(1.4);sp.set_color('#252525')
    ax.tick_params(which='both',direction='in',top=False,right=False,width=1.1,length=4.0)
    ax.tick_params(which='minor',length=2.2,width=.85)
    ax.set_axisbelow(True)
    ax.grid(True,which='major',color='#C3C7CC',linewidth=.55,linestyle=(0,(4,3)),alpha=.75)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax.xaxis.set_minor_locator(AutoMinorLocator(2));ax.yaxis.set_minor_locator(AutoMinorLocator(2))
    ax.margins(x=.06,y=.12)

def tint(c, strength=.2):
    from matplotlib.colors import to_rgb
    return tuple(1-strength+strength*v for v in to_rgb(c))

def face(st,c):
    return {'solid':c,'open':'white','light':tint(c,.23),'soft':tint(c,.58),'outline':tint(c,.06)}[st['fill']]

def draw(ax,d,df,st):
    """Public chart entry point; df and metadata may be replaced with real data."""
    apply_axes(ax)
    kind=d['kind'];cols=st['colors'];groups=d.get('groups',[])
    if st.get('horizontal') and kind in ['bar','box','violin','histogram']:
        from layouts import draw_horizontal
        return draw_horizontal(ax,d,df,st)
    ax.set_xlabel(d['xlabel']);ax.set_ylabel(d['ylabel'])
    if kind=='line':
        for i,g in enumerate(groups):
            z=df[df.group==g].groupby('x').y.agg(['mean','std']);x=z.index.to_numpy();y=z['mean'].to_numpy();sd=z['std'].to_numpy()
            if st.get('raw_trajectories'):
                for _,trajectory in df[df.group==g].groupby('replicate'):
                    ax.plot(trajectory.x,trajectory.y,color=cols[i],alpha=.18,lw=.65,zorder=1.6)
            ax.fill_between(x,y-sd,y+sd,color=cols[i],alpha=st['band'],linewidth=0,zorder=1.5)
            if st.get('uncertainty')=='envelope':
                ax.plot(x,y-sd,color=cols[i],lw=.65,ls=(0,(2,3)),alpha=.65,zorder=2)
                ax.plot(x,y+sd,color=cols[i],lw=.65,ls=(0,(2,3)),alpha=.65,zorder=2)
            elif st.get('uncertainty')=='errorbar':
                ax.errorbar(x,y,yerr=sd,fmt='none',ecolor=cols[i],elinewidth=.75,capsize=1.6,capthick=.7,zorder=2)
            ax.plot(x,y,color='#333333' if st.get('neutral') else cols[i],lw=st['width'],ls=st['lines'][i],marker=st['markers'][i],ms=st.get('marker_size',4.6),
                    mfc=cols[i] if st.get('neutral') else face(st,cols[i]),mec=cols[i],mew=1.05,markevery=st.get('marker_every',max(1,len(x)//8)),label=g,zorder=3)
        values=df.groupby(['group','x']).y.agg(['mean','std']);low=(values['mean']-values['std']).min();high=(values['mean']+values['std']).max();pad=(high-low)*.13
        ax.set_ylim(low-pad,high+pad);xpad=(df.x.max()-df.x.min())*.018;ax.set_xlim(df.x.min()-xpad,df.x.max()+xpad)
        ax.legend(loc='best',frameon=True)
    elif kind=='bar':
        cats=d['categories'];x=np.arange(len(cats));w=st.get('bar_width',.23)
        for i,g in enumerate(groups):
            means=[];sds=[]
            for j,cat in enumerate(cats):
                vals=df[(df.group==g)&(df.category.astype(str)==str(cat))].value.to_numpy();means.append(vals.mean());sds.append(vals.std(ddof=1))
                jitter=np.linspace(-w*.21,w*.21,len(vals))
                if not st.get('hide_raw'): ax.scatter(np.full(len(vals),x[j]+(i-(len(groups)-1)/2)*w)+jitter+st.get('raw_shift',0),vals,s=8.5,marker=st['markers'][i] if st.get('raw_markers') else 'o',facecolors=cols[i] if st.get('neutral') or st.get('raw_markers') else '#252525',edgecolors='white',linewidths=.24,alpha=.73,zorder=4)
            ax.bar(x+(i-(len(groups)-1)/2)*w+st.get('bar_shift',0),means,w*st.get('bar_body',.89),label=g,color=face(st,cols[i]),edgecolor='#333333' if st.get('neutral') else cols[i],linewidth=1.15,hatch=st['hatches'][i],zorder=2)
            if not st.get('hide_sd'): ax.errorbar(x+(i-(len(groups)-1)/2)*w+st.get('bar_shift',0),means,yerr=sds,fmt='none',ecolor='#333333',elinewidth=.9,capsize=2.2,capthick=.9,zorder=3)
        ax.set_xticks(x,cats);ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
        ax.set_ylim(0,df.value.max()*1.30);ax.set_xlim(-.6,len(cats)-.4)
        ax.legend(loc='upper left',ncols=3,columnspacing=.8,handlelength=1.2,handletextpad=.45,frameon=True)
    elif kind=='scatter':
        for i,g in enumerate(groups):
            z=df[df.group==g];ax.scatter(z.x,z.y,label=g,s=22,marker=st['markers'][i],facecolors=face(st,cols[i]),edgecolors='#333333' if st.get('neutral') else cols[i],linewidths=.85,alpha=.82,zorder=3)
        ax.legend(loc='best',frameon=True)
    elif kind in ['box','violin']:
        vals=[df[df.group==g].value.to_numpy() for g in groups];positions=np.arange(1,len(groups)+1)
        if kind=='box':
            bp=ax.boxplot(vals,positions=positions-(.16 if st.get('split_distribution') else 0),widths=st.get('box_width',.38 if st.get('split_distribution') else .53),patch_artist=True,showfliers=False,whis=1.5,
                 medianprops=dict(color='#1C1C1C',linewidth=1.55),whiskerprops=dict(color='#444444',linewidth=1),capprops=dict(color='#444444',linewidth=1))
            for i,b in enumerate(bp['boxes']): b.set_facecolor(face(st,cols[i]));b.set_edgecolor('#333333' if st.get('neutral') else cols[i]);b.set_linewidth(1.25);b.set_hatch(st['hatches'][i%3])
        else:
            vp=ax.violinplot(vals,positions=positions,widths=st.get('violin_width',.75),showextrema=False,bw_method='scott',points=120)
            for i,b in enumerate(vp['bodies']):
                if st.get('split_distribution'):
                    for path in b.get_paths(): path.vertices[:,0]=np.minimum(path.vertices[:,0],i+1)
                b.set_facecolor(face(st,cols[i]));b.set_edgecolor('#333333' if st.get('neutral') else cols[i]);b.set_alpha(1 if st['fill'] in ['open','outline'] else .65);b.set_linewidth(1.2)
                if st['hatches'][i%3]: b.set_hatch(st['hatches'][i%3])
            for i,v in enumerate(vals):
                q=np.percentile(v,[25,50,75]);ax.vlines(i+1,q[0],q[2],color='#303030',lw=2.1,zorder=4);ax.scatter(i+1,q[1],s=15,c='white',edgecolors='#303030',lw=.7,zorder=5)
        for i,v in enumerate(vals):
            # The same deterministic offsets in all styles (axes swap for horizontal charts).
            jit=np.random.default_rng(100+i).uniform(-.13,.13,len(v))
            if st.get('split_distribution'): jit+=.27
            ax.scatter(i+1+jit,v,s=9,marker=st['markers'][i] if st.get('raw_markers') else 'o',facecolors=cols[i],edgecolors='white',linewidths=.25,alpha=.68,zorder=3)
        ax.set_xticks(positions,groups);ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator());ax.set_xlim(.4,len(groups)+.6)
        lo=df.value.min();hi=df.value.max();ax.set_ylim(max(0,lo-(hi-lo)*.15),hi+(hi-lo)*.15)
    elif kind=='histogram':
        edges=d['bin_edges']
        for i,g in enumerate(groups):
            vals=df[df.group==g].value.to_numpy()
            if st['bins']=='stepfilled':
                ax.hist(vals,bins=edges,density=True,histtype='stepfilled',color=cols[i],alpha=.20,zorder=2)
            ax.hist(vals,bins=edges,density=True,histtype='step',color=cols[i],linewidth=1.55,linestyle=st['lines'][i],label=g,zorder=3,hatch=st['hatches'][i])
        heights=[np.histogram(df[df.group==g].value,bins=edges,density=True)[0].max() for g in groups]
        ax.set_ylim(0,max(heights)*1.22);ax.set_xlim(edges[0],edges[-1]);ax.legend(frameon=True,loc='best')
    elif kind=='heatmap':
        a=df.pivot(index='row',columns='column',values='value').to_numpy()
        cmap=LinearSegmentedColormap.from_list('custom',st['cmap'])
        if d.get('diverging'):
            cmap=LinearSegmentedColormap.from_list('diverging',[st['colors'][0],'#FAFAFA',st['colors'][1]])
            if st.get('monochrome') and not st.get('palette_id'): cmap=LinearSegmentedColormap.from_list('diverging',['#222222','#FFFFFF','#999999'])
            norm=TwoSlopeNorm(vmin=-2,vcenter=0,vmax=2)
        else: norm=Normalize(vmin=float(a.min()),vmax=float(a.max()))
        im=ax.imshow(a,aspect='auto',cmap=cmap,norm=norm,interpolation='nearest')
        ax.grid(False,which='both')
        ax.set_xticks(np.arange(len(d['columns'])),[str(v) for v in d['columns']]);ax.set_yticks(np.arange(len(d['rows'])),[str(v) for v in d['rows']])
        # Dashed cell-boundary grid remains visible over an opaque matrix.
        ax.set_xticks(np.arange(-.5,a.shape[1],1),minor=True);ax.set_yticks(np.arange(-.5,a.shape[0],1),minor=True)
        ax.set_axisbelow(False);ax.grid(which='minor',color='#B7BBC2',linewidth=.65,linestyle=(0,(3,3)),alpha=.9)
        ax.tick_params(which='minor',length=0);ax.tick_params(which='major',direction='in',length=3)
        cb=ax.figure.colorbar(im,ax=ax,fraction=.045,pad=.04);cb.set_label(d['colorbar'],size=9);cb.ax.tick_params(direction='in',labelsize=8,width=.8);cb.outline.set_linewidth(1.15)
    elif kind=='interval':
        for i,g in enumerate(groups):
            v=df[df.group==g].value.to_numpy();m=v.mean();ci=t.ppf(.975,len(v)-1)*v.std(ddof=1)/np.sqrt(len(v))
            ax.errorbar(m,i,xerr=ci,fmt=st['markers'][i%3],ms=5.6,mfc=face(st,cols[i]),mec=cols[i],mew=1.0,color=cols[i],elinewidth=1.65,capsize=3,capthick=1.1,zorder=3)
        ax.axvline(0,color='#555555',lw=.95,zorder=2);ax.set_yticks(range(len(groups)),groups);ax.invert_yaxis();ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator());ax.set_ylim(len(groups)-.5,-.5)
        bounds=[]
        for g in groups:
            v=df[df.group==g].value.to_numpy();ci=t.ppf(.975,len(v)-1)*v.std(ddof=1)/np.sqrt(len(v));bounds.extend([v.mean()-ci,v.mean()+ci])
        lo=min(0,min(bounds));hi=max(0,max(bounds));pad=(hi-lo)*.12;ax.set_xlim(lo-pad,hi+pad)
    leg=ax.get_legend()
    if leg:
        leg.get_frame().set_edgecolor('#444444');leg.get_frame().set_linewidth(.85);leg.get_frame().set_facecolor('white');leg.get_frame().set_alpha(.96);leg.set_zorder(10)
        leg.get_frame().set_boxstyle('square',pad=.2)
    return ax

def check_axes(ax):
    for side in ['left','right','bottom','top']:
        assert ax.spines[side].get_visible() and ax.spines[side].get_linewidth()>=1.3
    for axis in [ax.xaxis,ax.yaxis]:
        assert all(k._tickdir=='in' for k in axis.get_major_ticks())
        assert all(not k.tick2line.get_visible() for k in axis.get_major_ticks())
    assert any(g.get_visible() and g.is_dashed() for g in ax.get_xgridlines()+ax.get_ygridlines()) or any(tick.gridline.get_visible() and tick.gridline.is_dashed() for axis in [ax.xaxis,ax.yaxis] for tick in axis.get_minor_ticks())

def load_data(root=ROOT): return json.loads((Path(root)/'data/datasets.json').read_text())['datasets']

def save_figure(fig,path):
    fig.savefig(path,dpi=600,format='jpeg',facecolor='white',pil_kwargs={'quality':90,'subsampling':0})

def main():
    from layouts import make_figure, inspect_figure
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=ROOT)
    ap.add_argument('--font-dir',type=Path,default=os.environ.get('SCIENTIFIC_FONTS_DIR'))
    ap.add_argument('--styles',nargs='+',choices=list(STYLES),default=list(STYLES))
    ap.add_argument('--kinds',nargs='+',choices=KINDS,default=KINDS)
    ap.add_argument('--scenes',nargs='+',type=int,choices=[1,2,3],default=[1,2,3])
    ap.add_argument('--palettes',nargs='+',choices=['default']+list(PALETTES),default=['default'])
    ap.add_argument('--palette-samples',action='store_true',help='Use each style’s three curated alternative palettes')
    ap.add_argument('--allow-font-fallback',action='store_true')
    ap.add_argument('--no-previews',action='store_true')
    args=ap.parse_args()
    warnings.filterwarnings('error',message=r'Glyph .* missing from font.*')
    font_info=setup_fonts(args.font_dir,args.allow_font_fallback)
    root=args.root;datasets=load_data(root);records=[]
    for code in args.styles:
        for palette in sample_plan(STYLES)[code] if args.palette_samples else args.palettes:
            dest=root/'examples'/code if palette=='default' else root/'examples/palettes'/code/palette
            dest.mkdir(parents=True,exist_ok=True)
            for d in datasets:
                if d['kind'] not in args.kinds or d['scene'] not in args.scenes: continue
                csv=root/'data'/d['file']
                df=pd.read_csv(csv,dtype={'category':str} if d['kind']=='bar' else None)
                st=resolve(STYLES[code],palette)
                fig,axes,global_limits=make_figure(d,df,st)
                fig.set_size_inches(np.round(fig.get_size_inches(),2))
                fig.canvas.draw();inspect_figure(fig,axes)
                path=dest/(d['id']+'.jpg');save_figure(fig,path)
                width,height=map(lambda v:round(v*600),fig.get_size_inches())
                panel_limits=[dict(x=list(ax.get_xlim()),y=list(ax.get_ylim())) for ax in axes]
                plt.close(fig)
                with Image.open(path) as im:
                    assert im.format=='JPEG' and im.size==(width,height) and im.info.get('dpi')==(600,600)
                records.append(dict(style=code,palette=palette,dataset=d['id'],layout=STYLES[code]['layout'],
                    path=str(path.relative_to(root)),csv_sha256=hashlib.sha256(csv.read_bytes()).hexdigest(),
                    global_limits=global_limits,panel_limits=panel_limits,width=width,height=height,dpi=600,quality=90,synthetic=True))
                print(f'{code}/{palette}/{d["id"]}',flush=True)
    count=len(records);manifest_path=root/'examples/manifest.json'
    old=json.loads(manifest_path.read_text()).get('figures',[]) if manifest_path.exists() else []
    updated={(r['style'],r.get('palette','default'),r['dataset']) for r in records}
    records=[r for r in old if (r['style'],r.get('palette','default'),r['dataset']) not in updated]+records
    records.sort(key=lambda r:(r['style'],r.get('palette','default'),KINDS.index(r['dataset'].rsplit('_',1)[0]),r['dataset']))
    report=dict(fonts=font_info,software=dict(python=sys.version.split()[0],matplotlib=matplotlib.__version__,numpy=np.__version__,pandas=pd.__version__),figures=records)
    manifest_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    if not args.no_previews:
        from preview import build
        build(root,font_info)
    print(f'Rendered {count} figures; manifest contains {len(records)} figures.')

if __name__=='__main__':main()
