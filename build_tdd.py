# -*- coding: utf-8 -*-
"""生成《技术实现规格 TDD》HTML —— 供 html-to-doc 转换。"""
import io, json

OUT = r"C:\Users\Administrator\WorkBuddy\2026-12-15-16-26-23\output\yinyang-code-ready\stage2"
FN = "阴阳五行卡牌对战-技术实现规格TDD.html"

CSS = r"""
:root {
  --typography-fontFamily-heading: "黑体", "Microsoft YaHei", sans-serif;
  --typography-fontFamily-body: "宋体", "SimSun", serif;
  --typography-fontSize-h1: 18pt; --typography-fontSize-h2: 15pt;
  --typography-fontSize-h3: 13pt; --typography-fontSize-body: 12pt;
  --typography-fontSize-small: 10.5pt; --typography-lineHeight-body: 1.6;
  --fw-bold: 700; --fw-normal: 400;
  --fs-h1: var(--typography-fontSize-h1); --fs-h2: var(--typography-fontSize-h2);
  --fs-h3: var(--typography-fontSize-h3); --fs-body: var(--typography-fontSize-body);
  --fs-small: var(--typography-fontSize-small);
  --ff-heading: var(--typography-fontFamily-heading); --ff-body: var(--typography-fontFamily-body);
  --ff-mono: "Consolas", "Courier New", monospace;
  --color-primary: #1F3A5F; --color-accent: #8C2F2F; --color-text: #212121;
  --color-muted: #5A6472; --color-border: #C8D0DA; --color-headbg: #E8EDF4;
  --color-callout-bg: #F2F5FA; --spacing-paragraph: 0.6em; --spacing-section: 1.6em;
  --margin-page: 2.2cm; --page-content-width: 16.6cm;
  --fs-cover-title: 30pt; --fs-cover-sub: 15pt; --fs-cover-sub2: 12pt; --fs-cover-meta: 11pt;
}
@page { margin: var(--margin-page); @bottom-center { content: counter(page); } }
@page cover { margin: var(--margin-page); @bottom-center { content: none; } }
section[role="cover"] { page: cover; }
body { max-width: var(--page-content-width); margin-left:auto; margin-right:auto;
  font-family: var(--ff-body); font-size: var(--fs-body); line-height: var(--typography-lineHeight-body); color: var(--color-text); }
p { text-indent: 2em; margin-bottom: var(--spacing-paragraph); }
p.noind { text-indent: 0; }
h1 { font-family: var(--ff-heading); font-size: var(--fs-h1); font-weight: var(--fw-bold);
  color: var(--color-primary); margin-top: var(--spacing-section); margin-bottom: var(--spacing-paragraph);
  border-bottom: 1.5px solid var(--color-primary); padding-bottom: 4px; }
h2 { font-family: var(--ff-heading); font-size: var(--fs-h2); font-weight: var(--fw-bold);
  color: var(--color-primary); margin-top: var(--spacing-section); margin-bottom: var(--spacing-paragraph); }
h3 { font-family: var(--ff-heading); font-size: var(--fs-h3); font-weight: var(--fw-bold);
  color: var(--color-accent); margin-top: var(--spacing-paragraph); margin-bottom: var(--spacing-paragraph); }
ul, ol { margin-bottom: var(--spacing-paragraph); }
li { margin-bottom: 0.3em; }
table { width:100%; border-collapse: collapse; margin-bottom: var(--spacing-paragraph); font-size: var(--fs-small); }
th, td { border:0.5px solid var(--color-border); padding:5px 7px; text-align:left; vertical-align:top; }
th { background: var(--color-headbg); font-family: var(--ff-heading); font-weight: var(--fw-bold); }
code { font-family: var(--ff-mono); font-size: var(--fs-small); background: var(--color-callout-bg); padding: 0 2px; }
pre { font-family: var(--ff-mono); font-size: var(--fs-small); line-height:1.45; background: var(--color-callout-bg);
  border:0.5px solid var(--color-border); padding:8px 10px; margin-bottom: var(--spacing-paragraph);
  white-space: pre-wrap; word-break: break-all; text-indent:0; }
.callout { background: var(--color-callout-bg); border-left:3px solid var(--color-primary);
  padding:6px 10px; margin-bottom: var(--spacing-paragraph); font-size: var(--fs-small); }
.toc a { color: var(--color-primary); text-decoration:none; }
.cover-title { font-family: var(--ff-heading); }
"""

parts = []
def A(s): parts.append(s)

A("""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">
<meta name="docx-page-size" content="A4"><title>阴阳五行卡牌对战 - 技术实现规格 TDD</title>
<style>""")
A(CSS)
A("""</style></head><body>
<section role="cover">
  <p class="cover-title" style="font-size:var(--fs-cover-title);font-weight:var(--fw-bold);text-align:center;text-indent:0;color:var(--color-primary);">阴阳五行 · 卡牌对战游戏</p>
  <p class="cover-sub" style="font-size:var(--fs-cover-sub);text-align:center;text-indent:0;color:var(--color-muted);">技术实现规格（Technical Design Document）</p>
  <p class="cover-sub2" style="font-size:var(--fs-cover-sub2);text-align:center;text-indent:0;color:var(--color-muted);">可运行代码实现的逐层规格 · 数据 / 逻辑 / 工程 / 表现</p>
  <p class="cover-meta" style="font-size:var(--fs-cover-meta);text-align:center;text-indent:0;color:var(--color-muted);">版本：V2.0（轮次制 · 单职业实现基线）<br>配套：策划案 V2 · cards.json · 可运行原型 v2.0<br>编制日期：2026 年 12 月</p>
</section>
<section>
<h1 id="toc">目录</h1>
<div class="toc">
<ol class="toc">
<li><a href="#c1">第一章　文档定位与实现范围</a></li>
<li><a href="#c2">第二章　全局枚举定义（Enum Registry）</a></li>
<li><a href="#c3">第三章　核心数据结构（Schema）</a></li>
<li><a href="#c4">第四章　卡牌配置格式与 JSON 实例</a></li>
<li><a href="#c5">第五章　效果 DSL：原子操作清单</a></li>
<li><a href="#c6">第六章　目标选择器与触发器</a></li>
<li><a href="#c7">第七章　战斗状态机与帧循环</a></li>
<li><a href="#c8">第八章　结算算法与伪代码</a></li>
<li><a href="#c9">第九章　工程架构与接口定义</a></li>
<li><a href="#c10">第十章　表现层协议与输入映射</a></li>
<li><a href="#c11">第十一章　卡组构筑规则（可执行）</a></li>
<li><a href="#c12">第十二章　存档结构与配置加载</a></li>
<li><a href="#c13">第十三章　实现清单与验收标准</a></li>
</ol>
</div>
</section>
""")

