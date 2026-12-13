# DesignKit 交付检查清单

每个页面交付前逐项打勾；未通过的项要写明原因。

## 编译与运行

- [ ] `gradlew.bat :app:assembleDebug` 通过（无 warning 更好）
- [ ] APK 安装后能启动，无崩溃
- [ ] 页面在 360dp 宽手机上不横向溢出
- [ ] 页面在 600dp+ 宽屏/折叠屏上不被拉伸变形（内容可限宽或用两栏）

## 双风格

- [ ] `DkUiMode.Material` 截图一张
- [ ] `DkUiMode.Miuix` 截图一张
- [ ] 两种风格信息层级一致：同样的标题、同样的分组、同样的主操作
- [ ] 切换风格不需要重启 Activity
- [ ] Miuix 底栏是液态玻璃 / Material 底栏是滑动胶囊（不支持 shader 时自动降级）

## 导航与返回

- [ ] 二级页面用 `navigator.push(...)` 打开，顶栏出现返回箭头
- [ ] 系统返回键与返回箭头行为一致，都回到父页面而不是桌面
- [ ] 二级页面不显示底栏；返回根页面后底栏恢复
- [ ] 返回父页面时滚动位置保留；打开新页面从顶部开始
- [ ] 根页面按返回键才退出应用
- [ ] 切换语言/主题导致 Activity 重建后，仍停在原页面（导航栈已保存）
- [ ] 重建后滚动位置也保留（`DkScrollPositions`）
- [ ] 下拉展开后选项不显示多余箭头，选中项有勾
- [ ] 可搜索下拉：输入过滤、无匹配文案、选中后收起
- [ ] 滑块：点击轨道定位、拖拽跟手、`steps` 分步、禁用态不可拖
- [ ] 底部弹层点击遮罩可关闭，内容不被系统导航栏遮挡
- [ ] 标签页下划线随选中项动画移动，文字不换行

## 国际化

- [ ] 用户可见文案全部来自 `strings.xml`
- [ ] `values-zh-rCN` 有对应中文
- [ ] 设置页可切换语言，切换后立即生效
- [ ] 中文截图验证：主页、列表、设置、对话框
- [ ] 长英文在中文系统下不溢出；中文在窄屏不折行错位
- [ ] 组件标签（Back / Copy / Search）由调用方传入本地化文案

## 主题

- [ ] 浅色模式截图
- [ ] 深色模式截图（含 `DARK_AMOLED` 可选）
- [ ] 换一颗种子色后主色/容器色/文字对比度仍可读
- [ ] 没有硬编码颜色（搜索 `Color(0x`，只允许出现在 `DkTheme.kt` / `DkKeyColors`）

## 令牌

- [ ] 页面左右边距 = 24dp（`DkSpacing.page`）
- [ ] 卡片圆角 = 24dp（`DkRadius.lg`）
- [ ] 所有 padding/spacer 来自 `DkSpacing`
- [ ] 触控目标 ≥ 48dp
- [ ] 正文对比度 ≥ 4.5:1，辅助文字 ≥ 3:1

## 代码约束

- [ ] 页面文件没有 `import androidx.compose.material3.Button/Switch/Text`
- [ ] 页面文件没有 `import top.yukonga.miuix...`（图标库除外）
- [ ] 文本全部走 `DkText`，图标全部走 `DkIcon`
- [ ] 新增组件同时实现 Material 与 Miuix 两条路径
- [ ] 新增组件已加入 Catalog 页与 `references/components.md`

## 状态

- [ ] Loading 态（骨架/进度）
- [ ] Empty 态用 `DkEmptyState` 解释原因
- [ ] Error 态有原因与重试入口
- [ ] Content 态正常

## 可访问性

- [ ] 可点击元素有语义（`clickable` 或 `onClick`）
- [ ] 装饰性图标 `contentDescription = null`，功能性图标有描述
- [ ] 字体放大到 1.3x 不截断关键信息
- [ ] RTL 下不出现左右错位（用 start/end，不用 left/right）

## 视觉

- [ ] 一屏最多一个 Primary 按钮
- [ ] 卡片内没有嵌套卡片
- [ ] 行标题一行、说明不超过两行
- [ ] 分节标签使用 `Label` 角色，不大写乱用
- [ ] 向下滚动时大标题平滑收起、底栏滑出；向上滚动/回到顶部后恢复
- [ ] 底栏不遮挡最后一条内容（可滚动到底）
- [ ] 底栏下方不露出正文（胶囊底栏带渐变 scrim）
- [ ] 同类控件在两种风格下解剖结构一致（滑块/下拉/弹层/Tab 必须同形）
- [ ] 底栏 item 在等宽槽位中居中；点击无灰色 ripple 方块
- [ ] 液态玻璃开关两种风格都生效；关闭后回退为实心胶囊
- [ ] 左右滑动可切换 Tab，底栏胶囊连续跟随，页面切换有动画
- [ ] 折叠顶栏不在 composition 里逐帧读滚动值；标题用 graphicsLayer 缩放
- [ ] 长页面拆成多个 LazyColumn item，而不是单个 item 包住整页
- [ ] 底栏隐藏时不再录制 glass backdrop
- [ ] `dumpsys gfxinfo` 的 90th percentile 在可接受范围（模拟器参考 ≤ 24ms）

## 组件设计合同

- [ ] 新组件先写了语义、槽位、状态矩阵、双实现映射（见 `component-design.md`）
- [ ] API 语义命名，没有暴露 `UiMode` 或平台名
- [ ] 默认值全部来自令牌，无裸 dp / 硬编码色
- [ ] 文案与图标由调用方传入，组件不写死语言
- [ ] disabled / pressed / selected / empty / error 中至少覆盖本组件适用的状态
- [ ] Catalog 有条目、代码片段、双风格截图

## 截图命令（本机模拟器）

```powershell
$adb = 'C:\Android\sdk\platform-tools\adb.exe'
& $adb shell screencap -p /sdcard/shot.png
& $adb pull /sdcard/shot.png .\screenshots\shot.png
```
