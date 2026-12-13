# android-designkit

一个可分发的 **Agent Skill**：用 DesignKit 模板设计 Android UI，强制 Jetpack Compose + Material 3 Expressive / Miuix 双风格，按设计令牌和 `Dk*` 组件出稿。

> 这是**技能包**，不是 Android 工程，也不是 DSH 插件。真正的 Compose 组件库在 [gxy1110/designkit](https://github.com/gxy1110/designkit)。

## 包含什么

```text
SKILL.md                       # 技能入口：触发条件、流程、硬约束
references/
├── component-design.md        # 组件设计方法论（五层模型、API 原则、状态矩阵）
├── components.md              # 每个 Dk* 的 API 与行为
├── design-tokens.md           # 色彩、字体、间距、圆角、动效
├── page-recipes.md            # Home/Settings/List/Detail/About/Form 骨架
├── review-checklist.md        # 交付前检查清单
└── template-setup.md          # 克隆、环境、接入目标工程
scripts/
├── install.ps1                # Windows 安装
└── install.sh                 # macOS / Linux 安装
```

**不包含**组件源码、Gradle 依赖或 APK；这些由模板仓库提供。

## 安装

### 方式 A：脚本

```powershell
# Windows
git clone https://github.com/gxy1110/android-designkit-skill.git
cd android-designkit-skill
.\scripts\install.ps1 -WithTemplate
```

```bash
# macOS / Linux
git clone https://github.com/gxy1110/android-designkit-skill.git
cd android-designkit-skill
./scripts/install.sh --with-template
```

默认安装到 `~/.dsh/skills/android-designkit`，模板克隆到 `~/designkit`。

### 方式 B：手动

把整个目录复制到：

```text
~/.dsh/skills/android-designkit/
```

然后克隆模板：

```bash
git clone https://github.com/gxy1110/designkit.git ~/designkit
```

## 模板定位顺序

技能不会写死路径，按顺序查找：

1. `DESIGNKIT_HOME`
2. `./designkit`
3. `../designkit`
4. `~/designkit`
5. 都没有：提示克隆或询问路径

## 使用

在支持 Skill 的 Agent 里提出：

- “用 DesignKit 做一个设置页”
- “把这个页面改成 Material 3 + Miuix 双风格”
- “审查这个 Compose 页面是否符合 DesignKit”

Agent 会读取 `SKILL.md`，再按需加载 `references/`，并到模板仓库确认真实 API 后出代码。

## 环境要求

- JDK 21
- Android SDK：platform `android-37.2`、build-tools `37.0.0`
- 能访问 GitHub（首次克隆模板）

只有设计规则、不构建时，不需要 Android SDK；但要验证代码，必须能编译模板。

## 更新

```bash
cd android-designkit-skill
git pull
./scripts/install.sh --skip-template
```

模板单独更新：

```bash
cd ~/designkit && git pull
```

## 许可证

GPL-3.0-or-later。DesignKit 模板同样使用 GPL-3.0-or-later；SukiSU 的角色插画/图标有单独授权，不在本技能与模板内。