# ============ 第一章 ============
A("""<section>
<h1 id="c1">第一章　文档定位与实现范围</h1>
<p>本文档是《阴阳五行卡牌对战游戏策划案 V2》的下游实现规格。策划案回答「设计成什么样」，本文档回答「机器如何执行」。两者配套使用：策划案提供意图与数值背景，本文档提供字段、枚举、指令、状态与接口。程序或 AI 应<strong>以本文档为实现依据</strong>，策划案为背景参考。</p>
<h2>1.1 四层规格对应关系</h2>
<table>
<thead><tr><th>层</th><th>本文档章节</th><th>回答的问题</th><th>交付产物</th></tr></thead>
<tbody>
<tr><td>① 数据层</td><td>第 2、3、4 章</td><td>程序读什么</td><td>枚举表、Schema、cards.json（150 张）</td></tr>
<tr><td>② 逻辑层</td><td>第 5、6、7、8 章</td><td>程序做什么</td><td>效果 DSL、状态机、结算伪代码</td></tr>
<tr><td>③ 工程层</td><td>第 9、11、12 章</td><td>程序怎么组织</td><td>模块、接口、事件总线、构筑校验、存档</td></tr>
<tr><td>④ 表现层</td><td>第 10 章</td><td>玩家看到什么</td><td>状态同步协议、输入映射、时间参数</td></tr>
</tbody></table>
<h2>1.2 实现技术栈假设</h2>
<p>本文档的伪代码与接口以 TypeScript 风格描述，配置以 JSON 描述，但设计不绑定具体语言。配套原型为纯前端 HTML/JS（无构建、可直接打开），用于验证核心循环。服务端仅承担匹配、存档、排行榜与反作弊，战斗结算规则与客户端共用同一套配置与算法（客户端预演 + 服务端校验）。</p>
<div class="callout">命名约定：枚举值一律大写下划线（如 <code>SUMMON_UNIT</code>）；配置字段名小驼峰（如 <code>castModes</code>）；卡牌 ID 采用「类别前缀+两位序号」（如 <code>SUM01</code>）。所有 ID 全局唯一且稳定，不得在版本迭代中复用。</div>
</section>
""")

# ============ 第二章 枚举 ============
A("""<section>
<h1 id="c2">第二章　全局枚举定义（Enum Registry）</h1>
<p>以下枚举是全系统的「词汇表」。所有配置与代码必须引用这些值，禁止使用同义的自然语言字符串。枚举值即协议，前后端与配置表必须完全一致。</p>
<h2>2.1 卡牌属性枚举</h2>
<table>
<thead><tr><th>枚举名</th><th>取值</th><th>说明</th></tr></thead>
<tbody>
<tr><td>Quality 品质</td><td><code>WHITE, GREEN, BLUE, PURPLE, GOLD, RED</code></td><td>白/绿/蓝/紫/金/红，绑定费用与数值基准</td></tr>
<tr><td>Element 五行</td><td><code>WOOD, FIRE, EARTH, METAL, WATER</code></td><td>木/火/土/金/水</td></tr>
<tr><td>YinYang 阴阳</td><td><code>YIN, YANG, BOTH</code></td><td>阴/阳/阴阳合一（红卡太极）</td></tr>
<tr><td>Category 类别</td><td><code>SUMMON, BUFF, DEBUFF, CONTROL, RETRIEVE, DISRUPT, WEAPON, ARMOR</code></td><td>八大类目</td></tr>
<tr><td>Class 职业</td><td><code>MAGE, ANY</code></td><td>本期仅法修；体修（PHYSICAL）二期开放</td></tr>
<tr><td>CastMode 出牌方式</td><td><code>INSTANT, INCANT, CHANT, SACRIFICE</code></td><td>瞬发/念咒/吟唱/献祭；蓄力（CHARGE）随体修移除</td></tr>
</tbody></table>
<h2>2.2 运行时枚举</h2>
<table>
<thead><tr><th>枚举名</th><th>取值</th><th>说明</th></tr></thead>
<tbody>
<tr><td>TargetType 目标类型</td><td><code>SELF_HERO, ENEMY_HERO, SELF_SUMMON, ENEMY_SUMMON, SELF_ALL, ENEMY_ALL, SELF_FIELD, ENEMY_FIELD</code></td><td>本体/召唤物/全体/全场，区分敌我与单位类型</td></tr>
<tr><td>Zone 区域</td><td><code>DECK, HAND, PENDING, FIELD, DISCARD, EQUIP, EXILED</code></td><td>卡牌与单位所处区域（PENDING=本轮已排定）</td></tr>
<tr><td>BattlePhase 战斗阶段</td><td><code>DECIDE, BATTLE</code></td><td>出牌阶段 / 自动战斗阶段（按 round 循环）</td></tr>
<tr><td>ControlType 控制类型</td><td><code>ROOT, STUN, FREEZE, SILENCE, BANISH, KNOCKBACK, KNOCKUP, PULL, DISARM, PARALYZE</code></td><td>定身/眩晕/冰冻/沉默/禁锢/击退/击飞/拉扯/缴械/麻痹</td></tr>
<tr><td>Stat 属性</td><td><code>ATK, SPELL_DMG, DEF, HP, MOVE_SPD, ATK_SPD, CRIT, CRIT_DMG, PEN, LIFESTEAL, THORNS, DR, TENACITY, ACC, SYNERGY</code></td><td>可被增益/减益修改的属性</td></tr>
<tr><td>EffectOp 原子操作</td><td>见第五章全表</td><td>效果指令的操作码</td></tr>
</tbody></table>
<h2>2.3 五行关系常量表</h2>
<p>五行关系是相生克与出牌链的底层数据，必须做成常量表，禁止散落在逻辑里硬编码。</p>
<table>
<thead><tr><th>关系</th><th>映射（键 → 值）</th><th>用途</th></tr></thead>
<tbody>
<tr><td>相生 GENERATES</td><td><code>WOOD→FIRE, FIRE→EARTH, EARTH→METAL, METAL→WATER, WATER→WOOD</code></td><td>相生链、+20% 加成、相生馈赠</td></tr>
<tr><td>相克 OVERCOMES</td><td><code>WOOD→EARTH, EARTH→WATER, WATER→FIRE, FIRE→METAL, METAL→WOOD</code></td><td>+30% 伤害、召唤物 ×2、相克顺序 −20%</td></tr>
</tbody></table>
<div class="callout">实现提示：相生链判定用 <code>GENERATES[prev] === current</code>；克制判定用 <code>OVERCOMES[atk] === def</code>，被克方额外记 <code>OVERCOMES[def] === atk</code>。两表均可用 Map 常量实现，O(1) 查询。</div>
</section>
""")

