# -*- coding: utf-8 -*-
"""
本技能 · 动漫动作迁移提示词生成器 v2（白玉 Z-Image + KREA2 适配版）
======================================================================
为什么有 v2：
  旧版 gen_anime_v1 输出的是「英文 booru 标签汤」（masterpiece, 1girl, ...），
  而实际工作流 ComfyUI/工作流/白玉+Krea2.json 用的两个模型是：
    · 白玉 = Z-Image-Base-8steps-White_Marble  （阿里 Z-Image，S3-DiT，吃自然语言）
    · KREA2 = krea2_turbo_fp8 + qwen3vl 文本编码器（FLUX.1 Krea 系，吃自然语言）
  两者都以「自然语言」为最佳输入，工作流自带参考词（节点20水手服/节点40人鱼公主）
  就是标准的「9段式」。标签汤格式与模型不匹配 → 出图崩坏。

  另外工作流 CFG=1.0 且负向走 ConditioningZeroOut（空负向），
  → 负面提示词在此流程完全无效，安全只能靠「正向约束」。

v2.4 语言决策（2026-07-09 第三轮实测定版）：
  经三轮中英对照——v2.0 软中文 4/5 覆盖、v2.1 英文(floor-reaching/long dress 触发词) 0/5 覆盖、
  v2.2 硬中文命令+英文tag 1/5、v2.3 软中文回退 0/3（但仍抽到 U形领 露肩词）。
  → 真正元凶不是「英文」本身，而是「触发词」：
      · 英文 floor-reaching/long flowing/long dress/covered legs + 中文「下摆及地/无开衩/无露肤」
        + 礼服感词(盛装/ceremonial) 都会把模型推向前短后长晚礼服；
      · 领口词 U形领/一字领/袒领(V领)/挂脖/露肩 直接暴露肩胸。
  → 定版策略「英文骨架 + 软覆盖约束 + 领口安全 + 中文专名/发色 + 背景绑定」(DEFAULT_LANG="en")：
    · 英文承载结构，但覆盖只用软词「elegant graceful long traditional garment, modest, dignified,
      tasteful full coverage」，**绝不写 floor-reaching/long flowing/no slit/no exposed thigh/
      (long dress)/(covered legs)/ceremonial**；
    · 领口风险词 U形领/一字领/袒领/坦领/V领/挂脖/露肩/抹胸 从汉服组合层(_clean_outfit)与词池(BLOCK)双清；
    · 服装形制/传统色/饰品/背景意象用中文（qwen3vl 对中文专名理解最准）；
    · 发型段用中文「漆黑长直发」（实测最稳）；
    · 背景按「服装形制」绑定主题（HANFU_BG_MAP），避免硬凑。

v2 三大改造（延续）：
  1) 格式：booru 标签汤 → 自然语言 9 段式（对齐工作流自带参考词）。
  2) 安全（纯正向）：
       · 跳过两个「幼态/低龄」家族：童话精灵、哥特洛丽塔（Lolita 幼态倾向）；
       · 对其余 8 家族做「词级过滤」，剔除 战裙/露脐/露肩/开衩/紧身/贴身/吊带/
         抹胸/热裤/性感/透明/裹胸/分体/泳装/短裤/大腿袜/绝对领域/LOLITA 等风险词；
       · 每条正向写死：成年（18岁）、衣饰长款端庄覆盖、全身垂直站立、鞋履完整。
  3) 画质不缩水：保留 (masterpiece:1.2)(best quality:1.2) ultra-detailed +
       赛璐璐平涂 cel shading + 每族专属光效 + detailed background（绝不一刀切降质）。

用法：
    python gen_anime_v2.py <输出目录> [数量N，默认100] [随机种子] [语言en|cn]
例：
    python gen_anime_v2.py "output/anime_100" 100
    python gen_anime_v2.py "输出目录" 100 20260709 cn   # 仍需纯中文版时
"""
import os
import sys
import random

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(os.path.dirname(HERE), "references")
sys.path.insert(0, REF)
from anime_big_lib import COLORS, FAMILIES, compose_hanfu, hanfu_theoretical, _HANFU_OK  # noqa

