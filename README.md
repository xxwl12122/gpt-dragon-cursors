<div align="center">

**简体中文** | [English](README.en.md)

# 🐉 GPT Dragon Cursors

**GPT 娘 · 白龙娘 Windows 11 / 10 全 17 状态双配色 4K 高分屏鼠标指针套装**

*Sacred Pearl & Royal Amethyst · 108 Verified Files · 32–128px HiDPI*

<br/>

[![在线试玩 Live Playground](https://img.shields.io/badge/🎮_在线试玩_Live_Playground-7f60e0?style=for-the-badge)](https://xxwl12122.github.io/gpt-dragon-cursors/)&nbsp;&nbsp;[![下载最新版本 v1.0.0](https://img.shields.io/badge/⬇_下载_v1.0.0_ZIP-4b3c8e?style=for-the-badge)](https://github.com/xxwl12122/gpt-dragon-cursors/releases/latest)

<br/>

![Windows 11](https://img.shields.io/badge/Windows-11%20%2F%2010-0078D4?style=flat-square&logo=windows)
![4K HiDPI](https://img.shields.io/badge/HiDPI-32~128px%204K-C8B6FF?style=flat-square)
![Themes](https://img.shields.io/badge/Themes-Sacred%20Pearl%20%26%20Amethyst-8A74D8?style=flat-square)
![Verified](https://img.shields.io/badge/Verified%20Files-108%20%282%20Themes%20×%203%20Sizes%29-5C4EB0?style=flat-square)
![CI](https://github.com/xxwl12122/gpt-dragon-cursors/actions/workflows/ci.yml/badge.svg)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-555555?style=flat-square)](./LICENSE)

<br/>

### 🤍 圣白龙晶（Sacred Pearl · 经典默认）
![圣白龙晶 17 全状态总览](docs/preview_sheet.png)

### 💜 星雾紫晶（Royal Amethyst · 紫晶配色）
![星雾紫晶 17 全状态总览](docs/preview_sheet_amethyst.png)

</div>

---

## 🌟 核心亮点

- **🎨 双配色主题自由切换**：
  - **圣白龙晶 (`cursors/`)**：珠光白紫 + 深紫晶描边 + 外层白光晕 + 龙角龙翼 + 白玫瑰结与白龙尾；
  - **星雾紫晶 (`cursors_amethyst/`)**：皇家紫晶 + 铂银饰边 + 冰紫龙晶与紫晶龙尾，通透典雅。
- **🎮 在线试玩页**：[GitHub Pages 试玩页](https://xxwl12122.github.io/gpt-dragon-cursors/)支持深浅背景切换、双配色切换、三套尺寸同屏对比、可涂鸦魔法钢笔，以及每枚指针一键复制 CSS `cursor` 代码。
- **🖥️ 4K 超清多分辨率**：静态 `.cur` 内置 `32 / 48 / 64 / 96 / 128px` 五档位图，动态 `.ani` 内置 `32 / 48 / 64 / 96px` 四档位图。
- **📏 三套尺寸 × 双配色（共 108 个已校验文件）**：迷你 `0.68`、标准 `0.78`（推荐）、萌系大号 `0.95`，全部通过 GitHub Actions CI 与 Windows `LoadCursorFromFileW` / `GetIconInfo` 校验。
- **✨ 可选「轻呼吸动态主指针」**：`01_normal_breathe.ani`（自定义 RIFF `rate` 块），平时稳静不晃眼，每 ~2.8 秒冰紫龙晶轻轻微光呼吸。
- **🛡️ 安全原子安装 + 自动备份 + 彻底卸载**：安装前两阶段预检全部 17 个文件，首次安装自动备份原有方案，`Restore_Default.bat` 支持一键还原或完全卸载清理。

---

## 🎬 动态指针预览（`.ani`）

<div align="center">

| 呼吸常规彩蛋 (`01_normal_breathe.ani`) | 后台运行 (`03_working.ani`) | 忙 / 加载中 (`04_busy.ani`) | 链接选择 (`15_link.ani`) |
| :---: | :---: | :---: | :---: |
| <img src="docs/demo_normal_breathe.gif" width="136" alt="Breathing normal cursor"/> | <img src="docs/demo_working.gif" width="136" alt="Working animated cursor"/> | <img src="docs/demo_busy.gif" width="136" alt="Busy animated cursor"/> | <img src="docs/demo_link.gif" width="136" alt="Link animated cursor"/> |
| 8 帧（自定义 `rate`）<br/>静停后冰紫龙晶轻闪 | 12 帧 / 15 fps<br/>旋转龙晶环 + 摇晃白龙尾 | 16 帧 / 15 fps<br/>眨眼 + 龙角轻动 & 摇尾 | 10 帧 / 12 fps<br/>摇动白龙尾 + 白玫瑰结 |

</div>

---

## 🚀 快速安装

### 方式一：双击安装（推荐，免管理员权限）

1. 前往 [**Releases**](https://github.com/xxwl12122/gpt-dragon-cursors/releases/latest) 下载 `GPT-Dragon-Cursors-v1.0.0.zip` 并**完整解压**（附 `SHA256SUMS.txt`）。
2. 双击 **`Install.bat`**，按中文向导选择配色、尺寸与主指针样式，**即时生效**。

> 🔒 **安全提示**：首次双击网上下载的 `.bat` 可能会弹出 Windows SmartScreen 拦截，点击「**更多信息 → 仍要运行**」即可。

### 方式二：PowerShell 命令行安装

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\Install_GPT_Cursors.ps1 -Theme Pearl -Size Standard -AnimatedNormal -NoPrompt
```

### 方式三：传统 INF 安装（圣白龙晶标准版）

右键 [`Install.inf`](./Install.inf) → **安装**，随后在 `控制面板 → 鼠标 → 指针` 中选择 **`GPT Dragon Cursors`**。

### ↩️ 恢复原方案 / 完全卸载

双击 **`Restore_Default.bat`**（支持恢复原方案、重置 Windows 默认、完全卸载删除本地文件），或执行：

```powershell
.\Restore_Default_Cursors.ps1 -CleanUninstall -NoPrompt
```

---

## 🛠️ 重新构建与校验

```powershell
pip install -r build/requirements.txt
python build/generate_cursors.py --preset all
python build/export_size_demos.py
python build/make_preview.py --theme pearl
python build/make_preview.py --theme amethyst
python build/verify_cursors.py
```

---

## 📄 素材出处、致谢与授权（CC BY-NC-SA 4.0）

本项目为**非商业二次创作**，相关素材出处与权利归属如下：

- **原始角色形象与立绘原作者**：[ZipZipPipe（胖次狐）](https://space.bilibili.com/4168597)
- **参考设定图集出处（GPT 娘 · 白龙娘横版完整设定图）**：[lmy414/ai-chan-sheets](https://github.com/lmy414/ai-chan-sheets)（设定图补全部分采用 **CC BY-NC-SA 4.0** 协议）

本仓库所有成品指针、脚本、网页试玩页、预览图与文档同样遵循 **[CC BY-NC-SA 4.0（署名 - 非商业性使用 - 相同方式共享 4.0 国际）](./LICENSE)** 协议：禁止商业用途；转载或二次修改须保留署名并以相同协议共享。如原作者或权利方认为有不妥之处，请提 [Issue](https://github.com/xxwl12122/gpt-dragon-cursors/issues) 立即删除。

<!-- AI-CHAN-COLLECTION-START -->
---

## 🌟 AI 娘指针全家桶导航

> 全系列均适配 **Windows 11 / 10 全 17 状态**、**双配色 × 三尺寸（108 个已校验 4K `.cur`/`.ani`）**、**GitHub Pages 在线试玩**与 **CC BY-NC-SA 4.0** 协议。

| 角色与主题 | 双配色方案 | 仓库地址 | 在线试玩 | 下载 Release |
| :--- | :--- | :---: | :---: | :---: |
| 🐱 Gemini 娘 · 四角星猫耳 | 深蓝星穹 / 粉白樱星 | [GitHub](https://github.com/xxwl12122/gemini-neko-cursors) | [在线试玩](https://xxwl12122.github.io/gemini-neko-cursors/) | [下载 ZIP](https://github.com/xxwl12122/gemini-neko-cursors/releases/latest) |
| 🐳 DeepSeek 娘 · 鲸鱼女仆 | 深海鲸蓝 / 浪花白蓝 | [GitHub](https://github.com/xxwl12122/deepseek-whale-cursors) | [在线试玩](https://xxwl12122.github.io/deepseek-whale-cursors/) | [下载 ZIP](https://github.com/xxwl12122/deepseek-whale-cursors/releases/latest) |
| 🦇 Grok 娘 · 哥特吸血鬼 | 黑金哥特 / 绯红月影 | [GitHub](https://github.com/xxwl12122/grok-xai-cursors) | [在线试玩](https://xxwl12122.github.io/grok-xai-cursors/) | [下载 ZIP](https://github.com/xxwl12122/grok-xai-cursors/releases/latest) |
| **🐉 GPT 娘 · 白龙娘** ⭐ 当前仓库 | 圣白龙晶 / 星雾紫晶 | [GitHub](https://github.com/xxwl12122/gpt-dragon-cursors) | [在线试玩](https://xxwl12122.github.io/gpt-dragon-cursors/) | [下载 ZIP](https://github.com/xxwl12122/gpt-dragon-cursors/releases/latest) |
| 🌼 Claude 娘 · 橘发与菊花纹 | 暖橘金菊 / 奶杏书卷 | [GitHub](https://github.com/xxwl12122/claude-sunburst-cursors) | [在线试玩](https://xxwl12122.github.io/claude-sunburst-cursors/) | [下载 ZIP](https://github.com/xxwl12122/claude-sunburst-cursors/releases/latest) |
<!-- AI-CHAN-COLLECTION-END -->