# ============ 第三章 Schema ============
A("""<section>
<h1 id="c3">第三章　核心数据结构（Schema）</h1>
<p>以下为运行时核心对象的数据结构。字段类型标注在注释中；之后所有逻辑均围绕这些对象展开。</p>
<h2>3.1 CardDef 卡牌定义（静态配置）</h2>
<pre>{
  id: string,             // 全局唯一，如 "SUM01"
  name: string,
  quality: Quality,
  cost: number,           // 1-6
  element: Element,
  yinYang: YinYang,
  category: Category,
  cls: Class,             // 职业限制
  castModes: CastMode[],  // 构筑时锁定其中一种
  effects: Effect[] | { mage: Effect[], physical: Effect[] },  // 装备卡为双效果面
  raw: string,            // 原始效果文本（仅展示/校对）
  flavor: string          // 背景意象
}</pre>
<h2>3.2 Effect 效果指令（原子操作）</h2>
<pre>{
  op: EffectOp,                 // 操作码，见第五章
  target?: TargetType,          // 目标类型，默认依 op
  value?: number,               // 数值（伤害/护盾/回能等）
  pct?: number,                 // 百分比数值
  dur?: number,                 // 持续时间（秒）
  perSec?: number,              // 每秒数值（DOT/HOT/再生）
  count?: number,               // 数量（抽牌/召唤/弃牌等）
  stat?: Stat,                  // 属性（BUFF/DEBUFF）
  type?: ControlType,           // 控制类型
  trait?: string,               // 单位特性
  filter?: "ANY"|"SAME_ELEMENT",// 检索过滤
  note?: string                 // 未结构化的人类可读补充
}</pre>
<h2>3.3 BattleUnit 战斗单位（本体与召唤物统一抽象）</h2>
<pre>{
  uid: string,                  // 实例唯一 ID（运行时生成）
  owner: "P0"|"P1",             // 所属玩家
  kind: "HERO"|"SUMMON",        // 本体 / 召唤物 —— 差异化结算的判定依据
  cardId?: string,              // 召唤物来源卡
  element: Element,
  yinYang: YinYang,
  hp: number, maxHp: number,
  atk: number,
  shield: number,               // 护盾，超过本体 40% 上限的部分被裁剪
  stats: Record&lt;Stat, number&gt;,  // 当前属性修正集合（buff/debuff 汇总）
  statuses: StatusInstance[],   // 生效中的 DOT/HOT/控制
  traits: string[],             // 召唤物特性（嘲讽/阻挡弹道/反伤等）
  controlDiminish: number       // 本体控制递减计数：0→1→2→3(免疫)
}</pre>
<div class="callout">关键：<code>kind</code> 字段是「本体 vs 召唤物差异化结算」的唯一判定依据。所有目标系数、控制递减、增益折扣都以它为分支条件，不得另设标志位。</div>
<h2>3.4 PlayerState 玩家运行时状态</h2>
<pre>{
  id: "P0"|"P1",
  cls: Class,                   // 恒为 MAGE（本期）
  hp: number, maxHp: number,    // 4800（PVP 归一）
  hero: BattleUnit,             // 本体单位
  energy: number,               // 当前能量，每轮开始重置为 6
  energyMax: number,            // 10
  hand: CardInstance[],         // 手牌，上限 6
  deck: CardInstance[],         // 抽牌堆
  discard: CardInstance[],      // 弃牌堆
  field: BattleUnit[],          // 场上召唤物
  equipment: { weapon?: CardInstance, armor?: CardInstance },
  chain: { seq: Element[], progress: number },  // 五行出牌链
  pending: CardInstance[],      // 本轮已排定、待战斗阶段结算的牌
  ready: boolean,               // 本轮是否已就绪
  handLockUntil: number         // 锁手截止时间戳
}</pre>
<h2>3.5 DeckConfig 卡组配置（构筑产物）</h2>
<pre>{
  cards: { cardId: string, castMode: CastMode }[],  // 30 项，含锁定的出牌方式
  buildPattern: "BALANCE"|"GENERATE"|"COUNTER",    // 五行构筑模式
  heroClass: Class              // 恒为 MAGE
}</pre>
<h2>3.6 BattleState 战斗全局状态</h2>
<pre>{
  phase: "DECIDE"|"BATTLE",     // 出牌阶段 / 自动战斗阶段
  round: number,                // 当前轮次，从 1 起
  phaseEndMs: number,           // 本阶段结束时间戳
  clockMs: number,              // 战斗已进行毫秒
  tickRateHz: number,           // 逻辑帧率，建议 10~30
  players: [PlayerState, PlayerState],
  eventLog: BattleEvent[],      // 结算/录像用事件流
  seed: number                  // 随机种子（洗牌/随机效果，便于复盘）
}</pre>
</section>
""")

