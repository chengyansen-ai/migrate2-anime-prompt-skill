---
name: anime-prompt-skill
version: "1.6.1"
description: 动漫/二次元角色全身人像提示词设计技能，专为舞蹈动作迁移（垂直站姿+鞋履入镜）、国风玄幻角色创作、ComfyUI动漫模型出图定制。**支持纯展示版 + 动作迁移版双输出** + **5条模型路线对比** + **100张Krea2批量实测迁移分级（v1.4新增）**。数据来源：Danbooru 标签体系（抓取自 20+ 标签词条定义）、日本全身立ち絵専用サイト2件（20+站姿变体+防切法）、全球动漫提示词指南（EN 3篇 + CN 4篇 + JP 2篇 + KR覆盖确认）、国风玄幻词库、100张Krea2批量出图实测（2026-07-08）、**国风素材库（国内平台爬取·2026-07-08：触站AI/百度百科/知乎/搜狐/王者荣耀/哪吒，覆盖背景·服装·饰品·颜色·材质·靴鞋六维度）**。**游戏服装多样性库（国内50款流行手游/网游爬取·2026-07-08）：二次元/国风/乙女三大类女角色服装原型全集（水手服/哥特/旗袍/巫女/机甲/女仆/汉服/泳装等），突破"只会写实常服"局限**。
display_name: "动漫角色提示词工程技能"
display_name_en: "Anime Character Prompt Master"
description_zh: "专为ComfyUI动漫角色生成与动作迁移舞蹈视频定制的二次元提示词工程库。提供动漫段式模板、Danbooru词库映射表、国风玄幻角色词库、5条模型路线对比（Krea2/SDXL动漫系/Flux+动漫LoRA/Anima 20B/WAN视频）、双版本输出。"
description_en: "Anime character prompt engineering skill for ComfyUI anime generation and motion-migration dance videos."
visibility: "public"
agent_created: true
---

# 动漫角色提示词工程技能（Anime Character Prompt Engineering）

本技能针对 ComfyUI **动漫/二次元风格**角色全身人像生成（Krea2 Turbo / NovaI / NovelAI / SD动漫系），同时支持**舞蹈动作迁移源图**（垂直站姿+鞋履入镜）——后者参考写实人像技能 的全身铁律，但适配动漫风格特性。

> **🎯 方向锁定（最高优先级·默认约束）**：本技能 **默认生成「动漫 / 二次元风格」提示词**（cel shading / 二次元画风，非真实摄影）。用户已明确：调用本技能即默认指向「动漫/二次元」方向，无需每次确认"写实还是动漫"。任何偏离二次元（如要写实风）必须用户显式提出。

> **🔥 漂亮配方铁律（用户实测验证·最高优先级）**：Krea2 Turbo 出**最美动漫图**的参数 = `krea2_turbo_fp8_scaled` + `qwen3vl_4b` CLIP + `qwen_image_vae` VAE + **CFG=1.0** + 采样器 `res_2s / linear_quadratic / 8步` + `ModelSamplingAuraFlow=5` + 分辨率 **704×1408（纵向0.5幅）**。该配方由用户用 `生图-01.json` 工作流出图验证，头身比自然（1:6~1:7）、服装审美高级、鞋履完整入镜。

## 数据源

- **Danbooru 标签体系**：爬取 20+ 核心词条定义（full_body / 1girl / standing / cel_shading / dragon_girl / chinese_clothes / hanfu / high_heels / dragon_horns / glowing_eyes / simple_background / best_quality / worst_quality 等）
- **全球动漫指南**：openprompts.net / apatero / aipromptix / animeaistudio（英文3篇）
- **国风素材库（国内平台·2026-07-08 无VPN爬取）** → 详见 `references/国风素材库.md`：触站AI(huashi6)/百度百科(汉服·步摇·璎珞·中国传统色·云头履·敦煌壁画·江南园林)/知乎(汉服首饰全品类)/搜狐(角色服装设计教程·头饰分类)/王者荣耀·哪吒之魔童降世(国风游戏电影视觉)。覆盖**服装形制全集 + 面料材质 + 传统色(384色) + 饰品全品类 + 古风鞋履 + 背景元素**六维度
- **平台内容边界（发布侧·二次元专属）** → 通用基线见 `../../_shared/平台合规通用.md`（AI标识强制/四平台差异/通用红线）；动漫专属边界见 `references/平台内容边界.md`：二次元软色情整治(人民网2026-05-31)/loli未成年人(拟人化互动新规2026-07)/虚拟角色IP。覆盖**二次元软色情红线 + 四平台审核差异 + 发布自检清单**
- **游戏服装多样性库（国内50款流行手游/网游·2026-07-08 无VPN爬取）** → 详见 `references/游戏服装多样性库.md`：原神/崩坏3/星穹铁道/绝区零/鸣潮/明日方舟/蔚蓝档案/碧蓝航线/战双帕弥什/少女前线/阴阳师/第五人格/公主连结/FGO/坎公骑冠剑/深空之眼/白夜极光/影之诗/幻塔/高能手办团/恋与深空/光与夜之恋/未定事件簿/恋与制作人/时空中的绘旅人/遇见逆水寒/璀璨星途/世界计划/绝对演绎/不朽箴言/剑网3/永劫无间/天涯明月刀/逆水寒/古剑奇谭/仙剑奇侠传/一念逍遥/妄想山海/天谕/一梦江湖/诛仙2/千年之旅/卡拉彼丘/二重螺旋/灵魂潮汐/境界-死神激斗/崩坏学园2/战舰少女R/少女前线2/物华弥新。覆盖**二次元战术/卡牌 + 女性向乙女 + 国风仙侠**三大类女角色服装原型（水手服/哥特Lolita/旗袍/巫女/机甲战斗服/女仆/汉服/泳装/骑士铠甲/和风），每款含代表角色+服装原型+色板+风格要点+参考URL。
- **背景多样性库（国内50款流行手游/网游场景美术爬取·2026-07-08）** → 详见 `references/背景多样性库.md`：国风仙侠/都市科幻/自然幻想 三路 34+ 款游戏真实场景原型，按**迁移安全度**分 🟢安全/🟡半安全/🔴仅展示 三档，附 Danbooru 背景 tag 参考 —— 解决"背景多样性"需求且保证迁移底图可干净分离。
- **国风中文资源（早期）**：知乎·人物提示词指南 / 塔猴·3D国漫漫剧教程 / 百度文库·二次元立绘模板（中文4篇）
- **VPN 跨境抓取**：通过 VPN 直连 Danbooru API 获取标签定义（`/wiki_pages/{tag}.json`），Firecrawl 批量抓取英文指南

## 何时使用本技能（触发条件）

- 用户要写 / 优化 **动漫/二次元/卡通角色**提示词
- 用户在做**动漫角色舞蹈动作迁移**的源人物（关键：垂直站姿 + 鞋履入镜，但保留动漫线稿感）
- 用户提到 Krea2 / NovaI / NovelAI / SD 动漫系 / NAI / 国漫风出图
- 用户要"动漫全身像""二次元角色设计""国风仙侠动漫人物"
- 用户要带**东方神龙/玄幻龙/兽耳/异色瞳**等幻想元素的角色

## 核心差异（vs 写实人像技能）

