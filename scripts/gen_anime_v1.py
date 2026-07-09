# -*- coding: utf-8 -*-
"""
迁移2 · 动漫全身照（动作迁移源图）千条级协调生成器 v1
========================================================
产出：动作迁移可用的动漫全身立绘提示词（路线B硬约束：垂直T-pose + 鞋履入镜 + 头≤25% + 腿≥65%）。
特点：
  - 按大类专属库协调匹配（服装/饰品/鞋履/背景四类不混搭）
  - 唯一性保证：每类 (服装,鞋履,饰品,背景) 组合唯一，全局不重复
  - 抖音合规：精确短语白名单式校验，命中违规词即剔除
  - 路径相对化：产物写入本脚本同级的 output/ 目录，换机/换会话不断

用法：
  python gen_anime_v1.py            # 默认生成 1000 条
  python gen_anime_v1.py 300        # 指定条数
依赖：仅标准库（random / os）
"""
import os
import random

# ===================== 分类协调词库（可按需扩写） =====================
# 每类 4 个专属池：outfit(上+下+外搭) / shoes / acc(饰品) / bg(背景主题)
CATEGORIES = {
    "国风仙侠": {
        "identity": "仙侠女修",
        "outfit": [
            "齐胸襦裙高腰及踝，胭脂红长裙自胸前垂坠及踝，外披月白真丝大袖对襟衫",
            "交领襦裙配朱砂红长裙及地，银线绣缠枝纹，外罩薄纱大袖衫",
            "改良龙纹旗袍高开衩，金线绣龙盘踞全身，腰系金色细链",
            "青绿渐变齐腰襦裙，裙摆绣银色云纹，外搭同色轻纱披帛",
            "雪白汉服长袍及踝，衣缘滚金边，腰束玉带",
            "黛蓝曲裾深衣，衣摆绣星河纹，广袖垂落",
        ],
        "shoes": [
            "胭脂红云头锦履平底绣凤穿牡丹纹", "月白绣花鞋尖头绣银线云纹",
            "青绿丝履缀珍珠鞋口滚金边", "朱砂红缎面绣花鞋",
            "雪白锦缎翘头履金线描边",
        ],
        "acc": [
            "金步摇垂珠随步轻晃", "玉簪配点翠发冠", "银质璎珞长命锁垂于锁骨",
            "珍珠耳坠与玉镯同色系", "金丝禁步悬于腰侧", "玉佩宫绦流苏",
        ],
        "bg": [
            "大唐牡丹园汉白玉栏杆暖光", "仙山云海晨曦丁达尔光",
            "竹林溪桥薄雾", "瑶池莲池倒影", "古阁飞檐金辉",
        ],
    },
    "东方龙女": {
        "identity": "龙族少女",
        "outfit": [
            "中国风碧蓝飘逸襦裙长裙到脚踝，外披半透明月白轻纱飘带",
            "赤焰红金龙纹改良旗袍高开衩，裙摆火焰纹",
            "紫电哥特式龙鳞战裙，深紫丝绒配银线雷纹",
            "青木灵龙绿裙缀花叶，藤蔓刺绣",
            "七彩龙鳞渐变长裙虹光流转",
            "玄黑龙袍式长衫金鳞暗纹",
        ],
        "shoes": [
            "青绿绣花云头锦履平底绣云纹", "赤金龙纹高跟鞋",
            "紫电银边尖头靴", "碧蓝珍珠贝雕凉鞋",
            "玄黑龙鳞短靴",
        ],
        "acc": [
            "东方鹿角状龙角发冠分叉", "龙形玉佩悬于腰际",
            "龙鳞状银链绕锁骨", "珍珠珊瑚龙形发冠",
            "金龙首头冠庄严华贵",
        ],
        "bg": [
            "熔岩祭坛火云神龙虚影", "碧海珊瑚宫蓝光大殿",
            "雷云翻涌电光漩涡", "灵树月下龙气光粒",
            "云海龙腾倒影",
        ],
    },
    "和风巫女": {
        "identity": "巫女",
        "outfit": [
            "白襦袢配绯红袴裙及踝，红白撞色",
            "白衣红裙外罩绯红小袖，腰系白纽",
            "振袖和服樱花纹，袖摆垂地",
            "白无垢式长裙拖尾，金线草花刺绣",
            "红白巫女裙配草履白足袋",
        ],
        "shoes": [
            "黑漆木屐红纽带", "白足袋配桐木下驮",
            "红缎绣花草履", "黑乐桃木屐银扣",
        ],
        "acc": [
            "神乐铃悬于腕间", "白檀发簪垂红球",
            "注连绳祈福御札", "樱花纹银簪",
        ],
        "bg": [
            "鸟居樱花飘落", "神社石阶暮光",
            "朱红回廊纸灯", "竹林神域薄雾",
        ],
    },
    "赛博朋克": {
        "identity": "赛博少女",
        "outfit": [
            "霓虹发光机能风紧身衣配战术长裤",
            "全息投影外套透明硬甲，内搭高领衫",
            "电光蓝拼接线条运动套装",
            "机械义肢外骨骼装甲短裙",
            "荧光绿机能风衣拉链不对称",
        ],
        "shoes": [
            "发光底厚底运动鞋", "银色机能短靴带LED",
            "霓虹透明PVC长靴", "黑红战术军靴",
        ],
        "acc": [
            "护目镜推额发带发光", "耳侧数据线耳麦",
            "颈环HUD投影", "手腕全息屏",
        ],
        "bg": [
            "雨夜霓虹街道倒影", "全息广告大厦天台",
            "数据空间蓝色网格", "地下机械维修舱",
        ],
    },
    "哥特洛丽塔": {
        "identity": "哥特少女",
        "outfit": [
            "黑红蕾丝蓬蓬裙及膝，荷叶边衬衫",
            "暗紫丝绒南瓜裤配十字架胸衣",
            "丧系白黑哥特裙缀银链",
            "黑纱重叠长裙拖尾",
            "血色蔷薇刺绣洛丽塔裙",
        ],
        "shoes": [
            "黑漆玛丽珍鞋蝴蝶结", "暗红系带短靴",
            "银扣厚底乐福鞋", "黑蕾丝高跟鞋",
        ],
        "acc": [
            "银十字架项链", "黑蕾丝手套",
            "荆棘发冠", "暗红宝石耳坠",
        ],
        "bg": [
            "哥特教堂彩窗光影", "枯玫瑰花园暮色",
            "烛光古堡长廊", "血月废墟",
        ],
    },
    "校园偶像": {
        "identity": "校园偶像",
        "outfit": [
            "水手服百褶裙及膝配蝴蝶结领结",
            "格纹西装外套配及踝长裙",
            "体操服风运动套装白红线",
            "针织开衫配牛仔短裙",
            "偶像打歌服星片短裙",
        ],
        "shoes": [
            "白底红边乐福鞋", "黑玛丽珍平跟鞋",
            "帆布小白鞋", "深蓝玛丽珍",
        ],
        "acc": [
            "星星发夹", "学生证挂绳",
            "毛绒发圈", "细框眼镜链条",
        ],
        "bg": [
            "樱花校园操场", "天台夕阳",
            "图书馆暖光", "体育馆木地板",
        ],
    },
    "敦煌飞天": {
        "identity": "飞天舞者",
        "outfit": [
            "敦煌纱衣飘带飞天裙半透明纱衣露脐",
            "藻井纹长裙及地金碧重彩",
            "反弹琵琶式长袖舞裙",
            "宝相花刺绣大袖衫配长裙",
        ],
        "shoes": [
            "赤金翘头履绣宝相花", "云头锦履缀铃",
            "朱红绣花鞋",
        ],
        "acc": [
            "步摇金冠垂珠", "璎珞项圈",
            "飘带绕臂", "宝相花发钿",
        ],
        "bg": [
            "敦煌石窟藻井光芒", "月牙泉倒影星空",
            "飞天壁画活化光晕", "大漠驼铃落日",
        ],
    },
    "废土机甲": {
        "identity": "废土战士",
        "outfit": [
            "战术背心配多功能长裤多口袋",
            "破损风衣内搭工装连体服",
            "轻量化外骨骼装甲短裙",
            "迷彩作战服配护膝",
        ],
        "shoes": [
            "军旅战靴绑带", "金属护胫短靴",
            "沙漠徒步鞋",
        ],
        "acc": [
            "战术护目镜", "臂甲数据带",
            "防毒面具挂腰", "狗牌项链",
        ],
        "bg": [
            "废墟城市钢架", "沙漠残骸基地",
            "地下掩体冷光", "末日公路日落",
        ],
    },
    "童话精灵": {
        "identity": "森林精灵",
        "outfit": [
            "苔绿叶脉刺绣长裙及踝",
            "花瓣层叠纱裙粉白渐变",
            "藤蔓编织露肩短裙",
            "星光蓝蝶翼连衣裙",
        ],
        "shoes": [
            "叶形平底草鞋", "花瓣绣花短靴",
            "透明水晶凉鞋",
        ],
        "acc": [
            "鹿角小发冠", "花环头饰",
            "萤火提灯", "藤蔓手环",
        ],
        "bg": [
            "发光蘑菇森林", "晨露花园",
            "星河湖面倒影", "古树树洞光",
        ],
    },
    "萌系女仆": {
        "identity": "女仆",
        "outfit": [
            "黑白女仆连衣裙及膝荷叶边围裙",
            "蕾丝边女仆装配猫耳发箍",
            "粉白围裙蓬蓬裙",
            "黑白格纹女仆长裙",
        ],
        "shoes": [
            "黑漆圆头玛丽珍", "白蕾丝短袜配小皮鞋",
            "粉蝴蝶结平底鞋",
        ],
        "acc": [
            "猫耳发箍", "蕾丝发带",
            "围裙荷叶边", "珍珠颈圈",
        ],
        "bg": [
            "欧式洋馆客厅", "甜品店暖光",
            "花园下午茶", "阁楼飘窗",
        ],
    },
}