# ============ 第四章 JSON 实例 ============
A("""<section>
<h1 id="c4">第四章　卡牌配置格式与 JSON 实例</h1>
<p>配套的 <code>cards.json</code> 已由自然语言卡表完整转换为上述 CardDef 结构，共 150 张，类别分布：召唤 28 / 增益 25 / 减益 25 / 控制 22 / 检索 11 / 干扰 11 / 武器 14 / 防具 14。以下给出三类代表卡的完整实例，程序可据此推断其余卡的格式。</p>
<h2>4.1 召唤卡实例</h2>
<pre>{
  "id":"SUM01", "name":"青藤守卫", "quality":"WHITE", "cost":1,
  "element":"WOOD", "yinYang":"YANG", "category":"SUMMON",
  "cls":"ANY", "castModes":["INSTANT"],
  "effects":[
    {"op":"SUMMON","hp":300,"atk":40},
    {"op":"TRAIT","trait":"BLOCK_PROJECTILE"}
  ],
  "raw":"召 300/40，阻挡弹道", "flavor":"山野青藤缠绕成的人形守卫"
}</pre>
<h2>4.2 复合效果卡实例（红卡）</h2>
<pre>{
  "id":"DEB23", "name":"太极·金斩", "quality":"RED", "cost":6,
  "element":"METAL", "yinYang":"YANG", "category":"DEBUFF",
  "cls":"ANY", "castModes":["CHANT","SACRIFICE"],
  "effects":[
    {"op":"DAMAGE","value":480,"target":"ENEMY_HERO"},
    {"op":"DEBUFF","stat":"DEF","pct":35},
    {"op":"DEBUFF","stat":"HEAL_BAN","pct":100}
  ],
  "raw":"单体 480 + 破甲 35% + 禁疗", "flavor":"太极庚金，一斩断生"
}</pre>
<h2>4.3 装备卡实例（单效果面）</h2>
<pre>{
  "id":"WPN07", "name":"玄铁剑", "quality":"BLUE", "cost":3,
  "element":"METAL", "yinYang":"YANG", "category":"WEAPON",
  "cls":"ANY", "castModes":["INSTANT"], "slot":"WEAPON",
  "dualFace":false,
  "effects":[{"op":"BUFF","stat":"SPELL_DMG","pct":16}],
  "raw":"术法 +16%", "flavor":"玄铁重铸，厚重沉稳"
}</pre>
<div class="callout">单职业重构后，装备卡不再保留双修双效果面：<code>effects</code> 统一为数组，仅保留法修面（<code>dualFace:false</code>）。装备进入装备槽后持续生效，不参与抽牌循环；其五行/阴阳仍参与相生克与阴阳联动。</div>
</section>
""")

# ============ 第五章 效果DSL ============
A("""<section>
<h1 id="c5">第五章　效果 DSL：原子操作清单</h1>
<p>效果 DSL 是逻辑层的核心：每张卡的效果被拆成若干原子操作，引擎只需实现下表中每种 op 的执行函数，即可覆盖全部 150 张卡。这是「自然语言 → 可执行指令」的关键抽象。</p>
<h2>5.1 单位与伤害类</h2>
<table>
<thead><tr><th>op</th><th>参数</th><th>语义</th></tr></thead>
<tbody>
<tr><td><code>SUMMON</code></td><td>hp, atk, count?</td><td>在己方空位召唤单位，生成 BattleUnit(kind=SUMMON)，继承五行阴阳</td></tr>
<tr><td><code>SUMMON_MOD</code></td><td>stat, pct</td><td>修正本次召唤物的基础属性（肉盾血 +20%、输出攻 +20%）</td></tr>
<tr><td><code>TRAIT</code></td><td>trait, dur?</td><td>给目标单位挂载特性（TAUNT/BLOCK_PROJECTILE/SYNERGY/GUARD/DASH 等）</td></tr>
<tr><td><code>DAMAGE</code></td><td>value, target?</td><td>对目标造成基础伤害，进入第八章结算链</td></tr>
<tr><td><code>DOT</code></td><td>perSec, dur, target?, stack?</td><td>挂载持续伤害状态，可叠层，按 tick 结算</td></tr>
<tr><td><code>ON_DEATH_DAMAGE</code></td><td>value</td><td>挂载死亡触发的小范围伤害（火灵）</td></tr>
<tr><td><code>CONTACT_BURN</code></td><td>perSec</td><td>接触灼烧：近战攻击者受 DOT</td></tr>
<tr><td><code>EXECUTE</code></td><td>threshold</td><td>目标血量低于阈值（默认 15%）时触发即死，PVP 伤害封顶</td></tr>
</tbody></table>
<h2>5.2 增益 / 减益 / 护盾类</h2>
<table>
<thead><tr><th>op</th><th>参数</th><th>语义</th></tr></thead>
<tbody>
<tr><td><code>BUFF</code></td><td>stat, pct|value, dur?, target?</td><td>对己方挂载增益，同类加法叠加</td></tr>
<tr><td><code>DEBUFF</code></td><td>stat, pct|value, dur?, target?</td><td>对敌方挂载减益，同类加法叠加</td></tr>
<tr><td><code>SHIELD</code></td><td>value, target?</td><td>添加护盾，超过本体血量 40% 部分裁剪</td></tr>
<tr><td><code>HEAL</code></td><td>value|pct, target?</td><td>即时治疗（受禁疗状态影响）</td></tr>
<tr><td><code>HOT</code></td><td>perSec|pct, dur, target?</td><td>持续治疗</td></tr>
<tr><td><code>ENERGY</code></td><td>value</td><td>立即回复能量</td></tr>
<tr><td><code>REGEN</code></td><td>stat, perSec</td><td>持续再生（如回能 +1/秒）</td></tr>
<tr><td><code>AURA</code></td><td>aura, value</td><td>光环：对范围内友/敌持续施加效果</td></tr>
</tbody></table>
<h2>5.3 控制类</h2>
<table>
<thead><tr><th>op</th><th>参数</th><th>语义</th></tr></thead>
<tbody>
<tr><td><code>CONTROL</code></td><td>type, dur?, value?, target?</td><td>施加控制。本体走递减序列，召唤物 ×1.5 时长</td></tr>
<tr><td><code>INTERRUPT_ALL</code></td><td>—</td><td>移除敌方本轮 pending 中费用最高的一张（太极·雷缚；轮次制下替代原「打断读条」）</td></tr>
</tbody></table>
<h2>5.4 资源 / 牌库 / 干扰类</h2>
<table>
<thead><tr><th>op</th><th>参数</th><th>语义</th></tr></thead>
<tbody>
<tr><td><code>DRAW</code></td><td>count</td><td>抽牌，牌库空则重洗弃牌堆（首抽间隔缩至 1s）</td></tr>
<tr><td><code>SEARCH</code></td><td>count, filter</td><td>从牌库定向检索（ANY / SAME_ELEMENT）</td></tr>
<tr><td><code>REWIND</code></td><td>count?</td><td>弃牌堆回收洗回</td></tr>
<tr><td><code>DISCARD</code></td><td>count, target</td><td>令对手随机弃手牌</td></tr>
<tr><td><code>SEAL</code></td><td>count, dur</td><td>封印对手手牌，期间不可用</td></tr>
<tr><td><code>LOCK_HAND</code></td><td>dur</td><td>锁定对手全部手牌</td></tr>
<tr><td><code>DESTROY_DECK</code></td><td>count</td><td>销毁对手牌库顶 N 张</td></tr>
<tr><td><code>POISON_DECK</code></td><td>count</td><td>污染对手牌库 N 张（抽到时受伤）</td></tr>
<tr><td><code>CHAIN_PROGRESS</code></td><td>value</td><td>己方五行链进度 +N</td></tr>
<tr><td><code>CHAIN_RESET</code></td><td>target</td><td>清空对手五行链进度</td></tr>
<tr><td><code>COPY_LAST</code></td><td>—</td><td>复制对手上一张卡的效果</td></tr>
</tbody></table>
<div class="callout">扩展规则：新增卡牌时，若其效果无法用现有 op 表达，应先在本文档第五章登记新 op（含参数与语义），再更新 cards.json，禁止在配置里塞入引擎不认识的字符串。配套 cards.json 中标注为 <code>CUSTOM</code> / <code>note</code> 的少数项需在实现前逐条补登记。</div>
</section>
""")

