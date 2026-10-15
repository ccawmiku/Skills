"""Independent categorical + sequential palette catalogue; no plotting layout here."""
from copy import deepcopy

PALETTES={
 'P01':dict(name='海军蓝与砖红',colors=['#335E83','#AA5B50','#4F8573','#9A8147','#7E6A91'],cmap=['#F5F7FA','#AEC2D3','#335E83']),
 'P02':dict(name='湖蓝与赭金',colors=['#287C8E','#B27B3E','#6B7D50','#8E627B','#66748A'],cmap=['#F1F8F9','#A1C9CF','#287C8E']),
 'P03':dict(name='靛蓝与陶土',colors=['#53638E','#B57158','#60928C','#A18C50','#866B87'],cmap=['#F6F6FA','#B7C0D8','#53638E']),
 'P04':dict(name='森林与梅紫',colors=['#3E7658','#8F5F82','#A67D43','#577F9B','#9C655B'],cmap=['#F3F8F3','#ACC6AF','#3E7658']),
 'P05':dict(name='墨青与栗棕',colors=['#346F73','#955F48','#7A7696','#9C8B52','#698352'],cmap=['#F2F8F7','#A5CBC8','#346F73']),
 'P06':dict(name='莓红与灰蓝',colors=['#9B5364','#517B96','#88834C','#9C7653','#6B8F81'],cmap=['#FBF4F6','#D1A8B6','#9B5364']),
 'P07':dict(name='紫灰与芥金',colors=['#75638B','#AA883F','#3F858B','#9D6759','#5F785A'],cmap=['#F8F5FA','#C0B2CD','#75638B']),
 'P08':dict(name='石板与铜绿',colors=['#55677C','#4E8F7A','#B47A51','#9A6179','#8C8A56'],cmap=['#F4F6F9','#B7C1CF','#55677C']),
 'P09':dict(name='海洋与赤铁',colors=['#2E6F9B','#A65F45','#64866D','#91834E','#82648F'],cmap=['#F1F7FC','#A6C7DE','#2E6F9B']),
 'P10':dict(name='松绿与砂岩',colors=['#477A6A','#AA8159','#647CA2','#9C687C','#8C8D55'],cmap=['#F3F8F5','#AECABC','#477A6A']),
 'P11':dict(name='蓝紫与干玫瑰',colors=['#5E679A','#AC7279','#4D8B83','#A28A45','#6E8058'],cmap=['#F5F5FB','#B9BFDD','#5E679A']),
 'P12':dict(name='铁灰与暗金',colors=['#4F626B','#A0803F','#7C6690','#4B867D','#A96758'],cmap=['#F5F7F8','#B5C3C9','#4F626B']),
}

def resolve(style,palette='default'):
    result=deepcopy(style)
    if palette!='default':
        result.update(deepcopy(PALETTES[palette]));result['palette_id']=palette
    return result

def sample_plan(styles):
    # All styles share P01 for an honest same-colour layout comparison.
    return {code:['P01',f'P{(2*i)%11+2:02d}',f'P{(2*i+1)%11+2:02d}'] for i,code in enumerate(styles)}
