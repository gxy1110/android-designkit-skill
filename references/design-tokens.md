# 按层级选令牌

源文件位于 `components/src/main/java/dev/daji/designkit/ui/`。先看 `DkTokens.kt`、`DkPalette.kt` 与 `DkText.kt`。下表以本地移植版为例，使用旧模板时按实际存在的字段调整。

## 边距和圆角

| 层次 | 令牌 | 用法 |
|---|---|---|
| 页面 | `DkSpacing.page` | 主题感知的 Composable 属性，Miuix 12dp、Material 16dp。由 `DkScreen` 应用，内容不再叠加。在非 Composable 的 `LazyListScope` 中需要时先在外层读取 |
| 卡片 | `DkSpacing.lg`、`xl` | 普通卡片内边距 16dp，突出内容可用 20dp。带行内边距的列表采用分组项或零内边距卡片 |
| 组内关系 | `xxs`、`xs`、`sm`、`md` | 2、4、8、12dp。图标与附注靠近，同组控件用较小间距，跨卡片稍宽 |
| 大区块 | `xxl`、`xxxl`、`huge` | 24、32、48dp。检查 `DkSection` 已有的标题和组间距再加留白 |
| 形状 | `DkRadius.sm/md/lg/xl`、`pill` | 12、18、24、32、100dp。按组件角色选择，分段列表用首中尾不同圆角 |
| 首页 | `DkRadius.hero`、`tile` | 28、22dp，为主要状态区与紧凑信息块提供视觉区分 |
| 触控 | `DkSize.minTouchTarget`、`icon`、`smallIcon` | 48、24、18dp。图标和色点可以小，触控目标仍应足够大 |

检查实际可用宽度时，先从窗口扣除安全区和页面边距，再扣除容器、图标、间隙和尾部控件。若长标题或有单位的数值只剩几字宽，先把次要信息移到第二行，或让两列转为单列。尽量避免让用户靠猜测理解省略号。

## 配色与字阶

- 从 `dkColors()` 取色。页面用 `background / onBackground`。普通卡片用 `surfaceContainer / onSurface`，次要文字用 `onSurfaceVariant`。标签和操作可用 `primary`。有填色时成对使用 `primary / onPrimary`、`primaryContainer / onPrimaryContainer`、`secondaryContainer / onSecondaryContainer` 或 `error / onError`。
- 同一页面通过表面和间距表达分组。模板把 Material 的 `surfaceContainer` 用作页面、`surfaceBright` 用作普通卡片，列表使用分段圆角。Miuix 以原生 `surface` 为页面底色，卡片使用 `surfaceContainer`，列表更紧凑。保持标题、动作和阅读顺序。避免在每个区块重复铺大面积主色。
- `DkTextStyle` 提供 `Headline`、`Title`、`Subtitle`、`Body`、`Label`、`Caption`。前两者用于页面标题或关键数值，`Subtitle` 用于小标题，`Body` 用于正文，`Label` 和 `Caption` 分担标签与说明。带色背景上显式核对前景色，默认的浅灰说明可能不够清晰。

## 主题和动画

查 `core/.../theme/DkTheme.kt`。`DkTheme(uiMode, config)` 放在页面树外层。`DkUiMode` 决定组件风格，`DkColorMode` 决定明暗和动态取色，二者独立。

- Miuix 使用 `SYSTEM`、`LIGHT` 或 `DARK` 并传 `keyColor = 0` 时恢复原生色板。传入非零 ARGB 后走 Monet 路径，和 Material 共用指定种子色。
- 要跟随壁纸，选 `MONET_SYSTEM`、`MONET_LIGHT` 或 `MONET_DARK` 并传 `keyColor = 0`，核对 Android 12 以前的回退。仅设 `SYSTEM` 表示明暗随系统。
- 调色板和 `ColorSpec` 组合参考 `effectiveFor`。检查深色时注意 Material 的 `DARK_AMOLED` 与 Miuix 的 `pureBlack` 各自作用的表面。
- `DkMotion.Short/Medium/Long` 为 150、280、450ms，适合离散变化。手势进度直接跟随手指，回弹依据弹簧阻尼和速度调整。见[动效诊断](glass-motion.md)。

## 1.0 补充

- `DkLayout` 定义 600dp 侧栏、840dp 双栏、720dp 单个内容区上限、560dp 弹窗上限。首页使用 statusHeight、statusInset、tileHeight 与 tileInset。
- `DkDisplayType` 的 hero、metric 和 detail 为首页专用。普通正文继续用六种 DkTextStyle 角色。
- `DkElevation` 的 floating 和 raised 用于悬浮表面。`DkOpacity` 定义 Disabled、Scrim 与 Secondary。
- `DkGlass` 管理 edge、slot、inset、blur、refraction、restingHeight、pressedHeight、SurfaceAlpha 和 PressScale。玻璃仅用于有动态背景和明确层级的场合。
- `DkThemeConfig.pureBlack` 对两套风格的深色页面生效。reducedMotion 简化模板的导航、卡片和透镜反馈。它不保证第三方控件全部停用动画。