# ============ 固定人设（人物迁移必须同脸同发，不随机） ============
SEG_FACE = ("面容：瓜子脸、精致五官，大圆眼清澈明亮、眼神灵动，"
            "肌肤极白透粉、细腻无瑕，神情甜美清纯而端庄，")
SEG_HAIR = "发型：漆黑长直发垂落及腰，发丝柔顺、富有光泽，发梢自然，"

# ============ 质量头（画质绝不缩水） ============
SEG_HEAD = "(masterpiece:1.2), (best quality:1.2), high resolution, ultra-detailed,"

# ============ 姿态铁律（动作迁移：垂直站立 + 全身 + 鞋履完整） ============
SEG_POSE = ("姿态：全身垂直站立、正面朝向镜头(standing)，双脚并拢、重心居中，"
            "双手自然垂落身体两侧，四肢舒展无遮挡、全身完整入镜，")

# ============ 收尾 tag（模型可读的少量强调，画幅+构图） ============
# 注意：v2.0 实测用 (long legs:1.1) 即可，绝不加 (long dress)/(covered legs)——
# 后者在 KREA2 训练里与「前短后长晚礼服」强绑定，会反向诱发露腿。
SEG_TAIL = ("收尾tag：(full_body:1.2), (standing:1.2), (1girl:1.1), (solo:1.2), "
            "(small head:1.2), (long legs:1.1), (detailed background:1.1), (best quality:1.2)")
SEG_TAIL_EN = ("Closing tags: (full_body:1.2), (standing:1.2), (1girl:1.1), (solo:1.2), "
               "(small head:1.2), (long legs:1.1), (detailed background:1.1), (best quality:1.2)")

# ============ 每族专属光效（增艺术性，不降画质） ============
LIGHT = {
    "国风仙侠": "金色霞光晕染、丁达尔光束",
    "国漫漫剧风": "漫画感柔光、清新描线光",
    "东方龙女": "粼粼水光流转、珠光辉映",
    "敦煌飞天": "金碧重彩描金、宝光普照",
    "赛博朋克": "霓虹辉光、冷调体积光",
    "现代都市": "时尚硬光质感、高级布光",
    "九尾狐妖": "绯雾流光、狐影月华",
    "武侠剑修": "剑气清辉、松风微光",
    "朱雀神女": "赤金焰光、凤羽流辉",
    "暗黑魔女": "暗紫魔光、蚀月幽辉",
    "花仙精灵": "花瓣柔光、花朝清辉",
}

# ============ 英文骨架用：家族英文主题名 ============
FAM_EN = {
    "国风仙侠": "Chinese immortal fantasy (xianxia)",
    "国漫漫剧风": "Chinese donghua anime (guofeng manhua style)",
    "东方龙女": "Oriental dragon maiden",
    "敦煌飞天": "Dunhuang flying apsara",
    "赛博朋克": "Chinese guochao cyberpunk",
    "现代都市": "modern urban fashion",
    "九尾狐妖": "Chinese nine-tailed fox spirit (qingqiu)",
    "武侠剑修": "Chinese wuxia sword cultivator",
    "朱雀神女": "Vermilion bird phoenix goddess (zhuque)",
    "暗黑魔女": "Chinese dark witch / demonic maiden",
    "花仙精灵": "Chinese flower fairy / plant spirit",
}

# 国风仙侠里，部分形制只是上衣/罩衫，单独作为「整体服装概念」会让模型自由补短裙；
# 检测到这类形制时，自动补「长裙」使其成为完整穿搭。
_OUTER_TOPS = {
    "大袖衫", "褙子", "半臂", "比甲", "鹤氅", "氅衣", "披风", "斗篷", "大氅",
    "背心", "云肩", "裲裆", "褂", "衫子",
    "交领袄", "圆领袄", "方领袄", "立领袄", "竖领长袄", "琵琶袖袄", "夹袄", "大袄",
}


