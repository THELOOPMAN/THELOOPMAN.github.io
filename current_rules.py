"""Latest confirmed web-edition rules, applied after the original v0.8 baseline."""
def apply_current_rules(data):
    def text_update(x):
        if isinstance(x,str):
            return x.replace('12 月 18 日','12 月 15 日').replace('12.18','12.15').replace('中期毕设答辩','中期毕设汇报').replace('中期答辩计划','中期汇报计划')
        if isinstance(x,list):return [text_update(v) for v in x]
        if isinstance(x,dict):return {k:text_update(v) for k,v in x.items()}
        return x
    data=text_update(data)
    def section(group,ident):return next(c for c in data[group]['chapters'] if c['id']==ident)
    def p(s):return ['p',[s],{}]
    def h(s):return ['h',[s],{}]
    def table(head,rows):return ['table',[head,rows],{}]
    def table_of(c):return next(x[1] for x in c['items'] if x[0]=='table')
    def replace_all(replacements):
        def visit(x):
            if isinstance(x,str):
                for a,b in replacements.items():x=x.replace(a,b)
                return x
            if isinstance(x,list):return [visit(v) for v in x]
            if isinstance(x,dict):return {k:visit(v) for k,v in x.items()}
            return x
        return visit(data)

    section('levels','levels-2')['title']='镜头'
    inputs=section('combat','combat-2')
    inputs['items'][0]=p('【已有】连招已确定。未打开技能轮盘时，X 为普攻连段，Y 为重击（保留），A 为闪避，B 为交互／处决。按住 LB 打开技能轮盘，用 X／Y／A／B 选择并释放技能。防御以闪避与完美闪避为核心，闪避优先级最高；没有格挡、弹反与自由跳跃。')
    rows=table_of(inputs)[1]
    for row in rows:
        if row[0]=='X':row[2]='轮盘未打开时执行已确定连招；X4 抛环，X5 弹回后跃向目标劈下。'
        elif row[0]=='A':row[2]='轮盘未打开时为闪避；无方向输入的处理仍待验证。'
        elif row[0]=='LB／LT／RT／RB':row[:]=['LT／RT／RB','暂不分配','不新增独立投环或手动召回入口。']
        elif row[0]=='Y':row[2]='轮盘未打开时保留重击入口；动作参数和制作深度另行记录。'
        elif row[0]=='B':row[2]='轮盘未打开时为交互／处决；同次输入只执行一项。'
    rows.insert(3,['按住 LB','技能轮盘','打开轮盘后，用 X／Y／A／B 选择并释放对应技能。'])
    inputs['items'].extend([h('技能轮盘输入【已有】'),p('按住 LB 时，X／Y／A／B 路由到技能选择与释放，不同时触发普攻、重击、闪避或交互／处决。轮盘未打开时，恢复这些按键的基础战斗功能。XYAB 对应的技能暂时待定；松开 LB 的处理及施法中断规则待补。')])
    x1='右手持武器从右向左攻击，动作类似右勾拳，左手接住武器。'
    x2='左手持武器从左向右攻击，动作类似左勾拳，随后由右手持握武器。'
    combo=section('combat','combat-3')
    combo['items'][0]=p('【已有】连招已确定。X1 为右手持武器从右向左攻击并交至左手，类似右勾拳；X2 为左手持武器从左向右攻击，随后由右手持握，类似左勾拳。X3 转身劈下造成击退；X4 向后转身并扔出圆环；X5 在圆环弹回后跃向目标并劈下。动作前摇／有效／后摇帧及伤害／失衡参数均待定。')
    for row in table_of(combo)[1]:
        if row[0]=='X1':row[3]=x1
        elif row[0]=='X2':row[3]=x2
    chain=section('combat','combat-4');chain['title']='已确定连招与动作衔接'
    chain['items']=[
        table(['项目','已确定动作／功能','衔接与参数'],[
            ['X1',x1,'前摇／有效／后摇帧、伤害／失衡待定。'],
            ['X2',x2,'前摇／有效／后摇帧、伤害／失衡待定。'],
            ['X3','转身劈下，命中造成击退。','击退距离、受击方向与接敌规则待验证。'],
            ['X4','向后转身并扔出圆环。','圆环飞行、命中时点与连段衔接待联调。'],
            ['X5','圆环弹回后，跃向目标并劈下。','弹回时点、追击目标、落点和判定待联调。'],
            ['Y','重击入口保留。','动作参数和本期制作深度另行确认。']]),
        h('连段衔接'),p('连招方案已确定，制作与联调按当前方案展开。X4 与 X5 构成抛环、弹回和跃进劈下链路，动作实装与判定联调进度分别记录。'),
        h('12 月 15 日汇报验收【建议】'),p('基础 locomotion、战斗动画第一版、两个可走通关卡仍是汇报交付项。战斗按已确定连招盘点制作状态，验证 X3 击退、X4 抛环、X5 弹回跃进劈下，以及闪避／完美闪避、B 交互／处决与死亡倒放的衔接。'),
        h('闪避与动作清理'),p('所有已接入攻击和交互／处决状态继续遵守闪避最高优先级；取消时清理旧判定、位移和配对状态。X4／X5 联调需检查圆环唯一性、弹回确认、追击落点与镜头可读性。')]
    ring=section('combat','combat-6');ring['title']='圆环与连招状态'
    ring['items']=[p('【已有】按已确定连招，X4 向后转身并扔出圆环，X5 在圆环弹回后跃向目标并劈下。当前口径按连段内的抛出、弹回与追击描述。'),
        table(['模块','当前规则','待补／验证'],[
            ['持环近战','普攻起手、X3 击退、Y 重击入口、闪避与处决。','动作衔接与数值仍需联调。'],
            ['X4 抛环','向后转身并扔出圆环。','飞行轨迹、命中与取消时的圆环状态。'],
            ['X5 弹回追击','圆环弹回后，跃向目标并劈下。','弹回确认、目标可达、落点与伤害判定。'],
            ['独立投掷／手动召回','没有新增单独的操作入口。','是否扩展为独立能力另行确认。'],
            ['技能轮盘','按住 LB，以 X／Y／A／B 选择并释放技能。','XYAB 对应技能暂时待定。']]),
        h('武器状态【建议】'),p('持握、抛出、飞行、弹回和重新持握需保持单一圆环实例。受击、闪避取消、处决、死亡和复活时清理旧判定，避免圆环复制、丢失或重复结算。'),
        h('对场景和战斗的影响【建议】'),p('两关以走通和战斗展示为目标，不新增投环开门、远程弱点或手动召回才能前进的要求。X5 跃进属于连段动作，不增加自由跳跃键。')]
    execution=section('combat','combat-9');execution['title']='失衡与处决'
    execution['items'][0]=p('【已有】处决动画是体验重点。当前版本保留处决动作与演出，失衡阈值、生命条件和演出保护仍为建议规则。')
    stages=table_of(execution);stages[1]=[row for row in stages[1] if 'QTE' not in row[0]]
    execution['items'][6][1][0]=execution['items'][6][1][0].split('；QTE')[0]+'。'
    execution['items'][7][1][0]=execution['items'][7][1][0].split('不改变两种剧情结局。')[-1]
    execution['items'][8][1][0]=execution['items'][8][1][0].replace('、QTE 频率','')
    camera=section('levels','levels-2')
    table_of(camera)[1][2][2]='墙边使用备用机位；禁止穿模和遮挡处决动作。'
    animation=section('combat','combat-11')
    animation['items'][0]=p('12 月 15 日战斗首版验收建议如下；基础 locomotion 的完整验收由《系统策划》维护。连招方案已确定，动作实装程度逐项盘点；帧数、伤害／失衡和 Y 重击制作深度继续另行确认。')
    animation_rows=table_of(animation)[1]
    for row in animation_rows:
        if row[0]=='战斗第一版':row[1:]=['已确定连招、X3 击退、X4 抛环、X5 弹回跃进劈下、基础受击与死亡；Y 重击入口保留。','盘点并验证已接入动作；B 交互／处决与 LB 技能轮盘可验证。']
    animation_rows.append(['技能轮盘','按住 LB 打开，X／Y／A／B 选择并释放技能。','检查面键输入分流、技能提示与释放反馈，避免同时触发基础动作。'])
    system=section('systems','systems-1')
    system['items'][0]=p('基础 locomotion 覆盖角色移动、起停、转向与碰撞；战斗键位和动作优先级由《战斗策划》维护。连招已确定，Y 为重击（保留），B 为交互／处决；按住 LB 打开技能轮盘，用 X／Y／A／B 选择并释放技能。')
    system['items'][3]=p('探索采用行走、奔跑与情境翻越；不设自由跳跃键。X5 为圆环弹回后的连段跃进劈下。轮盘未打开时，B 交互提示应指出当前唯一目标；移动和吸附不穿墙。')
    skills=section('systems','systems-2')
    skills['items'][0][1][0]+='【已有】按住 LB 打开技能轮盘，使用 X／Y／A／B 选择并释放技能。'
    for row in table_of(skills)[1]:
        if row[0]=='圆环时间印记':row[1]='后续候选，是否接入当前连招和技能轮盘仍待确认。'
    skills['items'].extend([h('技能轮盘操作【已有】'),p('按住 LB 显示技能轮盘；X／Y／A／B 用于选择并释放对应技能。XYAB 对应的技能名称与效果暂时待定。'),
        table(['选择键','对应技能','操作'],[[key,'待定','按住 LB 时选择并释放对应技能。'] for key in ['X','Y','A','B']]),
        h('轮盘待补规则'),p('XYAB 对应技能暂时待定。需补齐松开 LB 的处理、轮盘是否影响游戏速度，以及无能量、冷却和施法中断时的表现。')])
    hud=section('systems','systems-5')
    hud['items'][1]=p('建议展示生命、已实装技能能量与 B 交互／处决目标。按住 LB 显示技能轮盘，并标注 X／Y／A／B 对应技能、可用状态与释放反馈。增加完美闪避即时反馈，不显示旧版防御压力；接近敌人只显示当前目标生命与失衡，可处决提示高于普通目标标记。')
    technical=table_of(section('systems','systems-6'))[1]
    technical[0][1]='GAS 管理已确定连招、闪避和 B 交互／处决；Y 重击入口保留；按住 LB 的技能轮盘负责 X／Y／A／B 选择与技能释放。'
    technical[1][1]='维护持握、X4 抛出／飞行、弹回和 X5 追击状态；处理动作取消、圆环唯一性与重复命中保护。'
    overview=section('overview','overview-1')
    overview['items'][3]=p('空间控制：以已确定连招、X3 击退、移动与闪避调整距离；X4 向后转身并扔出圆环，X5 在圆环弹回后跃向目标并劈下。攻击吸附帮助兑现目标意图，具体帧数与伤害／失衡待定。')
    plan=section('overview','overview-4')
    plan['items'][0]=p('【已有】汇报日期确认为 2026 年 12 月 15 日。交付目标为基础 locomotion、战斗动画第一版、两个关卡。两个关卡一个白盒、一个地编，主要为走廊横版战斗，达到走通即可。连招已确定，技能操作为按住 LB 打开轮盘、XYAB 选择并释放；下表为倒排建议，实际完成度仍需盘点。')
    table_of(plan)[1]=[
        ['12.08—12.09','基础 locomotion 联调；按已确定连招接入动作；验证 LB 技能轮盘；白盒走通、地编路线铺设。','两关路径明确，首批动作可操作，技能轮盘输入可验证。'],
        ['12.10—12.11','横版群战、完美闪避反馈与连招衔接；两关分别打包验证。','两关均可从入口走到出口，战斗动画有第一版。'],
        ['12.12—12.13','整合两关与动作；处理墙角、视角、碰撞、卡死，确定汇报路线。','完整演示至少连续走通两轮。'],
        ['12.14','冻结新增内容，只修阻断；备份可玩包、录屏与汇报素材并彩排。','演示机三轮通过，有备用包和视频。'],
        ['12.15','按已跑通路线汇报三个交付项。','明确展示首版动画、白盒与地编的阶段状态。']]
    risk=section('overview','overview-5');risk['items'][4][1][0]=risk['items'][4][1][0].replace('12 月 16 日','12 月 14 日')
    missing=section('overview','overview-6')
    missing['items'][3]=p('P1：X3 击退距离、连招帧数与伤害／失衡、Y 重击制作深度、松开 LB 的处理、B 交互优先级、敌人招式表、收藏馆最新平面图／白盒尺寸、Boss 身份与动作参考、目标 PC 配置。XYAB 对应技能暂时待定。P2：完整成长、商业流程时长、发行平台、语言、定价、配音、重玩评价和无障碍范围。')
    missing['items'][5]=p('最新确认：汇报时间为 12 月 15 日，连招方案已确定；X4 向后转身抛环，X5 在圆环弹回后跃向目标并劈下。按住 LB 打开技能轮盘，XYAB 选择并释放技能。Y 重击（保留）、轮盘关闭时 B 交互／处决、闪避最高优先、主角救人动机与死亡倒放继续沿用。')
    # Camera statements belong to Combat; preserve the other chapter anchors.
    data['levels']['chapters'].remove(camera)
    camera['id']='combat-camera'
    data['combat']['chapters'].append(camera)
    data=replace_all({
        '当前版本全程使用持环近战，不需要抛环或收环完成这段循环。':'连招按当前已确定方案衔接。',
        '辅助模式可扩大完美闪避与 QTE 窗口、降低伤害':'辅助模式可扩大完美闪避窗口、降低伤害',
        '建议提供自动 QTE、镜头震动强度':'建议提供镜头震动强度',
        '切片至少包含 QTE 自动完成与震动／闪光开关':'切片至少包含震动／闪光开关',
        '动画、镜头、声音和少量 QTE 共同形成记忆点。':'动画、镜头与声音共同形成记忆点。',
        '当前检查墙角、台阶与持环死亡；离手死亡留待后续恢复投掷再测，倒放后角色须回到合法地面且武器唯一。':'检查墙角、台阶、持环死亡及 X4／X5 圆环离手期间的死亡；倒放后角色须回到合法地面且圆环唯一。',
        '抛环、回程控制与远程弱点暂缓。':'X4 抛环与 X5 弹回追击按已确定连招实现；独立远程机制另行确认。',
        '后续恢复投掷模块后再评估成长。':'先验证当前连招，再评估相关成长收益。',
        '后续候选：恢复投掷后才测试远程弱点。':'后续候选：扩展远程机制时再测试弱点。',
        '恢复投掷后再测离手状态。':'连段抛环与弹回追击需测试离手状态。'
    })
    # Apply the latest targeted browser cleanup without changing combo tables.
    combo=section('combat','combat-3')
    combo['items']=[item for item in combo['items'] if not (item[0]=='p' and item[1][0].startswith('【已有】连招已确定。X1 为'))]
    ring=section('combat','combat-6')
    ring['items']=ring['items'][:2]
    group=section('combat','combat-7')
    group['items'][0][1][0]=group['items'][0][1][0].replace('以下是本项目的实现提案，不是对《师父》内部算法的声明。','')
    enemies=section('combat','combat-8')
    enemies['items'][0]=p('【已有】基础敌人与重型敌人为主要杂兵；精英打手为精英怪，战斗层级介于 Boss 与杂兵之间。')
    for row in table_of(enemies)[1]:
        if row[0]=='精英变体，后续':
            row[:]=['精英打手（精英怪）','介于 Boss 与杂兵之间的独立敌人层级；具体招式与战斗表现待定。','生命、失衡与伤害参数待定。']
    # Unified player health/stamina resource, confirmed by the project owner.
    balance={
        'id':'systems-balance','title':'平衡值',
        'items':[
            p('角色的血量与体力合并为一个资源，命名为“平衡值”。受到伤害、奔跑和闪避会减少平衡值；完美闪避和命中敌人会回复平衡值，脱战状态下也会缓慢恢复。'),
            h('变化来源'),
            table(['事件／状态','平衡值变化','数值与细节'],[
                ['受到伤害','减少。','伤害扣减公式和扣减量待定。'],
                ['奔跑','减少。','按时间还是按行为扣减、具体消耗速率待定。'],
                ['闪避','减少。','单次消耗量待定。'],
                ['完美闪避','成功时回复。','回复量及与闪避消耗的结算顺序待定。'],
                ['命中敌人','回复。','回复量、多段命中及技能命中的具体统计规则待定。'],
                ['脱战状态','缓慢恢复。','脱战判定、恢复开始时点与恢复速率待定。']]),
            h('归零与死亡'),
            p('平衡值归零后角色仍然存活，归零后再次受到伤害才死亡。本次伤害将正数平衡值扣至零时，只进入零平衡状态；已处于零平衡状态时，再次受到有效伤害才进入死亡流程。'),
            p('零平衡状态下仍按命中敌人、完美闪避与脱战恢复规则处理回复。平衡值不足或归零时奔跑、闪避是否受限，仍待确认。'),
            h('HUD 表现'),
            p('平衡条融合原血量条与体力条。数值减少时，左端向右、右端向左，同时朝中间收缩；数值回复时反向向左右展开。归零时条形为空，但角色尚未死亡。'),
            h('待补参数'),
            p('平衡值上限与初始值、各行为消耗和回复量、脱战恢复规则、低值反馈、复活后恢复量，以及与时间技能资源的关系待定。')]
    }
    data['systems']['chapters'].insert(0,balance)
    data['systems']['desc']='定义平衡值、基础移动与交互、时间能力、死亡复活、成长、界面及工程数据边界。'
    combat_loop=section('combat','combat-1')
    combat_loop['items'][7]=p('命中敌人和完美闪避会回复平衡值；受伤、奔跑与闪避会消耗平衡值，脱战状态下缓慢恢复。Y 重击入口保留，动作与收益另行确认；处决必须先由战斗创造条件。')
    dodge=section('combat','combat-5')
    dodge_rows=table_of(dodge)[1]
    dodge_rows[0][1]+=' 闪避会消耗平衡值，消耗量待定。'
    dodge_rows[1][1]+=' 成功时回复平衡值，回复量待定。'
    dodge['items'][6][1][0]='闪避消耗平衡值，完美闪避成功时回复平衡值；消耗量、回复量与结算顺序待定。结合闪避时长、位移和可再次输入时点调节连续闪避。'+dodge['items'][6][1][0].split('不自行新增体力消耗。')[-1]
    dodge['items'].extend([h('平衡值与防御'),p('平衡值归零后仍存活，再次受伤才死亡；闪避与完美闪避继续承担规避、站位与回复的作用。平衡值不足时的动作可用性仍待明确，闪避最高优先级的规则继续保留。')])
    execution=section('combat','combat-9')
    execution['items'][8][1][0]=execution['items'][8][1][0].replace('是否回复生命','处决是否额外回复平衡值')
    loc=section('systems','systems-1')
    loc['items'][3][1][0]+=' 奔跑会减少平衡值，消耗方式与速率待定。'
    skills=section('systems','systems-2')
    skills['items'].append(p('本章时间技能能量为原有候选规则，技能资源与平衡值的关系尚待确认；平衡值的消耗和回复量由“平衡值”章节维护。'))
    for row in table_of(skills)[1]:
        if row[0]=='个人短回溯':row[1]='恢复 1—2 秒前位置及部分近期损失的平衡值为候选效果；具体恢复规则、变化账本与安全落点待定。'
    revival=section('systems','systems-3')
    revival['items'][2]=p('平衡值归零后仍存活；已处于零平衡状态时再次受到有效伤害 → 正向播放死亡动画 → 进入复活流程 → 倒放这段死亡动画 → 回到可行动姿态。倒放期间屏蔽旧攻击、脚步、死亡音效和掉落通知，避免动画事件反向重触发。')
    for row in table_of(revival)[1]:
        row[1]=row[1].replace('动画倒放与生命恢复事件分离','动画倒放与平衡值恢复事件分离').replace('生命恢复量','平衡值恢复量')
    hud=section('systems','systems-5')
    hud['items'][1]=p('玩家资源 HUD 以平衡条融合血量与体力。平衡值减少时，条形从左右两端向中间同步收缩；回复时向两侧展开。归零时条形为空，角色仍存活，之后再次受伤才死亡。按住 LB 显示技能轮盘，标注 XYAB 对应技能、可用状态与释放反馈。敌人的生命与失衡信息、B 交互／处决提示继续独立维护。')
    technical=table_of(section('systems','systems-6'))[1]
    technical.insert(1,['玩家平衡值','统一处理受伤、奔跑、闪避扣减；完美闪避、命中敌人与脱战回复。每次有效伤害先读取受击前的平衡值：原值大于零则扣至最低零，原值已为零才进入死亡。HUD 订阅同一数值变化，更新左右两端的收缩／展开。'])
    table_of(section('overview','overview-1'))[1].append(['角色资源','血量与体力合并为平衡值；受伤、奔跑、闪避减少，完美闪避与命中回复，脱战缓慢恢复。归零后再次受伤才死亡。'])
    missing=section('overview','overview-6')
    missing['items'][3][1][0]+=' 平衡值的上限、初始值、消耗／回复量、脱战判定与恢复速率、零值时的动作可用性待定。'
    data=replace_all({
        '确认死亡倒放后的生命、位置、敌人状态和代价。':'确认死亡倒放后的平衡值、位置、敌人状态和代价。',
        '恢复点、生命及敌人状态待定。':'恢复点、平衡值及敌人状态待定。'
    })
    # Confirmed order of spaces in the collection-hall level.
    route=section('levels','levels-3')
    route['title']='个人收藏馆：关卡流程'
    route['items'][0]=p('个人收藏馆按以下七段顺序推进：大厅 → 陈列室 → 长廊 → 走廊 → 数字交互厅 → 大厅二楼走廊 → Boss 房。各段耗时、敌人配置与检查点位置待定；12 月 15 日两关交付仍按前文范围执行。')
    route_table=table_of(route)
    route_table[0]=['区域','战斗／流程内容','下一段']
    route_table[1]=[
        ['大厅','教学战斗。','陈列室'],
        ['陈列室','群战战斗。','长廊'],
        ['长廊','横版战斗。','走廊'],
        ['走廊','通行衔接。','数字交互厅'],
        ['数字交互厅','群战与精英怪战斗。','大厅二楼走廊'],
        ['大厅二楼走廊','通行衔接。','Boss 房'],
        ['Boss 房','Boss 战斗。','本路线终点']]
    section('levels','levels-1')['items'][0]=p('一个白盒、一个地编，主要展示走廊横版战斗，目标走通。A／B 为两份交付的编号；个人收藏馆的完整区域顺序见后文，两份演示关卡各自覆盖哪些区域仍待明确。')
    # Time travel damages memory; the Bureau exploits the protagonist's goal.
    world=section('story','story-1')
    world['items'][1]=p('主角所处的当前时间为 2045 年。他一心想救回爱人；敌人为阻止时间管理局诞生而采取的行动，恰好导致爱人死亡，因此他要消灭这些敌人、改变这一结果。主角不属于时间猎人。借时间装置，他的意识连接到过去用 3D 打印制作的身体；后续干预不断改变他熟悉的人物与关系。每次时间穿越都会损害大脑，造成部分记忆缺失，他需要通过照片或便签提醒自己。时间管理局利用这一弱点，引导他穿越回过去阻止敌人，以保证管理局自身的存在；主角在救回爱人的行动中，也被管理局所利用。')
    table_of(world)[1].append(['穿越代价与记忆提醒','每次时间穿越都会损害大脑，造成部分记忆缺失；照片与便签帮助主角提醒自己。','具体缺失的记忆、提醒内容及各场次的呈现顺序待补。'])
    world['items'][5][1][0]=world['items'][5][1][0].replace('角色是否保留旧记忆由时间装置提供统一解释。','主角每次穿越造成的记忆损伤、具体缺失内容及照片／便签的提醒信息须保持一致。')
    world['items'].extend([h('照片与便签的叙事作用'),p('照片与便签承担主角的记忆提醒功能，帮助他维持救回爱人的行动目标。该表达以诺兰的《记忆碎片》为创作参考；具体照片、便签文字及逐场使用方式待补。')])
    factions=section('story','story-2')
    factions['items'][0][1][0]+=' 每次穿越造成的脑损伤与部分记忆缺失，使他需要依赖照片或便签提醒自己；时间管理局利用这一弱点，引导他回到过去阻止敌人，维持自身存在。'
    for row in table_of(factions)[1]:
        if row[0]=='未来时间管理局':
            row[1]+=' 利用主角穿越后的记忆缺失，让他回到过去阻止敌人，以保证管理局的存在。'
            row[2]+=' 与主角跨时发生联系的方式、利用其记忆缺失的具体过程。'
        elif row[0]=='主角':
            row[1]+=' 每次穿越损伤大脑并缺失部分记忆，借照片或便签提醒自己，在救援行动中被管理局利用。'
            row[2]+=' 具体记忆缺失内容、提醒材料，以及何时察觉自己被利用。'
    factions['items'][3]=p('幸存者的目标是阻止时间管理局诞生。主角的目标是救回爱人，消灭敌人服务于改变爱人死亡的结果。时间管理局则利用主角的记忆缺失，引导他回到过去阻止幸存者，让他的救援行动同时维护管理局的存在。')
    characters=section('story','story-3')
    character_rows=[x[1][1] for x in characters['items'] if x[0]=='table'][1]
    for row in character_rows:
        if row[0]=='主角':
            row[1]+=' 每次穿越后缺失部分记忆，依赖照片／便签提醒自己，并被管理局利用。'
            row[2]+=' 记忆缺失范围、照片／便签内容与察觉被利用的时机。'
    character_rows.append(['时间管理局','利用主角的记忆缺失与救人行动，让他穿越回去阻止敌人，保证自身存在。','与主角联系的具体方式、引导过程及真相揭示场次。'])
    scenes=section('story','story-4')
    scenes['items'][5][1][0]+=' 还需补齐每次穿越造成哪些记忆缺失、照片和便签分别提醒什么、管理局如何引导主角，以及主角何时察觉自己被利用。'
    # Keep actual pending parameter values; remove only bracketed status labels.
    import re
    def without_status_labels(value):
        if isinstance(value,str):return re.sub(r'【(?:已有|建议|待定|暂缓)[^】]*】','',value)
        if isinstance(value,list):return [without_status_labels(v) for v in value]
        if isinstance(value,dict):return {k:without_status_labels(v) for k,v in value.items()}
        return value
    return without_status_labels(data)