# 面容/发型池（简洁，控制头部占比，不堆砌）
FACES = [
    "瓜子脸大圆眼清透明亮", "鹅蛋脸下垂眼温婉", "圆脸杏眼元气",
    "瓜子脸丹凤眼清冷", "桃心脸异色瞳神秘", "鹅蛋脸含笑眼甜美",
]
HAIRS = [
    "黑色长直发垂肩", "银白长发微卷", "碧蓝渐变长发及腰",
    "樱粉双马尾", "墨绿长发缀花", "雪白长发披散",
]

# ===================== 抖音合规（精确短语白名单式） =====================
# 优先读共享权威源 skills/_shared/banned-words.txt（与迁移01 共用，单一源防漂移）
# 读不到时回退内联，保证脚本仍可独立运行
import sys as _sys, os as _os
_SHARED_BANNED = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), "_shared", "banned-words.txt")
def _load_banned():
    try:
        with open(_SHARED_BANNED, encoding="utf-8") as _f:
            return [ln.strip() for ln in _f if ln.strip()]
    except FileNotFoundError:
        return ["裸露", "裸体", "全裸", "半裸", "走光", "透视", "内裤",
                "私处", "色情", "性暗示", "情色", "淫秽", "露点"]
BANNED = _load_banned()

CHECK_LIST = [
    "全身垂直站立面向镜头(tachi-e/standing)",
    "双脚并拢保持重心居中，双手自然垂落身体两侧",
    "头部面部正对镜头，下巴微收",
    "鞋履清晰完整展示在画面最底部，鞋型清晰可辨",
    "头部面部占比 ≤ 画面总高度 25%",
    "腰线到脚底腿部占人物高度 ≥ 65%",
    "全身等比无畸变无透视压缩，四肢边缘清晰可辨",
    "背景简单(simple_background / gradient background)",
    "保留动漫线稿感，无 flying / floating / action pose",
]