# ============ 国风仙侠：服装形制 → 背景主题绑定（避免硬凑） ============
# 根据 outfit 字符串里出现的形制关键词，挑选语义协调的背景池
HANFU_BG_MAP = [
    # 礼服 / 婚庆 / 宫阙
    ({"凤冠霞帔", "钿钗礼衣", "霞帔", "翟衣", "袆衣", "大衫", "鞠衣", "命妇大袖衫", "绛纱袍"},
     ["九重宫阙", "金殿烛光", "朱阁绮户", "琼楼玉宇", "故宫红墙", "天坛祈年", "颐和长廊",
      "琉璃宝塔", "宝相花穹顶", "流金穹顶", "锦绣山河", "月华楼阁", "瑶池玉阶"]),
    # 深衣 / 礼仪 / 古迹
    ({"曲裾深衣", "直裾深衣", "朱子深衣", "袿衣", "杂裾垂髾", "襜褕", "禅衣"},
     ["故宫红墙", "天坛祈年", "长城夕照", "兵马俑阵", "大足石刻", "永乐宫壁", "龙门石窟",
      "云冈石窟", "莫高窟藻井", "克孜尔石窟", "麦积山龛", "金殿烛光", "朱阁绮户"]),
    # 道袍 / 直裰 / 直身 / 江湖
    ({"道袍", "直裰", "直身", "短褐", "缺胯袍", "袴褶"},
     ["武当紫霄", "青城幽径", "峨眉金顶", "青城幽径", "仙山霞光", "烟岚叠嶂", "千里江山",
      "青绿山水", "金碧山水", "张家界峰林", "梵净山金顶", "稻城雪山", "蓬莱霞光"]),
    # 大袖衫 / 褙子 / 半臂 / 比甲 / 披风 / 斗篷 / 鹤氅 → 山水/雪景/江湖
    ({"大袖衫", "褙子", "半臂", "比甲", "披风", "斗篷", "大氅", "鹤氅", "氅衣", "背心", "云肩", "裲裆", "褂", "衫子"},
     ["仙山霞光", "蓬莱霞光", "烟岚叠嶂", "千里江山", "青绿山水", "金碧山水", "武当紫霄",
      "青城幽径", "峨眉金顶", "稻城雪山", "平湖秋月", "三潭印月", "断桥残雪", "苏堤春晓",
      "雷峰夕照", "宝石流霞", "南屏晚钟"]),
    # 袄裙 / 马面裙 / 百迭裙 / 旋裙 → 古镇/园林/宫廷
    ({"袄裙", "明制袄裙", "马面裙", "明制马面裙", "侧裥式马面裙", "阑干裙", "百褶裙",
      "鱼鳞裙", "凤尾裙", "月华裙", "襕裙", "清制马面裙", "两片式马面裙",
      "破裙", "间色裙", "条纹间裙", "留仙裙", "旋裙", "百迭裙", "三裥裙",
      "诃子裙", "同心裙", "合欢裙", "褶裙", "交窬裙"},
     ["故宫红墙", "天坛祈年", "颐和长廊", "拙政园廊", "留园冠云", "三潭印月", "平湖秋月",
      "苏堤春晓", "断桥残雪", "宝石流霞", "千里江山", "青绿山水", "金沙大漠", "星沙瀚海"]),
    # 襦裙类（上下分裁，偏日常/仙女） → 园林/仙境/花间
    ({"齐胸襦裙", "齐腰襦裙", "交领襦裙", "袒领襦裙", "对襟襦裙", "高腰襦裙",
      "半臂襦裙", "坦领襦裙", "宋制褙子襦裙", "唐制大袖襦裙"},
     ["仙山霞光", "琼花玉树", "玉树琼枝", "瑶池玉阶", "星河天阶", "平湖秋月", "三潭印月",
      "苏堤春晓", "断桥残雪", "青绿山水", "千里江山", "锦绣山河", "烟岚叠嶂"]),
    # 袍服 / 通裁 / 朝服
    ({"圆领袍", "圆领衫", "襕衫", "襕袍", "曳撒", "贴里"},
     ["故宫红墙", "天坛祈年", "长城夕照", "金殿烛光", "九重宫阙", "太和殿", "午门",
      "颐和园", "布达拉宫", "大昭寺金顶", "色达红墙"]),
]


def choose_hanfu_bg(outfit, bg_pool, rng):
    """根据 outfit 形制关键词，从 bg_pool 中挑选语义协调的子集。"""
    matched = []
    for keywords, candidates in HANFU_BG_MAP:
        if any(kw in outfit for kw in keywords):
            matched.extend([c for c in candidates if c in bg_pool])
    if matched:
        return rng.choice(list(dict.fromkeys(matched)))
    return rng.choice(bg_pool)