# ============ 第六章 目标与触发器 ============
A("""<section>
<h1 id="c6">第六章　目标选择器与触发器</h1>
<h2>6.1 目标选择器（Target Resolver）</h2>
<p>每张效果在执行前，先由目标选择器把 TargetType 解析为具体的 BattleUnit 列表。解析规则固定如下：</p>
<table>
<thead><tr><th>TargetType</th><th>解析结果</th><th>默认作用域</th></tr></thead>
<tbody>
<tr><td><code>SELF_HERO</code></td><td>[施法者本体]</td><td>增益、治疗、护盾默认</td></tr>
<tr><td><code>ENEMY_HERO</code></td><td>[对手本体]</td><td>伤害、DOT、控制默认</td></tr>
<tr><td><code>SELF_SUMMON</code></td><td>施法者全部召唤物</td><td>召唤物增益</td></tr>
<tr><td><code>ENEMY_SUMMON</code></td><td>对手全部召唤物</td><td>清场类</td></tr>
<tr><td><code>SELF_ALL</code></td><td>[本体]+全部己方召唤物</td><td>全体增益</td></tr>
<tr><td><code>ENEMY_ALL</code></td><td>[本体]+全部敌方召唤物</td><td>全场伤害/控制</td></tr>
<tr><td><code>SELF_FIELD</code></td><td>己方最近空位坐标</td><td>召唤落点</td></tr>
<tr><td><code>ENEMY_FIELD</code></td><td>敌方区域坐标</td><td>区域性法术</td></tr>
</tbody></table>
<h2>6.2 触发器清单（Trigger）</h2>
<table>
<thead><tr><th>触发时机</th><th>触发码</th><th>典型用途</th></tr></thead>
<tbody>
<tr><td>出牌结算时</td><td><code>ON_RESOLVE</code></td><td>绝大多数效果的默认时机</td></tr>
<tr><td>命中时</td><td><code>ON_HIT</code></td><td>附魔、接触类效果</td></tr>
<tr><td>单位死亡时</td><td><code>ON_DEATH</code></td><td>火灵死亡小爆</td></tr>
<tr><td>每逻辑帧</td><td><code>ON_TICK</code></td><td>DOT/HOT/光环/再生</td></tr>
<tr><td>每回合/周期</td><td><code>ON_PERIOD</code></td><td>周期增益</td></tr>
</tbody></table>
<div class="callout">默认规则：Effect 未显式指定 trigger 时，引擎按 op 归类——伤害/治疗/召唤/抽牌走 <code>ON_RESOLVE</code>；DOT/HOT/REGEN/AURA 走 <code>ON_TICK</code>；ON_DEATH_DAMAGE 走 <code>ON_DEATH</code>。</div>
</section>
""")

# ============ 第七章 状态机 ============
A("""<section>
<h1 id="c7">第七章　战斗状态机与帧循环（轮次制）</h1>
<p>V2.0 起战斗由「实时操作」改为「轮次制」：出牌阶段限时决策，双方就绪后战斗阶段全自动结算。玩家在战斗阶段<strong>不做任何操作</strong>，从机制上消除实时操作压力。蓄力（体修专属）随体修移除而废弃；念咒/吟唱不再有读条，仅保留效果系数。</p>
<h2>7.1 战斗主状态机（按轮循环）</h2>
<pre>INIT → DRAW(开局抽 5) → [ 每轮循环:
         DECIDE(出牌限时) → BATTLE(自动结算) → CHECK → 未分胜负则下一轮
       ] → RESULT

INIT   : 载入配置、洗牌（seed）、双方 PlayerState 初始化（能量=6，血=4800）
DRAW   : 双方各抽 5 张
DECIDE : 出牌阶段。首轮 15 秒，后续每轮 30 秒；玩家把要出的牌排入 pending，
         双方就绪（或倒计时归零自动就绪）后进入 BATTLE。无能量自然回复、无自动抽牌。
BATTLE : 自动战斗。按费用从低到高结算双方 pending 的牌；召唤物每 1.2s 自动攻击；
         DOT/HOT 每 1s 结算；持续约 6 秒（可通过倍速缩短）。玩家不操作。
CHECK  : 一方本体血量 ≤ 0 则进 RESULT；否则 round++、补牌至 5、回 DECIDE。
RESULT : 记录事件流、上报服务端。</pre>
<h2>7.2 阶段与轮次参数</h2>
<table>
<thead><tr><th>参数</th><th>值</th><th>说明</th></tr></thead>
<tbody>
<tr><td>DECIDE_FIRST</td><td>15000 ms</td><td>首轮出牌时限</td></tr>
<tr><td>DECIDE_ROUND</td><td>30000 ms</td><td>第 2 轮起每轮出牌时限</td></tr>
<tr><td>BATTLE_MS</td><td>6000 ms</td><td>自动战斗演绎时长（×2/×4 倍速等比缩短）</td></tr>
<tr><td>每轮起始能量</td><td>6</td><td>每轮 DECIDE 开始重置为 6，不在战斗中自然回复</td></tr>
<tr><td>每轮补牌</td><td>至 5 张</td><td>BATTLE 结束后补至 5，手牌上限 6</td></tr>
</tbody></table>
<h2>7.3 出牌方式（仅效果系数，无读条）</h2>
<table>
<thead><tr><th>方式</th><th>职业</th><th>读条</th><th>效果系数</th><th>备注</th></tr></thead>
<tbody>
<tr><td>瞬发 INSTANT</td><td>通用</td><td>无</td><td>×1.0</td><td>—</td></tr>
<tr><td>念咒 INCANT</td><td>法修</td><td>无</td><td>×1.1</td><td>—</td></tr>
<tr><td>吟唱 CHANT</td><td>法修</td><td>无</td><td>×1.3</td><td>—</td></tr>
<tr><td>献祭 SACRIFICE</td><td>通用</td><td>无</td><td>×1.2</td><td>耗 8% 生命或 2 能量</td></tr>
</tbody></table>
<p>轮次制下所有出牌在 DECIDE 阶段排定、BATTLE 阶段统一结算，因此读条与打断机制被移除；原「蓄力 CHARGE」「打断读条」相关规则作废。控制类效果改为「使目标召唤物本轮无法攻击」，本体控制走递减序列。</p>
<h2>7.4 帧循环伪代码</h2>
<pre>onTick(dt):                       // dt = 1000/tickRateHz
  state.clockMs += dt
  if phase == DECIDE:
    updateCountdown()             // 倒计时归零 → 未就绪者自动就绪
    if allReady(): enterBattlePhase()
  else if phase == BATTLE:
    for p in players:
      updateStatuses(p, dt)       // DOT/HOT 每 1s；控制过期
      for u in p.field:            // 召唤物每 1.2s 自动攻击
        if !u.stunned && now-u.lastAtk >= 1200: attack(nearestTauntOrFirst)
      p.field = filterAlive(p.field)
    if now >= phaseEnd: endBattlePhase()  // 判胜负 / 下一轮</pre>
</section>
""")

