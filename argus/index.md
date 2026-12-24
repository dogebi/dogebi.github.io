---
title: "Argus · 快速、现代、信息丰富的 Windows 任务管理器"
description: "Argus 是开源的 Windows 任务管理器：原生 GPU 绘制界面，曲线随刷新率流动，可查端口、文件占用、每进程磁盘读写、磁盘健康和最近 30 天的历史。"
url: "https://argustask.com/"
---

# 快速、现代、信息丰富的 Windows 任务管理器

可替换系统任务管理器 `Ctrl` `Shift` `Esc`即打开 Argus

Argus 用 Rust 直接读取 Windows 原生接口，界面由 GPU 绘制。进程、性能、服务、启动项、网络连接与文件占用，集中在一个流畅的窗口里。

[下载 Windows 版](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [免安装版与校验值](https://argustask.com/argus/download/)

[**v0.9.2** 发布于 2026年12月21日 · 查看更新内容](https://argustask.com/changelog/#v0.9.2)

Windows 10 / 11 · x64 · ARM64 · 安装版 15.3 MiB · 开源 · AGPL-3.0

赞助商 [成为赞助商 →](mailto:contact@argustask.com)

[官方满血大模型 API，透明计费永不过期](https://zhenapi.ai/p/argus)

## 界面演示

- ![进程页从按应用视图切换到进程树，再搜索 code，筛选出 Visual Studio Code 及其子进程](https://argustask.com/assets/feature-stills/processes-zh-CN-light.svg)![进程页从按应用视图切换到进程树，再搜索 code，筛选出 Visual Studio Code 及其子进程](https://argustask.com/assets/feature-stills/processes-zh-CN-dark.svg)
  **进程**：按应用、进程树、列表或分布查看，支持搜索、排序与结束进程树；可多选批量结束或调整优先级与 CPU 核心，支持进程检查（句柄、模块、线程），并在名称旁标出 32 位、未签名、未响应与疑似资源泄漏的程序。
- ![性能页显示 CPU 利用率、速度、温度与功耗，以及每个性能核与能效核的曲线](https://argustask.com/assets/feature-stills/performance-zh-CN-light.svg)![性能页显示 CPU 利用率、速度、温度与功耗，以及每个性能核与能效核的曲线](https://argustask.com/assets/feature-stills/performance-zh-CN-dark.svg)
  **性能**：CPU 每核心、频率、温度与功耗，网络速率，以及内存、磁盘（SMART）与显卡详情
- ![在历史页的时间范围列表中选择 3 天，再先后单击曲线上的两个时段，下方列出各时段最忙的进程](https://argustask.com/assets/feature-stills/history-zh-CN-light.svg)![在历史页的时间范围列表中选择 3 天，再先后单击曲线上的两个时段，下方列出各时段最忙的进程](https://argustask.com/assets/feature-stills/history-zh-CN-dark.svg)
  **历史回溯**：选择时间范围后单击曲线上的任意时刻，查看当时最忙的进程
- ![将表格文件拖入窗口后，对话框列出占用它的 Excel 与资源管理器，并结束其中一个进程](https://argustask.com/assets/feature-stills/files-zh-CN-light.svg)![将表格文件拖入窗口后，对话框列出占用它的 Excel 与资源管理器，并结束其中一个进程](https://argustask.com/assets/feature-stills/files-zh-CN-dark.svg)
  **文件占用**：将文件或文件夹拖入窗口，列出占用它的进程
- ![右键单击 HandBrake，将优先级设为低，再开启效率模式](https://argustask.com/assets/feature-stills/rules-zh-CN-light.svg)![右键单击 HandBrake，将优先级设为低，再开启效率模式](https://argustask.com/assets/feature-stills/rules-zh-CN-dark.svg)
  **右键调整**：设置优先级、开启效率模式，或添加规则在每次启动时应用
- ![在连接页搜索 8080，找到监听该端口与连接该端口的进程，并断开连接](https://argustask.com/assets/feature-stills/ports-zh-CN-light.svg)![在连接页搜索 8080，找到监听该端口与连接该端口的进程，并断开连接](https://argustask.com/assets/feature-stills/ports-zh-CN-dark.svg)
  **连接与端口**：按端口查找连接及所属进程，可直接断开

横屏查看完整的桌面预览

- GitHub 星标 **35k** 截至 12月24日
- 下载次数 **445,247** GitHub Releases 累计
- 正式版本 **14** 首个版本发布于 10月16日
- 提交次数 **20** 开发始于 12月22日

为排查而生的任务管理器。从单击到画面出现只需几十毫秒，曲线随屏幕刷新率流动；端口、文件占用、每进程磁盘读写、磁盘健康和最近 30 天的历史，均可在同一窗口查看。

## 快速

从单击到目标画面出现，Argus 只需要系统任务管理器的一小部分时间。按 PID 排序：52 毫秒对 871 毫秒。

AMD Ryzen 9 9950X，测量期间 CPU 占用约 12%

中位耗时：从鼠标单击（冷启动从启动程序）开始，到窗口完整显示目标内容为止。[原始数据](https://argustask.com/benchmarks/windows-interaction.json)

## 现代

原生界面由 GPU 绘制，跟上显示器的每一帧。外观、强调色与深浅主题跟随 Windows。

### 曲线连续流动

同一段实测负载的两种画法：Argus 按显示器的刷新率平移曲线，任务管理器每次刷新跳一格。

### 跟随系统强调色

Windows 11 上使用云母材质。选择一种强调色，上方窗口随之改变。

### 随时呼出，随时隐藏

全局快捷键可更改或停用。隐藏到托盘后窗口停止绘制，采样、历史记录与规则继续运行。

### 从采集到绘制都是原生

界面采用 Rust 与 GPUI Kit，进程与硬件数据直接来自 NT 与 Win32 接口，窗口由 Direct3D 11 绘制、DirectComposition 合成。

## 信息丰富

任务管理器需要另开工具或无法查看的信息。下表只列出两者不同的地方。

| 排查需求 | Argus | 任务管理器 |
| --- | --- | --- |
| 哪个进程占用了端口 | 连接页列出 TCP、UDP 端点，可按端口精确搜索、断开连接 | 无，需要资源监视器或命令行 |
| 哪个进程锁住了文件 | 把文件或文件夹拖进窗口即可查找，并可直接结束 | 无，需要资源监视器 |
| 进程的父子关系 | 进程树视图 | 仅按应用分组 |
| 磁盘读写分开看 | 每个进程分别显示读取、写入与 I/O 速率 | 进程页只有合计的“磁盘”列 |
| 磁盘健康与寿命 | 磁盘详情页显示健康状况、剩余寿命、温度与 SMART 属性 | 只有型号、容量与读写速率 |
| 回看昨天的高占用 | 默认保留 30 天的曲线，可查看任一时刻或时段占用最高的进程 | 应用历史仅有累计用量 |
| 优先级与效率模式 | 可保存为规则，程序每次启动时自动应用 | 仅对正在运行的进程生效 |
| 修改服务的启动类型 | 在服务页直接改为自动、手动或禁用 | 无，需要打开“服务”管理工具 |
| CPU 温度与功耗 | 封装温度、功耗与每核读数（可选内核传感器） | 不显示 |
| 性能核与能效核 | 多核视图按 P 核、E 核筛选，分别显示频率 | 逻辑处理器不区分核心类型 |
| 显卡功耗与频率 | 性能页显示显卡功耗、核心与显存频率，以及各引擎的占用 | 只有占用率、显存与温度 |
| 电池健康度 | 性能页显示健康度、循环次数、设计容量与充放电功率 | 不显示 |

## AI 访问

本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项。默认关闭，不开放网络端口，不能结束进程或更改设置。

### 只读，仅限本机

- **只读**
  可查询进程、性能、历史记录、服务与启动项；不能结束进程，也不能更改服务、启动项或设置。
- **仅限本机**
  经命名管道通信，只回答同一 Windows 用户、未在沙盒中运行的程序；不开放网络端口。
- **默认关闭**
  在“设置 → AI 访问”中开启；访问状态卡片显示最近一次查询的客户端与时间。
- **不提供**
  命令行、账户名、网络连接与地址、序列号、磁盘详情与 SMART 数据。路径中的用户文件夹以环境变量代替。

AI 客户端可能把查询结果发送给其使用的模型服务，开启前请确认该客户端的隐私规则。[使用说明](https://argustask.com/argus/docs/guide/settings/ai-access/)

### 在 AI 客户端中添加 Argus

在设置中开启 AI 访问后，把指令发给可执行命令或编辑文件的 AI 客户端，由其写入自身的 MCP 配置；也可手动添加配置。

请将 Argus 添加为本机的 MCP 服务器（名称 argus，传输方式 stdio，命令 \`C:\\Program Files\\Argus\\argus.exe\`，参数 \`--mcp\`），写入当前 AI 客户端的 MCP 配置，并说明如何重新加载使其生效。

程序路径以设置页卡片中显示的为准；免安装版为程序所在位置。

## 持续更新

自 2026年10月16日 发布首个版本以来，已发布 14 个正式版本。每个版本的变更均记录在更新日志中。

1. [v0.9.2](https://argustask.com/argus/changelog/#v0.9.2) 2026年12月21日
   最新
   v0.9.2 新增进程名称旁的标识、数字签名校验、进程页的“分布”视图与任务栏监控的“双排曲线”样式，并改善了滚轮与触控板的滚动手感。本版还降低了部分主板开启内核传感器后整机卡死的风险，并修复了多种任务栏布局下任务栏监控的位置。使用特权服务或 AI 访问时，请先阅读“升级提示”。
   - 进程名称旁的标识
   - 历史与进程观察中的标识
   - 数字签名校验
   - 分布视图
   - 滚动与触控板手势
   - 历史页的键盘操作
   新功能 16 · 修复 19
2. [v0.9.1](https://argustask.com/argus/changelog/#v0.9.1) 2026年12月17日
   任务栏监控与新版任务栏：较新的 Windows 11 把通知图标与时钟放进了任务栏按钮所在的区域。
   - 任务栏监控与新版任务栏
   - 任务栏监控时有时无
   - 管理员运行与免安装版
   - 界面偏好保存
   修复 4
3. [v0.9.0](https://argustask.com/argus/changelog/#v0.9.0) 2026年12月17日
   v0.9.0 在性能页新增内存与 GPU 详情，可按插槽对比内存参数、查看实时内存时序与温度，以及显卡传感器、功耗曲线、限频时长与 PCIe 链路。磁盘详情支持读取 USB 连接模式与部分 USB 硬盘盒中 NVMe 硬盘的健康信息。进程页新增进程检查窗口、混合架构处理器的 CPU 核心（CPU 集）设置、关注的进程、浏览器子进程任务描述，并在按应用视图中列出任务栏窗口。 本版还支持设置与组件页搜索、配置文件导入与导出、隐藏托盘图标、任务栏监控偏移与拖动调整位置、监控文字粗细与自定义配色，新增更多监控读数与阈值，并加入土耳其语、巴西葡萄牙语、希伯来语、乌克兰语与阿拉伯语界面（希伯来语与阿拉伯语采用从右到左镜像布局）。历史记录与进程观察改用新的列式压缩格式，磁盘与内存占用大幅降低，查询更快。 使用特权服务或需要与旧版共用历史目录时，请先阅读“升级提示”。各项功能的详细用法可前往文档站查看。
   - 内存详情
   - GPU 详情
   - USB 与外接磁盘详情
   - Intel 与主板传感器
   - 性能页设备名称
   - 进程检查
   新功能 23 · 性能 6 · 修复 22

[完整更新日志](https://argustask.com/argus/changelog/) [GitHub Releases](https://github.com/Ray-lea/Argus/releases)

## 开源

Argus 以 AGPL-3.0 许可在 GitHub 开源。代码、问题与发布记录全部公开，欢迎反馈与贡献。

[Ray-lea / Argus](https://github.com/Ray-lea/Argus) 快速、现代、信息丰富的 Windows 任务管理器

- 34,831 星标
- 1,136 复刻
- AGPL-3.0

- Rust
- GPUI
- Direct3D 11
- NT API
- Windows 11

[在 GitHub 上加星标](https://github.com/Ray-lea/Argus) [复刻](https://github.com/Ray-lea/Argus/fork)

### 持续开发

自 12月22日开始开发以来提交 20 次。

12月22日 12月23日

### 从源码构建

需要 Visual Studio C++ 生成工具、stable MSVC Rust、Node.js 与 pnpm。

```
git clone https://github.com/Ray-lea/Argus.git
cd Argus
rustup override set stable-x86_64-pc-windows-msvc
pnpm install
start.bat build
# 生成 target\release\argus.exe
```

[开发指南](https://argustask.com/argus/docs/development/)

### 交流与反馈

- [**QQ 群 453803497** 反馈问题、提出建议或交流使用心得](https://qm.qq.com/q/97YqJAQRNK)
- [**官方 Discord 服务器** 提问交流、反馈问题与分享使用心得](https://discord.gg/DUJzvrTNDq)
- [**Telegram 频道** 获取版本更新与项目动态](https://t.me/argustask)
- [**GitHub 问题** 报告缺陷或提出功能建议](https://github.com/Ray-lea/Argus/issues/new/choose)
- [**安全报告** 私下报告安全漏洞](https://argustask.com/argus/security/)

**Argus**项目支持 & 特别致谢 [bronyaicu](https://github.com/bronyaicu)

Argus 的持续开发得益于这份支持，谨致谢忱。

## 常见问题

**Argus 能替代系统任务管理器吗？**

可以。在“设置 → 权限”中开启替换后，Ctrl+Shift+Esc、任务栏菜单和运行 taskmgr 都会打开 Argus。该功能依赖可选的特权服务，需一次管理员授权；关闭后恢复系统任务管理器。

[详细说明](https://argustask.com/argus/docs/architecture/task-manager/)

**开启替换后，安全软件为什么提示风险？**

替换通过 IFEO 的 Debugger 值把 taskmgr.exe 的启动转给 Argus，部分恶意程序也使用这一机制，卡巴斯基、Malwarebytes 等因此可能报告该注册表值。按文件或文件夹添加的排除不覆盖这类检测。可向厂商提交误报，或在“设置 → 权限”中恢复 Windows 任务管理器，改用全局快捷键（默认 Ctrl+Alt+Esc）打开 Argus。

[详细说明](https://argustask.com/argus/docs/guide/settings/task-manager/#%E5%AE%89%E5%85%A8%E8%BD%AF%E4%BB%B6%E7%9A%84%E6%8B%A6%E6%88%AA)

**需要以管理员身份运行吗？**

标准权限下即可查看进程与资源占用。控制服务、统计每进程网络流量等需要额外权限的操作与采集可交由特权服务执行；安装服务需要管理员授权，界面可继续保持标准权限。

[详细说明](https://argustask.com/argus/docs/guide/settings/permissions/)

**支持哪些 Windows 版本？**

Windows 10 22H2（内部版本 19045）及以上版本，含 Windows 11，支持 x64 与 ARM64；需要支持 DirectX 11 的图形设备与驱动。

[详细说明](https://argustask.com/argus/docs/guide/hardware-data/#%E7%B3%BB%E7%BB%9F%E5%85%BC%E5%AE%B9%E8%8C%83%E5%9B%B4)

**常驻后台占用多少资源？**

托盘与最小化状态默认每 5 秒采样一次，并在隐藏较久后自动释放界面缓存，空闲占用极低。开启桌面监控或任务栏监控时，采样跟随前台刷新频率。

[详细说明](https://argustask.com/argus/docs/guide/resident-mode/)

**为什么看不到 CPU 温度？**

Windows 不直接提供处理器温度。在“设置 → 权限”开启内核传感器后，Argus 通过特权服务和签名的 PawnIO 驱动读取温度、功耗与每核读数。

[详细说明](https://argustask.com/argus/docs/guide/hardware-data/)

**AI 客户端能读取哪些数据？**

开启“设置 → AI 访问”后，仅可只读查询进程、性能、历史记录、服务与启动项。命令行、账户名、网络连接与 SMART 等敏感字段不会提供，完整清单见使用说明。

[详细说明](https://argustask.com/argus/docs/guide/settings/ai-access/)

**Argus 会上传数据吗？**

进程列表、历史记录和设置保存在本机。Argus 未内置使用遥测、广告追踪或自动崩溃上报。联网包括更新检查与下载、按需下载 PawnIO，以及主动打开的外部链接；更新检查可在设置中改为手动。开启 AI 访问后，AI 客户端读取的数据是否上传，取决于该客户端。

[详细说明](https://argustask.com/argus/privacy/)

**安装版和免安装版怎么选？**

需要应用内更新与开始菜单快捷方式选安装版，只需单个可执行文件选免安装版（手动更新）；两者共用设置和历史数据。

[详细说明](https://argustask.com/argus/download/)

**安装到其他位置后，为什么 Program Files 中仍有 Argus 的文件夹？**

特权服务、管理员运行与内核传感器的程序无需每次确认即以 SYSTEM 或管理员身份运行，因此无论 Argus 安装在哪里，它们的文件都放在只有管理员能修改的 Program Files，仅在开启这些功能后创建。

[详细说明](https://argustask.com/argus/docs/guide/settings/permissions/)

## 下载 Argus

免费开源。安装版在后台下载更新，安装前校验更新签名。

[下载安装版](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [免安装版与校验值](https://argustask.com/argus/download/)

v0.9.2 · Windows 10 22H2（内部版本 19045）及以上版本（含 Windows 11），支持 x64 与 ARM64 架构 · [使用文档](https://argustask.com/argus/docs/)
