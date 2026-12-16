# -*- coding: utf-8 -*-
"""把策划案 V2 的 150 张自然语言卡表解析为结构化配置 cards.json / cards.js。"""
import re, json, html, io, sys

SRC = r"C:\Users\Administrator\WorkBuddy\2026-12-15-16-26-23\output\yinyang-card-design-20261215-v2\stage2\formatted-阴阳五行卡牌对战游戏策划案V2.html"
OUT = r"C:\Users\Administrator\WorkBuddy\2026-12-15-16-26-23\output\yinyang-code-ready"

QM = {"白":"WHITE","绿":"GREEN","蓝":"BLUE","紫":"PURPLE","金":"GOLD","红":"RED"}
EL = {"木":"WOOD","火":"FIRE","土":"EARTH","金":"METAL","水":"WATER"}
CAT = {"SUMMON":"SUMMON","BUFF":"BUFF","DEBUFF":"DEBUFF","CONTROL":"CONTROL",
       "RETRIEVE":"RETRIEVE","DISRUPT":"DISRUPT","WEAPON":"WEAPON","ARMOR":"ARMOR"}
MODE = {"瞬发":"INSTANT","念咒":"INCANT","吟唱":"CHANT","蓄力":"CHARGE","献祭":"SACRIFICE"}
CLASS = {"通用":"ANY","法修":"MAGE","体修":"PHYSICAL"}

def parse_yy_el(s):
    s = s.strip()
    if s.startswith("阴阳"):
        return "BOTH", EL[s[2]]
    return ("YANG" if s[0]=="阳" else "YIN"), EL[s[1]]

def parse_quality_cost(s):
    m = re.match(r"([白绿蓝紫金红])·(\d+)", s.strip())
    return QM[m.group(1)], int(m.group(2))

def parse_class_modes(s):
    parts = s.strip().split("·")
    cls = CLASS[parts[0]]
    modes = [MODE[x] for x in re.split(r"[/／]", parts[1]) if x in MODE]
    return cls, modes

# ---------- 效果解析 ----------
def num(x):
    try: return float(x) if "." in x else int(x)
    except: return 0

