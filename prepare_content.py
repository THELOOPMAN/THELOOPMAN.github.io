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
# Retain the user's five browser annotations when regenerating the web edition.
out=json.loads(json.dumps(out,ensure_ascii=False))
combat=out['combat']['chapters']
combat[0]['title']='核心战斗循环'
combo=next(c for c in combat if c['id']=='combat-3')
combo['items'][0]=['p',['【已有】普攻最多五连击的方向保留；X3 为转身劈下击退。X4 为向后转身并扔出圆环；X5 为圆环弹回后，跃向目标并劈下。前摇／有效／后摇帧及伤害／失衡参数均待定。圆环抛出与召回本期仍暂缓。'],{}]
for kind,args,*_ in combo['items']:
    if kind=='table':
        args[0][3]='作用'
        for row in args[1]:
            row[1:3]=['待定','待定']
            if row[0]=='X4':row[3]='向后转身并扔出圆环'
            if row[0]=='X5':row[3]='圆环弹回后，跃向目标并劈下'
combo['items']=[item for item in combo['items'] if not (item[0]=='p' and item[1][0].startswith('【建议】输入缓冲先试'))]

# Further browser annotations: trim only the selected labels, row and prose.
loop=combat[0]
for kind,args,*_ in loop['items']:
    if kind=='table':
        args[0][1]='循环'
        args[1]=[row for row in args[1] if row[0]!='完整流程']
    elif kind=='h' and args[0]=='一段目标体验【建议示例，不是固定脚本】':
        args[0]='目标体验'
for chapter_id,prefix in [
    ('combat-4','【待定】X1／X2 的具体动作、X4／X5 的本期替代'),
    ('combat-6','本页取代旧版的离手／召回状态表。'),
]:
    section=next(c for c in combat if c['id']==chapter_id)
    section['items']=[item for item in section['items'] if not (item[0]=='p' and item[1][0].startswith(prefix))]
boss=next(c for c in combat if c['id']=='combat-10')
for kind,args,*_ in boss['items']:
    if kind=='p':args[0]=args[0].replace('暂称“收藏馆守卫”，不预设其正式身份。','')

from current_rules import apply_current_rules
out=apply_current_rules(out)
from meeting_review import apply_meeting_review
out=apply_meeting_review(out)

# Current character sheets, grouped according to the user's classification.
art=next(c for c in out['story']['chapters'] if c['id']=='story-art')
art['gallery']=[entry for entry in art['gallery'] if entry[0].startswith('scene-')]
character_art=[
    {'id':'story-hero-art','title':'主角概念图','items':[], 'fullArt':True,
     'gallery':[['character-protagonist.png','主角 · 角色概念图'],['character-protagonist-model.jpg','主角 · 模型三视图']]},
    {'id':'story-enemy-art','title':'小型敌人与重型敌人概念图','items':[], 'fullArt':True,
     'gallery':[['character-small-heavy.png','小型敌人与重型敌人 · 角色概念图'],['character-heavy-model.jpg','重型敌人 · 模型三视图'],['character-small-suit-model.jpg','小型敌人 · 西装模型三视图'],['character-small-shirt-model.jpg','小型敌人 · 衬衫模型三视图']]},
    {'id':'story-elite-art','title':'精英怪概念图','items':[], 'fullArt':True,
     'gallery':[['character-elite-concept.png','精英怪 · 概念设定'],['character-elite-portrait.png','精英怪 · 形象展示']]},
]
art_index=out['story']['chapters'].index(art)
out['story']['chapters'][art_index:art_index]=character_art
art.pop('gallery',None)
out['story']['chapters'][out['story']['chapters'].index(art):out['story']['chapters'].index(art)]=[
    {'id':'story-scene-art','title':'场景概念图','items':[], 'fullArt':True,
     'gallery':[
         ['environment-concept-01.png','展陈空间 · 组合展架'],
         ['environment-concept-02.png','暖光展厅 · 空间氛围'],
         ['environment-concept-03.png','中庭空间 · 悬挂构件'],
         ['environment-concept-04.png','展厅战斗 · 氛围构图'],
         ['environment-concept-05.png','冷色展陈空间'],
         ['environment-concept-06.png','红色空间 · 群战氛围'],
         ['environment-concept-07.png','展柜与顶灯 · 空间设计'],
         ['environment-concept-08.jpg','展陈空间 · 布展状态'],
         ['environment-concept-09.png','暖光展厅 · 视觉标注稿'],
     ]},
    {'id':'story-prop-art','title':'场景道具细节','items':[], 'fullArt':True, 'propArt':True,
     'gallery':[['environment-prop-display.png','道具细节 · 立式展示台'],['environment-prop-incense.png','道具细节 · 香炉与台座']]},
]
# Retire the standalone midterm delivery section and its overview plan.
out['overview']['chapters']=[c for c in out['overview']['chapters'] if c['id']!='overview-4']

dist=here/'dist';(dist/'assets').mkdir(exist_ok=True,parents=True)
(dist/'data.js').write_text('window.PROJECT_DATA = '+json.dumps(out,ensure_ascii=False)+';\n',encoding='utf-8')
assets=['cover-hero-hq.jpg','core-battle-hq.jpg','scene-concept-01-hq.jpg','scene-concept-04-hq.jpg','character-concept-fighter-hq.jpg','hero-sketch-01-hq.jpg','level-blockout-hq.jpg']
for name in assets:shutil.copy2(root/'ppt_build/assets_hq_compressed'/name,dist/'assets'/name)
(dist/'downloads').mkdir(exist_ok=True)
shutil.copy2(root/'output/Rewinder_v0.8_策划分册合集.zip',dist/'downloads/Rewinder-v0.8.zip')
print('Prepared',sum(len(p['chapters']) for p in out.values()),'chapters and',len(assets),'images')