# ============ 第八章 结算算法 ============
A("""<section>
<h1 id="c8">第八章　结算算法与伪代码</h1>
<h2>8.1 五步结算公式链</h2>
<p>任何一个数值效果（伤害/治疗/护盾）都必须走同一条结算链，禁止在效果函数里各自计算。顺序固定，不可交换。</p>
<pre>final = base
  × tagMod        // ①标签：阳伤+10% / 阴控续+10%；克制+30% / 被克−20% / 相生+20%
  × castMod       // ②释放：瞬发1.0 / 念咒1.1 / 吟唱1.3 / 献祭1.2（蓄力已移除）
  × targetMod     // ③目标：增益→召唤物×0.5~0.6；伤害→召唤物×1.3~1.4；控制→本体×0.5/召唤物×1.5
  × chainMod      // ④五行链：相生逐层+8%/+16%/+24%；归一+100%(独立例外)
  × (1 + clamp(bonus, 0, 0.8))   // ⑤加成上限：同类加法、跨类乘法，总增伤≤+80%
final = clamp(final, 0, target.maxHp)   // 血量不为负</pre>
<h2>8.2 加成叠加规则</h2>
<table>
<thead><tr><th>类别</th><th>叠加方式</th><th>上限</th></tr></thead>
<tbody>
<tr><td>同类增益（如多个攻击+）</td><td>加法</td><td>计入总 +80%</td></tr>
<tr><td>跨类增益（攻击×克制×相生）</td><td>乘法</td><td>结果计入总 +80%</td></tr>
<tr><td>五行归一 +100%</td><td>独立例外，不参与 +80% 裁剪</td><td>每场最多 2 次</td></tr>
<tr><td>减益（防御−、受伤+）</td><td>同类加法，独立裁剪</td><td>减防 ≤ 60%，受伤+ ≤ 80%</td></tr>
</tbody></table>
<h2>8.3 差异化结算：本体 vs 召唤物</h2>
<p>这是设计与实现中必须严格区分的一点。结算前先读 <code>target.kind</code>，不同分支使用不同系数：</p>
<table>
<thead><tr><th>效果类型</th><th>对本体 HERO</th><th>对召唤物 SUMMON</th><th>设计意图</th></tr></thead>
<tbody>
<tr><td>增益 BUFF</td><td>×1.0</td><td>×0.5~0.6</td><td>防止召唤物滚雪球</td></tr>
<tr><td>伤害 DAMAGE</td><td>×1.0</td><td>×1.3~1.4</td><td>鼓励清场</td></tr>
<tr><td>控制 CONTROL</td><td>×0.5 + 递减序列</td><td>×1.5</td><td>本体抗控、召唤物易控</td></tr>
<tr><td>治疗 HEAL</td><td>×1.0</td><td>不可对召唤物</td><td>治疗只作用本体</td></tr>
</tbody></table>
<h2>8.4 控制递减序列（仅本体）</h2>
<pre>HERO.controlDiminish: 0 → 1 → 2 → 3
第1次控制：时长×1.0
第2次控制：时长×0.6
第3次控制：时长×0.3
第4次起   ：免疫 1.5s，随后计数归零
SUMMON 不享受递减，直接按 ×1.5 结算</pre>
<h2>8.5 主结算函数伪代码</h2>
<pre>function resolveEffect(effect, source, targets, ctx):
  for t in targets:                          // targets 已由选择器解析
    let final = effect.value ?? effect.pct
    final *= tagMod(effect, source, t)       // ①标签 + 五行
    final *= CAST_COEF[ctx.castMode]         // ②释放
    final *= targetMod(effect.op, t.kind)    // ③目标类型
    if (effect.op === "CONTROL" && t.kind === "HERO"):
        final *= DIMINISH[t.controlDiminish] // 本体控制递减
        t.controlDiminish = min(t.controlDiminish+1, 3)
    final *= chainMod(ctx, source)           // ④五行链
    final = applyCap(final, ctx.bonus)        // ⑤+80% 上限（归一例外）
    dispatch(effect.op, t, final, ctx)       // 执行原子操作
    ctx.eventLog.push({effect, t, final})    // 事件流</pre>
</section>
""")

