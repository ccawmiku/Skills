"""Build navigation previews, equal-colour layout comparisons, and palette swatches."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont
from render import ROOT, STYLES, load_data, setup_fonts
from palettes import PALETTES, sample_plan


def mixed(draw,xy,text,fonts,size=27,fill='#252525'):
    latin=ImageFont.truetype(fonts['latin']['path'],size)
    chinese=ImageFont.truetype(fonts['chinese']['path'],size)
    x,y=xy
    for c in text:
        font=chinese if ord(c)>=0x2E80 else latin
        draw.text((x,y),c,font=font,fill=fill);x+=font.getlength(c)


def grid(path,title,items,fonts,cols=3,cell=(760,660)):
    rows=(len(items)+cols-1)//cols;w,h=cell
    canvas=Image.new('RGB',(w*cols,rows*h+115),'white');draw=ImageDraw.Draw(canvas)
    mixed(draw,(30,22),title,fonts,31)
    mixed(draw,(30,66),'全部为模拟数据 · 缩略图用于导航，原图为 600 dpi JPEG',fonts,24,fill='#555555')
    for index,(label,source) in enumerate(items):
        x=index%cols*w;y=index//cols*h+115
        mixed(draw,(x+20,y+9),label,fonts,24)
        if not Path(source).exists():raise FileNotFoundError(source)
        with Image.open(source) as im:
            im.thumbnail((w-32,h-60),Image.Resampling.LANCZOS)
            canvas.paste(im,(x+(w-im.width)//2,y+49+(h-60-im.height)//2))
    canvas.save(path,quality=90,dpi=(600,600))


def swatches(root,fonts):
    entries=[('S'+code,st['name'],st['colors']) for code,st in STYLES.items()]
    entries += [(code,p['name'],p['colors']) for code,p in PALETTES.items()]
    canvas=Image.new('RGB',(2380,12*145+150),'white');dr=ImageDraw.Draw(canvas)
    mixed(dr,(30,25),'配色目录：10 套默认配色 + 12 套独立备选',fonts,34)
    mixed(dr,(30,78),'S 编号是风格默认配色；P 编号可独立搭配全部 10 种布局',fonts,26)
    for i,(code,name,colors) in enumerate(entries):
        col=i//11;row=i%11;x=col*1190+30;y=row*145+145
        mixed(dr,(x,y),f'{code}  {name}',fonts,29)
        for j,c in enumerate(colors):
            xx=x+j*224;dr.rectangle((xx,y+45,xx+205,y+96),fill=c)
            mixed(dr,(xx,y+102),c.upper(),fonts,25)
    canvas.save(root/'previews/palette_catalog.jpg',quality=90,dpi=(600,600))


def structural_comparisons(root,fonts):
    for kind,name in [('line','折线图'),('bar','柱状图')]:
        items=[(code+' '+st['name'],root/'examples/palettes'/code/'P01'/f'{kind}_01.jpg') for code,st in STYLES.items()]
        grid(root/'previews'/f'{kind}_same_palette.jpg',name+'：统一 P01 配色，仅比较结构',items,fonts,cols=2,cell=(1120,960))


def build(root=ROOT,fonts=None):
    root=Path(root);fonts=fonts or json.loads((root/'examples/manifest.json').read_text())['fonts']
    (root/'previews').mkdir(exist_ok=True);datasets=load_data(root)
    for code,st in STYLES.items():
        items=[(d['id']+' '+d['title'],root/'examples'/code/(d['id']+'.jpg')) for d in datasets]
        grid(root/'previews'/f'{code}_overview.jpg',code+' '+st['name']+'：24 幅例图',items,fonts)
    for kind,name in [('line','折线图'),('bar','柱状图')]:
        for suffix,codes in [('comparison',list(STYLES)),('new_comparison',list(STYLES)[6:])]:
            items=[(code+' '+STYLES[code]['name']+' · 场景 '+str(d['scene']),root/'examples'/code/(d['id']+'.jpg')) for code in codes for d in datasets if d['kind']==kind]
            grid(root/'previews'/f'{kind}_{suffix}.jpg',name+'：'+str(len(codes))+' 组结构 × 3 套共享数据',items,fonts)
    structural_comparisons(root,fonts);swatches(root,fonts)
    for code,ps in sample_plan(STYLES).items():
        items=[(p+' '+PALETTES[p]['name']+' · '+('折线' if kind=='line' else '柱状'),root/'examples/palettes'/code/p/f'{kind}_01.jpg') for kind in ['line','bar'] for p in ps]
        grid(root/'previews'/f'{code}_palette_comparison.jpg',code+' '+STYLES[code]['name']+'：3 套可切换配色',items,fonts)
    print('Built 27 preview JPEGs.')

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--font-dir',required=True)
    args=parser.parse_args();build(ROOT,setup_fonts(args.font_dir))