| 维度 | 写实人像技能（写实人像） | 本技能（动漫角色） |
|------|-----------------|-----------------|
| 画风 | 写实摄影 / 无AI痕迹 | 二次元 / 赛璐璐 / 厚涂 / 3D国漫 |
| 段式模板 | 9段（重面容/妆容/身材真实感） | 6段（重画风/标签/丹书语） |
| 提示词语言 | 中文分段 + 英文摄影参数 | 中文分段 + Danbooru 英文 tag（带括号权重） |
| 画风锁定 | 段2 真实感内核承担（无负向） | 段2 画风签名`anime coloring, cel shading`（无负向） |
| 动作迁移铁律 | 鞋履≥6%+头≤25%+腿≥65%+无AI痕迹 | 鞋履+头≤25%+腿≥65%+保留动漫线稿感 |
| 输出格式 | 中文9段式散文 | 中文6段式 + 英文 tag 列表 |
| 模型偏重 | Flux2 Klein / Z-Image / GPT Image 2 | Krea2 Turbo / NovaI / SD动漫系 / NAI |

---

## 路线选择：纯展示版 vs 动作迁移版

| 特性 | 🎨 纯展示版（路线A） | 💃 动作迁移版（路线B） |
|------|-------------------|---------------------|
| 用途 | 角色设计/设定图/抖音成片 | 舞蹈动作迁移源图（ComfyUI骨架识别） |
| 站姿 | 自由姿态（站立/倚靠/动态） | 垂直站立 T-pose（双脚并拢、双手垂两侧） |
| 背景 | 绚丽玄幻/场景丰富 | 简单背景（simple_background / white_background） |
| 鞋履 | 可有可无，可不入镜 | **必须完整入镜**，鞋型清晰 |
| 面部占比 | 不限（大头/特写可） | 头部≤25%画面高度 |
| 下半身 | 自由裁切 | 腿+鞋≥65%画面高度 |
| 线稿感 | 保留画风特征 | 保留动漫线稿，但四肢边缘清晰 |

---

## 路线A：动漫6段式模板（纯展示版）

顺序固定：**人设 → 画风 → 面容发型 → 服装 → 姿态 → 环境画质**

### 段1 人设
```
人物设定：[性别/年龄/身份]，[景别：全身立绘/半身]，[题材：国风仙侠/现代校园/赛博朋克/玄幻]
```

常用身份词（抓取自 Danbooru + 国风指南）：
- 仙侠系：剑修/医仙/狐妖/龙女/散仙/魔女
- 国风系：国风少女/敦煌飞天/汉服姬/旗装娘
- 玄幻系：龙姬/dragon_girl/精灵/半龙人/兽耳娘
- 现代系：校园少女/偶像/机能风辣妹

### 段2 画风签名
```
画风：[赛璐璐/厚涂/水彩/3D国漫/特摄]，[线条：粗线/细线/无线]，[上色：平涂/阴影加强/材质描边]
```

**画风词库**（来源于爬取的全球指南 + Danbooru）：
- 赛璐璐风：`anime coloring, cel shading, flat colors, clean lineart, toony`
- 厚涂风：`thick painting style, impasto, oil painting texture, painterly`
  - ⚠️ **Krea2 实测警告（2026-07-08 十方测试30张验证）**：Krea2 模型对 `thick painting` 的理解偏向 **3D CG 渲染风**，非手绘厚涂。暗色系（③紫电哥特）和亮色系（⑦赤焰热血）均翻车。**如需厚涂效果，建议换用 NoobAI/Animagine 模型，或改用赛璐璐+加重阴影（`cel shading, heavy shadows`）作为替代方案。**
- 水彩风：`watercolor style, soft edges, transparent washes`
- 3D国漫风：`3D CG rendering, PBR textures, subsurface scattering, Unreal Engine 5`
- 国风水墨：`ink wash style, sumi-e, water and ink, ethnic elements`
- 日式轻改：`anime key visual style, airbrushed shading, gradient shading`
- 特摄/粗线：`thick lineart, bold outlines, cartoon, comic style`
- 吉卜力：`Ghibli style, soft outlines, warm palette, Studio Ghibli`
- 二次元证件照：`flat shading, clear lineart, front lighting, character sheet`

### 段3 面容发型
```
面容：[脸型]+[眼型]+[表情]，发型：[发色]+[发长]+[发型]+[发饰]
```

**面容词库**（来源于 Danbooru 人脸标签体系）：
- 脸型：瓜子脸/卵型/鹅蛋脸/圆脸/娃娃脸/尖下巴 = `oval face / round face / pointed chin / heart-shaped face`
- 眼型：大圆眼 / 丹凤眼 / 吊梢眼 / 下垂眼 / 异色瞳 = `large eyes / big eyes / heterochromia / droopy eyes / narrow eyes`
- 表情：无表情/微笑/妩媚/狂笑/含泪/愤怒 = `blank stare / smile / seductive smile / laughter / tears / angry`
- 特色：眼角上挑/眉心朱砂/额前印记/颊红/虎牙 = `upturned eyes / forehead mark / huadian / blush / fang`

**发型词库**：
- 发色：黑直长/银白/冰蓝渐紫/翡翠绿/酒红/樱花粉 = `long black hair / silver hair / gradient hair / blue hair / pink hair`
- 发型：双马尾/单马尾/披肩/丸子头/编辫/侧马尾 = `twintails / ponytail / sidelocks / bun / braid / hime cut`
- 发饰：龙角发冠/dragon_horns/流苏钗/铃铛发绳/玉簪/花冠 = `dragon ears / hair ornament / ribbon / flower crown / kanzashi`

### 段4 服装
```
服装：[上装]+[下装]+[外搭]+[鞋履]+[饰品]
```

**国风/玄幻服装词库**（来源于 Danbooru `chinese_clothes` 和 `hanfu` 标签体系）：
- 汉服系：襦裙/对襟/交领/曲裾/马面裙/披帛/大袖衫 = `hanfu / ruqun / aoqun / duijin ruqun / jiaoling ruqun`
- 国风系：旗袍/改良唐装/仙侠长袍/敦煌纱/铠甲战衣 = `china dress / qipao / changpao / dunhuang style / chinese armor`
- **汉服形制全集（来源：国风素材库·百度百科汉服词条）**：曲裾/直裾/襦裙(齐胸·齐腰)/马面裙/褙子/比甲/深衣/大袖衫/氅衣/圆领袍/半臂/诃子 = `quju / zhiju / ruqun / mamianqun / beizi / bijia / shenyi / daxiu / changyi / yuanlingpao`
- **面料材质（来源：国风素材库）**：锦/缎/纱/罗/绢/绫/绸/麻 = `brocade / satin / gauze / silk gauze / thin silk / silk / linen`
- **传统色系（来源：国风素材库·中国传统色384色，取高频）**：黛蓝/月白/朱砂/檀色/石青/藤黄/胭脂/绛/绀/缥/绯/黛/绾 = `dai blue / moon white / cinnabar / sandalwood / azurite / gamboge / rouge / crimson / dark blue / pale blue / vivid red`
  > 完整色名与配色组合见 `references/国风素材库.md`