# ============ 第九章 工程架构 ============
A("""<section>
<h1 id="c9">第九章　工程架构与接口定义</h1>
<h2>9.1 模块划分</h2>
<table>
<thead><tr><th>模块</th><th>职责</th><th>依赖</th></tr></thead>
<tbody>
<tr><td>config/</td><td>加载 cards.json、枚举常量、五行关系表</td><td>无</td></tr>
<tr><td>deck/</td><td>卡组构筑校验（配额、五行约束、出牌方式）</td><td>config</td></tr>
<tr><td>engine/</td><td>战斗状态机、帧循环、目标选择、结算链</td><td>config, deck</td></tr>
<tr><td>effects/</td><td>各 EffectOp 的执行函数</td><td>engine</td></tr>
<tr><td>ai/</td><td>对手决策（出牌策略）</td><td>engine</td></tr>
<tr><td>net/</td><td>匹配、服务端校验、结果上报</td><td>engine</td></tr>
<tr><td>view/</td><td>渲染、输入、状态同步</td><td>engine（只读状态）</td></tr>
</tbody></table>
<h2>9.2 核心接口签名</h2>
<pre>// 引擎入口
class BattleEngine {
  constructor(configs: CardDef[], deckA: DeckConfig, deckB: DeckConfig, seed: number)
  start(): void
  playCard(playerId: PlayerId, cardUid: string, target?: TargetRef): Result
  tick(dtMs: number): void
  getState(): Readonly&lt;BattleState&gt;      // 视图只读
  onEvent(cb: (e: BattleEvent) =&gt; void): void
}

// 效果执行器注册表
type EffectHandler = (effect: Effect, source: BattleUnit, targets: BattleUnit[], ctx: ResolveCtx) =&gt; void
const EffectRegistry: Record&lt;EffectOp, EffectHandler&gt;

// 构筑校验
function validateDeck(deck: DeckConfig): { valid: boolean, errors: string[] }</pre>
<h2>9.3 事件总线与事件流</h2>
<p>所有状态变更通过事件流记录，用于：表现层订阅、战斗复盘、反作弊回放。事件结构固定：</p>
<pre>interface BattleEvent {
  t: number,                    // 时间戳（clockMs）
  type: "PLAY"|"RESOLVE"|"DAMAGE"|"HEAL"|"SUMMON"|"CONTROL"|"DRAW"|"END",
  actor: PlayerId,
  payload: object
}</pre>
<div class="callout">反作弊要求：PVP 对局强制记录完整事件流 + 随机种子 seed。服务端可用相同 seed 重放整局比对结果，识别异常伤害/胜率飙升/代打。这是成仙资格挂钩排行榜的必备保障。</div>
<h2>9.4 确定性与随机</h2>
<p>所有随机（洗牌、随机弃牌、随机目标）必须走 <code>seed</code> 驱动的伪随机数生成器（PRNG），禁止用 <code>Math.random</code>。同一 seed + 同一输入序列必须产生完全相同的事件流——这是复盘、校验与 AI 训练的前提。</p>
</section>
""")

# ============ 第十章 表现层 ============
A("""<section>
<h1 id="c10">第十章　表现层协议与输入映射</h1>
<h2>10.1 状态 → 画面同步</h2>
<p>视图层只通过 <code>getState()</code> 读取只读状态，并通过事件流触发动画，禁止直接修改引擎状态。每次 UI 刷新映射如下：</p>
<table>
<thead><tr><th>状态字段</th><th>画面元素</th><th>更新方式</th></tr></thead>
<tbody>
<tr><td>player.hp / shield</td><td>血条 / 护盾条</td><td>数值变更事件驱动补间动画</td></tr>
<tr><td>player.energy</td><td>能量球</td><td>按 energyRegen 节奏平滑增长</td></tr>
<tr><td>player.hand[]</td><td>手牌区</td><td>抽牌/打出事件驱动进出场动画</td></tr>
<tr><td>player.field[]</td><td>召唤物站位</td><td>SUMMON 事件驱动落点</td></tr>
<tr><td>phase + phaseEndMs</td><td>倒计时 / 阶段条</td><td>DECIDE 显示倒计时，BATTLE 显示结算中</td></tr>
<tr><td>player.pending[]</td><td>本轮已排定卡牌</td><td>出牌阶段排牌时即时显示</td></tr>
<tr><td>player.ready</td><td>就绪状态与按钮</td><td>双方就绪触发战斗阶段</td></tr>
<tr><td>chain.seq</td><td>五行链指示器</td><td>相生高亮、归一就绪提示</td></tr>
</tbody></table>
<h2>10.2 输入映射</h2>
<table>
<thead><tr><th>玩家操作</th><th>引擎调用</th><th>约束</th></tr></thead>
<tbody>
<tr><td>点击手牌</td><td>选中卡 → 排入 pending</td><td>仅 DECIDE 阶段、能量足够、未就绪</td></tr>
<tr><td>点击「就绪开战」</td><td><code>playerReady()</code></td><td>双方就绪后进入自动战斗</td></tr>
<tr><td>构筑阶段选方式</td><td>写入 DeckConfig.cards[].castMode</td><td>受 castModes 白名单限制</td></tr>
<tr><td>战斗阶段</td><td>无输入（全自动结算）</td><td>玩家不操作，仅观看</td></tr>
</tbody></table>
<h2>10.3 认知负荷控制（硬性需求）</h2>
<ul>
<li><strong>卡面信息分层</strong>：默认只显示品质色 / 五行 / 费用；长按或悬停展开完整效果与出牌方式。</li>
<li><strong>推荐出牌高亮</strong>：相生链下一属性卡高亮，归一就绪时强提示。</li>
<li><strong>限时决策提示</strong>：DECIDE 阶段显著显示倒计时（首轮 15 秒 / 后续 30 秒），归零自动就绪，避免拖延。</li>
<li><strong>排牌可预览</strong>：已排定的牌与剩余能量实时显示，就绪前可调整；就绪后不可更改。</li>
<li><strong>无实时操作压力</strong>：战斗阶段全自动，玩家从「每秒决策」降为「每轮一次限时决策」。</li>
</ul>
</section>
""")