# ============ 英文骨架用：每族光效英文 ============
LIGHT_EN = {
    "国风仙侠": "golden sunset glow with Tyndall light beams",
    "国漫漫剧风": "clean manga-style soft light with crisp line glow",
    "东方龙女": "shimmering rippling water reflections and pearl luster",
    "敦煌飞天": "rich gold-and-mineral pigments with radiant holy light",
    "赛博朋克": "neon glow with cool volumetric light",
    "现代都市": "fashionable hard-light texture with high-end studio lighting",
    "九尾狐妖": "soft pink fox-fire glow with moonlit mist",
    "武侠剑修": "cool sword-aura glow with pine breeze light",
    "朱雀神女": "golden phoenix flame glow with radiant light",
    "暗黑魔女": "dark violet arcane glow with eerie moonlight",
    "花仙精灵": "soft petal glow with floral dawn light",
}

# ============ 英文骨架固定段（发色仍用中文，实测最稳） ============
# 注：发色句用中文（qwen3vl 对中文黑发理解最稳），不加任何括号元标注（否则被当提示词渲染）
SEG_HAIR_EN = "Hair: 漆黑长直发垂落及腰，发丝柔顺、富有光泽，发梢自然，"
SEG_FACE_EN = ("Face: oval face, delicate refined features, large round bright clear eyes "
               "with a lively gaze, extremely fair translucent pink flawless skin, "
               "a sweet, pure and dignified expression,")
# v2.4：姿态段对齐 v2.0（不提腿/覆盖，避免触发礼服感）；全身垂直站立+完整入镜
SEG_POSE_EN = ("Pose: standing upright, full body facing the camera frontally, feet together "
               "with centered weight, both arms hanging naturally at the sides, "
               "limbs relaxed and unobstructed, the entire body within the frame,")

# ============ 跳过的家族（幼态 / 低龄倾向，平台高风险） ============
SKIP_FAMILIES = {"童话精灵", "哥特洛丽塔", "时尚短裙"}

# ============ 词级安全过滤（纯正向流程，风险词直接从词池剔除） ============
BLOCK = [
    "战裙", "露脐", "露腿", "露肩", "露背", "开衩", "高开衩", "紧身", "贴身",
    "吊带", "抹胸", "热裤", "性感", "透明", "半透明", "透纱", "裹胸", "裹身",
    "分体", "泳装", "短裤", "连体", "瑜伽", "大腿袜", "吊带袜", "绝对领域",
    "短裙", "网球裙", "啦啦队", "体操服", "运动短", "LOLITA", "洛丽塔",
    "背心热裤", "小恶魔",
    # —— 长度冲突词：与"floor-reaching/覆盖到脚踝"矛盾，会诱发露腿/露膝，一并剔除
    "及膝", "齐膝", "过膝", "及大腿", "迷你", "超短",
]

# ============ 领口/袖型风险词（诱发露肩露胸；汉服组合层不经 BLOCK 池过滤，需单独清） ============
# U形领/一字领/袒领(坦领)/V领/挂脖 均为露肩露胸 neckline；露肩/抹胸虽已在 BLOCK，这里一并兜底
NECKLINE_RISK = ["U形领", "一字领", "袒领", "坦领", "V领", "挂脖", "露肩", "抹胸", "鸡心领"]


def _clean_outfit(o: str) -> str:
    """剔除汉服组合层 compose_hanfu 可能混入的领口/风险词（该函数不经 BLOCK 池过滤）。"""
    for n in NECKLINE_RISK:
        o = o.replace(n, "")
    for b in BLOCK:
        o = o.replace(b, "")
    return o.strip("、 ").strip()


def _safe(word: str) -> bool:
    # BLOCK 拦截通用风险词；NECKLINE_RISK 拦截领口露肩词（如坦领/袒领/U形领/鸡心领）。
    # 注意：国风仙侠的 style 池合并了 hanfu_master 的「领型」词，必须一并过滤，否则会漏网写进提示词。
    return not any(b in word for b in BLOCK) and not any(n in word for n in NECKLINE_RISK)