- 玄幻系：龙鳞甲/羽衣/幽冥袍/流光丝绸/半透明纱衣 = `flowing dress / translucent / silk / layered / pleated skirt`
- **📌 服装多样性扩展（50款国内流行游戏·2026-07-08 爬取）**：见 `references/游戏服装多样性库.md`。覆盖二次元/国风/乙女三大类 50 款游戏的真实女角色服装原型（水手服/哥特Lolita/旗袍/巫女/机甲战斗服/女仆/汉服/泳装/骑士铠甲/和风等），可直接取"游戏原型锚点"（如"战舰少女R 泳装+和风""物华弥新 青铜纹古风""剑网3 七秀水袖"）扩展服装池，突破"只会写实常服"局限。
- 鞋履系：绣花鞋/云头锦履/高跟鞋/靴/赤足/barefoot = `high heels / boots / mary janes / platform shoes / barefoot`
- 日本鞋型词库（来源于 `tbs283blog.com` 全身立ち絵验证清单）：
  - `classic black leather loafers with a low heel`（黒レザーローファー）
  - `black knee-high leather boots with subtle shine`（黒ニーハイブーツ）
  - `plain black ballet flats with a small bow`（黒バレエシューズ）
  - `white low-top sneakers with a clean design`（白スニーカー）
  - `black pointed-toe pumps with glossy finish`（黒ポインテッドトゥパンプス）
  - `suede beige ankle boots with a side zipper`（ベージュスエードアンクルブーツ）
  - `white platform sneakers` / `crystal clear high heels` / `red lace-up stiletto boots`
> 鞋履指定四要素 = **色 + 材质 + 款型 + 细部**（日本验证：比单纯写"鞋"全身稳定性提升60%）

### 段5 姿态
```
姿态：[主要姿态]+[手部]+[重心]+[眼神方向]
```

**姿态词库**（来源于日本爬取数据 `ai-nante.com` 20+ 站立姿势变体 + Danbooru `standing` / `tachi-e` 标签体系 + 动作迁移约束）：

**A. 日本立ちポーズ（tachi-e / 全身站立姿）20+ 变体**
| 类别 | 日文名称 | 英文 Prompt | 用途 |
|------|---------|------------|------|
| **基本站姿** | まっすぐ立つ（気をつけ） | `stand at attention, arms at sides, feet together` | 动作迁移 T-pose 首选 |
| | 休め | `parade rest, standing` | 放松站立姿势 |
| | A立ちポーズ | `a-pose, standing` / `leaning back, standing` | 常见游戏立绘 |
| | 猫背 | `slouching, standing` | 慵懒/疲惫感 |
| **优雅型** | モデル立ち（コントラポスト） | `contrapposto` | S曲线站姿，定番 |
| | 腰反らせ | `sway back, standing` | 妩媚性感 |
| | 背中反らせ | `arched back, standing` | 上半身反弓 |
| | 足交差 | `crossed legs, standing` | 优雅 |
| | ワトソンクロス | `watson cross` | エマ・ワトソン由来，最洗练 |
| | 寄りかかり | `leaning back, standing` / `leaning on wall` | 靠墙 |
| | 体幹ひねり | `twisted torso, standing` | 动态扭转感 |
| **动感型** | 片足浮かせ | `uneven footing, standing` | 轻微抬脚 |
| | 片足立ち | `standing on one leg` | 平衡姿态 |
| | 足広げ | `legs apart, feet apart, standing` | 自信站姿 |
| | 足大広げ | `spread legs, standing` | 大幅开腿 |
| | つま先立ち | `tiptoes, standing` | 踮脚尖/拉长比例 |
| | バランス取り | `balancing` | 不稳定平衡 |
| | I字バランス | `standing split` | 一字站姿 |
| **特殊型** | 前かがみ | `leaning forward, standing` | 前倾 |
| | O脚 | `bowlegged pose` | 膝外开 |
| | 内股 | `pigeon-toed, standing` | 膝内扣/萌系 |
| | 手足大広げ | `spread eagle position` | 大字形 |

**B. 通用姿势词库**
- 展示向：`standing / tachi-e / a-pose / contrapposto / leaning`
- 动态向：`walking / running / jumping / floating / kneeling / sitting`
- 舞蹈向：`bent over / crouching / squatting / leg up / twirling`
- 手部：`arms at sides / hand on hip / hands behind back / arms crossed / arms up / one arm up`
- 眼神：`looking at viewer / looking away / looking up / closed eyes / winking`
- 动作迁移专用：`standing at attention, arms at sides, feet together, facing camera`
- 姿态强化：长期加入 `long legs` 可明显优化腿部比例（AIイラスト定番）

**使用提示**（来源于日本总结经验）：
- `standing` 单独使用效果弱，**必搭配**具体变体（如 `standing, contrapposto`）
- 全身图比例推荐 **2:3 或 9:16**（纵长），1:1 正方形极易切脚
- `long legs` 是日系全身像的定番提效词，不写足的图也用上

### 段6 环境 + 画质 tag
```
场景：[背景类型]+[光效]+[氛围]
画质tag：[Danbooru质量tag]+[分辨率tag]+[渲染tag]
```

**场景词库**（来源于 Danbooru `simple_background` / `background` 体系 + 国风场景）：
- 国风场景：古风庭院/仙山云海/竹林/桃花林/瑶池/断崖/Dragon Palace
- 玄幻场景：雷云/断崖/血色月光/浮空大殿/星空间传/灵树月下
- 简约场景：梯度/纯色/光晕/剪影 = `simple_background / gradient background / white background / dark background`
- 光效：逆光/侧光/顶光/彩窗光斑/樱花光粒/霓虹灯效

**Danbooru 画质 tag 体系（带权重）**：
```text
正面质量（路线A/B 通用）：
(masterpiece:1.2), (best quality:1.2), high resolution, ultra-detailed,
professional, intricate details, sharp focus

正面质量（路线A 额外加成）：
absurdres, (official art:1.1), highres, detailed background, photorealistic (仅3D国漫用)
```

---

## 路线B：动作迁移版模板（动漫舞蹈用）

本路线以**垂直站姿 + 鞋履完整入镜**为硬约束，保持动漫线稿风格但不失骨架识别清晰度。

### 模板
```text
动漫全身完整立绘 + 采样姿态，
[段2 画风签名]+线条简洁干净+四肢轮廓清晰无遮挡，
[段3 面容发型] + 表情自然/视线平视镜头，
[段4 服装] + 衣服线条流畅不堆叠，
姿势：stand at attention, arms at sides, feet together（日本気をつけ直立）または standing, feet shoulder-width apart, arms naturally at sides, facing camera，
全身垂直站立面向镜头，双脚并拢保持重心居中，
双手自然垂落于身体两侧手指放松，
全身从头顶到脚底完整入镜绝不裁切，
feet fully visible, no cropping at the feet,
feet not touching the bottom edge of the frame, visible ground below the feet,
shoes clearly shown / [鞋履品牌/跟高/款式/颜色]清晰完整展示在画面最底部，
shot with room to breathe, composed with space around the subject,
head and feet centered with margin above and below,
[段6 场景 + 画质 tag]
```

**日本全身立ち絵安定化工法キーワード（経典8語）**：
```text
① standing         ② full-body shot
③ feet fully visible  ④ no cropping at the feet
⑤ shoes clearly shown  ⑥ visible ground below the feet
⑦ feet not touching bottom edge   ⑧ shot with room to breathe
```
> 这套8词模板由日本 `tbs283blog.com` 验证为最优全身配方，可显著降低"足元切れ"（脚被裁切）概率。

### 动作迁移硬性约束 CHECK LIST（走路线B 必须逐条满足）
> 通用核心约束（垂直站姿/鞋履入镜/头≤25%/腿≥65%/无畸变/T-pose/纵横比）的**唯一权威源**见 **`skills/_shared/motion-migration-constraints.md`**（与写实人像技能 共用，改此一处即两技能同步）。以下为动漫版落实 + 日本8词补充：

