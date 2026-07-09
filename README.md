# 动漫角色提示词工程技能 · Anime Character Prompt Engineering

> 一套面向 **ComfyUI（Krea2 模型）** 的动漫 / 二次元角色全身人像提示词工程体系：中文 6 段式模板 + Danbooru 标签 + 千条级批量生成器 + 平台合规边界。开箱即用，帮你稳定产出「垂直全身 + 鞋履入镜」的动作迁移源图，以及高质感的角色设定图。

[![Version](https://img.shields.io/badge/version-v1.6.1-blue)](https://github.com/chengyansen-ai/migrate2-anime-prompt-skill)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB)](https://www.python.org)
[![Platform: ComfyUI](https://img.shields.io/badge/platform-ComfyUI%20%2F%20Krea2-orange)](https://www.comfy.org)
[![Prompts: CC0](https://img.shields.io/badge/prompts-CC0_public_domain-blueviolet)](LICENSE)

---

## 🌟 为什么需要它

画动漫全身像时，你大概率遇到过这些坑：

- **切脚 / 鞋履不入镜** → 动作迁移时骨架识别失败，图生视频人物漂移
- **头身比崩坏**（大头小身）→ 出图「一眼 AI」
- **提示词散乱** → 每次从零写，风格不统一、协调度低
- **平台合规踩雷** → 二次元软色情红线、AI 标识漏打被限流

本技能用**结构化模板 + 硬约束 + 批量生成器**一次性解决：把「人物设定 → 服装 → 鞋履 → 动作姿态 → 背景 → 画风锁定」拆成 6 段，并用可量化的动作迁移铁律兜底，让每张图都满足「垂直全身 + 鞋履入镜 + 头≤25% + 腿≥65%」。

---

## ✨ 特性

- **中文 6 段式模板**：结构清晰、可直接出图，告别散装提示词。
- **Danbooru 标签融合**：在自由描述之外提供标准标签写法，兼顾可读性与模型理解。
- **千条级批量生成器**：`scripts/gen_anime_v1.py` 一键生成 1000 条协调、唯一的动作迁移源图提示词，内置抖音 BANNED 精确短语校验。
- **动作迁移硬约束**：锁定「垂直全身 + 鞋履入镜 + 头≤25% + 腿≥65%」等硬指标，确保图生视频骨架可识别。
- **平台合规内置**：`references/平台内容边界.md` 覆盖 AI 标识、二次元软色情红线、四平台审核差异与发布自检清单。
- **双形态输出**：`纯展示版` + `动作迁移版` 一键切换，附多模型路线对比与实测分级。
- **自测脚本**：`scripts/selftest.py` 改动后一键跑生成 + 合规校验，输出 OK/WARN。
- **丰富语料库**：内置国风仙侠、游戏服装多样性、背景多样性、Danbooru 标签定义等 10 份参考资料。

---

## 🎯 适用场景

| 你想做 | 本技能能否帮上 |
|---|---|
| 用 ComfyUI + Krea2 出动漫全身人像 | ✅ 主用场景 |
| 做舞蹈 / 姿势动作迁移源图（图生视频） | ✅ 动作迁移版专为此设计 |
| 国风 / 玄幻 / 游戏角色创作 | ✅ 内置国风素材库、游戏服装库 |
| 纯绘画 / 线稿 / 非 ComfyUI 出图 | ⚠️ 模板可借鉴，但参数（CFG=1、Krea2 流水线）需自行适配 |
| 真人写实人像 | ❌ 本技能专注动漫 / 二次元风格；真人写实需求请使用通用写实提示词方案 |

---

## 📐 核心：6 段式提示词模板

```
[段1 人物设定] 1girl, [年龄/体型/发型/发色/瞳色/五官特征]
[段2 服装]    [上装] + [下装/连衣] + [材质] + [颜色] + [设计点]
[段3 鞋履]    [跟高] + [鞋头] + [材质] + [细节]，画面最底部完整展示
[段4 动作姿态] standing, full-body, feet together, arms at sides, looking at viewer
[段5 背景]    [场景] + [光影] + [氛围]
[段6 画风锁定] anime style, cel shading / thick lineart, masterpiece, best quality
```

**动作迁移硬约束（必须逐条满足）**

- 全身垂直站立面向镜头，双脚并拢 / 平行，双手自然下垂贴身体两侧
- 画面底部必须完整包含鞋子，鞋型清晰可辨
- 头部面部占比 ≤ 画面总高度 25%
- 腰线到脚底腿部占人物高度 ≥ 65%
- 全身等比无畸变无透视压缩；脚底不悬空，鞋底完全接触地面
- 纵横比推荐 704×1408（0.5 幅纵向全身）/ 2:3 / 9:16，不推荐 1:1（易切脚）

> 完整模板说明、反面模式、路线对比见 `SKILL.md` 与 `references/`。

---

## ⚡ 快速开始（批量生成器）

要求 Python 3.10+（生成器仅用标准库，无需安装第三方包）。

```bash
# 1. 克隆仓库
git clone https://github.com/chengyansen-ai/migrate2-anime-prompt-skill.git
cd migrate2-anime-prompt-skill

# 2. （可选）创建虚拟环境
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. 生成 20 条试跑（调试用）
python scripts/gen_anime_v1.py 20

# 4. 生成全量 1000 条（默认）
python scripts/gen_anime_v1.py 1000

# 5. 运行自测（生成 + BANNED 合规校验）
python scripts/selftest.py
```

输出落在 `scripts/output/`（已被 `.gitignore` 忽略，属运行时产物，不会污染仓库）。

作为 WorkBuddy 技能使用时，将本仓库整个目录放入 WorkBuddy 的 `skills/` 目录即可直接调用。

---

## 🖼️ 示例画廊

`examples/example_prompts.md` 提供了 3 条可直接复制的完整提示词（国风仙侠 / 赛博朋克 / 和风巫女），均满足动作迁移硬约束并通过合规校验。节选如下：

**国风仙侠（动作迁移版）**
```
1girl, slender figure, long black hair with silver hairpin, purple eyes, delicate features.
Hanfu: floor-length lavender silk robe with cloud embroidery, wide sleeves, high waist.
Footwear: ivory flat silk slippers with cloud embroidery, fully visible at bottom of frame.
standing, full-body, feet together, arms at sides, looking at viewer, no extra motion.
Background: mountain lake at dawn, mist over water, pine-covered peaks, soft morning light.
anime style, cel shading, masterpiece, best quality, clean lineart.
```

---

## 🗂️ 仓库结构

```
migrate2-anime-prompt-skill/
├─ README.md                  # 本文件（通用说明）
├─ SKILL.md                   # WorkBuddy 技能本体（可直接放入 skills/ 使用）
├─ LICENSE                    # MIT（代码 / 脚本）+ CC0（提示词语料）
├─ .gitignore
├─ scripts/
│  ├─ gen_anime_v1.py         # 千条级批量生成器（标准库，无第三方依赖）
│  └─ selftest.py             # 改动后自测：生成 + 合规校验
├─ references/                # 参考资料（提示词工程语料，CC0）
│  ├─ 平台内容边界.md          # 合规红线 + 四平台差异 + 发布自检
│  ├─ anime-style-presets.md   # 风格预设库
│  ├─ 国风素材库.md            # 国风 / 仙侠素材
│  ├─ 游戏服装多样性库.md
│  ├─ 背景多样性库.md
│  ├─ 服装×背景联合索引.md
│  ├─ danbooru_tag_defs.txt   # Danbooru 标签定义
│  ├─ en_anime_guides.txt     # 英文 anime 指南
│  ├─ dragon_fullbody_5_prompts.md
│  └─ anime-global-knowledge.md
└─ examples/
   └─ example_prompts.md      # 3 条可直接复制的完整示例提示词
```

---

## 🛡️ 平台内容合规边界

本项目**内置合规校验**，但发布前请务必再过一遍 `references/平台内容边界.md`：

- 所有 AI 生成内容发布须打 **AI 标识**（抖音：高级设置 → 发文助手自主声明 → 内容由 AI 生成）
- 严守**二次元软色情**红线：避开透视露点、低胸特写、挑逗姿态、幼态 loli 等
- 具体 IP 角色（如雷电将军）涉及著作权，商用需授权
- 生成器已内置 `BANNED` 精确短语校验（单字「裸」会误伤裸色高跟鞋，故用精确短语白名单）

---

## 📚 参考资料

| 文件 | 内容 |
|---|---|
| `SKILL.md` | 技能完整定义：模板、路线对比、铁律、反模式、自测 |
| `references/平台内容边界.md` | 发布侧合规（AI 标识 / 二次元软色情 / 四平台差异 / 自检清单） |
| `references/anime-style-presets.md` | 各风格（国风 / 赛博 / 和风 / 哥特…）预设签名 |
| `references/国风素材库.md` | 国风仙侠 / 敦煌 / 龙女素材 |
| `references/danbooru_tag_defs.txt` | Danbooru 标准标签 |

---

## 🤝 贡献与社区

欢迎使用、Star、提 Issue 和 Pull Request！

1. Fork 本仓库
2. 新建分支 `feat/your-feature`
3. 提交更改（提示词 / 参考资料以 CC0 许可贡献）
4. 发起 Pull Request

请确保新增提示词**通过合规校验**，且不破坏「动作迁移硬约束」。也欢迎补充更多风格预设、国风 / 游戏素材，或分享你的出图实测。

---

## 📄 许可证

- **代码与脚本**（`scripts/*.py`、`SKILL.md` 的结构定义）：[MIT License](LICENSE)
- **提示词语料与参考资料**（`references/*`、`examples/*`）：以 **CC0 1.0** 公共领域贡献，可自由使用、修改、商用，无需署名。

---

## 🔗 参考与致谢

- 排版参考自 GitHub 优质仓库实践（ComfyUI、awesome-chatgpt-prompts、Best-README-Template、awesome-agent-skills 等）
- 合规口径参考人民网·新华视点「二次元软色情」专项整治评论、网信办《人工智能生成合成内容标识办法》、深度合成服务管理规定
- 模型流水线：ComfyUI + Krea2 Turbo（krea2_turbo_fp8_scaled.safetensors）+ Qwen3 CLIP

---

<p align="center">Made with ❤️ for the AI art & ComfyUI community · Star ⭐ if it helps you!</p>
