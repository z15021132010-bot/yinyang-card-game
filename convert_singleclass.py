# -*- coding: utf-8 -*-
"""玩法重构：去除体修/蓄力，仅保留法修。
- 13 张 PHYSICAL 卡 -> MAGE，效果文案与 flavor 改写为法修版
- 全部 CHARGE（蓄力）出牌方式 -> INCANT（念咒）
- 保持 150 张规模，ID/品质/费用/五行阴阳/类别/数值不变
"""
import json

SRC = "cards.json"
cards = json.load(open(SRC, encoding="utf-8"))

# 体修卡 -> 法修版：改写 raw 文案、flavor、卡名（部分）
# 保持 effects 数值不变，只替换"肉身/附魔/近战"等体修话术为法修话术
REWRITE = {
    "SUM14": {"name": "藤甲灵",   "raw": "召唤藤甲灵：护盾 16%，8s", "flavor": "藤甲结成的护身法灵"},
    "SUM17": {"name": "焰环灵",   "raw": "召唤焰环灵：接触灼烧 80/秒", "flavor": "环身燃烧的火之法灵"},
    "SUM21": {"name": "剑影灵",   "raw": "召唤剑影灵：协同攻击 +190", "flavor": "法术化生的飞剑之灵"},
    "BUF11": {"name": "青木咒",   "raw": "术法伤害 +16%，法术吸血 10%", "flavor": "青木灵气灌注法术"},
    "BUF14": {"name": "金刚咒",   "raw": "法术暴击 +20%，法术穿透 20%", "flavor": "金刚法相加持术法"},
    "BUF18": {"name": "磐石身",   "raw": "法术护盾 1000 + 减伤 25%", "flavor": "磐石法相，坚固不摧"},
    "BUF20": {"name": "饮血咒",   "raw": "法术吸血 20%", "flavor": "以血养法的古老咒术"},
    "DEB10": {"name": "裂甲咒",   "raw": "法术破甲 16%", "flavor": "裂甲咒文，专破坚防"},
    "DEB16": {"name": "恐惧嚎",   "raw": "施加恐惧：目标命中下降 16%", "flavor": "直击心神的恐惧法音"},
    "DEB20": {"name": "断筋咒",   "raw": "目标移速 -20%（法术）", "flavor": "断其筋脉的法术"},
    "CTL11": {"name": "缠身锁",   "raw": "定身 2.25s", "flavor": "藤锁缠身，动弹不得"},
    "CTL12": {"name": "震地咒",   "raw": "群眩晕 2.5s", "flavor": "法力震地，群敌眩晕"},
    "CTL18": {"name": "擒龙手",   "raw": "单体禁锢 2.5s", "flavor": "擒拿法印，锁敌于空"},
}

# 修正上面故意写的键笔误
REWRITE["DEB20"]["raw"] = "目标移速 -20%（法术）"

converted = 0
charge_removed = 0
for c in cards:
    cid = c["id"]
    if c.get("cls") == "PHYSICAL":
        c["cls"] = "MAGE"
        if cid in REWRITE:
            c.update(REWRITE[cid])
        converted += 1
    # 全局：蓄力 -> 念咒（去重）
    modes = c.get("castModes", [])
    new_modes = []
    for m in modes:
        nm = "INCANT" if m == "CHARGE" else m
        if m == "CHARGE":
            charge_removed += 1
        if nm not in new_modes:
            new_modes.append(nm)
    c["castModes"] = new_modes
    # 装备卡：双效果面 -> 单一法修面（去掉体修面）
    if isinstance(c.get("effects"), dict) and "mage" in c["effects"]:
        c["effects"] = c["effects"]["mage"]
        c["dualFace"] = False
        # raw 只保留法修面描述（斜杠前段）
        if "/" in c.get("raw", ""):
            c["raw"] = c["raw"].split("/")[0].strip()

json.dump(cards, open(SRC, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
with open("cards.js", "w", encoding="utf-8") as f:
    f.write("window.CARDS = ")
    json.dump(cards, f, ensure_ascii=False, separators=(",", ":"))
    f.write(";")

from collections import Counter
print("体修卡转法修:", converted)
print("蓄力方式替换:", charge_removed)
print("总卡数:", len(cards))
print("职业分布:", dict(Counter(c.get("cls") for c in cards)))
modes = Counter()
for c in cards:
    for m in c.get("castModes", []):
        modes[m] += 1
print("出牌方式分布:", dict(modes))
assert all(c.get("cls") != "PHYSICAL" for c in cards)
assert all("CHARGE" not in c.get("castModes", []) for c in cards)
assert len(cards) == 150
print("校验通过")
