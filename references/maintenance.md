# 模板与技能同步

产品接入先按[模板接入](template-setup.md)确定本地版本。仅当维护模板与技能时执行下列检查。以下命令在包含 designkit 和 skills 的源码包根目录运行。Python 3.10 及以上，无额外 Python 依赖。

1. 模板变更后运行 `python designkit/scripts/verify.py`，对照差异检查函数参数、默认值、令牌、资源和示例。确认公开 API 变化符合预期再使用 `--write` 更新 api/designkit.json。提取器针对本工程顶层 Dk 函数的声明格式，类型定义和运行时行为仍需查源码。
2. 把新增组件写入[组件选择](components.md)，更新受影响的页面示例、对照截图与设计意图。使用[长列表多选](../examples/SelectionPage.kt)、[账号偏好](../examples/AccountPreferences.kt)和[表单内容](../examples/SaveForm.kt)检查实际调用。
3. 在本地可信模板中运行 `python designkit/scripts/verify.py --compile --skill skills/android-designkit`。这会在 app 测试目录内生成临时 Kotlin 文件并调用 Gradle，结束后自动清理。离线缓存完整时可加 `--offline`。
4. 确认模板已提交后运行 `python skills/android-designkit/scripts/validate_skill.py --template designkit --sync`，更新兼容记录和 API 快照。提交前重复运行并去掉 `--sync`。仅检查发行包时省略两个选项。源码版本不同仍以目标的真实接口为准。
5. 运行[任务评测](../evals/tasks.json)，比较实际产物、操作流程和编译结果。交付时分别记录通过项、差异和未验证设备。安装命令看 README。

快照保存的是可供检索的签名和令牌。检查脚本会将快照与模板清单、组件索引、文件链接和截图逐项比对。更新标题或来源版本不会自动证明视觉一致性。

评测时只给执行者任务和工作区，完成后再按每条 checks 核对。每项有可复查证据计 1 分，缺少证据记为未测。单个场景满分 3 分，建议至少 2 分并且没有阻断性缺陷。编译失败、引用不存在的 API、破坏业务功能或关键路径无法操作都需要修正。脚本只校验任务结构，不会代替人工或独立执行评测。

在技能根目录运行 `python scripts/package_skill.py android-designkit.zip` 可生成独立安装包。目标文件需要尚未使用。脚本只包含技能资源，在临时目录解压后验证。GitHub Actions 按 compatibility.json 指定的模板提交复测，打包前会编译示例。