def _filter_pool(pool):
    out = [w for w in pool if _safe(w)]
    return out if out else pool  # 极端情况下不至于空池


def build_families(skip=True):
    """构建安全家族表。skip=True（默认）时跳过幼态/低龄风险家族(SKIP_FAMILIES)。"""
    safe = {}
    for fam, d in FAMILIES.items():
        if skip and fam in SKIP_FAMILIES:
            continue
        safe[fam] = {
            "bg":     list(d["bg"]),               # 背景已在词库层过滤移动物/动物，无需再滤
            "outfit": _filter_pool(d["outfit"]),
            "style":  _filter_pool(d["style"]),
            "acc":    _filter_pool(d["acc"]),
            "shoes":  _filter_pool(d["shoes"]),
        }
    return safe


# ============ 东方龙女 · 安全分支（用户 2026-07-09 定版） ============
# 用户确认东方龙女按「青玉龙女 / 玄冥龙女」两安全分支生成：
#   · 饰品必带龙角（强化龙女特征，避免随机抽到龙纹禁步而弱化）；
#   · 色系走青玉系（碧绿/天水碧/玉色/青碧）与玄冥系（玄色/紫酱/绀青/黛蓝/紫电）；
#   · 长裙已靠 BLOCK 层过滤（裹胸/短裙/露腿/贴身鱼鳞/战裙 均剔除），无需额外处理。
DRAGON_COLORS = {
    "碧绿", "天水碧", "青碧", "玉色", "苍翠", "铜青", "青葱", "水色", "翡翠", "艾绿",
    "石绿", "松花绿", "青翠", "青色", "碧色", "黛绿", "葱绿", "豆绿",
    "玄色", "玄青", "乌黑", "紫酱", "绀青", "青莲", "黛蓝", "黛紫", "紫电", "雪青", "螺青",
}

# ============ 家族配额（国风为平台安全区，权重最高；合计=100） ============
QUOTA = {
    "国风仙侠": 25,
    "国漫漫剧风": 20,
    "东方龙女": 12,
    "敦煌飞天": 12,
    "现代都市": 8,
    "赛博朋克": 4,
    "九尾狐妖": 6,
    "武侠剑修": 5,
    "朱雀神女": 4,
    "暗黑魔女": 2,
    "花仙精灵": 2,
}

# ============ 头部特征必带（强化家族辨识度，避免随机抽到弱化特征） ============
# 每个家族强制从饰品池抽含指定关键词的饰品（如龙角/狐耳/凤冠），确保出图特征稳定。
HEAD_FEATURE = {
    "九尾狐妖": ["狐耳"],
    "武侠剑修": ["斗笠", "长剑"],
    "朱雀神女": ["凤冠", "凰羽发簪"],
    "暗黑魔女": ["魔角", "暗月发冠"],
    "花仙精灵": ["花冠", "花神发簪"],
}


def build_prompt_cn(fam, bg, outfit, style, acc, shoes, color):
    """【v2.3 · 回退 v2.0 中文主体句 + 保留 v2.2 背景绑定】
    覆盖约束用 v2.0 的软中文（衣饰长款、覆盖得体、端庄大方），
    不加任何英文 (long dress)/(covered legs) tag——实测那些 tag 反而诱发露腿。
    背景由 gen_unique 里的 choose_hanfu_bg 按形制绑定，避免硬凑。"""
    outfit_phrase = f"{color}{outfit}".strip()
    lines = [
        SEG_HEAD,
        f"动漫全身完整立绘（竖版·full_body），{fam}主题、绚丽盛景，成年少女（18岁），",
        f"画风：赛璐璐平涂(anime coloring, cel shading)，{LIGHT.get(fam, '柔和体积光')}，"
        f"线条简洁干净、四肢轮廓清晰无遮挡，柔和阴影上色，",
        SEG_FACE,
        SEG_HAIR,
        f"饰品：{acc}，点缀精致，",
        f"服装整体概念：{outfit_phrase}，{style}，衣饰长款、覆盖得体、端庄大方，"
        f"是一件有设计感的传统{fam}服饰，",
        f"鞋履：{shoes}，鞋履完整、清晰展示在画面最底部，",
        SEG_POSE,
        f"背景场景：{bg}，色彩绚丽绽放、层次丰富，皆为静态景致、无移动物、无动物，"
        f"前景轻微虚化形成画框，",
        SEG_TAIL,
    ]
    return "\n".join(lines)