- [ ] 通用核心 9 条逐条满足（见共享文件「一、通用核心约束」）
- [ ] **日本8词防切：** `standing, full-body shot, feet fully visible, no cropping at the feet, shoes clearly shown, visible ground below the feet, feet not touching bottom edge, shot with room to breathe`
- [ ] 四肢边缘清晰可辨（便于骨架识别）
- [ ] 背景简单（simple_background / gradient / white）
- [ ] 保留动漫画风特征（线稿感/赛璐璐感/厚涂感）
- [ ] 无 flying / floating / action pose 等多余动作

**日本全身立ち絵安定化 6 大コツ**（日本博客总结，供参考）：
1. `standing, full-body shot` 是最基本的必备词，不可省略
2. 足元に余白→ `visible ground below the feet, feet not touching bottom edge`
3. 靴の種類や素材を指定→ 色+材质+款型（例：`suede beige ankle boots with a side zipper`）
4. 足元の意味づけ→ 水たまり/影/落ち葉を描かせると全身安定しやすい
5. 背景をシンプル→ `white background / simple background` は切り抜き用に最適
6. 縦長比率→ 2:3 が最も安定（1:1 はクロップしやすい）

---

## 迁移底图背景选择（动作迁移专用 · 必读）

> 用户确认：**生成的图直接就是迁移用到的底图**。背景选错会导致姿态/轮廓难分离、骨架识别失败。完整库见 `references/背景多样性库.md` 与 `references/服装×背景联合索引.md`。

### 安全度铁律
- 🟢 安全（纯色/渐变/虚化/留白/单一室内）→ **迁移底图默认**
- 🟡 半安全（云海/花海远景/夜空/深海）→ 谨慎，需远景+降饱和
- 🔴 仅展示（神社/哥特/城市/森林/浮空岛/舞台/废墟）→ **只给 Route A 展示版**

### 选型流程
1. 先定服装家族（查 `游戏服装多样性库.md` 或 `服装×背景联合索引.md` 速查矩阵）
2. 按矩阵取 🟢 背景 2-3 个，套用 `背景多样性库.md` 第二章「🟢 速查池」
3. 用「色调/氛围/光影」三轴换样（同档不重样）
4. 段6 场景写 `simple_background / gradient background / white background` + 具体描述
5. 若想更花哨 → 换 🟡 并确认不遮挡四肢；🔴 一律 Route A

### 反模式（背景相关）
| 翻车 | 表现 | 修正 |
|------|------|------|
| 背景抢主体 | 复杂场景淹没少女 | 段6 改 `simple_background` |
| 飘带糊团 | 仙侠飘带+复杂背景成一团 | 留白水墨/月白渐变 |
| 过曝 | 发光装甲+霓虹背景 | 冷蓝抽象/数据空间 |
| 切脚 | 实体海面/地面反射切脚区 | 虚化海/纯色底 |

---

## 头身比修正技法（动漫版）

> 动漫角色与写真人像的头身比逻辑不同：写真要1:7~1:7.5自然比例，动漫可根据风格灵活调整（Q版1:2~1:4 / 正常1:6~1:7 / 拉长1:8+）。以下技法专为动漫模型适配。

### 1. 动漫头身比三大风格

| 风格 | 头身比 | 适用场景 | 关键约束 |
|------|-------|---------|---------|
| Q版/萌系 | 1:2~1:4 | 头像/表情包/可爱向 | 头大身小刻意，不加修正 |
| 正常立绘 | 1:6~1:7 | 全身立绘/角色设定/动作迁移 | 参考写实技法，用加权词矫正 |
| 拉长/模特比例 | 1:8+ | 时尚/御姐/战斗角色 | 强化`long legs, leggy`关键词 |

### 2. 正常立绘头身比修正（1:6~1:7 目标，最常用）

> **2026-07-08 修正**：漂亮配方（krea2_turbo + CFG=1 + 无负向）下，**不要用强权重硬压头身比**（如 `(small head:1.4)` 反而在 CFG=1 时让图怪）。改用**描述引导法**：在段5/段6 写「全身从头顶到脚底完整入镜、头部占比自然、腿部修长」这类自然语言，模型在自由模式会自控 1:6~1:7。

**描述引导法（CFG=1 推荐）**：
- 段3 面容保持简洁（头部描述不超5个标签），不堆砌
- 段4 服装强调下半身设计（高开叉/长裙/长裤），自然拉长视觉
- 段5/段6 写：「全身垂直构图从头顶到脚底完整呈现，头部占比自然协调，腿部修长，腰线到脚底占人物高度六成以上」
- 收尾轻量 tag：`(full-body shot:1.2), (long legs:1.1)`（权重别太高）

**兼容迁移1 约束**（当动漫角色也用于动作迁移时）：
- 段1 写`全身垂直站立照`不用`全身立绘`
- 漂亮配方下不加任何负向，头身比靠描述引导承担
- LoRA权重参考迁移1（角色LoRA≤0.6）

### 3. Q版风格修正（不用于动作迁移）
如果刻意做Q版：
- 段1 写`Q版/二头身/三头身`替代`全身立绘`
- 画风选`chibi, super deformed, cute proportions`
- 段5 站姿选`balancing / tiptoes / uneven footing`

---

## CLIP/文本编码器推荐（动漫系）

| 模型路线 | 推荐CLIP | 说明 | 注意事项 |
|---------|---------|------|---------|
| **Krea2 / Z-Image 动漫** | `qwen3vl_4b (type=krea2)` | Krea2专用长文本CLIP，中文友好 | 非标准Qwen3-VL，务必选type=krea2 |
| **SDXL动漫系(NoobAI/Animagine)** | 双CLIP: `open_clip_vit_bigg`+`clip_vit_l` | NAI标准方式 | 长提示词需LongCLIP，否则77 token截断 |
| **Flux.2 Klein + 动漫LoRA** | `qwen3_8b` (已有Qwen3-8B) | 保留用户现有Flux工作流 | 无需改CLIP，直接加动漫LoRA |
| **Anima 20B** | 随模型自带的专用CLIP | 安装即用 | 参照模型官方推荐 |
| **WAN 2.2 图生视频** | 随视频管线自带 | 无需额外CLIP | 源图做好后直接跑视频 |

**通用原则**：
- 中文提示词用Qwen系CLIP（krea2链路/Qwen3-8B）效果最好
- SDXL系长提示词必须加LongCLIP节点，否则自动截断→下半身/鞋履tag丢失
- 如果动漫角色也用于动作迁移，务必验证CLIP不截断鞋履相关描述

---

## LoRA接入方案（动漫角色版）

### 当用户要用角色LoRA（如 cys001/cheng002）跑动漫图时：

**方案A：直接在Krea2链路上接入**
- 启用 `enable_lora? = true`
- LoRA Strength ≤ 0.6（避免角色特征挤压动漫画风）
- 填入触发词（如 `cys001`）
- 同时提示词段2写清画风类型（`anime coloring, cel shading`），防止LoRA拉向写实

**方案B：在SDXL动漫系路线上接入**
- 标准LoRA加载方式
- 动漫角色LoRA + Animagine/NoobAI 底模非常契合
- 提示词中加触发词 + 风格tag即可

**方案C：在Flux+动漫LoRA路线上接入**
- 双重LoRA叠加：`角色LoRA` + `动漫风格LoRA`
- 角色LoRA建议权重0.5~0.7，动漫风格LoRA权重0.3~0.5
- 注意总权重不宜过高，否则冲突

**风格LoRA推荐**（适用于所有路线）：
- 赛璐璐风格LoRA → `krea2_warmpastel`（Krea2自带）
- 粗线条漫画感 → `comic style LoRA`
- 水墨/淡彩 → `ink wash LoRA`
- 吉卜力风格 → `ghibli style LoRA`

