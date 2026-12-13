# DesignKit 设计令牌

所有值都来自 `dev.daji.designkit.ui`，禁止在页面里写裸值。

## 颜色

### 色彩模式 `DkColorMode`

| 值 | 含义 |
|---|---|
| `SYSTEM` | 跟随系统深浅色 |
| `LIGHT` / `DARK` | 强制浅色 / 深色 |
| `MONET_SYSTEM` | 跟随系统深浅色 + 系统壁纸取色 |
| `MONET_LIGHT` / `MONET_DARK` | 强制深浅色 + 系统壁纸取色 |
| `DARK_AMOLED` | 深色 + 纯黑背景 |

### 调色板风格 `DkPaletteStyle`

`TonalSpot`（默认，最稳）、`Neutral`、`Vibrant`、`Expressive`、`Rainbow`、`FruitSalad`、`Monochrome`、`Fidelity`、`Content`、`Cmf`。

> 2025 / 2026 ColorSpec 只对 TonalSpot / Neutral / Vibrant / Expressive 生效，其余风格会自动降级到 2021。

### 语义色 `DkColors`（`dkColors()`）

| 角色 | 用途 |
|---|---|
| `background` | 页面底色 |
| `surface` | 卡片内的纯色块 / 输入框底 |
| `surfaceContainer` | 普通卡片 |
| `surfaceContainerHigh` | 分段控件轨道、强调容器 |
| `onBackground` | 页面主文本 |
| `onSurface` | 卡片内主文本 |
| `onSurfaceVariant` | 说明文字、未选中图标 |
| `primary` | 主色：主按钮、选中态、分节标题 |
| `onPrimary` | 主色上的文字/图标 |
| `primaryContainer` | 主色容器：Hero 卡、选中胶囊 |
| `onPrimaryContainer` | 主色容器上的文字/图标 |
| `secondaryContainer` | 次级容器、Tonal 按钮底 |
| `outline` | 描边（通常 18% 透明度） |
| `error` / `onError` | 错误态 |

**规则**：不要用 `Color(0xFFFFFFFF)`、`Color.Black`、`Color.White` 直接画 UI。需要纯黑/纯白时用 `background` / `onBackground`。

## 字阶 `DkTextStyle`

| 角色 | Material | Miuix | 用途 |
|---|---|---|---|
| `Headline` | headlineLarge | 34sp Bold | 页面大标题 |
| `Title` | titleLarge | 22sp SemiBold | 卡片主标题、数字 |
| `Subtitle` | titleMedium | 17sp Medium | 区块标题 |
| `Body` | bodyLarge | 15sp Normal | 正文、行标题 |
| `Label` | labelLarge | 13sp Normal | 分节标签、按钮文字 |
| `Caption` | bodySmall | 12sp Normal | 说明、辅助信息 |

默认颜色：Caption 用 `onSurfaceVariant`，Label 用 `primary`，其余用 `onBackground`。

## 间距 `DkSpacing`

| 令牌 | 值 | 典型用途 |
|---|---|---|
| `xxs` | 2dp | 图标与文本的贴合 |
| `xs` | 4dp | 行内小间隙 |
| `sm` | 8dp | 标签与内容、卡片间距 |
| `md` | 12dp | 控件之间 |
| `lg` | 16dp | 卡片内边距 |
| `xl` | 20dp | 大卡片内边距 |
| `xxl` | 24dp | 分节上边距、页面边距 |
| `xxxl` | 32dp | 空状态上下留白 |
| `huge` | 48dp | 大区块分隔 |
| `page` | 24dp | 页面左右边距 |

**规则**：所有 padding / spacer 必须来自这张表；不要出现 13dp、18dp、22dp。

## 圆角 `DkRadius`

| 令牌 | 值 | 用途 |
|---|---|---|
| `sm` | 12dp | 小控件 |
| `md` | 18dp | 行选中态、内层胶囊 |
| `lg` | 24dp | 卡片、底栏（默认） |
| `xl` | 32dp | Hero 卡、大图容器 |
| `pill` | 100dp | 状态胶囊、分段控件 |

## 尺寸 `DkSize`

| 令牌 | 值 |
|---|---|
| `minTouchTarget` | 48dp |
| `icon` | 24dp |
| `smallIcon` | 18dp |
| `bottomBar` | 64dp |
| `swatch` | 30dp |

## 动效 `DkMotion`

`Short = 150ms`（点击反馈）、`Medium = 280ms`（展开/切换）、`Long = 450ms`（页面转场）。

## 主题接线

```kotlin
DkTheme(
    uiMode = DkUiMode.Miuix,
    config = DkThemeConfig(
        colorMode = DkColorMode.SYSTEM,
        keyColor = 0xFFFF9CA8.toInt(),
        paletteStyle = DkPaletteStyle.TonalSpot,
        colorSpec = ColorSpec.SpecVersion.SPEC_2025,
        pureBlack = false,
    ),
) { App() }
```

- `keyColor = 0` 表示跟随系统壁纸（Android 12+），否则使用给定 ARGB。
- 主题是纯数据；持久化由宿主负责（SharedPreferences / DataStore）。
- 运行时切换 `uiMode` 不需要 recreate Activity。