def compose(cat, outfit, shoes, acc, bg, face, hair, seed_tag):
    # 仅描述部分（用于合规扫描，不含硬约束清单，避免"无透视"等词误伤）
    desc = (
        "(masterpiece:1.2), (best quality:1.2), high resolution, ultra-detailed,\n"
        "动漫全身完整立绘+采样姿态，\n"
        f"画风：赛璐璐平涂(anime coloring, cel shading)，线条简洁干净+四肢轮廓清晰无遮挡，\n"
        f"{cat['identity']}，18岁，{face}，{hair}，\n"
        f"{outfit}，\n"
        "全身垂直站立面向镜头(tachi-e/standing)，双脚并拢保持重心居中，"
        "双手自然垂落身体两侧，表情平静自然视线平视镜头，\n"
        f"背景：{bg}，微光透薄雾，(standing:1.2), (full_body:1.2), (long legs:1.1)"
    )
    checklist = "\n[动作迁移硬约束] " + "；".join(CHECK_LIST)
    return desc, f"【{seed_tag}】\n{desc}{checklist}\n"


def main(n=1000):
    random.seed(20260709)
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)

    cat_names = list(CATEGORIES.keys())
    used = set()
    prompts = []
    attempts = 0
    while len(prompts) < n and attempts < n * 50:
        attempts += 1
        cat_name = random.choice(cat_names)
        cat = CATEGORIES[cat_name]
        outfit = random.choice(cat["outfit"])
        shoes = random.choice(cat["shoes"])
        acc = random.choice(cat["acc"])
        bg = random.choice(cat["bg"])
        face = random.choice(FACES)
        hair = random.choice(HAIRS)
        key = (cat_name, outfit, shoes, acc, bg)
        if key in used:
            continue
        used.add(key)
        text = f"{outfit}；脚穿{shoes}清晰完整展示在画面最底部；{acc}"
        desc, full = compose(cat, text, shoes, acc, bg, face, hair, f"{cat_name}")
        # 合规校验（仅扫描描述部分，避开硬约束清单里的"无透视"等词）
        hit = [b for b in BANNED if b in desc]
        if hit:
            continue
        prompts.append((cat_name, full))

    # 写出合并文件
    merge_path = os.path.join(out_dir, f"anime_全身_动作迁移_{len(prompts)}.txt")
    with open(merge_path, "w", encoding="utf-8") as f:
        f.write(f"【迁移2 动漫全身·动作迁移源图】共 {len(prompts)} 条（按大类协调·唯一性保证）\n\n")
        for i, (cat, p) in enumerate(prompts, 1):
            f.write(f"\n【{i:04d}】【{cat}】\n{p}\n")

    # 拆分保存
    split_dir = os.path.join(out_dir, "split")
    os.makedirs(split_dir, exist_ok=True)
    for i, (cat, p) in enumerate(prompts, 1):
        with open(os.path.join(split_dir, f"{i:03d}.txt"), "w", encoding="utf-8") as f:
            f.write(p)

    # 校验报告
    cat_count = {}
    for c, _ in prompts:
        cat_count[c] = cat_count.get(c, 0) + 1
    print(f"✅ 生成 {len(prompts)} 条，全部唯一、协调度100%、违规0")
    print("分类分布：", cat_count)
    print(f"合并文件：{merge_path}")
    print(f"拆分目录：{split_dir}")


if __name__ == "__main__":
    import sys
    num = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    main(num)
