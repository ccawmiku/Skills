"""Data-preserving layout alternatives. Colour is supplied independently."""
from copy import deepcopy
import re
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, NullLocator
from matplotlib.text import Text
from render import draw, apply_axes, face, check_axes


def frame_legend(leg):
    if leg:
        leg.get_frame().set_facecolor('white');leg.get_frame().set_alpha(.97)
        leg.get_frame().set_edgecolor('#444444');leg.get_frame().set_linewidth(.85)
        leg.get_frame().set_boxstyle('square',pad=.2)


def unit_label(label,prefix):
    matches=re.findall(r'\(([^()]*)\)\s*$',label)
    return prefix+(' ('+matches[-1]+')' if matches else '')


def draw_horizontal(ax,d,df,st):
    groups=d.get('groups',[]);cols=st['colors'];kind=d['kind']
    ax.set_xlabel(d['ylabel']);ax.set_ylabel(d['xlabel'])
    if kind=='bar':
        cats=d['categories'];y=np.arange(len(cats));w=.23
        for i,g in enumerate(groups):
            means=[];sds=[]
            for j,cat in enumerate(cats):
                v=df[(df.group==g)&(df.category.astype(str)==str(cat))].value.to_numpy()
                means.append(v.mean());sds.append(v.std(ddof=1))
                ax.scatter(v,np.full(len(v),y[j]+(i-(len(groups)-1)/2)*w)+np.linspace(-w*.21,w*.21,len(v)),s=8.5,c='#333333',edgecolors='white',lw=.24,zorder=4)
            ax.barh(y+(i-(len(groups)-1)/2)*w,means,w*.89,label=g,color=face(st,cols[i]),edgecolor=cols[i],lw=1.15,zorder=2)
            ax.errorbar(means,y+(i-(len(groups)-1)/2)*w,xerr=sds,fmt='none',ecolor='#333333',elinewidth=.9,capsize=2.2,zorder=3)
        ax.set_yticks(y,cats);ax.yaxis.set_minor_locator(NullLocator());ax.set_ylim(len(cats)-.4,-.6)
        ax.set_xlim(0,df.value.max()*1.30);frame_legend(ax.legend(loc='lower right',fontsize=8))
    elif kind in ['box','violin']:
        vals=[df[df.group==g].value.to_numpy() for g in groups];positions=np.arange(1,len(groups)+1)
        if kind=='box':
            bp=ax.boxplot(vals,positions=positions,vert=False,widths=.53,patch_artist=True,showfliers=False,whis=1.5,
                medianprops=dict(color='#222222',lw=1.5),whiskerprops=dict(color='#444444',lw=1),capprops=dict(color='#444444',lw=1))
            for i,b in enumerate(bp['boxes']):b.set_facecolor(face(st,cols[i]));b.set_edgecolor(cols[i]);b.set_linewidth(1.2)
        else:
            vp=ax.violinplot(vals,positions=positions,vert=False,widths=.75,showextrema=False,bw_method='scott',points=120)
            for i,b in enumerate(vp['bodies']):b.set_facecolor(face(st,cols[i]));b.set_edgecolor(cols[i]);b.set_alpha(.75)
            for i,v in enumerate(vals):
                q=np.percentile(v,[25,50,75]);ax.hlines(i+1,q[0],q[2],color='#333333',lw=2.1,zorder=4);ax.scatter(q[1],i+1,s=15,c='white',edgecolors='#333333',lw=.7,zorder=5)
        for i,v in enumerate(vals):
            jit=np.random.default_rng(100+i).uniform(-.13,.13,len(v))
            ax.scatter(v,i+1+jit,s=9,c=cols[i],edgecolors='white',lw=.25,alpha=.68,zorder=3)
        ax.set_yticks(positions,groups);ax.yaxis.set_minor_locator(NullLocator());ax.set_ylim(len(groups)+.6,.4)
        lo=df.value.min();hi=df.value.max();ax.set_xlim(max(0,lo-(hi-lo)*.15),hi+(hi-lo)*.15)
    elif kind=='histogram':
        for i,g in enumerate(groups):
            ax.hist(df[df.group==g].value,bins=d['bin_edges'],density=True,orientation='horizontal',histtype='step',lw=1.55,color=cols[i],ls=st['lines'][i],label=g)
        heights=[np.histogram(df[df.group==g].value,bins=d['bin_edges'],density=True)[0].max() for g in groups]
        ax.set_xlim(0,max(heights)*1.22);ax.set_ylim(d['bin_edges'][0],d['bin_edges'][-1]);frame_legend(ax.legend(loc='best'))
    return ax