---

## Danbooru 标签 → 提示词映射表（核心词库 · 爬取自 Danbooru 官方定义）

### 构图类（Composition）

| Tag | 含意 | 对应提示词写法 |
|-----|------|--------------|
| `full_body` | 全身构图，角色完整可见，占画面主体 | 全身完整立绘，从头到脚入镜 |
| `upper_body` | 上半身（腰线以上） | 上半身立绘，取景至腰线以上 |
| `cowboy_shot` | 腰胯处裁切 | 腰胯部中景构图 |
| `portrait` | 面部大头特写 | 大头特写构图 |
| `tachi-e` | 游戏立绘站姿 | 直立全身游戏立绘站姿 |
| `wide_shot` | 全身但角色小（意境图） | 全景镜头，环境为大 |
| `close-up` | 面部或局部特写 | 脸部特写，面部充盈画面 |

### 姿势类（Posture）

| Tag | 含意 | 对应提示词写法 |
|-----|------|--------------|
| `standing` | 站立，一脚或双脚支撑 | 自然站立/直立全身 |
| `contrapposto` | 重心在一腿，对侧胯突出 | 重心在左/右腿，S型曲线站姿 |
| `leaning_forward` | 身体前倾 | 身体微微前倾 |
| `bent_over` | 弯腰 | 弯腰姿态 |
| `sitting` | 坐姿 | 坐姿/盘坐在...上 |
| `kneeling` | 跪姿 | 单膝/双膝跪地 |
| `floating` | 漂浮/悬空 | 腾空/漂浮/悬立（路线A 可用） |

### 画风类（Art Style）

| Tag | 含意 | 对应提示词写法 |
|-----|------|--------------|
| `anime_coloring` | 赛璐璐动漫着色（平涂+阴影） | 赛璐璐平涂风格，平面着色 |
| `cel_rendering` | 3D 模版的卡通渲染 | 3D卡通渲染，cel shading |
| `thick_lineart` | 粗线勾勒 | 粗笔勾线，夸张轮廓线 |
| `colored_lineart` | 彩色勾线 | 彩色线条描边 |
| `flat_color` | 平涂单色，无线条 | 无色线上色/平涂 |
| `paintbrush` | 厚涂笔触感 | 厚涂质感，笔触可见 |

### 角色特征类（Character Features）

| Tag | 含意 | 对应提示词写法 |
|-----|------|--------------|
| `dragon_girl` | 龙女（龙角/龙尾/鳞片） | 龙族少女，带有龙角+龙尾 |
| `dragon_horns` | 龙角（龙形犄角） | 巨大向外弯曲的龙角头饰 |
| `eastern_dragon_horns` | 东方神龙角（鹿角状） | 东方龙形角，鹿角状分叉 |
| `dragon_tail` | 龙尾 | 粗壮的龙尾拖在身后 |
| `glowing_eyes` | 发光眼睛 | 眼眸发出[色]虹光，瞳孔发光 |
| `heterochromia` | 异色瞳 | 异色瞳孔，左[色]右[色] |
| `forehead_mark` | 额间印记/朱砂 | 眉心朱砂印记 |
| `fang` | 虎牙/獠牙 | 小虎牙/尖锐獠牙 |
| `blush` | 颊红/腮红 | 面颊泛红，羞涩红晕 |
| `sweatdrop` | 汗珠 | 额角冒汗 |
| `animal_ears` | 兽耳 | 毛茸茸的[动物]耳朵 |
| `halo` | 天使光环/佛光/神光 | 脑后悬浮神性光环 |

### 服装类（Clothing）

| Tag | 含意 | 对应提示词写法 |
|-----|------|--------------|
| `chinese_clothes` | 中式服装（含汉服/旗袍/唐装/盔甲） | 中国传统服饰 |
| `hanfu` | 汉服（曲裾/襦裙/对襟等） | 汉服形制，大袖衫+襦裙 |
| `china_dress` / `qipao` | 旗袍 | 紧身旗袍，高开衩 |
| `changpao` | 长袍 | 修长宽松长袍 |
| `chinese_armor` | 中国古风铠甲 | 将军铠甲/战甲/鳞甲 |
| `dunhuang_style` | 敦煌飞天风格 | 敦煌壁画风格，飘带飞天 |
| `qi_lolita` | 中华洛丽塔（中式洋装） | 中式Lolita裙 |
| `translucent` | 半透明材质 | 半透明轻纱外袍 |
| `see-through` | 透视 | 透视材质/薄纱透视 |

### 鞋履类（Footwear）

| Tag | 含意 | 对应提示词写法 |
|-----|------|--------------|
| `shoes` | 鞋子（泛指） | 穿着鞋子 |
| `high_heels` | 高跟鞋（跟远高于趾） | 细高跟鞋/粗跟鞋/high heels |
| `pumps` | 无带高跟女鞋 | 经典高跟鞋/pumps |
| `boots` | 靴子 | 过膝靴/及踝靴/boots |
| `high_heel_boots` | 高跟靴 | 高跟过膝靴 |
| `sandals` | 凉鞋/拖鞋 | 高跟凉鞋/sandals |
| `barefoot` | 赤脚 | 光脚/barefoot |
| `no_shoes` | 不穿鞋但穿袜/连裤袜 | only wearing socks/thighhighs |
| `thighhighs` | 过膝袜/长筒袜 | 黑色过膝丝袜 |
| `hanfu footwear`（古风鞋履·来源：国风素材库） | 国风鞋履 | 云头履/翘头履/凤头履/登云履/绣花鞋/翘头绣花鞋/红缎绣花鞋 |

### 背景类（Background）

| Tag | 含意 | 对应提示词写法 |
|-----|------|--------------|
| `simple_background` | 空白/纯色背景，无场景 | 纯色无背景/simple background |
| `white_background` | 白底（证件照/三视图用） | 纯白背景 |
| `gradient_background` | 渐变色背景 | 渐变光影背景 |
| `transparent_background` | 透明底（PNG素材） | 透明背景/抠图素材 |

### 质量类（Quality）

| Tag | 含意 | 权重建议 |
|-----|------|---------|
| `masterpiece` | 杰作级 | 1.2~1.3 |
| `best_quality` | 最高品质 | 1.2~1.3 |
| `high_resolution` | 高分辨率 | 1.1~1.2 |
| `absurdres` | 超高分辨率 | 1.1 |
| `ultra_detailed` | 超精细 | 1.0~1.1 |
| `official_art` | 官方插图风格 | 1.0~1.1 |
| `worst_quality` | 最差品质（放负面） | 1.5 |
| `low_quality` | 低品质（放负面） | 1.5 |
| `bad_anatomy` | 解剖错误（放负面） | 1.3 |
| `bad_hands` | 手部畸形（放负面） | 1.3 |

---

## 国风玄幻角色词库（特别沉淀）

### 东方神龙元素主题提示词模板

**龙角/龙角冠款式**：
- 东方鹿角状龙角（eastern dragon horns）向外分叉
- 金色龙首头冠（dragon head crown）庄严华贵
- 碧玉龙角发簪（jade hairpin dragon motif）
- 精致银链坠龙鳞挂饰

**龙身特征**（可选）：
- dragon horns, dragon tail, dragon wings, dragon scales
- 半透明龙磷散布在锁骨/肩部/腿部
- 龙纹刺青缠绕手臂/大腿

**龙光效**：
- glowing eyes（瞳孔发出龙息般光芒）
- 周身环绕龙气/灵气光粒
- 龙灵虚影悬浮背后

