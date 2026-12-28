---
title: "隐私政策 · Argus"
description: "Argus 的本地数据存储、更新请求与网络连接。"
url: "https://argustask.com/privacy/"
---

# 隐私政策

Argus 的本地数据存储、更新请求与网络连接。

Argus 在本机处理进程、硬件、网络连接与资源占用数据，设置、历史记录（默认保留 30 天）、程序文件的数字签名校验结果和诊断日志保存在本机。Argus 不内置使用行为遥测、广告追踪或自动崩溃上报，也不会自动上传进程列表、命令行、账户名、文件内容或历史记录。

### 联网功能与控制

| 功能 | 何时联网、访问对象与发送内容 | 控制方式 |
| --- | --- | --- |
| 检查与下载更新 | 自动检查默认开启，启动约 1 分钟后检查，此后每天一次，失败约 6 小时后重试。安装版自动下载更新。自动线路在 GitHub Releases 及其文件分发域名与 Cloudflare 托管的官方镜像（`update.argustask.com` 和 `dl.argustask.com`）之间优先使用近期成功的线路。两者可能同时收到请求，失败后依次尝试配置的代理和内置代理 `gh-proxy.com`、`gh-proxy.org`。0.9.2 及更早版本还会尝试已停用的 `ghfast.top`。选择“仅使用官方镜像”后，应用内更新请求只发往镜像。接收方可获知 IP 地址、请求时间、资源地址（含更新通道、版本或语言）、`Argus/<版本>` User-Agent 及续传字节范围。线路记录和未完成的下载保存在本机。 | 在“设置 → 更新”关闭“自动检查更新”后，仅手动检查触发新的检查；已有下载可能继续完成。选择“下载线路 → 仅连接 GitHub”可停用代理回退，也可指定代理。免安装版同样检查版本，下载由“前往下载”打开浏览器完成。 |
| 安装或升级 PawnIO | 手动开启内核传感器并授权安装或升级驱动时，根据需要从 PawnIO 官方 GitHub Releases 及其文件分发域名下载安装包；接收请求的服务可获知 IP 地址、请求时间、文件地址和 Argus 版本。 | 内核传感器为可选功能；保持关闭即可避免此下载。恢复已保存的设置不会自动下载安装驱动。 |
| 外部链接与反馈 | 单击项目主页、发布页、PawnIO 官网、QQ 群、Discord 服务器或 Telegram 频道链接时，由浏览器或相应应用访问该服务。提交 Issue、群消息、日志或截图时，接收方获得主动提交的内容及相应账号信息。从硬件适配报告打开 GitHub 表单时，网址含标题与硬件特征码，部分标题包含处理器名称。 | 由用户打开链接、选择附件并提交。日志可能包含系统与硬件信息，以及与故障有关的实际路径（含用户目录名称）；提交前可检查并删去敏感内容。硬件适配报告含硬件型号与 BIOS 版本，不含序列号、账户名和路径。未适配的 AMD 扩展传感器另含该版本的原始采样数据、对照读数、采样时间差与功耗计量间隔，可在复制前清空采样。未适配的磁盘另含 SMART 属性，如通电时间与累计写入量。报告全文在复制前显示，由用户自行粘贴。公开 Issue 及其附件可被其他人查看。 |

AI 访问默认关闭。开启后，本机同一 Windows 用户的 AI 客户端可只读查询进程、性能、历史记录、服务与启动项数据；Argus 不提供命令行、账户名、网络连接与地址。AI 客户端可能把读取的数据发送给其使用的模型服务，适用该客户端的隐私规则。详见 [AI 访问](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/ai-access.md)。

官网、文档和下载文件由 Cloudflare 托管。访问时，Cloudflare 可处理 IP 地址、请求时间、资源路径和浏览器或客户端标识。文档搜索在浏览器本地执行。通过域名邮箱发送的来信由 Cloudflare 转交维护者。详见 [Cloudflare 隐私政策](https://www.cloudflare.com/privacypolicy/)。

Argus 服务器从 GitHub 获取项目的公开统计数据。浏览器向 Argus 读取统计数据时不附带 Cookie 或来源页面地址。官方下载镜像按文件统计整包下载请求次数，计数时不记录访客标识。

第三方服务按各自的隐私规则处理请求数据：

- GitHub 文件下载、PawnIO 安装包下载及 Issue 反馈：[GitHub 隐私声明](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)。
- `gh-proxy.com` 与目前跳转至该站的 `gh-proxy.org`：[GH-Proxy 隐私政策](https://gh-proxy.com/privacy)。自定义代理由其运营方公布隐私规则。代理服务由各自运营方管理，可通过“仅连接 GitHub”避免向更新代理发送请求。
- QQ 群与 QQ 服务：[腾讯产品隐私政策入口](https://www.tencent.com/zh-cn/policies/)中的 QQ 隐私保护指引。
- [Discord 隐私政策](https://discord.com/privacy)。
- Telegram 频道：[Telegram 隐私政策](https://telegram.org/privacy)。手动访问其他网站时，适用该网站公布的隐私政策。

操作说明见[更新设置](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/updates.md)和[内核传感器](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/kernel-sensors.md)。隐私问题可通过 [GitHub Issues](https://github.com/Ray-lea/Argus/issues) 联系维护者；涉及漏洞或敏感材料时使用[私密安全报告](https://github.com/Ray-lea/Argus/security/advisories/new)。