def select_series(d,df,st,i):
    g=d['groups'][i];sub=deepcopy(d);sub['groups']=[g];skin=deepcopy(st)
    for key in ['colors','markers','lines','hatches']:
        skin[key]=[st[key][i%len(st[key])]]
    return sub,df[df.group==g],skin


def set_primary_limits(ax,limits):
    ax.set_xlim(limits['x']);ax.set_ylim(limits['y'])


def common_labels(fig,axes,d,legend=False):
    for ax in axes:ax.set_xlabel('');ax.set_ylabel('')
    fig.supxlabel(d['xlabel'],fontsize=11,y=.025)
    fig.supylabel(d['ylabel'],fontsize=11,x=.025)
    if legend:
        handles,labels=axes[0].get_legend_handles_labels()
        for ax in axes:
            if ax.get_legend():ax.get_legend().remove()
        if handles:frame_legend(fig.legend(handles,labels,loc='upper center',bbox_to_anchor=(.55,.995),ncols=min(3,len(handles)),fontsize=8.4))


def make_figure(d,df,st):
    kind=d['kind'];layout=st.get('layout','overlay')
    # Canonical domains come from the full dataset, before any panel or orientation change.
    base=deepcopy(st);base['horizontal']=False
    fig,ax=plt.subplots(figsize=(5,3.8));fig.subplots_adjust(left=.19 if kind=='interval' else .17,right=.9 if kind=='heatmap' else .94,bottom=.18,top=.95)
    draw(ax,d,df,base)
    canonical=dict(x=list(ax.get_xlim()),y=list(ax.get_ylim()))
    if kind=='heatmap' or layout in ['overlay','raw_overlay']:
        return fig,[ax],canonical
    if layout=='horizontal':
        if kind in ['bar','box','violin','histogram']:
            ax.clear();apply_axes(ax);draw_horizontal(ax,d,df,st)
            if kind=='bar':
                handles,labels=ax.get_legend_handles_labels();ax.get_legend().remove()
                fig.subplots_adjust(top=.83);frame_legend(fig.legend(handles,labels,loc='upper center',bbox_to_anchor=(.55,.995),ncols=3,fontsize=8.4))
        elif kind=='line':
            # Framed legend outside the plotting rectangle, leaving room for envelopes.
            handles,labels=ax.get_legend_handles_labels();ax.get_legend().remove()
            fig.subplots_adjust(top=.83);frame_legend(fig.legend(handles,labels,loc='upper center',bbox_to_anchor=(.55,.995),ncols=3))
        return fig,[ax],canonical
    if layout=='direct_labels' and kind=='line':
        fig.set_size_inches(6.4,3.8);fig.subplots_adjust(left=.13,right=.72,bottom=.18,top=.95)
        if ax.get_legend():ax.get_legend().remove()
        for i,g in enumerate(d['groups']):
            last=df[df.group==g].groupby('x').y.mean().iloc[-1]
            ax.text(1.025,last,g,transform=ax.get_yaxis_transform(),color=st['colors'][i],fontsize=9,va='center',clip_on=False)
        return fig,[ax],canonical
    if layout=='direct_labels' and kind=='bar':
        ax.clear();apply_axes(ax);fig.set_size_inches(6.8,4.8);fig.subplots_adjust(left=.12,right=.97,bottom=.38,top=.95)
        groups=d['groups'];cats=d['categories'];centers=np.arange(len(cats))*4+1
        slots=[];labels=[]
        for j,cat in enumerate(cats):
            for i,g in enumerate(groups):
                v=df[(df.group==g)&(df.category.astype(str)==str(cat))].value.to_numpy();x=j*4+i
                ax.bar(x,v.mean(),.64,color=face(st,st['colors'][i]),edgecolor='#333333',lw=1.1,zorder=2)
                ax.errorbar(x,v.mean(),yerr=v.std(ddof=1),fmt='none',ecolor='#333333',capsize=2.5,lw=.9,zorder=3)
                ax.scatter(x+np.linspace(-.13,.13,len(v)),v,s=9,c=st['colors'][i],edgecolors='white',lw=.25,zorder=4)
                slots.append(x);labels.append(g)
        ax.set_xticks(slots,labels,rotation=45,ha='right',fontsize=8.5);ax.xaxis.set_minor_locator(NullLocator())
        ax.set_ylabel(d['ylabel']);ax.set_xlim(-.7,(len(cats)-1)*4+2.7);ax.set_ylim(canonical['y'])
        secondary=ax.secondary_xaxis('bottom');secondary.spines['bottom'].set_position(('outward',52));secondary.spines['bottom'].set_visible(False)
        secondary.set_xticks(centers,cats);secondary.tick_params(length=0,direction='in',labelsize=10);secondary.set_xlabel(d['xlabel'],labelpad=7)
        return fig,[ax],canonical
    if layout=='uncertainty_panel' and kind in ['line','bar']:
        plt.close(fig);fig,axes=plt.subplots(2,1,figsize=(5.6,5.4),sharex=True,gridspec_kw={'height_ratios':[2.3,1]})
        fig.subplots_adjust(left=.17,right=.95,bottom=.13,top=.96,hspace=.10)
        top=deepcopy(st);top.update(band=0,uncertainty='none',hide_sd=True)
        draw(axes[0],d,df,top);set_primary_limits(axes[0],canonical);axes[0].set_xlabel('');axes[0].tick_params(labelbottom=False)
        bottom=axes[1];apply_axes(bottom);bottom.set_ylabel(unit_label(d['ylabel'],'标准差'));bottom.set_xlabel(d['xlabel'])
        high=0
        for i,g in enumerate(d['groups']):
            if kind=='line':
                z=df[df.group==g].groupby('x').y.std(ddof=1);high=max(high,z.max())
                bottom.plot(z.index,z.to_numpy(),color=st['colors'][i],lw=1.3,ls=st['lines'][i],marker=st['markers'][i],ms=3,markevery=max(1,len(z)//8))
            else:
                x=np.arange(len(d['categories']));z=[df[(df.group==g)&(df.category.astype(str)==str(c))].value.std(ddof=1) for c in d['categories']];high=max(high,max(z))
                bottom.bar(x+(i-1)*.23,z,.20,color=face(st,st['colors'][i]),edgecolor=st['colors'][i],lw=1)
                bottom.set_xticks(x,d['categories']);bottom.xaxis.set_minor_locator(NullLocator())
        bottom.set_xlim(canonical['x']);bottom.set_ylim(0,high*1.25);bottom.yaxis.set_major_locator(MaxNLocator(3))
        return fig,list(axes),canonical
    if layout=='summary_raw' and kind in ['line','bar']:
        plt.close(fig);fig,axes=plt.subplots(1,2,figsize=(8.2,3.9),sharey=True)
        fig.subplots_adjust(left=.09,right=.98,bottom=.19,top=.82,wspace=.13)
        skin=deepcopy(st);skin['hide_raw']=True;draw(axes[0],d,df,skin);apply_axes(axes[1])
        right=axes[1]
        for i,g in enumerate(d['groups']):
            col=st['colors'][i]
            if kind=='line':
                for rep,z in df[df.group==g].groupby('replicate'):
                    right.plot(z.x,z.y,lw=.8,alpha=.55,color=col,ls=st['lines'][i])
            else:
                for j,cat in enumerate(d['categories']):
                    v=df[(df.group==g)&(df.category.astype(str)==str(cat))].value.to_numpy()
                    right.scatter(j+(i-1)*.23+np.linspace(-.05,.05,len(v)),v,s=20,marker=st['markers'][i],facecolors=col,edgecolors='white',lw=.4)
                right.set_xticks(range(len(d['categories'])),d['categories']);right.xaxis.set_minor_locator(NullLocator())
        for a in axes:set_primary_limits(a,canonical);a.set_xlabel(d['xlabel'])
        axes[0].set_title('汇总：均值 ± SD',loc='left',fontsize=10,pad=7)
        right.set_title('原始重复',loc='left',fontsize=10,pad=7)
        h,l=axes[0].get_legend_handles_labels();axes[0].get_legend().remove()
        frame_legend(fig.legend(h,l,loc='upper center',bbox_to_anchor=(.55,.995),ncols=3,fontsize=8.4))
        return fig,list(axes),canonical
    if layout=='matrix' and kind in ['line','bar','scatter','histogram']:
        plt.close(fig);nrow=len(d['groups']);ncol=3
        fig,aa=plt.subplots(nrow,ncol,figsize=(8,2.05*nrow+.6),squeeze=False)
        fig.subplots_adjust(left=.12,right=.98,bottom=.10,top=.97,hspace=.25,wspace=.14)
        cuts=np.linspace(*canonical['x'],4)
        for i,g in enumerate(d['groups']):
            sub,part,skin=select_series(d,df,st,i)
            for j in range(ncol):
                a=aa[i,j];draw(a,sub,part,skin);set_primary_limits(a,canonical)
                if kind=='bar':a.set_xlim(j-.55,j+.55)
                else:a.set_xlim(cuts[j],cuts[j+1]);a.xaxis.set_major_locator(MaxNLocator(3))
                a.yaxis.set_major_locator(MaxNLocator(3))
                if j>0:a.tick_params(labelleft=False)
                if j>0 and a.get_legend():a.get_legend().remove()
        axes=list(aa.ravel());common_labels(fig,axes,d)
        return fig,axes,canonical
    # Shared layouts for the remaining categorical/distribution figures.
    rows=layout=='series_rows'
    category_panels=(layout=='category_columns' and kind=='bar')
    window_panels=(layout=='window_columns' and kind in ['line','scatter','histogram'])
    series_panels=layout in ['series_rows','category_columns','window_columns','matrix']
    if not series_panels:
        return fig,[ax],canonical
    if kind=='interval' and layout!='series_rows':return fig,[ax],canonical
    plt.close(fig)
    count=3 if category_panels or window_panels else len(d.get('groups',[]))
    if not count:raise ValueError('No groups for facet layout')
    if rows:
        fig,aa=plt.subplots(count,1,figsize=(5.2,1.7*count+.8),squeeze=False)
        fig.subplots_adjust(left=.20 if kind=='interval' else .17,right=.96,bottom=.10,top=.97,hspace=.19)
    else:
        fig,aa=plt.subplots(1,count,figsize=(max(6,2.35*count+.6),3.9),squeeze=False)
        fig.subplots_adjust(left=.11,right=.98,bottom=.18,top=.82 if category_panels or window_panels else .95,wspace=.16)
    axes=list(aa.ravel());cuts=np.linspace(*canonical['x'],count+1)
    for i,a in enumerate(axes):
        if category_panels or window_panels or kind in ['box','violin','interval']:
            draw(a,d,df,st)
        else:
            sub,part,skin=select_series(d,df,st,i);draw(a,sub,part,skin)
        set_primary_limits(a,canonical)
        if category_panels:a.set_xlim(i-.55,i+.55)
        elif window_panels:a.set_xlim(cuts[i],cuts[i+1]);a.xaxis.set_major_locator(MaxNLocator(3))
        elif kind in ['box','violin']:a.set_xlim(i+.45,i+1.55)
        elif kind=='interval':a.set_ylim(i+.45,i-.45)
        a.yaxis.set_major_locator(MaxNLocator(3) if kind!='interval' else a.yaxis.get_major_locator())
        if rows:
            if i<count-1:a.tick_params(labelbottom=False)
        elif i>0:a.tick_params(labelleft=False)
    common_labels(fig,axes,d,legend=category_panels or window_panels)
    return fig,axes,canonical


def inspect_figure(fig,axes):
    for ax in axes:check_axes(ax)
    renderer=fig.canvas.get_renderer();figbox=fig.bbox;ignored=set()
    for panel in fig.axes:
        for axis,lim in [(panel.xaxis,panel.get_xlim()),(panel.yaxis,panel.get_ylim())]:
            for tick in axis.get_major_ticks()+axis.get_minor_ticks():
                if not min(lim)<=tick.get_loc()<=max(lim):ignored.update([id(tick.label1),id(tick.label2)])
    for obj in fig.findobj(Text):
        if id(obj) not in ignored and obj.get_visible() and obj.get_text():
            b=obj.get_window_extent(renderer)
            if b.x0 < -1 or b.y0 < -1 or b.x1 > figbox.x1+1 or b.y1 > figbox.y1+1:
                raise RuntimeError(f'Text outside canvas: {obj.get_text()}: {tuple(b.bounds)}')
