"""Generate the 24 shared, synthetic datasets. No published data are used."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SEED = 20261015

def generate(root=ROOT):
    dest = Path(root) / 'data'
    dest.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    datasets = []
    def save(kind, scene, title, frame, **meta):
        key = f'{kind}_{scene:02d}'
        frame.to_csv(dest / f'{key}.csv', index=False, float_format='%.8f')
        datasets.append(dict(id=key, kind=kind, scene=scene, title=title,
                             file=f'{key}.csv', synthetic=True, **meta))
    # Longitudinal repeats are correlated within each simulated specimen/run.
    specs = [
        ('电池循环容量保持', np.arange(0, 501, 25), '循环次数', '容量保持率 (%)', ['基准电极','表面包覆','复合电极']),
        ('细胞增殖时间曲线', np.arange(0, 73, 6), '培养时间 (h)', '相对细胞数', ['对照','低剂量','高剂量']),
        ('模型训练收敛', np.arange(0, 101, 5), '训练轮次', '验证集准确率 (%)', ['基线模型','迁移学习','改进模型'])]
    for scene, (title,x,xlabel,ylabel,groups) in enumerate(specs,1):
        rows=[]
        for g, group in enumerate(groups):
            for rep in range(6):
                offset=rng.normal(0, .55 if scene!=2 else .025)
                if scene==1: y=100-(.045-.014*g)*x-.0025*np.sqrt(x)+offset*(1-np.exp(-x/100))+rng.normal(0,.25,len(x));y[0]=100
                elif scene==2: y=1+(2.7-0.85*g)*(np.exp((.018-.0025*g)*x)-1)+offset*x/72+rng.normal(0,.035,len(x));y[0]=1
                else: y=55+(31+4*g)*(1-np.exp(-x/(26-4*g)))+offset+rng.normal(0,.35,len(x))
                rows.extend(dict(x=float(a), group=group, replicate=rep+1, y=float(b)) for a,b in zip(x,y))
        save('line',scene,title,pd.DataFrame(rows),xlabel=xlabel,ylabel=ylabel,groups=groups,n=6,summary='mean_sd',paired=True)
    bars=[('催化剂温度响应','反应温度 (°C)','转化率 (%)',['180','220','260'],['催化剂 A','催化剂 B','催化剂 C'],[[35,52,69],[45,65,82],[56,76,91]],3),
          ('成像算法噪声鲁棒性','噪声水平','峰值信噪比 (dB)',['低','中','高'],['传统算法','卷积模型','改进模型'],[[33,29,25],[36,32,28],[38,35,31]],.8),
          ('水样污染物去除','污染物','去除率 (%)',['染料','抗生素','酚类'],['吸附材料 A','吸附材料 B','复合材料'],[[61,55,49],[73,68,62],[88,83,79]],3.3)]
    for scene,(title,xlabel,ylabel,cats,groups,means,sd) in enumerate(bars,1):
        rows=[]
        for gi,g in enumerate(groups):
            for ci,cat in enumerate(cats):
                for rep,y in enumerate(rng.normal(means[gi][ci],sd,6),1): rows.append(dict(category=cat,group=g,replicate=rep,value=y))
        save('bar',scene,title,pd.DataFrame(rows),xlabel=xlabel,ylabel=ylabel,categories=cats,groups=groups,n=6,summary='mean_sd',paired=False)
    scatter=[('材料孔隙率与热导率','孔隙率 (%)','热导率 (W/(m·K))', ['材料 A','材料 B','材料 C']),
             ('传感器标定','参考浓度 (μmol/L)','传感信号 (mV)',['批次 A','批次 B','批次 C']),
             ('降水与生态生产力','年降水量 (mm)','净初级生产力 (g/(m²·a))',['样地 A','样地 B','样地 C'])]
    for scene,(title,xlabel,ylabel,groups) in enumerate(scatter,1):
        rows=[]
        for g,group in enumerate(groups):
            if scene==1: x=rng.uniform(10,65,30);y=1.65-.017*x+g*.12+rng.normal(0,.075,30)
            elif scene==2: x=rng.uniform(0,100,30);y=3+.78*x+g*2+rng.normal(0,3.5,30)
            else: x=rng.uniform(300,1300,30);y=180+g*45+750*(1-np.exp(-x/850))+rng.normal(0,38,30)
            rows.extend(dict(group=group,x=a,y=b) for a,b in zip(x,y))
        save('scatter',scene,title,pd.DataFrame(rows),xlabel=xlabel,ylabel=ylabel,groups=groups,n=30,summary='raw')
    for kind in ['box','violin']:
        scenes=[('药物干预后细胞因子','实验组','细胞因子浓度 (pg/mL)',['对照','低剂量','中剂量','高剂量']),
                ('薄膜制备工艺比较','制备工艺','载流子迁移率 (cm²/(V·s))',['工艺 A','工艺 B','工艺 C','工艺 D']),
                ('算法运行延迟','算法','推理延迟 (ms)',['算法 A','算法 B','算法 C','算法 D'])]
        for scene,(title,xlabel,ylabel,groups) in enumerate(scenes,1):
            rows=[]
            for g,group in enumerate(groups):
                if scene==1: vals=rng.lognormal(np.log(115-20*g),.24,32)
                elif scene==2: vals=np.maximum(.1,rng.normal(12+4*g,2+g*.3,32))
                else: vals=rng.lognormal(np.log(45-7*g),.2+g*.015,32)
                rows.extend(dict(group=group,replicate=i+1,value=y) for i,y in enumerate(vals))
            save(kind,scene,title,pd.DataFrame(rows),xlabel=xlabel,ylabel=ylabel,groups=groups,n=32,summary='tukey' if kind=='box' else 'kde_quartiles',paired=False)
    hist=[('纳米颗粒粒径分布','粒径 (nm)',['制备批次 A','制备批次 B']),('仪器测量误差分布','测量误差 (μm)',['原始校准','改进校准']),('单细胞荧光分布','荧光强度 (a.u.)',['未刺激','刺激后'])]
    for scene,(title,xlabel,groups) in enumerate(hist,1):
        rows=[]
        for g,group in enumerate(groups):
            if scene==1: v=rng.lognormal(np.log(72+g*12),.21,350)
            elif scene==2: v=rng.normal(1.2-g,2.7-g*.9,350)
            else: v=rng.gamma(4+g*2,110,350)
            rows.extend(dict(group=group,value=y) for y in v)
        frame=pd.DataFrame(rows);edges=np.histogram_bin_edges(np.round(frame.value.to_numpy(),8),bins=20)
        save('histogram',scene,title,frame,xlabel=xlabel,ylabel='概率密度',groups=groups,n=350,summary='density',bin_edges=edges.tolist())
    heat=[('热处理工艺性能窗口','保温时间 (min)','温度 (°C)','强度 (MPa)',[10,20,30,40,50,60],[300,350,400,450,500]),
          ('基因表达响应','处理条件','基因','标准化表达量',['对照','处理 A','处理 B','处理 C','恢复'],['IL6','TNF','STAT3','JUN','FOS','GAPDH']),
          ('跨数据集模型泛化','测试数据集','模型','准确率 (%)',['数据集 A','数据集 B','数据集 C','数据集 D','数据集 E'],['模型 A','模型 B','模型 C','模型 D'])]
    for scene,(title,xlabel,ylabel,clabel,cols,rows) in enumerate(heat,1):
        xx,yy=np.meshgrid(np.arange(len(cols)),np.arange(len(rows)))
        if scene==1: values=610+230*np.exp(-((xx-3)**2/5+(yy-2)**2/2))+rng.normal(0,8,xx.shape)
        elif scene==2: values=rng.normal(0,.24,xx.shape)+np.array([[0,1.5,1.0,.6,.2],[0,1.3,.7,.4,.1],[0,.4,.8,1.5,.2],[0,1.1,.8,.3,0],[0,.8,1.3,.6,.1],[0,0,0,0,0]])
        else: values=73+yy*4-xx*1.7+rng.normal(0,1.1,xx.shape)
        frame=pd.DataFrame([dict(row=i,column=j,value=values[i,j]) for i in range(len(rows)) for j in range(len(cols))])
        save('heatmap',scene,title,frame,xlabel=xlabel,ylabel=ylabel,colorbar=clabel,columns=cols,rows=rows,summary='synthetic_matrix',diverging=scene==2)
    forests=[('材料改性效果差值','抗拉强度差值 (MPa)',['表面处理','掺杂改性','热处理','复合改性','界面增强'],[8,14,-2,21,16],[7,9,8,11,10]),
             ('干预实验效果差值','血压变化差值 (mmHg)',['干预 A','干预 B','干预 C','干预 D','干预 E'],[-3,-7,1,-10,-5],[5,6,5,7,6]),
             ('模型消融效果差值','准确率差值 (百分点)',['加入特征','数据增强','去除正则','迁移学习','联合优化'],[1.5,2.7,-.8,3.3,4.5],[1.4,1.8,1.5,2.1,2.2])]
    for scene,(title,xlabel,groups,means,sds) in enumerate(forests,1):
        rows=[]
        for g,m,s in zip(groups,means,sds):
            rows.extend(dict(group=g,replicate=i+1,value=y) for i,y in enumerate(rng.normal(m,s,24)))
        save('interval',scene,title,pd.DataFrame(rows),xlabel=xlabel,ylabel='实验比较',groups=groups,n=24,summary='mean_t95',paired=False)
    (dest/'datasets.json').write_text(json.dumps(dict(seed=SEED,synthetic=True,datasets=datasets),ensure_ascii=False,indent=2)+'\n')
    return datasets

if __name__=='__main__':
    print(f'Generated {len(generate())} shared datasets (seed={SEED}).')