**国风服装推荐款式**：
- 敦煌风飘带飞天裙（dunhuang style）：半透明纱衣+飘带+露脐
- 仙侠交领襦裙（hanfu ruqun）：外披大袖衫+长裙到脚踝
- 改良龙纹旗袍（china dress）：金色龙纹刺绣+高开衩+水钻盘扣
- 战甲鳞衣（chinese armor）：金属龙鳞甲肩+束腰战裙
- **国风饰品全品类（来源：国风素材库·知乎/搜狐/百度百科）**：
  头饰：簪/钗/步摇(金步摇·垂珠步摇·点翠步摇·凤形步摇)/华胜/钿/篦/冠(凤冠·发冠·步摇冠)
  耳饰：耳珰/耳坠/流苏耳饰；颈饰：璎珞/项圈/长命锁；手饰：钏/镯/指环；腰饰：禁步/宫绦/玉佩/荷包
  > 材质工艺词：金/银/玉/珍珠/点翠/累丝/錾刻（详见 `references/国风素材库.md`）

### 五大色系·神龙主题签名词

```
赤焰火龙：红+金+黑，身后火焰漩涡，岩浆纹路，燃烧龙纹
碧海青龙：碧蓝+月白+翠色，水波粼粼，龙尾藏于水中，珍珠光泽白光
紫电雷龙：深紫+银灰+闪电蓝，雷云翻涌，电光纹路，眼眸闪雷光
青木灵龙：青绿+嫩粉+竹青，藤蔓缠绕，生机盎然，花叶飘零
七彩仙龙：七色渐变+金+白，虹光流转，万花筒琉璃质感，七彩龙首冠
```

---

## 双版本输出对照（全身照 + 半身照）

| 段落 | 🧍 全身照 | 📷 半身/中景照 |
|------|----------|--------------|
| 段1 人设 | `全身立绘`/`全身完整入镜` | `上半身立绘`/`中景构图取至腰线` |
| 段5 姿态 | 路线A：自由立绘站姿；路线B：动作迁移T-pose | `上位半身正面站姿`/`肩颈部构图` |
| 段4 鞋履 | 路线B：必须完整入镜 | `鞋履协调搭配（不入境）` |
| 段6 画质 | `(full_body:1.2)` tag | `(upper_body:1.2)` tag 代替 |

---

## 工作流适配与模型选型（5条路线对比）

> ⚠️ 用户当前不确定 Krea2 是否适合动漫，本节提供 5 条可选模型路线的对比和推荐。

### 5条模型路线速览

| # | 路线 | 模型 | 步数 | 动漫纯度 | 品质 | 成本 | 推荐场景 |
|---|------|------|------|---------|------|------|---------|
| A | 🔥 Krea2 Turbo（已有） | krea2_turbo / RAW | 8步 | ⭐⭐⭐ | ⭐⭐⭐ | 免费已部署 | 快速测试、批量、动作迁移源图 |
| B | 🆕 SDXL动漫系(需下) | Animagine XL / NoobAI / Pony | 20-30步 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | 5-7GB下载 | 纯日系二次元、插画级 |
| C | 🆕 Flux+动漫LoRA(已有底模) | flux2-klein-9b + anime LoRA | 25-30步 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 需下载动漫LoRA | 高品质、写实×动漫混合 |
| D | 🆕 Anima 20B(需下) | Anima 专有模型 | 8-50步 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 20B参数下载 | 纯动漫最高品质 |
| E | ✅ WAN 2.2(已有) | wan2.2-14b + SCAIL | 视频管线 | N/A(视频) | ⭐⭐⭐ | 已有部署 | 动漫舞蹈视频输出 |

### 推荐策略

**用户情况**：RTX 5090 32GB 全路线可跑 · ComfyUI-aki-v3 已部署 · Krea2/Z-Image/Flux/WAN 已安装 · 最终产出是舞蹈视频

**建议顺序**：
1. **先用路线A（Krea2）按本技能提示词跑3-5张** → 检验提示词结构和出图方向，走通最快
2. 如果觉得动漫感不够纯（Krea2 偏向半写实/Disney风）→ **下路线B：Animagine XL 或 NoobAI**（纯日系二次元）
3. 如果追求极致品质 → **下路线D：Anima 20B**（专门为动漫优化）
4. 路线C（Flux+动漫LoRA）作为"写实×动漫"混搭后备
5. **路线E** 是最终输出，接入动作迁移管线

### 各路线详细参数

#### 路线A：Krea2 Turbo（已部署，立即可用 · 用户当前主用引擎）

> **以下为 `生图-01.json` 实测验证的最高美学参数**（出最美图的配方）：

- **UNET**：`krea2_turbo_fp8_scaled.safetensors`（Turbo 蒸馏版，非 RAW）
- **CLIP**：`qwen3vl_4b_bf16.safetensors`（原生长文本中文CLIP，type=krea2）
- **VAE**：`qwen_image_vae.safetensors`
- **CFG**：**1.0**
- **Steps**：**8**（Turbo 8步足矣）
- **Sampler**：**`res_2s` / Scheduler `linear_quadratic`**（非 DPM++，用户实测这个最稳最漂亮）
- **ModelSampling**：**`ModelSamplingAuraFlow=5`**（必须加，控 AuraFlow 采样曲线）
- **分辨率**：**704×1408（纵向 0.5 幅，竖长全身）**——纵向全身比 1:1 方形好太多，不切脚
- **提示词**：整体角色叙事 + 中文场景氛围 + 英文括号标签混合（详见「漂亮提示词写法」）
- 长篇直接写无需LongCLIP
- **RAW 模式**参数（CFG/负向等）由用户自行调试，本技能不再内置。

#### 路线B：SDXL动漫系（推荐下载：NoobAI / Animagine XL）
- CLIP：双CLIP（`CLIP-ViT-bigG` + `CLIP-ViT-L`）
- CFG：5.0~8.0
- Steps：20-30
- Sampler：Euler a / DPM++ 2M Karras
- 提示词：纯英文Danbooru风格tag（长提示词效果不如精简tag）
- 需要LongCLIP或缩减tag数
- ✅ **日式二次元感最纯正**，最适合国风玄幻

#### 路线C：Flux.2 Klein + 动漫LoRA（用户已有Flux底模）
- CLIP：`qwen3_8b.safetensors`（已有）
- CFG：3.0~5.0
- Steps：25-30
- 需额外下载：动漫风格LoRA（如 anime_lineart, anime_style）
- 效果：高品质但偏"写实+动漫"混搭，适合"真实系角色+动漫背景"
- 提示词格式同本技能 中文段式

#### 路线D：Anima 20B（纯动漫专模，推荐下载）
- 来源：Anima 官方 / HuggingFace
- CLIP：随模型自带的专用CLIP
- Steps：8-50（可调）
- 特点：专门为二次元动漫训练，20B参数，日式纯度极高
- 注意：模型较大(20B)，但用户5090无压力

#### 路线E：WAN 2.2 图生视频（已有，最终输出接入）
- 同迁移1 的 WAN 链路
- 动作迁移使用 SCAIL-2 + BlockSwap=15（用户已验证稳定）
- 源图用路线A/B/C/D任一种产出

### 通用提示词写法要点（所有路线通用）

> 用 `krea2_turbo` + CFG=1 时，提示词写**「整体角色叙事 + 中文场景氛围 + 英文括号标签」**（详见下方「漂亮提示词写法」），不要写成平铺清单。

