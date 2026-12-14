<p align="center">
  <img src="./src/main/resources/images/logo.png" width="120"/>
</p>
<h2 align="center">网络端口管理工具</h2>

<p align="center">
  一个轻量、高效、现代化的端口监控与进程管理工具
</p>
<p align="center">
  <img src="https://img.shields.io/badge/java-25%2B-orange"/>
  <img src="https://img.shields.io/badge/javafx-25%2B-blue"/>
  <img src="https://img.shields.io/badge/platform-Windows%20%7C%20Mac%20%7C%20Linux-green"/>
</p>

---

## 🚀 项目简介

**网络端口管理工具（network-port-tools）** 是一款基于 JavaFX 开发的跨平台桌面应用，  
用于帮助开发者、运维人员快速查看系统端口占用情况，并对进程进行高效管理。

在日常开发中，经常会遇到：

* ❓ 端口被占用却不知道是谁
* ❓ 服务启动失败（Address already in use）
* ❓ 查端口需要频繁使用命令行

👉 本工具通过 **可视化界面 + 实时数据 + 一键操作**，  
让端口管理变得简单直观。

---

## ⚠️ 为什么需要它

常见痛点：

* 🔥 端口被占用却找不到进程
* 🧩 `netstat / lsof` 命令繁琐
* 🐢 手动排查效率低
* 💣 杀错进程导致系统异常

👉 一个可视化工具，可以节省你大量时间。

---

## 🔗 项目地址

**Gitee 地址：** https://gitee.com/aevorineon/network-port-tools

**Github 地址：** https://github.com/aevorineon/network-port-tools

---

## :star::star::star: Star

如果这个工具帮你节省了哪怕 1 分钟排查时间：

👉 请给个 **Star ⭐**

你的支持会让项目持续迭代优化，也欢迎：

* 提 Issue 🐛
* 提 PR 🚀
* 一起完善功能 💡

---

## :dash::dash::dash: 下载安装

可以在 Github Releases 下载：

每个平台最多提供两个包，均内置 Java 运行时，无需额外安装 Java。

| 平台 | 架构 | 格式 |
| --- | --- | --- |
| Windows | x64 | 完整镜像 ZIP、EXE 安装程序 |
| macOS | Intel x64、Apple Silicon arm64 | 各一个 DMG |
| Linux | x64 | DEB（Debian/Ubuntu）、RPM（Fedora/RHEL 系） |

### 下载与安装