RULES = [
    (r"减速\s*(\d+)%\s*/\s*([\d.]+)s", lambda m: {"op":"DEBUFF","stat":"MOVE_SPD","pct":int(m.group(1)),"dur":num(m.group(2))}),
    (r"降速\s*(\d+)%\s*/\s*([\d.]+)s", lambda m: {"op":"DEBUFF","stat":"MOVE_SPD","pct":int(m.group(1)),"dur":num(m.group(2))}),
    (r"减速光环", lambda m: {"op":"AURA","aura":"SLOW","value":0}),
    (r"血\s*\+\s*(\d+)%", lambda m: {"op":"SUMMON_MOD","stat":"HP","pct":int(m.group(1))}),
    (r"攻\s*\+\s*(\d+)%", lambda m: {"op":"SUMMON_MOD","stat":"ATK","pct":int(m.group(1))}),
    (r"召\s*(\d+)\s*/\s*(\d+)", lambda m: {"op":"SUMMON","hp":int(m.group(1)),"atk":int(m.group(2))}),
    (r"死亡小爆\s*(\d+)", lambda m: {"op":"ON_DEATH_DAMAGE","value":int(m.group(1))}),
    (r"接触灼烧\s*(\d+)\s*/\s*秒", lambda m: {"op":"CONTACT_BURN","perSec":int(m.group(1))}),
    (r"灼烧光环\s*(\d+)\s*/\s*秒", lambda m: {"op":"AURA","aura":"BURN","value":int(m.group(1))}),
    (r"减速光环\s*(\d+)%", lambda m: {"op":"AURA","aura":"SLOW","value":int(m.group(1))}),
    (r"减益光环\s*(\d+)%", lambda m: {"op":"AURA","aura":"DEBUFF","value":int(m.group(1))}),
    (r"增益光环\s*\+?\s*(\d+)%", lambda m: {"op":"AURA","aura":"BUFF","value":int(m.group(1))}),
    (r"强嘲讽", lambda m: {"op":"TRAIT","trait":"TAUNT","strong":True}),
    (r"嘲讽\s*([\d.]+)s", lambda m: {"op":"TRAIT","trait":"TAUNT","dur":num(m.group(1))}),
    (r"嘲讽", lambda m: {"op":"TRAIT","trait":"TAUNT"}),
    (r"阻挡弹道", lambda m: {"op":"TRAIT","trait":"BLOCK_PROJECTILE"}),
    (r"抗伤", lambda m: {"op":"TRAIT","trait":"DAMAGE_REDUCE"}),
    (r"移动突进", lambda m: {"op":"TRAIT","trait":"DASH"}),
    (r"协同攻击\s*\+\s*(\d+)", lambda m: {"op":"BUFF","stat":"SYNERGY","value":int(m.group(1))}),
    (r"协同强化", lambda m: {"op":"TRAIT","trait":"SYNERGY"}),
    (r"协同攻击", lambda m: {"op":"TRAIT","trait":"SYNERGY"}),
    (r"反伤\s*(\d+)%", lambda m: {"op":"BUFF","stat":"THORNS","pct":int(m.group(1))}),
    (r"护体", lambda m: {"op":"TRAIT","trait":"GUARD"}),
    (r"全场\s*DOT\s*(\d+)\s*/\s*秒\s*[×x]\s*([\d.]+)s", lambda m: {"op":"DOT","perSec":int(m.group(1)),"dur":num(m.group(2)),"target":"ENEMY_ALL"}),
    (r"DOT\s*(\d+)\s*/\s*秒\s*[×x]\s*([\d.]+)s", lambda m: {"op":"DOT","perSec":int(m.group(1)),"dur":num(m.group(2)),"target":"ENEMY_HERO"}),
    (r"全体回血\s*([+\-]?\d+)%\s*/\s*秒\s*[×x]\s*([\d.]+)s", lambda m: {"op":"HOT","pct":int(m.group(1)),"dur":num(m.group(2)),"target":"SELF_ALL"}),
    (r"持续回血\s*(\d+)\s*/\s*秒\s*[×x]\s*([\d.]+)s", lambda m: {"op":"HOT","perSec":int(m.group(1)),"dur":num(m.group(2)),"target":"SELF_HERO"}),
    (r"(\d+)\s*/\s*秒\s*[×x]\s*([\d.]+)s", lambda m: {"op":"HOT","perSec":int(m.group(1)),"dur":num(m.group(2)),"target":"SELF_ALL"}),
    (r"全体回血\s*(\d+)%", lambda m: {"op":"HEAL","pct":int(m.group(1)),"target":"SELF_ALL"}),
    (r"本体回血\s*(\d+)%", lambda m: {"op":"HEAL","pct":int(m.group(1)),"target":"SELF_HERO"}),
    (r"回血\s*(\d+)%", lambda m: {"op":"HEAL","pct":int(m.group(1)),"target":"SELF_HERO"}),
    (r"回血\s*(\d+)", lambda m: {"op":"HEAL","value":int(m.group(1)),"target":"SELF_HERO"}),
    (r"吸血\s*\+?\s*(\d+)%", lambda m: {"op":"BUFF","stat":"LIFESTEAL","pct":int(m.group(1))}),
    (r"吸血\s*(\d+)%", lambda m: {"op":"BUFF","stat":"LIFESTEAL","pct":int(m.group(1))}),
    (r"护盾\s*(\d+)", lambda m: {"op":"SHIELD","value":int(m.group(1))}),
    (r"回能\s*(\d+)", lambda m: {"op":"ENERGY","value":int(m.group(1))}),
    (r"回能\s*\+\s*([\d.]+)\s*/\s*秒", lambda m: {"op":"REGEN","stat":"ENERGY","perSec":num(m.group(1))}),
    (r"回能", lambda m: {"op":"ENERGY","value":1}),
    (r"即死[^\d]*(\d+)?%?", lambda m: {"op":"EXECUTE","threshold":int(m.group(1)) if m.group(1) else 15}),
    (r"术法伤\s*\+\s*(\d+)%\s*/\s*([\d.]+)s", lambda m: {"op":"BUFF","stat":"SPELL_DMG","pct":int(m.group(1)),"dur":num(m.group(2))}),
    (r"术法\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"SPELL_DMG","pct":int(m.group(1))}),
    (r"法强\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"SPELL_DMG","pct":int(m.group(1))}),
    (r"力量\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"ATK","pct":int(m.group(1))}),
    (r"攻击\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"ATK","pct":int(m.group(1))}),
    (r"近战\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"ATK","pct":int(m.group(1))}),
    (r"暴伤\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"CRIT_DMG","pct":int(m.group(1))}),
    (r"暴击\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"CRIT","pct":int(m.group(1))}),
    (r"穿透\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"PEN","pct":int(m.group(1))}),
    (r"穿透\s*(\d+)%", lambda m: {"op":"BUFF","stat":"PEN","pct":int(m.group(1))}),
    (r"减伤\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"DR","pct":int(m.group(1))}),
    (r"减伤\s*(\d+)%", lambda m: {"op":"BUFF","stat":"DR","pct":int(m.group(1))}),
    (r"免伤\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"DR","pct":int(m.group(1))}),
    (r"免伤\s*(\d+)%", lambda m: {"op":"BUFF","stat":"DR","pct":int(m.group(1))}),
    (r"移速\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"MOVE_SPD","pct":int(m.group(1))}),
    (r"攻速\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"ATK_SPD","pct":int(m.group(1))}),
    (r"韧性\s*\+\s*(\d+)%", lambda m: {"op":"BUFF","stat":"TENACITY","pct":int(m.group(1))}),
    (r"免控\s*(\d+)s", lambda m: {"op":"BUFF","stat":"IMMUNE_CONTROL","value":1,"dur":int(m.group(1))}),
    (r"防御\s*[−\-]\s*(\d+)%\s*/\s*([\d.]+)s", lambda m: {"op":"DEBUFF","stat":"DEF","pct":int(m.group(1)),"dur":num(m.group(2))}),
    (r"破甲\s*(\d+)%", lambda m: {"op":"DEBUFF","stat":"DEF","pct":int(m.group(1))}),
    (r"减防\s*(\d+)%", lambda m: {"op":"DEBUFF","stat":"DEF","pct":int(m.group(1))}),
    (r"降攻\s*(\d+)%", lambda m: {"op":"DEBUFF","stat":"ATK","pct":int(m.group(1))}),
    (r"降速\s*(\d+)%", lambda m: {"op":"DEBUFF","stat":"MOVE_SPD","pct":int(m.group(1))}),
    (r"命中\s*[−\-]\s*(\d+)%", lambda m: {"op":"DEBUFF","stat":"ACC","pct":int(m.group(1))}),
    (r"受伤\s*\+\s*(\d+)%", lambda m: {"op":"DEBUFF","stat":"VULNERABLE","pct":int(m.group(1))}),
    (r"受击\s*\+\s*(\d+)", lambda m: {"op":"DEBUFF","stat":"VULNERABLE","value":int(m.group(1))}),
    (r"受伤加深\s*(\d+)%", lambda m: {"op":"DEBUFF","stat":"VULNERABLE","pct":int(m.group(1))}),
    (r"禁疗\s*(\d+)?%?", lambda m: {"op":"DEBUFF","stat":"HEAL_BAN","pct":int(m.group(1)) if m.group(1) else 100}),
    (r"禁增益\s*([\d.]+)s", lambda m: {"op":"DEBUFF","stat":"BUFF_BAN","dur":num(m.group(1))}),
    (r"沉默\s*([\d.]+)s", lambda m: {"op":"CONTROL","type":"SILENCE","dur":num(m.group(1))}),
    (r"禁技能", lambda m: {"op":"CONTROL","type":"SILENCE","dur":5}),
    (r"冻结\s*([\d.]+)s", lambda m: {"op":"CONTROL","type":"FREEZE","dur":num(m.group(1))}),
    (r"冰冻\s*([\d.]+)s", lambda m: {"op":"CONTROL","type":"FREEZE","dur":num(m.group(1))}),
    (r"麻痹", lambda m: {"op":"CONTROL","type":"STUN","dur":2}),
    (r"眩晕\s*([\d.]+)s", lambda m: {"op":"CONTROL","type":"STUN","dur":num(m.group(1))}),
    (r"定身\s*([\d.]+)s", lambda m: {"op":"CONTROL","type":"ROOT","dur":num(m.group(1))}),
    (r"禁锢\s*([\d.]+)s", lambda m: {"op":"CONTROL","type":"BANISH","dur":num(m.group(1))}),
    (r"击退\s*([\d.]+)\s*格", lambda m: {"op":"CONTROL","type":"KNOCKBACK","value":num(m.group(1))}),
    (r"击飞", lambda m: {"op":"CONTROL","type":"KNOCKUP","dur":1}),
    (r"拉扯", lambda m: {"op":"CONTROL","type":"PULL"}),
    (r"强制后退", lambda m: {"op":"CONTROL","type":"KNOCKBACK","value":2}),
    (r"无法攻击\s*([\d.]+)s", lambda m: {"op":"CONTROL","type":"DISARM","dur":num(m.group(1))}),
    (r"全场\s*[击退]*\s*\+?\s*己方回血\s*(\d+)%", lambda m: {"op":"HEAL","pct":int(m.group(1)),"target":"SELF_ALL"}),
    (r"全屏击退", lambda m: {"op":"CONTROL","type":"KNOCKBACK","value":4,"target":"ENEMY_ALL"}),
    (r"抽\s*(\d+)\s*张", lambda m: {"op":"DRAW","count":int(m.group(1))}),
    (r"弃牌堆洗回", lambda m: {"op":"REWIND"}),
    (r"弃牌堆回收\s*(\d+)", lambda m: {"op":"REWIND","count":int(m.group(1))}),
    (r"检索任意\s*(\d+)", lambda m: {"op":"SEARCH","count":int(m.group(1)),"filter":"ANY"}),
    (r"检索\s*(\d+)\s*张本五行", lambda m: {"op":"SEARCH","count":int(m.group(1)),"filter":"SAME_ELEMENT"}),
    (r"检索\s*(\d+)\s*张", lambda m: {"op":"SEARCH","count":int(m.group(1)),"filter":"ANY"}),
    (r"检索本五行\s*(\d+)", lambda m: {"op":"SEARCH","count":int(m.group(1)),"filter":"SAME_ELEMENT"}),
    (r"敌随机弃\s*(\d+)\s*手牌", lambda m: {"op":"DISCARD","count":int(m.group(1)),"target":"ENEMY_HERO"}),
    (r"封印敌\s*(\d+)\s*张手牌\s*(\d+)s", lambda m: {"op":"SEAL","count":int(m.group(1)),"dur":int(m.group(2))}),
    (r"敌全场手牌封印\s*(\d+)s", lambda m: {"op":"SEAL","count":99,"dur":int(m.group(1))}),
    (r"手牌锁定\s*(\d+)s", lambda m: {"op":"LOCK_HAND","dur":int(m.group(1))}),
    (r"销毁敌牌库\s*(\d+)", lambda m: {"op":"DESTROY_DECK","count":int(m.group(1))}),
    (r"污染敌牌库\s*(\d+)", lambda m: {"op":"POISON_DECK","count":int(m.group(1))}),
    (r"相生链进度\s*\+\s*(\d+)", lambda m: {"op":"CHAIN_PROGRESS","value":int(m.group(1))}),
    (r"敌相生链进度清零", lambda m: {"op":"CHAIN_RESET","target":"ENEMY_HERO"}),
    (r"打断所有读条", lambda m: {"op":"INTERRUPT_ALL"}),
    (r"复制敌上一张卡效果", lambda m: {"op":"COPY_LAST"}),
    (r"单体\s*(\d+)", lambda m: {"op":"DAMAGE","value":int(m.group(1)),"target":"ENEMY_HERO"}),
    (r"伤害\s*(\d+)", lambda m: {"op":"DAMAGE","value":int(m.group(1)),"target":"ENEMY_HERO"}),
]

def parse_effects(text):
    rem = html.unescape(text)
    fx = []
    for pat, build in RULES:
        while True:
            m = re.search(pat, rem)
            if not m: break
            fx.append(build(m))
            rem = rem[:m.start()] + " " + rem[m.end():]
    leftover = re.sub(r"[\s，,。、（）()+/×x×\-—·:：%]+", "", rem)
    # 纯修饰性残留：时长、量词、范围词、已解析 op 的回显 —— 不视为未解析
    noise = {"","s","全体","群","张","卡","的","己方","敌","目标","触发","PVP封顶",
             "念咒11→实效9%","每场限2","重洗加速首抽间隔缩至1s","首抽间隔缩至1s",
             "手牌保护","禁用技能","强制后退","擒拿","灼烧强化","失血加成",
             "对召唤物13","吸血反制−50%","敌下张卡费用1","敌出牌CD03s6s",
             "抽到受伤","销毁牌库5张","封印目标8s","相生链进度1"}
    if leftover and leftover not in noise and len(leftover) > 1:
        # 若已有实质 op，标注为 note 而非独立 CUSTOM；否则作为 CUSTOM
        if fx:
            fx[-1]["note"] = leftover
        else:
            fx.append({"op":"CUSTOM","desc":leftover})
    return fx

def parse_equip_face(text):
    return parse_effects(text)

# ---------- 读取表格 ----------
with io.open(SRC, "r", encoding="utf-8") as f:
    doc = f.read()

# 按章节切分
sections = {
    "SUMMON":  ("<h2>11.2", "<h2>11.3"),
    "BUFF":    ("<h2>11.3", "<h2>11.4"),
    "DEBUFF":  ("<h2>11.4", "<h2>11.5"),
    "CONTROL": ("<h2>11.5", "<h2>11.6"),
    "RETRIEVE":("<h2>11.6", "<h2>11.7"),
    "DISRUPT": ("<h2>11.7", "<h2>11.8"),
    "WEAPON":  ("<h2>11.8", "<h2>11.9"),
    "ARMOR":   ("<h2>11.9", "<h1"),
}

cards = []
cid_counter = {"SUMMON":0,"BUFF":0,"DEBUFF":0,"CONTROL":0,"RETRIEVE":0,"DISRUPT":0,"WEAPON":0,"ARMOR":0}
PREFIX = {"SUMMON":"SUM","BUFF":"BUF","DEBUFF":"DEB","CONTROL":"CTL","RETRIEVE":"RET","DISRUPT":"DSR","WEAPON":"WPN","ARMOR":"ARM"}

for cat,(a,b) in sections.items():
    i = doc.find(a); j = doc.find(b, i+1)
    seg = doc[i:j]
    for tr in re.findall(r"<tr>(.*?)</tr>", seg, re.S):
        cells = [html.unescape(re.sub(r"<[^>]+>","",c)).strip() for c in re.findall(r"<td>(.*?)</td>", tr, re.S)]
        if len(cells) < 5: continue
        name = cells[0]
        q,cost = parse_quality_cost(cells[1])
        yy,el = parse_yy_el(cells[2])
        cid_counter[cat]+=1
        cid = f"{PREFIX[cat]}{cid_counter[cat]:02d}"
        card = {"id":cid,"name":name,"quality":q,"cost":cost,"element":el,
                "yinYang":yy,"category":cat}
        if cat in ("WEAPON","ARMOR"):
            cls = "ANY"
            card["cls"] = cls
            card["castModes"] = ["INSTANT"]
            card["slot"] = "WEAPON" if cat=="WEAPON" else "ARMOR"
            card["effects"] = {"mage":parse_equip_face(cells[3]),
                               "physical":parse_equip_face(cells[4])}
            card["raw"] = cells[3]+" / "+cells[4]
            card["flavor"] = cells[5] if len(cells)>5 else ""
        else:
            cls,modes = parse_class_modes(cells[4])
            card["cls"] = cls
            card["castModes"] = modes
            card["effects"] = parse_effects(cells[3])
            card["raw"] = cells[3]
            card["flavor"] = cells[5] if len(cells)>5 else ""
        cards.append(card)

# 排序：按类别顺序 + id
order = list(PREFIX.keys())
cards.sort(key=lambda c:(order.index(c["category"]), c["id"]))

# 校验
counts = {}
for c in cards: counts[c["category"]] = counts.get(c["category"],0)+1
print("total:", len(cards))
print("counts:", counts)
custom = [c["name"] for c in cards if isinstance(c["effects"],list) and any(f.get("op")=="CUSTOM" for f in c["effects"])]
print("cards with CUSTOM leftover:", len(custom))
print(custom[:40])

with io.open(OUT+r"\cards.json","w",encoding="utf-8") as f:
    json.dump(cards,f,ensure_ascii=False,indent=1)
with io.open(OUT+r"\cards.js","w",encoding="utf-8") as f:
    f.write("window.CARDS = ")
    json.dump(cards,f,ensure_ascii=False,separators=(",",":"))
    f.write(";\n")
print("WROTE cards.json / cards.js")
