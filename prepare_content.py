"""Rebuild browser data from the approved v0.8 planning source (workspace only)."""
from pathlib import Path
import json, shutil
here=Path(__file__).resolve().parent
root=here.parents[1]
s=(root/'planning_build/split_v08.py').read_text(encoding='utf-8')
env={'__file__':str(root/'planning_build/split_v08.py')}
exec(s[:s.index('out=root/')],env)
packs=env['transform'](env['packs'])
ids=['combat','levels','systems','story','overview']
out={}
for ident,pack in zip(ids,packs.values()):
    out[ident]=pack
    for i,c in enumerate(pack['chapters']):
        c.pop('old',None)
        c['id']=f'{ident}-{i+1}'
out['story']['label']='剧情与美术'
art=packs['00_项目总纲与制作计划']['chapters'][2]
art=json.loads(json.dumps(art,ensure_ascii=False))
art['id']='story-art';art['title']='美术、动画与声音方向'
art['gallery']=[['scene-concept-01-hq.jpg','场景概念 · 展馆空间'],['character-concept-fighter-hq.jpg','敌人概念 · 面具打手'],['hero-sketch-01-hq.jpg','主角设计草图'],['scene-concept-04-hq.jpg','场景概念 · 红色室内']]
out['story']['chapters'].append(art)
out['story']['desc']='从主角救回爱人的动机，到远未来的猎杀幸存者；在剧本、角色与红黑视觉中建立同一个世界。'
dist=here/'dist';(dist/'assets').mkdir(exist_ok=True,parents=True)
(dist/'data.js').write_text('window.PROJECT_DATA = '+json.dumps(out,ensure_ascii=False)+';\n',encoding='utf-8')
assets=['cover-hero-hq.jpg','core-battle-hq.jpg','scene-concept-01-hq.jpg','scene-concept-04-hq.jpg','character-concept-fighter-hq.jpg','hero-sketch-01-hq.jpg','level-blockout-hq.jpg']
for name in assets:shutil.copy2(root/'ppt_build/assets_hq_compressed'/name,dist/'assets'/name)
(dist/'downloads').mkdir(exist_ok=True)
shutil.copy2(root/'output/Rewinder_v0.8_策划分册合集.zip',dist/'downloads/Rewinder-v0.8.zip')
print('Prepared',sum(len(p['chapters']) for p in out.values()),'chapters and',len(assets),'images')
