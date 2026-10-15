"""Render six restrained scientific styles from shared CSVs. Run with --help."""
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
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
KINDS=['line','bar','scatter','box','violin','histogram','heatmap','interval']
STYLES={
 '01':dict(name='蓝橙经典', colors=['#2864A0','#D47A32','#419789','#8B6D9C','#757575'],markers=['o','s','^','D'],lines=['-','-','-'],fill='solid',hatches=['','',''],width=1.65,band=.14,bins='stepfilled',cmap=['#F2F6FA','#9DBFD6','#245684']),
 '02':dict(name='冷色开放', colors=['#217F86','#5363A5','#4B93B7','#758C9B','#373E53'],markers=['o','D','s','^'],lines=['-','--','-.'],fill='open',hatches=['','',''],width=1.55,band=.07,bins='step',cmap=['#F1F7F7','#99CBCB','#28577F']),
 '03':dict(name='暖色细纹', colors=['#993F50','#B28235','#526B82','#A97058','#6E586F'],markers=['s','^','o','D'],lines=['-','--',':'],fill='light',hatches=['','//','..'],width=1.65,band=.09,bins='stepfilled',cmap=['#FBF7EF','#D9B785','#86505B']),
 '04':dict(name='黑白印刷', colors=['#202020','#666666','#999999','#B5B5B5','#444444'],markers=['o','s','^','D'],lines=['-','--','-.'],fill='open',hatches=['','///','xxx'],width=1.6,band=.08,bins='step',cmap=['#FAFAFA','#BDBDBD','#303030']),
 '05':dict(name='自然低饱和', colors=['#39735A','#A56D51','#637F96','#94815F','#64616E'],markers=['D','o','v','s'],lines=['-','-','--'],fill='soft',hatches=['','',''],width=1.9,band=.11,bins='stepfilled',cmap=['#F4F7F2','#A4C2AF','#315D4D']),
 '06':dict(name='紫青精确', colors=['#6C568D','#238B91','#B68B41','#5C7088','#8A6675'],markers=['^','s','o','D'],lines=['-','-.','--'],fill='outline',hatches=['','',''],width=1.45,band=.06,bins='step',cmap=['#F7F4FA','#B9ACD2','#514774']),
}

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
    ax.set_xlabel(d['xlabel']);ax.set_ylabel(d['ylabel'])
    if kind=='line':
        for i,g in enumerate(groups):
            z=df[df.group==g].groupby('x').y.agg(['mean','std']);x=z.index.to_numpy();y=z['mean'].to_numpy();sd=z['std'].to_numpy()
            ax.fill_between(x,y-sd,y+sd,color=cols[i],alpha=st['band'],linewidth=0,zorder=1.5)
            ax.plot(x,y,color=cols[i],lw=st['width'],ls=st['lines'][i],marker=st['markers'][i],ms=4.6,
                    mfc=face(st,cols[i]),mec=cols[i],mew=1.05,markevery=max(1,len(x)//8),label=g,zorder=3)
        values=df.groupby(['group','x']).y.agg(['mean','std']);low=(values['mean']-values['std']).min();high=(values['mean']+values['std']).max();pad=(high-low)*.13
        ax.set_ylim(low-pad,high+pad);xpad=(df.x.max()-df.x.min())*.018;ax.set_xlim(df.x.min()-xpad,df.x.max()+xpad)
        ax.legend(loc='best',frameon=True)
    elif kind=='bar':
        cats=d['categories'];x=np.arange(len(cats));w=.23
        for i,g in enumerate(groups):
            means=[];sds=[]
            for j,cat in enumerate(cats):
                vals=df[(df.group==g)&(df.category.astype(str)==str(cat))].value.to_numpy();means.append(vals.mean());sds.append(vals.std(ddof=1))
                jitter=np.linspace(-w*.21,w*.21,len(vals))
                ax.scatter(np.full(len(vals),x[j]+(i-1)*w)+jitter,vals,s=8.5,facecolors='#252525',edgecolors='white',linewidths=.24,alpha=.73,zorder=4)
            ax.bar(x+(i-1)*w,means,w*.89,label=g,color=face(st,cols[i]),edgecolor=cols[i],linewidth=1.15,hatch=st['hatches'][i],zorder=2)
            ax.errorbar(x+(i-1)*w,means,yerr=sds,fmt='none',ecolor='#333333',elinewidth=.9,capsize=2.2,capthick=.9,zorder=3)
        ax.set_xticks(x,cats);ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
        ax.set_ylim(0,df.value.max()*1.30);ax.set_xlim(-.6,len(cats)-.4)
        ax.legend(loc='upper left',ncols=3,columnspacing=.8,handlelength=1.2,handletextpad=.45,frameon=True)
    elif kind=='scatter':
        for i,g in enumerate(groups):
            z=df[df.group==g];ax.scatter(z.x,z.y,label=g,s=22,marker=st['markers'][i],facecolors=face(st,cols[i]),edgecolors=cols[i],linewidths=.85,alpha=.82,zorder=3)
        ax.legend(loc='best',frameon=True)
    elif kind in ['box','violin']:
        vals=[df[df.group==g].value.to_numpy() for g in groups];positions=np.arange(1,len(groups)+1)
        if kind=='box':
            bp=ax.boxplot(vals,positions=positions,widths=.53,patch_artist=True,showfliers=False,whis=1.5,
                 medianprops=dict(color='#1C1C1C',linewidth=1.55),whiskerprops=dict(color='#444444',linewidth=1),capprops=dict(color='#444444',linewidth=1))
            for i,b in enumerate(bp['boxes']): b.set_facecolor(face(st,cols[i]));b.set_edgecolor(cols[i]);b.set_linewidth(1.25);b.set_hatch(st['hatches'][i%3])
        else:
            vp=ax.violinplot(vals,positions=positions,widths=.75,showextrema=False,bw_method='scott',points=120)
            for i,b in enumerate(vp['bodies']):
                b.set_facecolor(face(st,cols[i]));b.set_edgecolor(cols[i]);b.set_alpha(1 if st['fill'] in ['open','outline'] else .65);b.set_linewidth(1.2)
                if st['hatches'][i%3]: b.set_hatch(st['hatches'][i%3])
            for i,v in enumerate(vals):
                q=np.percentile(v,[25,50,75]);ax.vlines(i+1,q[0],q[2],color='#303030',lw=2.1,zorder=4);ax.scatter(i+1,q[1],s=15,c='white',edgecolors='#303030',lw=.7,zorder=5)
        for i,v in enumerate(vals):
            # The same deterministic offsets in all six styles.
            jit=np.random.default_rng(100+i).uniform(-.13,.13,len(v))
            ax.scatter(i+1+jit,v,s=9,facecolors=cols[i],edgecolors='white',linewidths=.25,alpha=.68,zorder=3)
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
            if st['name']=='黑白印刷': cmap=LinearSegmentedColormap.from_list('diverging',['#222222','#FFFFFF','#999999'])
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

def contact_sheets(root,datasets,styles,font_info):
    # Contact sheets are only navigational previews; single figures are the originals.
    font=ImageFont.truetype(font_info['chinese']['path'],30)
    small=ImageFont.truetype(font_info['chinese']['path'],23)
    def label(xy,txt,font,fill):
        x,y=xy
        en=ImageFont.truetype(font_info['latin']['path'],font.size)
        for ch in txt:
            selected=font if ord(ch)>=0x2E80 else en
            dr.text((x,y),ch,font=selected,fill=fill)
            x+=selected.getlength(ch)
    target=Path(root)/'previews';target.mkdir(exist_ok=True)
    for code in styles:
        canvas=Image.new('RGB',(2280,8*610+140),'white');dr=ImageDraw.Draw(canvas)
        label((35,25),f'{code}  {STYLES[code]["name"]}   |   24 张例图 · 全部为模拟数据',font=font,fill='#252525')
        for k,d in enumerate(datasets):
            x=(k%3)*760;y=(k//3)*610+100
            im=Image.open(Path(root)/'examples'/code/(d['id']+'.jpg'));im.thumbnail((740,545),Image.Resampling.LANCZOS)
            canvas.paste(im,(x+(760-im.width)//2,y+42))
            label((x+24,y+8),d['id']+'  '+d['title'],font=small,fill='#333333')
        canvas.save(target/f'{code}_overview.jpg',quality=90,dpi=(600,600))
    for kind in ['line','bar']:
        canvas=Image.new('RGB',(2280,6*630+130),'white');dr=ImageDraw.Draw(canvas)
        label((35,25),('折线图' if kind=='line' else '分组柱状图')+'：六组风格 × 三套共享模拟数据',font=font,fill='#252525')
        for row,code in enumerate(STYLES):
            for col,d in enumerate(z for z in datasets if z['kind']==kind):
                x=col*760;y=row*630+95
                label((x+25,y+6),f'{code} {STYLES[code]["name"]} · 场景 {d["scene"]}',font=small,fill='#333333')
                p=Path(root)/'examples'/code/(d['id']+'.jpg')
                if p.exists():
                    im=Image.open(p);im.thumbnail((740,565),Image.Resampling.LANCZOS);canvas.paste(im,(x+(760-im.width)//2,y+45))
        canvas.save(target/f'{kind}_comparison.jpg',quality=90,dpi=(600,600))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=ROOT);ap.add_argument('--font-dir',type=Path,default=os.environ.get('SCIENTIFIC_FONTS_DIR'))
    ap.add_argument('--styles',nargs='+',choices=list(STYLES),default=list(STYLES))
    ap.add_argument('--kinds',nargs='+',choices=KINDS,default=KINDS)
    ap.add_argument('--allow-font-fallback',action='store_true');ap.add_argument('--no-previews',action='store_true')
    args=ap.parse_args();warnings.filterwarnings('error',message=r'Glyph .* missing from font.*');font_info=setup_fonts(args.font_dir,args.allow_font_fallback)
    root=args.root;datasets=load_data(root);records=[]
    for code in args.styles:
        dest=root/'examples'/code;dest.mkdir(parents=True,exist_ok=True)
        for d in datasets:
            if d['kind'] not in args.kinds: continue
            csv=root/'data'/d['file'];df=pd.read_csv(csv, dtype={'category':str} if d['kind']=='bar' else None)
            fig,ax=plt.subplots(figsize=(5.0,3.8))
            fig.subplots_adjust(left=.19 if d['kind']=='interval' else .17,right=.94 if d['kind']!='heatmap' else .9,bottom=.18,top=.95)
            draw(ax,d,df,STYLES[code]);fig.canvas.draw();check_axes(ax)
            # Text and legend bounds are checked at the actual export layout.
            renderer=fig.canvas.get_renderer();figbox=fig.bbox
            ignored=set()
            for panel in fig.axes:
                for axis,lim in [(panel.xaxis,panel.get_xlim()),(panel.yaxis,panel.get_ylim())]:
                    for tick in axis.get_major_ticks()+axis.get_minor_ticks():
                        if not min(lim)<=tick.get_loc()<=max(lim):
                            ignored.update([id(tick.label1),id(tick.label2)])
            for obj in fig.findobj(Text):
                if id(obj) not in ignored and obj.get_visible() and obj.get_text():
                    b=obj.get_window_extent(renderer)
                    if b.x0 < -1 or b.y0 < -1 or b.x1 > figbox.x1+1 or b.y1 > figbox.y1+1:
                        raise RuntimeError(f'Text outside canvas: {code}/{d["id"]}: {obj.get_text()}')
            path=dest/(d['id']+'.jpg');save_figure(fig,path)
            limits=dict(x=list(ax.get_xlim()),y=list(ax.get_ylim()))
            plt.close(fig)
            with Image.open(path) as im:
                assert im.format=='JPEG' and im.size==(3000,2280) and im.info.get('dpi')==(600,600)
            records.append(dict(style=code,dataset=d['id'],path=str(path.relative_to(root)),csv_sha256=hashlib.sha256(csv.read_bytes()).hexdigest(),limits=limits,width=3000,height=2280,dpi=600,quality=90,synthetic=True))
            print(f'{code}/{d["id"]}',flush=True)
    rendered_count=len(records)
    manifest_path=root/'examples/manifest.json'
    if manifest_path.exists():
        old=json.loads(manifest_path.read_text()).get('figures',[])
        updated={(r['style'],r['dataset']) for r in records}
        records=[r for r in old if (r['style'],r['dataset']) not in updated]+records
        records.sort(key=lambda r:(r['style'],KINDS.index(r['dataset'].rsplit('_',1)[0]),r['dataset']))
    report=dict(fonts=font_info,software=dict(python=sys.version.split()[0],matplotlib=matplotlib.__version__,numpy=np.__version__,pandas=pd.__version__),figures=records)
    (root/'examples/manifest.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    if not args.no_previews and set(args.kinds)==set(KINDS):contact_sheets(root,datasets,args.styles,font_info)
    print(f'Rendered {rendered_count} figures; manifest contains {len(records)} figures.')

if __name__=='__main__':main()