def build_prompt_en(fam, bg, outfit, style, acc, shoes, color):
    """【v2.4 · 软英文重做】英文骨架但去掉 v2.1 诱发露腿的触发词
    (floor-reaching / long flowing / no slit / no exposed thigh / ceremonial dress)。
    覆盖约束改为软英文，对齐 v2.0 软中文「衣饰长款、覆盖得体、端庄大方」。
    服装形制/传统色/饰品/背景意象保留中文专名；发色中文「漆黑长直发」。"""
    fam_en = FAM_EN.get(fam, fam)
    outfit_phrase = f"{color}{outfit}".strip()   # 中文专名（含传统色）
    lines = [
        SEG_HEAD,
        f"A complete anime full-body standing portrait (vertical, full_body), "
        f"{fam_en} theme, a splendid vibrant scene, an adult young woman (18 years old),",
        f"Art style: anime coloring with cel shading, {LIGHT_EN.get(fam, 'soft volumetric light')}, "
        f"clean simple outlines, clearly separated unobstructed limbs, gentle soft shading,",
        SEG_FACE_EN,
        SEG_HAIR_EN,
        f"Accessory: a delicately detailed traditional ornament — {acc},",
        f"Outfit: {outfit_phrase}, {style}, an elegant and graceful long traditional garment, "
        f"modest and dignified, with tasteful full coverage; a refined {fam_en} design,",
        f"Footwear: {shoes}, both shoes fully visible and clearly shown "
        f"at the very bottom of the frame,",
        SEG_POSE_EN,
        f"Background: {bg}, gorgeous richly layered colors, entirely static "
        f"scenery with no moving objects, no animals, slight foreground blur forming a frame,",
        SEG_TAIL_EN,
    ]
    return "\n".join(lines)


def build_prompt(fam, bg, outfit, style, acc, shoes, color, lang="en"):
    if lang == "cn":
        return build_prompt_cn(fam, bg, outfit, style, acc, shoes, color)
    return build_prompt_en(fam, bg, outfit, style, acc, shoes, color)


def gen_unique(n=100, seed=20260709, lang="en", one_per_family=False, include_skip=False):
    random.seed(seed)
    fams = build_families(skip=not include_skip)
    # 依配额分配；若某族配额多于其唯一组合上限，自动溢出到其它族
    quota = {f: q for f, q in QUOTA.items() if f in fams}
    seen = set()
    out = []

    def try_one(fam):
        d = fams[fam]
        style = random.choice(d["style"])
        acc = random.choice(d["acc"])
        shoes = random.choice(d["shoes"])
        if fam == "国风仙侠" and _HANFU_OK:
            # compose_hanfu 不经 BLOCK 池过滤，需单独清掉领口/风险词（尤其 U形领/袒领 等露肩词）
            for _ in range(40):
                outfit = _clean_outfit(compose_hanfu(random))
                if outfit:
                    break
            # 上衣/罩衫类形制单独出现会诱导模型补短裙，自动补「长裙」使其完整
            if any(kw in outfit for kw in _OUTER_TOPS):
                outfit += "长裙"
            color = ""
            bg = choose_hanfu_bg(outfit, d["bg"], random)
        else:
            outfit = random.choice(d["outfit"])
            color = random.choice(COLORS)
            bg = random.choice(d["bg"])
            if fam == "东方龙女":
                # 安全分支：饰品必带龙角（强化龙女特征）；色系偏青玉/玄冥两系
                dragon_acc = [a for a in d["acc"] if "龙角" in a]
                if dragon_acc:
                    acc = random.choice(dragon_acc)
                dc = [c for c in COLORS if c in DRAGON_COLORS]
                if dc:
                    color = random.choice(dc)
            elif fam in HEAD_FEATURE:
                # 头部特征必带：强化家族辨识度（狐耳/斗笠长剑/凤冠/魔角/花冠）
                hf = [a for a in d["acc"] if any(k in a for k in HEAD_FEATURE[fam])]
                if hf:
                    acc = random.choice(hf)
        key = (fam, bg, outfit, style, acc, shoes, color)
        if key in seen:
            return None
        seen.add(key)
        meta = {"背景": bg, "服装": f"{color}{outfit}".strip(),
                "款式": style, "饰品": acc, "鞋履": shoes}
        return (fam, build_prompt(fam, bg, outfit, style, acc, shoes, color, lang), meta)

    if one_per_family:
        # 跨家族测试模式：每个家族各取 1 条（可含风险家族）
        fam_order = list(quota.keys())
        if include_skip:
            fam_order += [f for f in SKIP_FAMILIES if f in FAMILIES]
        random.shuffle(fam_order)   # 打乱家族顺序，增加跨家族随机性
        for fam in fam_order:
            r = try_one(fam)
            if r:
                out.append(r)
        return out

    # 第一轮：按配额生成
    for fam, q in quota.items():
        got, attempts = 0, 0
        while got < q and attempts < q * 200 + 500:
            attempts += 1
            r = try_one(fam)
            if r:
                out.append(r); got += 1

    # 第二轮：补足总数（若第一轮有家族组合耗尽）
    all_f = list(quota.keys())
    attempts = 0
    while len(out) < n and attempts < n * 300:
        attempts += 1
        r = try_one(random.choice(all_f))
        if r:
            out.append(r)

    return out[:n]


