# 定位与接入 DesignKit

## 找到实际源码

优先使用当前工程已接入的版本。独立模板可检查 `DESIGNKIT_HOME`、当前目录、`./designkit`、`../designkit` 和 `~/designkit`。验证 `settings.gradle.kts`、`core/src/main/` 与 `components/src/main/` 的存在。当前源码包中的 `source/SukiSU/manager` 仅供原版视觉和交互对照。

没有本地模板且任务需要源码时，可在工作区的空闲目录获取[模板仓库](https://github.com/gxy1110/designkit)。核对实际版本，远端与本地移植版可能不同。仅需设计建议时可按本技能推导布局，并标明缺少源码验证的部分。

## 查看涉及的模块

- `:core` 的 `src/main/java/dev/daji/designkit/core/theme/DkTheme.kt` 管理颜色和风格。
- `:components` 的 `src/main/java/dev/daji/designkit/ui/` 提供页面壳、布局令牌和可组合控件。
- `:app` 的 `MainActivity.kt`、`DesignKitApp.kt` 和 `navigation/` 演示根页面、返回栈、玻璃采样和滚动位置恢复。
- `:catalog` 的 `CatalogScreen.kt`、`DkCatalog.kt`、`Showcase.kt` 演示组件用法和交互。

需要接入独立项目时，根据项目已有模块命名和依赖策略复用 `:core`、`:components`。只在任务需要时引入示例代码。迁移源码时保留相应的许可和署名，避免覆盖已有 Gradle 或业务模块。

## 构建相关

1. 核对 `gradle/libs.versions.toml`、`gradle/wrapper/gradle-wrapper.properties` 和模块的 `build.gradle.kts`。本地模板使用 JDK 21、Android SDK platform `android-37.2`、build-tools `37.0.0` 和项目自带 Wrapper。SDK 位置可由 `ANDROID_HOME` 或模板的 `local.properties` 提供。
2. 模块直接接入时，在目标 `settings.gradle.kts` 中登记实际模块，将依赖合并进宿主。注意 `:components` 对 `:core` 为 `implementation`，直接使用主题类型的宿主也应依赖 `:core`。检查 Compose 编译器、BOM、Miuix、MaterialKolor 及宿主直接使用的库。
3. 当前模板支持 minSdk 24，Miuix blur/glass 库声明了更高的最低版本。核对 `app/src/main/AndroidManifest.xml` 与着色器运行时分支。`tools:overrideLibrary` 只影响清单合并，低版本仍需可执行的降级路径。验证关闭玻璃和低版本首次进入时的行为。
4. 在目标根目录运行 `./gradlew :app:assembleDebug` 或 `.\gradlew.bat :app:assembleDebug`，模块名按工程调整。若构建失败，记录首次失败的任务与错误，区分依赖、SDK 和源码问题。可继续进行本地代码审查与[截图对照](review-checklist.md)。

### Windows 中文路径与工程副本

在 PowerShell 中进入含 `gradlew.bat` 的工程目录。若 Android Gradle 插件明确提示路径含非 ASCII 字符（例如目录名带“副本”），可在本次构建中跳过该路径检查。保留参数外层引号。

```powershell
.\gradlew.bat "-Pandroid.overridePathCheck=true" :app:assembleDebug
```

若复制工程后编译日志仍引用旧目录的绝对路径，先核查 `local.properties` 中的 SDK 路径及模块配置。确认路径正确后，可清理当前工程的构建产物并暂时禁用构建缓存再编译一次。

```powershell
.\gradlew.bat "-Pandroid.overridePathCheck=true" clean :app:assembleDebug --no-build-cache
```

`android.overridePathCheck` 只跳过插件的路径预检。若构建工具本身无法读写中文路径，可在纯 ASCII 路径下使用干净的工程副本复测。常规增量构建省略 `clean` 和 `--no-build-cache`。
