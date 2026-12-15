# android-designkit

用于设计、实现和评审 Android Compose 双风格界面的 Agent Skill。模板组件、依赖和 APK 属于独立的 [DesignKit 工程](https://github.com/gxy1110/designkit)。

## 3.0.0 与模板 1.0.0

[设计原则和双风格截图](references/design.md) · [宽屏与无障碍](references/adaptive.md) · [兼容记录](compatibility.json) · [维护与评测](references/maintenance.md)

技能包含 50 个目录条目的选择说明、可检索的函数签名、9 张模拟器截图及长列表与异步表单示例。运行 `python scripts/validate_skill.py` 检查安装完整性。技能可以独立阅读，编译和运行时需要 Android 工程。

## 使用

在包含本技能的工作区，可直接指定 [SKILL.md](SKILL.md)。可以像这样提出需求。

- 按 SukiSU Miuix 首页的信息层级重排这个工具页，保留现有功能，并验证 Material 模式。
- 对照原版悬浮底栏，定位按住后图标重影、横滑时指示器跳格的原因并修复。
- 评审设置页在窄屏、字体放大和深色模式下的可读性。

入口文件按任务指向页面配方、组件索引、设计令牌、组件设计、[玻璃与动效诊断](references/glass-motion.md)和[验收方法](references/review-checklist.md)。优先使用目标工程实际接入的版本。独立模板可放在相邻的 `designkit/`，其他位置可设置 `DESIGNKIT_HOME`。版本和构建环境见[接入说明](references/template-setup.md)。

## 可选安装

在技能仓库根目录运行。以下默认安装到 `~/.dsh/skills/android-designkit`。Codex 用户可以指定自己的 skills 目录。已在本地使用模板时可跳过获取远端模板，避免切换到不同版本。

```powershell
# Windows，默认目录
.\scripts\install.ps1 -SkipTemplate

# Codex，使用默认 CODEX_HOME 时
.\scripts\install.ps1 -SkillDir (Join-Path $HOME '.codex/skills/android-designkit') -SkipTemplate
```

```bash
# macOS 或 Linux，默认目录
bash scripts/install.sh --skip-template

# Codex
SKILL_DIR="${CODEX_HOME:-$HOME/.codex}/skills/android-designkit" bash scripts/install.sh --skip-template
```

需要同时获取模板时，Windows 把 `-SkipTemplate` 换成 `-WithTemplate`，其他平台将 `--skip-template` 换成 `--with-template`。脚本默认把模板克隆到 `~/designkit`。若该目录已有 Git 工程，脚本会执行 `git pull --ff-only`。

## 离线截图对照

Python 3 标准库即可。提供两张相同分辨率的 PNG，输出文件名需尚未使用。

```sh
python scripts/compare_ui.py before.png after.png -o compare.html --bottom 450
```

打开生成的 HTML 可拖动分隔线、切换全屏截图与底部特写、查看差异。省略 `--bottom` 时默认先显示整页。HTML 内嵌两张原始截图，不依赖外部服务。

## 许可证

GPL-3.0-or-later。SukiSU 的角色插画和特殊授权图标未随技能包分发。