从 [GitHub Releases](https://github.com/aevorineon/network-port-tools/releases) 下载与系统及 CPU 架构对应的包。

- Windows：双击 EXE 安装；或将 ZIP 完整解压到独立目录，运行 `network-port-tools.exe`。
- macOS：打开对应架构的 DMG，将 `network-port-tools.app` 拖入应用目录。当前包未进行 Apple 公证，需要按系统提示确认来源。
- Linux：Debian/Ubuntu 使用 DEB，Fedora/RHEL 系使用 RPM，两者不能通用。

请让解压版所在目录保持可写，以便后续自动更新替换文件。2.0.0 的历史安装包仍可从旧 Release 下载。

## ✨ 核心功能

### 🔍 端口监控

- 实时查看系统端口占用情况
- 支持 TCP / UDP
- 显示进程名称 + PID


### ⚡ 智能搜索

- 支持端口 / 进程名 / PID 搜索
- 实时过滤
- 快速定位问题进程


### 🎯 端口扫描

- 指定端口范围扫描
- 快速检测开放端口
- 支持批量分析

### 💀 进程管理

- 一键终止占用端口的进程
- 批量终止（多选）
- 安全提示避免误操作

### 📊 数据操作
- 复制端口信息
- 导出 CSV
- 批量处理

### ⌨ 快捷键支持
- Ctrl + R 刷新
- Ctrl + F 搜索
- Ctrl + A 全选
- Delete 终止进程

## 🧠 设计理念

> 提高效率，而不是增加负担

本工具强调：

- ✅ 极简操作（减少命令行依赖）
- ✅ 快速定位问题
- ✅ 安全可控（避免误杀系统进程）


## 🛠 技术栈

- Java 25
- JavaFX 25
- AtlantaFX（现代 UI）
- Ikonli 图标库
- Hutool 工具库
- SLF4J + Logback

## 🛫️ 起飞
功能 截图
![截图](./doc/img.png)

## 📌 注意事项
- ⚠ 某些进程需要 管理员权限 才能终止
- ⚠ 请勿终止系统关键进程
- ⚠ 大范围端口扫描可能较慢

## ❤️ 支持
如果你觉得这个项目对你有帮助：
👉 点个 Star ⭐ 支持一下作者！


## 📄 License
Apache License 2.0

## 自动更新与版本发布（2.0.1 起）

本项目使用 `io.github.lxwise:fx-updater:3.0.0-SNAPSHOT`，依赖通过 POM 中的 Sonatype 快照仓库解析。
启动后自动检查 GitHub Releases；底部快捷键提示栏最右侧的升级图标可随时手动检查，并显示检查结果、更新说明和下载进度。
原生安装版匹配相同格式的安装包，解压版匹配完整镜像 ZIP。安装前请结束正在执行的命令，升级成功后框架自动重启并清理旧文件。

2.0.0 没有更新器，需要先从 [GitHub Releases](https://github.com/aevorineon/network-port-tools/releases) 手动安装 2.0.1，之后才支持应用内更新。

| 文件 | 用途 | 下一次发布时需要修改什么 |
| --- | --- | --- |
| `pom.xml` | 业务版本、v3 快照依赖及打包插件 | 将业务 `version` 改为新版本，例如 `2.0.2` |
| `src/main/resources/fx-updater.properties` | 客户端身份、版本、安装类型和 GitHub 更新来源 | 同一仓库通常不用改；版本和安装类型由 Maven 自动填充 |
| `release-draft.properties` | 所有平台的发布包和唯一一份更新说明 | 更新 `notes`；包名、版本和 tag 中的占位符自动替换 |
| `.github/scripts/release.py` | 校验版本、调用 SDK 打 ZIP、计算摘要并生成清单 | 一般不用改；新增平台或格式时调整 |
| `.github/workflows/release.yml` | 使用既有 `mvn jfx:package` 构建和发布全部平台 | 一般不用改 |

发布步骤：

1. 修改 POM 业务版本和 `release-draft.properties` 的 `notes`。说明用 `\n` 换行，不维护单独的说明文件。
2. 提交并推送代码，再创建对应标签，例如 `git tag v2.0.2`、`git push origin v2.0.2`。
3. GitHub Actions 仅构建六个包：Windows x64 ZIP/EXE、macOS arm64/x64 DMG、Linux x64 DEB/RPM。除 Windows 外不发布完整镜像 ZIP，也不构建 MSI。
4. 全部包成功后，统一生成 `update.properties` 和 `SHA256SUMS`，上传到草稿 Release，最后公开为最新版本；中途构建失败不会暴露不完整的更新清单。

客户端固定读取 `https://github.com/aevorineon/network-port-tools/releases/latest/download/update.properties`，清单中的 tag 将下载固定到同一次发布。
本地打包继续使用 `mvn jfx:package`（默认完整镜像），或显式传入 `-DAPP_TYPE=exe` / `dmg` / `deb` / `rpm`。
macOS 发布包未配置 Apple 开发者证书和公证；macOS/Windows/Linux 的原生安装权限仍由系统处理。


### v2.0.2 与后续版本发布时修改哪些文件

本次 2.0.2 修复首次检查更新的响应、权限不足时的进程终止及结果误判，调整终止按钮颜色，新增 16 项常用诊断命令。
权限不足时会弹出系统授权窗口；取消授权或受保护的系统进程仍会显示失败原因，不会伪报成功。预设命令参数经过校验，自定义命令保留原始 Shell 用法。

常规发布只需修改以下两个文件：

1. `pom.xml`：将项目顶层 `version` 改为新业务版本。本次为 `2.0.2`，不是修改框架依赖版本。
2. `release-draft.properties`：更新 `notes`，按需调整 `mandatory` 和 `minimumVersion`。版本、tag、附件名中的 `${project.version}` 自动替换。

随后提交代码并推送 `v2.0.2` 标签。无需手写 `update.properties` 或摘要，也无需修改客户端版本配置、Application、FXML、发布脚本或流水线。只有新增平台/包类型或迁移仓库时才需要调整这些文件。
客户端 `fx-updater.properties` 的 `app.version`、`app.package` 由 Maven 写入；GitHub Release 的说明直接读取草稿中的 notes，不单独维护说明文件。