def audit(results):
    """六维跨条查重 + 家族分布统计（用生成时记录的 meta，语言无关）。"""
    dims = {"背景": {}, "服装": {}, "款式": {}, "饰品": {}, "鞋履": {}}
    fam_count = {}
    full_keys = set()
    dup_full = 0
    for fam, txt, meta in results:
        fam_count[fam] = fam_count.get(fam, 0) + 1
        for k in dims:
            v = meta.get(k, "")
            dims[k][v] = dims[k].get(v, 0) + 1
        if txt in full_keys:
            dup_full += 1
        full_keys.add(txt)
    report = {
        "总条数": len(results),
        "整条重复数": dup_full,
        "家族分布": fam_count,
        "各维唯一值数": {k: len(v) for k, v in dims.items()},
        "各维最大重复次数": {k: (max(v.values()) if v else 0) for k, v in dims.items()},
    }
    return dup_full == 0, report


DEFAULT_LANG = "en"   # v2.4 定版：英文骨架（软英文覆盖约束 + 领口安全 + 中文专名/发色）


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "./generated_anime_v2"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 20260709
    lang = sys.argv[4].lower() if len(sys.argv) > 4 else DEFAULT_LANG
    mode = sys.argv[5].lower() if len(sys.argv) > 5 else ""   # 可选 "fam"=每家族各1条, "fam-all"=含风险家族
    if lang not in ("en", "cn"):
        lang = DEFAULT_LANG
    one_fam = mode.startswith("fam")
    inc_skip = (mode == "fam-all")
    os.makedirs(out_dir, exist_ok=True)
    if one_fam:
        n = len([f for f in QUOTA if f in build_families(skip=not inc_skip)])
    results = gen_unique(n, seed, lang, one_per_family=one_fam, include_skip=inc_skip)
    width = max(3, len(str(len(results))))
    for i, (fam, txt, meta) in enumerate(results, 1):
        fn = os.path.join(out_dir, f"{i:0{width}d}.txt")
        with open(fn, "w", encoding="utf-8") as f:
            f.write(txt + "\n")
    ok, report = audit(results)
    fmt = "英文骨架9段式(专名/发色中文)" if lang == "en" else "中文主体9段式(v2.0软约束+背景绑定)"
    tag = "【跨家族各1条】" if one_fam else ""
    print(f"已生成 {len(results)} 条 {tag}{fmt} 提示词 -> {out_dir}")
    print(f"整条唯一: {'是' if ok else '否'}（整条重复 {report['整条重复数']} 条）")
    print("家族分布:", report["家族分布"])
    print("各维唯一值数:", report["各维唯一值数"])
    print("各维最大重复次数:", report["各维最大重复次数"])
    if _HANFU_OK:
        print(f"汉服组合层已启用 · 国风仙侠组合数 ≈ {hanfu_theoretical():,}")


if __name__ == "__main__":
    main()