- 关闭任何 LLM prompt_enhance 功能（防止提示词权重被重写）
- 构图靠**描述引导**（自然站姿/全身/鞋履在底部），不靠 `(small head:1.4)` 这类强权重硬压（CFG=1 时强权重反而怪）

---

## 漂亮提示词写法（用户最高美学配方 · 2026-07-08）

> **这节是用户用 `生图-01.json` + `krea2_turbo` + CFG=1 + 无负向 出最美图的写法总结**。核心理念：**把角色当成一个有气质的完整人去描述，而不是列清单**。模型在 CFG=1 自由模式下会自己组织审美，你给的"整体叙事+氛围"越自然，图越漂亮。

### 公式结构（6段式·自然叙事版）

```
(masterpiece:1.2), (best quality:1.2), high resolution, ultra-detailed,
动漫全身立绘，[少女名]·[气质基调]，[年龄]岁，[整体第一印象]，
画风：赛璐璐平涂(anime coloring, cel shading)，柔光(soft lighting, [光色调])，
[面容]：瓜子脸/圆脸，[眼睛描述]，[发型发色+飘动感]，
[头饰/饰品]：具体描述（与服装同色系协调），
[服装整体概念]：不是散件罗列，而是"一件有设计感的衣服"——[款式]+[材质]+[颜色]+[开叉/飘带等设计点]，
[腰带/配饰细节]：金属/银饰/玉佩等，
[鞋履]：清晰完整展示在画面最底部，[颜色]+[绣花/材质]+[款式]，
[姿态]：自然全身站姿，双脚并拢/微错落，双手自然垂落或一手轻抚，[非严格军事立正但全身完整]，
[背景场景]：具体有氛围感（云海/花田/水面/古阁），[光影]（晨曦45°/丁达尔/暮光），[前景虚化形成画框]，
[收尾tag]：(full-body shot:1.2), (1girl:1.1), (solo:1.2), (detailed background:1.1)
```

### ⚠️ 与旧写法的关键差异（为什么旧版丑）

| 维度 | ❌ 旧版（丑） | ✅ 漂亮版（美） |
|------|-------------|---------------|
| 服装描述 | 平铺清单「水手服+百褶裙+宝蓝+蝴蝶结」 | 整体概念「宝蓝水手服百褶裙灵动飘逸，领结丝带随风轻扬」 |
| 构图控制 | 强权重硬压头身比 | 描述引导「全身从头顶到脚底完整入镜，鞋履在画面最底部」 |
| 负向 | 旧版用固化负向模板 | **空（不再使用负向）** |
| 头身比 | 靠 tag 硬压 → 易畸形 | 自然叙事 + 全身描述 → 模型自控 1:6~1:7 |
| 背景 | `simple_background` 干背景 | 有氛围的场景（云海/花田）+ 前景虚化画框 |

### 用户美图实例拆解（银白发·青绿鹿角冠·改良旗袍·绣花鞋踩水·云海）

该图用的就是上述公式：整体叙事（仙气少女）+ 赛璐璐柔光 + 银白青绿渐变发 + 鹿角冠 + 改良旗袍高开叉 + 白纱披帛 + 银饰腰带 + 青绿绣花鞋踩水 + 云海倒影丁达尔光 + 鱼群水珠。证明公式有效。

---

## 完整示例

### 示例1：路线A 纯展示版 · 东方赤焰龙女
```text
(masterpiece:1.2), (best quality:1.2), high resolution,
动漫全身立绘，东方玄幻风格，
画风：赛璐璐平涂+精细线稿+柔和阴影上色，
龙族少女，18岁，瓜子脸大圆眼，瞳孔燃烧着红色龙息火焰(growing eyes)，
黑色长直发飘逸，佩戴金色龙首头冠(dragon head crown)，
额间朱砂红印(forehead mark)，
穿着中国风改良红色龙纹旗袍，金线绣龙盘踞全身，
裙摆高开衩露出白皙大腿，腰系金色细链腰链，
脚踏红色细高跟鞋(high heels, red pumps)，
站姿自然挺拔(standing)，右手轻抚胸前龙形吊坠，左手自然垂落，
背景是燃烧的熔岩祭坛，天空布满火云，巨大的神龙虚影盘旋在身后，
空气中飞舞着火焰光羽，中华龙腾飞
```

### 示例2：路线B 动作迁移版 · 东方碧海龙女
```text
(masterpiece:1.2), (best quality:1.2), high resolution,
动漫全身完整立绘+采样姿态，
画风：赛璐璐风格+线条简洁干净+四肢轮廓清晰无遮挡，
龙族少女，18岁，瓜子脸大圆眼清透明亮，
碧蓝色长发垂肩，佩戴珍珠珊瑚龙形发冠，
身穿中国风碧蓝色飘逸襦裙长裙到脚踝(hanfu)，
外披半透明月白轻纱飘带，腰间系玉珠串链，
全身垂直站立面向镜头(tachi-e/standing)，
双脚并拢保持重心居中，双手自然垂落身体两侧，
表情平静自然，视线平视镜头，
鞋类：青绿色绣花云头锦履，平底绣云纹，清晰完整展示在画面最底部，
背景：渐变色简单背景(gradient background)，微光透过薄雾，
(standing:1.2), (full_body:1.2), (long legs:1.1)
```

---

## 工作流（接到需求后怎么做）

1. **判路线**：是否用于动漫动作迁移？是 → 路线B + 套 CHECK LIST；否 → 路线A（纯展示）
2. **判画风**：用户指哪种二次元风？赛璐璐→段2 取`anime coloring`；厚涂→`thick painting`；3D国漫→`3D CG rendering`；特摄→`thick lineart`
3. **取词库**：查上方 Danbooru 映射表、国风词库、色系签名词填入段3/段4/段6
4. **填模板**：6段按需填充。段3/段4 用词库精准替换，段6 画质 tag 标准化套用
5. **套约束**：动作迁移 → 跑 CHECK LIST（头身比/鞋履/无畸变靠正向描述引导，不加负向）
6. **负向提示词**：不使用（用户已弃用）。画风防写实漂移靠段2 画风签名（`anime coloring, cel shading`）；头身比/鞋履靠描述引导 + 动作迁移 CHECK LIST 承担
7. **出提示词**：给用户中文段式 + Danbooru tag 列表（英文括号权重），直接可复制粘贴
8. **迭代**：用户出图 → 反馈头身比→调段6 画质tag权重；反馈画风偏移→换段2 签名词；反馈手部→用描述引导（`long legs`/全身完整入镜）或换姿态规避，不加负向

---

## 千条级批量生成（动漫版 · 全身动作迁移源图）

> 当你要一次生成上百上千条动漫全身照（动作迁移源图），用本技能的生成器：按 10 大类专属库协调匹配，保证唯一性、协调性、抖音合规，且每条自带动作迁移硬约束。

- **生成器**：`scripts/gen_anime_v1.py`（随技能打包，路径相对，换机/换会话不断）
- **用法**：`python scripts/gen_anime_v1.py 1000`（默认 1000 条；可传参指定条数）
- **产出**：`output/anime_全身_动作迁移_<N>.txt`（合并）+ `output/split/001.txt~`（拆分），均落在技能目录内
- **保证**：
  - 唯一性：每类 (服装,鞋履,饰品,背景) 组合唯一，全局不重复
  - 协调性：四类按大类专属库匹配，不混搭
  - 合规：精确短语白名单校验，违规词 0 命中
  - 动作迁移硬约束：每条自带 CHECK LIST（垂直 T-pose / 鞋履入镜 / 头≤25% / 腿≥65% / 无畸变）