# ============ 第十一章 构筑规则 ============
A("""<section>
<h1 id="c11">第十一章　卡组构筑规则（可执行）</h1>
<p>构筑规则必须是可编码的校验函数，而非设计描述。以下把三条约束（类型配额、品质配额、五行模式）转成校验逻辑。</p>
<h2>11.1 硬约束</h2>
<table>
<thead><tr><th>约束</th><th>规则</th></tr></thead>
<tbody>
<tr><td>卡组张数</td><td>恰好 30 张（无 20 张旧上限）</td></tr>
<tr><td>单卡重复</td><td>同名卡最多 2 张</td></tr>
<tr><td>类型配额</td><td>召唤≤6、增益≤6、减益≤6、控制≤4、武器≤2、防具≤2、检索≤2、干扰≤2（合计上限恰为 30，与卡组张数自洽）</td></tr>
<tr><td>品质配额</td><td>红≤1、金≤2、紫≤3、蓝≤4、绿≤6、白不限</td></tr>
<tr><td>出牌方式</td><td>每张卡在构筑时锁定 1 种 castMode，且须在其 castModes 白名单内</td></tr>
<tr><td>职业限制</td><td>本期仅法修：cls=MAGE 与 cls=ANY 的卡均可带（全部卡已去体修化）。蓄力方式已移除，castModes 仅含瞬发/念咒/吟唱/献祭。体修（PHYSICAL）二期开放。</td></tr>
</tbody></table>
<h2>11.2 五行携带模式（三选一）</h2>
<table>
<thead><tr><th>模式</th><th>规则</th></tr></thead>
<tbody>
<tr><td>BALANCE 均衡</td><td>五种五行每种携带 ≤6 张</td></tr>
<tr><td>GENERATE 相生专精</td><td>选一条相生链（如木火土），链上每属性 ≤10 张；链外不相克属性 ≤5 张；相克属性禁带</td></tr>
<tr><td>COUNTER 相克禁令</td><td>选 1-2 个相克属性为主，各 ≤13 张；被其相克的属性禁带</td></tr>
</tbody></table>
<div class="callout">相克禁令的实现：设主属性集合 S，若 <code>∃ s∈S, OVERCOMES[s]===candidate</code> 则 candidate 禁带（除非五形同时存在的 BALANCE 模式）。这条约束是「五行携带约束」的设计意图落点。</div>
<h2>11.3 校验函数伪代码</h2>
<pre>function validateDeck(deck):
  errors = []
  if deck.cards.length !== 30: errors.push("张数≠30")
  countBy = groupBy(deck.cards, c =&gt; c.category)
  for (cat, limit) of TYPE_LIMIT:
    if countBy[cat] &gt; limit: errors.push(`${cat} 超过 ${limit}`)
  for (q, limit) of QUALITY_LIMIT:
    if countQuality(q) &gt; limit: errors.push(`${q} 超过 ${limit}`)
  for card of deck.cards:
    def = CARDS[card.cardId]
    if !def.castModes.includes(card.castMode): errors.push(`${card.name} 出牌方式非法`)
    // 本期 heroClass 恒为 MAGE；ALL 卡（cls=ANY/MAGE）均可带，无体修冲突
  if !validateElementPattern(deck): errors.push("五行携带模式不满足")
  return { valid: errors.length===0, errors }</pre>
</section>
""")

# ============ 第十二章 存档与加载 ============
A("""<section>
<h1 id="c12">第十二章　存档结构与配置加载</h1>
<h2>12.1 配置加载</h2>
<p><code>cards.json</code> 为唯一卡牌数据源，客户端与服务端共同加载。加载时执行完整性校验：ID 唯一、字段齐全、op 已登记、数值在基准区间内。校验失败应阻断启动并报告具体卡 ID。</p>
<h2>12.2 存档结构</h2>
<pre>{
  playerId, level, exp,                  // 1-50 级
  talents: { hp, atk, energy },          // 天赋点分配，上限 24
  collection: cardId[],                  // 已拥有卡牌（图鉴按属性组合计）
  decks: DeckConfig[],                   // 保存的卡组
  pvp: { rank, points, season },         // 段位与积分
  immortal: { yuanScore, candidate },    // 仙缘积分与候选资格
  currency: { gold, tickets, shards }    // 经济资源
}</pre>
<p>PVP 血量统一归一为 4800（本期仅法修，原体修 6500 方案二期启用），等级只提供天赋点，天赋在 PVP 按 50% 生效——此规则须在服务端强制，防止满级号虐新手。</p>
<h2>12.3 版本兼容</h2>
<p>配置与存档均带 <code>version</code> 字段。卡牌数值调整升配置版本并保留旧版本只读，历史对局回放须用对局当时的配置版本重放，避免版本漂移导致校验失败。</p>
</section>
""")

# ============ 第十三章 实现清单 ============
A("""<section>
<h1 id="c13">第十三章　实现清单与验收标准</h1>
<h2>13.1 实现顺序（依赖优先）</h2>
<ol>
<li>config：枚举常量 + cards.json 加载与校验</li>
<li>effects：实现第五章全部 EffectOp 的执行函数（先覆盖 cards.json 中实际出现的 op）</li>
<li>engine：状态机 + 帧循环 + 目标选择 + 五步结算链 + 差异化系数</li>
<li>deck：构筑校验函数（含五行三模式）</li>
<li>ai：基础出牌策略 + 确定性随机</li>
<li>view：状态同步 + 输入映射 + 认知负荷控制项</li>
<li>net：事件流上报 + 服务端重放校验</li>
</ol>
<h2>13.2 验收标准</h2>
<table>
<thead><tr><th>项</th><th>验收条件</th></tr></thead>
<tbody>
<tr><td>配置完整</td><td>cards.json 150 张全部通过加载校验，op 全部已登记</td></tr>
<tr><td>结算正确</td><td>同 seed 同输入，事件流完全一致；差异化系数与控制递减经单测覆盖</td></tr>
<tr><td>构筑合规</td><td>非法卡组（张数/配额/五行/方式）全部被 validateDeck 拒绝</td></tr>
<tr><td>核心闭环</td><td>原型可完成一局：抽牌→出牌→相生克→召唤→结算→胜负</td></tr>
<tr><td>无死锁</td><td>空手保底、牌库重洗、能量加速回复均生效，不会出现空场等待</td></tr>
</tbody></table>
<h2>13.3 已知待办（实现前需补登记）</h2>
<p>cards.json 中标注为 <code>CUSTOM</code> / <code>note</code> 的少数卡（约 5 张，如「烛心灼」的失血加成、「封印符」的禁用技能、「掣肘」的出牌 CD 延迟）含尚未结构化的细节。实现前应按第五章扩展规则逐条登记为新 op 或参数，再进入 effects 实现。其余 145 张卡已完全结构化，可直接驱动。</p>
</section>
</body></html>""")

html = "".join(parts)
with io.open(OUT + "\\" + FN, "w", encoding="utf-8") as f:
    f.write(html)
print("WROTE", FN, "len=", len(html))
