# 模板获取与接入

技能只包含设计规则；真正的组件库在独立仓库：

**https://github.com/gxy1110/designkit**

## 1. 克隆

```bash
git clone https://github.com/gxy1110/designkit.git designkit
```

推荐放在当前工作区下，技能会自动找到 `./designkit`；也可以放到任意位置并设置：

```bash
# macOS / Linux
export DESIGNKIT_HOME=/path/to/designkit

# Windows
setx DESIGNKIT_HOME "D:\path\to\designkit"
```

## 2. 环境

| 项 | 要求 |
|---|---|
| JDK | 21 |
| Android SDK | platform `android-37.2`、build-tools `37.0.0` |
| Gradle | 9.9.3（仓库自带 wrapper） |
| 依赖 | 见 `designkit/gradle/libs.versions.toml` |

SDK 路径用 `ANDROID_HOME`，或在 `designkit/local.properties` 写 `sdk.dir=...`（不要提交）。

## 3. 验证模板

```bash
cd designkit
./gradlew :app:assembleDebug        # Windows: gradlew.bat
```

APK 在 `app/build/outputs/apk/debug/app-debug.apk`。

## 4. 接入目标工程

目标工程没有 DesignKit 时，复制两个模块：

```text
designkit/core/        -> <target>/core/
designkit/components/  -> <target>/components/
```

然后在 `settings.gradle.kts` 加：

```kotlin
include(":core")
include(":components")
```

并照抄 `designkit/core/build.gradle.kts`、`designkit/components/build.gradle.kts` 里的插件、Compose BOM、Miuix、material-color-utilities 依赖。

Miuix 的 blur/glass 声明了 minSdk 33，目标 `AndroidManifest.xml` 需要：

```xml
<uses-sdk tools:overrideLibrary="top.yukonga.miuix.kmp.blur,top.yukonga.miuix.kmp.glass" />
```

## 5. 路径约定

组件源码路径：

```text
core/src/main/java/dev/daji/designkit/core/theme/
components/src/main/java/dev/daji/designkit/ui/
```

页面示例：

```text
app/src/main/java/dev/daji/designkit/screens/Screens.kt
catalog/src/main/java/dev/daji/designkit/catalog/CatalogScreen.kt
```