- **扩写**：分类词库在脚本顶部 `CATEGORIES` 字典，按需增补 outfit/shoes/acc/bg 即可

---

## 爬取数据参考文件（位于 `references/` 目录）

| 文件 | 内容 |
|------|------|
| `danbooru_tag_defs.txt` | Danbooru 20+ 标签官方定义原文 |
| `en_anime_guides.txt` | 全球动漫提示词工程指南精选（英文3篇，13KB） |
| `dragon_fullbody_5_prompts.md` | 东方神龙5张全身像首发示例词库（148行） |
| `anime-style-presets.md` | 📌 动漫10大风格预设（萌系/古风/赛博/热血/哥特/和风/废土/学院/童话/敦煌） |
| `anime-global-knowledge.md` | 📌 全球知识加固（日/中/英/韩数据汇总 + 模型选型对比 + CLIP + 参数指南） |
| `国风素材库.md` | 📌 **国内平台爬取·2026-07-08（无VPN）**：汉服形制全集/面料/传统色(384色·五正五色)/饰品全品类(簪钗步摇华胜钿冠·璎珞·禁步)/古风鞋履(云头履·翘头履·凤头履·登云履·绣花鞋)/敦煌藻井·江南园林背景 —— 国风元素基准数据库 |
| `平台内容边界.md` | 📌 **发布侧合规·二次元专属**：通用基线见 _shared/平台合规通用.md；本文件补二次元软色情红线/loli未成年人/虚拟角色IP/动漫暴露宽容度 —— 迁移视频发出去前的边界依据 |
| `游戏服装多样性库.md` | 📌 **服装多样性·2026-07-08（无VPN爬取50款国内流行手游/网游）**：二次元战术/卡牌 + 女性向乙女 + 国风仙侠 三大类 50 款游戏真实女角色服装原型全集（水手服/哥特/旗袍/巫女/机甲/女仆/汉服/泳装等），每款含代表角色+服装原型+色板+风格要点+参考URL —— 突破"只会写实常服"、扩展年轻少女服装池 |
| `背景多样性库.md` | 📌 **背景多样性·2026-07-08（无VPN爬取50款游戏场景美术）**：国风/都市科幻/自然幻想 34+款游戏场景原型，按迁移安全度分🟢/🟡/🔴三档+Danbooru背景tag —— 动作迁移底图背景选型依据 |
| `服装×背景联合索引.md` | 📌 **服装×背景联合索引·2026-07-08**：把游戏服装库的17个服装家族映射到迁移安全背景，含速查矩阵+分家族详解+可抄提示词片段 —— 生成迁移底图时一键选背景 |

---


## 平台合规与发布边界（迁移视频发布侧 · 必读）

> 通用基线（AI标识/四平台差异/通用红线）见 `../../_shared/平台合规通用.md`；动漫专属边界见 `references/平台内容边界.md`（二次元软色情整治/loli未成年人/虚拟角色IP）。用户迁移类型为**自训女性人脸LORA**，发布前必过此章。

### 1. AI 标识强制（所有平台）
- 用女性人脸LORA出的图/视频，**发布必打AI标**。抖音路径：`高级设置 → 发文助手自主声明 → 内容由AI生成`；其他平台对应入口也要标。
- 第三方AIGC工具（含ComfyUI出的图）生成的内容，**也必须主动标识**，不是可选项。
- AIGC辅助创作本身不违规；违规只发生在「虚假/侵权/低俗」内容。

### 2. 女性人脸LORA 合规（本需求核心）
- ✅ **虚拟形象基底**（非以真人照片作参考微调）→「可识别性」低 → 肖像权风险低 → 可正常发布（仍须打AI标）。
- ⚠️ **真人基底**（用真人像训练/微调，产出能被识别为该真人）→ 构成侵权，须取得授权+显著标识，否则下架+赔偿（北京互联网法院「可识别性」判例）。
- 动作：确认LORA基底是虚拟设计；账号注明「原创虚拟形象·AI生成」进一步切割风险。

### 3. 二次元女性角色「软色情」红线（动作迁移设计法则）
- **安全区**：全身入镜+鞋履完整、国风长款服装（汉服/长裙/战裙）、健康向舞蹈（古风舞/民族舞/走秀/武舞）、清冷仙气/英气/甜美表情。
- **红线（限流/下架/处罚）**：扭臀顶胯/向镜头挑逗/舔唇媚眼特写；胸/臀局部特写；透视露点；超高开叉/露脐/仅内衣语境非运动；文案低俗词（「福利/私密/懂的都懂」）。
- 监管口径：人民网/新华视点 2025–2026 密集批评「二次元沦为软色情」，类推到视频高压。

### 4. 发布自检清单
- [ ] 已打AI标识（抖音：高级设置→内容由AI生成）
- [ ] 人脸LORA为虚拟形象、非真人基底（切割肖像权风险）
- [ ] 无扭臀/挑逗/局部特写动作
- [ ] 服装遮盖度好（国风长款优先），无透视露点
- [ ] 文案/标题无低俗引导词
- [ ] BGM/字体/素材有授权或用平台自带库
- [ ] 各平台单独过一遍（抖音标准最严，作底稿）

---

## 反模式（动漫专属避坑点）

| 翻车点 | 表现 | 修正 |
|--------|------|------|
| 写实过头不像动漫 | 像3D渲染的写实图不是二次元 | 段2 加`anime coloring, flat shading` 锁定画风（负向已取消，靠画风签名防漂移） |
| 比例失调/手部畸形 | 手指多或少/手臂过长 | 段5/段6 用描述引导（`long legs` / 全身完整入镜）；手部问题由用户调试或换姿态规避 |
| 画风不一致 | 线稿有粗有细/有无线混搭 | 段2 画风签名只选一个方向 |
| 动作迁移骨架识别失败 | 鞋不在底端/四肢被服装遮挡 | 路线B 强制 CHECK LIST；服装选立体感强不堆叠的 |
| 国风变日式 | 汉服变浴衣/疑似和服 | 段4 尽量用 Danbooru 国风汉服词，避免日式混淆 |
| 背景杂乱淹没人 | 背景细节太多AI分不清主体 | 段6 用`simple_background`或`gradient background` |
| 龙角像牛角 | 东方龙角(分叉鹿角状)变西方龙角 | 加`(eastern dragon horns:1.2)`明确 |

---

## 版本历史

- **v1.6.1**（2026-07-09）：平台合规拆分——经核实真人/二次元边界不同（肖像权属真人专属、二次元软色情/loli 属动漫专属），**不合并**。通用基线抽到 `skills/_shared/平台合规通用.md`；本技能 `references/平台内容边界.md` 改为**二次元专属版**（补二次元软色情整治[人民网2026-05-31] / loli未成年人[拟人化互动新规2026-07] / 虚拟角色IP / 动漫暴露宽容度），并同步更新正文 3 处引用指向 _shared 通用基线。
- **v1.6.0**（2026-07-09）：用户指令清理——① Krea2 CFG 统一锁定 1.0，删除全部 CFG=3 相关论述与验证报告中的 CFG 黄金法则表；② 彻底删除所有负向提示词内容（画质 tag 负向块 / RAW 模式备选 / 负向策略整节 / 反模式负向行 / 工作流负向步骤）；③ 去重「漂亮配方」重复内容（顶部铁律 + 通用写法要点 + 漂亮提示词写法 合并，删冗余）；④ 动作迁移铁律腿部占比统一为 ≥65%（与写实人像技能 对齐）；⑤ 新增千条级批量生成器 `scripts/gen_anime_v1.py` 与本章节。
