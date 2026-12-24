---
title: "Argus · 快速、現代、資訊豐富的 Windows 工作管理員"
description: "Argus 是開放原始碼的 Windows 工作管理員：GPU 繪製的原生介面、隨螢幕更新率移動的折線、連接埠、檔案使用狀況、各處理程序磁碟 I/O、磁碟健康，以及 30 天的歷程記錄。"
url: "https://argustask.com/zh-TW/"
---

# 快速、現代、 資訊豐富的 Windows 工作管理員

可取代工作管理員 `Ctrl` `Shift` `Esc`即可開啟 Argus

Argus 以 Rust 直接讀取 Windows 原生介面，由 GPU 繪製視窗。處理程序、效能、服務、啟動項目、網路連線與檔案使用狀況，集中於同一個流暢的視窗。

[下載 Windows 版](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [免安裝版與總和檢查碼](https://argustask.com/argus/zh-TW/download/)

[**v0.9.2** 發布於 2026年12月21日 · 更新內容](https://argustask.com/zh-TW/changelog/#v0.9.2)

Windows 10 / 11 · x64 · ARM64 · 安裝版 15.3 MiB · 開放原始碼 · AGPL-3.0

贊助商 [成為贊助商 →](mailto:contact@argustask.com)

[Real official LLM APIs, clear pricing.](https://zhenapi.ai/p/argus)

## 介面示範

- ![處理程序頁從依應用程式檢視切換到處理程序樹，再搜尋 code，篩選出 Visual Studio Code 及其子處理程序](https://argustask.com/assets/feature-stills/processes-zh-TW-light.svg)![處理程序頁從依應用程式檢視切換到處理程序樹，再搜尋 code，篩選出 Visual Studio Code 及其子處理程序](https://argustask.com/assets/feature-stills/processes-zh-TW-dark.svg)
  **處理程序**：依應用程式、處理程序樹、清單或分佈檢視，支援搜尋、排序與結束處理程序樹；可多選批次結束或調整優先順序與 CPU 核心，支援處理程序檢查（控制代碼、模組、執行緒），並在名稱旁標出 32 位元、未簽署、沒有回應與疑似資源洩漏的程式。
- ![效能頁顯示 CPU 使用率、速度、溫度與功耗，以及每個效能核心與效率核心的折線](https://argustask.com/assets/feature-stills/performance-zh-TW-light.svg)![效能頁顯示 CPU 使用率、速度、溫度與功耗，以及每個效能核心與效率核心的折線](https://argustask.com/assets/feature-stills/performance-zh-TW-dark.svg)
  **效能**：CPU 各核心、時脈、溫度與功耗，網路速率，以及記憶體、磁碟（SMART）與顯示卡詳細資料
- ![在歷程記錄頁的時間範圍清單中選擇 3 天，再先後按一下折線上的兩個時段，下方列出各時段最忙碌的處理程序](https://argustask.com/assets/feature-stills/history-zh-TW-light.svg)![在歷程記錄頁的時間範圍清單中選擇 3 天，再先後按一下折線上的兩個時段，下方列出各時段最忙碌的處理程序](https://argustask.com/assets/feature-stills/history-zh-TW-dark.svg)
  **歷程記錄**：選擇時間範圍後按一下折線上的任意時刻，檢視當時最忙碌的處理程序
- ![將試算表檔案拖放至視窗後，對話方塊列出使用它的 Excel 與檔案總管，並結束其中一個處理程序](https://argustask.com/assets/feature-stills/files-zh-TW-light.svg)![將試算表檔案拖放至視窗後，對話方塊列出使用它的 Excel 與檔案總管，並結束其中一個處理程序](https://argustask.com/assets/feature-stills/files-zh-TW-dark.svg)
  **檔案使用狀況**：將檔案或資料夾拖放至視窗，列出使用它的處理程序
- ![以滑鼠右鍵按一下 HandBrake，將優先順序設為低，再開啟效率模式](https://argustask.com/assets/feature-stills/rules-zh-TW-light.svg)![以滑鼠右鍵按一下 HandBrake，將優先順序設為低，再開啟效率模式](https://argustask.com/assets/feature-stills/rules-zh-TW-dark.svg)
  **快顯功能表**：設定優先順序、開啟效率模式，或新增規則於每次啟動時套用
- ![在連線頁搜尋 8080，找到接聽與連線該連接埠的處理程序，並中斷連線](https://argustask.com/assets/feature-stills/ports-zh-TW-light.svg)![在連線頁搜尋 8080，找到接聽與連線該連接埠的處理程序，並中斷連線](https://argustask.com/assets/feature-stills/ports-zh-TW-dark.svg)
  **連線與連接埠**：依連接埠尋找連線及所屬處理程序，可直接中斷

將手機轉為橫向以查看完整桌面

- GitHub 星標 **35k** 截至 12月24日
- 下載次數 **445,247** GitHub Releases 累計
- 正式版本 **14** 始於 10月16日
- 提交次數 **20** 始於 12月22日

專為排查問題而設計。從按一下到畫面出現只需數十毫秒，折線隨螢幕更新率移動；連接埠、檔案使用狀況、各處理程序磁碟 I/O、磁碟健康與30 天歷程，均可在同一處查看。

## 快速

從按一下到目標畫面出現，Argus 所需時間為工作管理員的一小部分。依 PID 排序：52 毫秒，對照 871 毫秒。

AMD Ryzen 9 9950X，測量期間 CPU 使用率約 12%

中位耗時：從滑鼠按一下（冷啟動從啟動程式）開始，到視窗完整顯示目標內容為止。[原始資料](https://argustask.com/benchmarks/windows-interaction.json)

## 現代

GPU 繪製的原生視窗，跟上螢幕的每一影格。外觀、強調色與佈景主題跟隨 Windows。

### 連續移動的折線

同一段實測負載的兩種畫法：Argus 按螢幕更新率平移折線，工作管理員每次重新整理移動一格。

### 跟隨系統強調色

Windows 11 使用雲母材質。選取強調色後，上方視窗會隨之變更。

### 隨時呼出，隨時隱藏

全域快速鍵可變更或停用。隱藏至系統匣後，視窗停止繪製；取樣、歷程記錄與規則繼續執行。

### 從擷取到繪製皆為原生

介面使用 Rust 與 GPUI Kit。處理程序及硬體資料直接來自 NT 與 Win32 介面；Direct3D 11 負責繪製，DirectComposition 負責合成。

## 資訊豐富

集中顯示工作管理員需另開工具或未提供的資訊。下表列出兩者有差異的項目。

| 排查需求 | Argus | 工作管理員 |
| --- | --- | --- |
| 查詢使用連接埠的處理程序 | 連線頁列出 TCP 與 UDP 端點，可依連接埠精確搜尋及中斷連線 | 需使用資源監視器或命令列 |
| 查詢使用檔案的處理程序 | 拖放檔案或資料夾至視窗，即可查詢並結束使用它的處理程序 | 需使用資源監視器 |
| 父子處理程序關係 | 處理程序樹檢視 | 僅依應用程式分組 |
| 磁碟讀取與寫入 | 各處理程序分別顯示讀取、寫入及 I/O 速率 | 磁碟欄僅顯示合計值 |
| 磁碟健康與壽命 | 磁碟詳細資料頁顯示健康狀態、剩餘壽命、溫度與 SMART 屬性 | 僅顯示型號、容量與讀寫速率 |
| 回看昨天的高負載時刻 | 預設保留 30 天折線，可查看任意時刻或時段最忙碌的處理程序 | 應用程式歷程記錄僅顯示累計值 |
| 優先順序與效率模式 | 儲存為規則，在程式每次啟動時自動套用 | 僅套用至目前執行的處理程序 |
| 變更服務的啟動類型 | 可在服務頁直接改為自動、手動或已停用 | 需使用「服務」主控台 |
| CPU 溫度與功耗 | 選用核心感測器可讀取封裝溫度、功耗與各核心數值 | 未提供 |
| 效能核心與效率核心 | 多核心檢視可依 P 核心與 E 核心篩選，並顯示各自時脈 | 邏輯處理器未區分核心類型 |
| GPU 功耗與時脈 | 效能頁顯示 GPU 功耗、核心與記憶體時脈，以及各引擎的使用率 | 僅顯示使用率、記憶體與溫度 |
| 電池健康度 | 效能頁顯示健康度、循環次數、設計容量與充放電功率 | 未提供 |

## AI 存取

本機的 AI 用戶端可透過 MCP 唯讀查詢處理程序、效能、歷程記錄、服務與啟動項目。 預設關閉，不開放網路連接埠，無法結束處理程序或變更設定。

### 唯讀，僅限本機

- **唯讀**
  可查詢處理程序、效能、歷程記錄、服務與啟動項目；無法結束處理程序，也無法變更服務、啟動項目或設定。
- **僅限本機**
  透過具名管道通訊，只回應同一 Windows 使用者、未在沙箱中執行的程式；不開放網路連接埠。
- **預設關閉**
  在「設定 → AI 存取」中開啟；存取狀態卡片顯示最近一次查詢的用戶端與時間。
- **不提供**
  命令列、帳戶名稱、網路連線與位址、序號、磁碟詳細資料與 SMART 資料。路徑中的使用者資料夾以環境變數代替。

AI 用戶端可能將查詢結果傳送給其使用的模型服務，開啟前請確認該用戶端的隱私權規範。[Guide](https://argustask.com/docs/guide/settings/ai-access/)

### 在 AI 用戶端中新增 Argus

在設定中開啟 AI 存取後，將指令傳送給可執行命令或編輯檔案的 AI 用戶端，由其寫入自身的 MCP 設定；也可手動新增設定。

請將 Argus 新增為本機的 MCP 伺服器（名稱 argus，傳輸方式 stdio，命令 \`C:\\Program Files\\Argus\\argus.exe\`，參數 \`--mcp\`），寫入目前 AI 用戶端的 MCP 設定，並說明如何重新載入使其生效。

程式路徑以設定頁卡片中顯示的為準；免安裝版為程式所在位置。

## 持續改進

自 2026年10月16日 首次發布以來，已發行 14 個版本。每項變更均記錄於更新記錄。

1. [v0.9.2](https://argustask.com/argus/zh-TW/changelog/#v0.9.2) 2026年12月21日
   最新
   v0.9.2 新增處理程序名稱旁的標記、數位簽章驗證、處理程序頁的「分佈」檢視與工作列監控的「雙排曲線」樣式，並改善了滑鼠滾輪與觸控板的捲動手感。本版還降低了部分主機板開啟核心感測器後系統凍結的風險，並修正了多種工作列配置下工作列監控的位置。使用特殊權限服務或 AI 存取時，請先閱讀「升級提示」。
   - 處理程序名稱旁的標記
   - 歷程記錄與處理程序觀察中的標記
   - 數位簽章驗證
   - 分佈檢視
   - 捲動與觸控板手勢
   - 歷程記錄頁的鍵盤操作
   新功能 16 · 修正 19
2. [v0.9.1](https://argustask.com/argus/zh-TW/changelog/#v0.9.1) 2026年12月17日
   工作列監控與新版工作列：較新的 Windows 11 把通知圖示與時鐘放進了工作列按鈕所在的區域。
   - 工作列監控與新版工作列
   - 工作列監控時有時無
   - 系統管理員執行與免安裝版
   - 介面偏好儲存
   修正 4
3. [v0.9.0](https://argustask.com/argus/zh-TW/changelog/#v0.9.0) 2026年12月17日
   v0.9.0 在效能頁新增記憶體與 GPU 詳細資料，可依插槽比較記憶體參數、查看即時記憶體時序與溫度，以及顯示卡感測器、功耗曲線、限頻時長與 PCIe 連結。磁碟詳細資料支援讀取 USB 連線模式與部分 USB 外接盒中 NVMe 硬碟的健康資訊。處理程序頁新增處理程序檢查視窗、混合架構處理器的 CPU 核心（CPU 集）設定、關注的處理程序、瀏覽器子處理程序工作描述，並在「依應用程式」檢視中列出工作列視窗。 本版還支援設定頁與元件頁搜尋、設定檔匯入與匯出、隱藏系統匣圖示、工作列監控偏移與拖曳調整位置、監控字重與自訂配色，新增更多監控讀數與閾值，並加入土耳其文、巴西葡萄牙文、希伯來文、烏克蘭文與阿拉伯文介面（希伯來文與阿拉伯文採用由右至左鏡像配置）。歷程記錄與處理程序觀察改用新的欄式壓縮格式，磁碟與記憶體使用量大幅降低，查詢更快。 使用特殊權限服務或需與舊版共用歷程資料夾時，請先閱讀「升級提示」。各項功能的詳細用法可前往文件網站（簡體中文）查看。
   - 記憶體詳細資料
   - GPU 詳細資料
   - USB 與外接磁碟詳細資料
   - Intel 與主機板感測器
   - 效能頁裝置名稱
   - 處理程序檢查
   新功能 23 · 效能 6 · 修正 22

[完整更新記錄](https://argustask.com/argus/zh-TW/changelog/) [GitHub Releases](https://github.com/Ray-lea/Argus/releases)

## 開放原始碼

Argus 以 AGPL-3.0 授權在 GitHub 公開開發。程式碼、問題及發行記錄皆公開，歡迎意見反應與貢獻。

[Ray-lea / Argus](https://github.com/Ray-lea/Argus) 快速、現代、資訊豐富的 Windows 工作管理員

- 34,831 個星標
- 1,136 次分支複製
- AGPL-3.0

- Rust
- GPUI
- Direct3D 11
- NT API
- Windows 11

[在 GitHub 加上星標](https://github.com/Ray-lea/Argus) [建立分支複本](https://github.com/Ray-lea/Argus/fork)

### 持續開發

自 12月22日 開始開發以來，已提交 20 次。

12月22日 12月23日

### 從原始碼建置

需要 Visual Studio C++ Build Tools、stable MSVC Rust、Node.js 與 pnpm。

```
git clone https://github.com/Ray-lea/Argus.git
cd Argus
rustup override set stable-x86_64-pc-windows-msvc
pnpm install
start.bat build
# 產生 target\release\argus.exe
```

[Development guide](https://argustask.com/docs/development/)

### 交流與意見反應

- [**官方 Discord 伺服器** 提問交流、意見反應與分享使用心得](https://discord.gg/DUJzvrTNDq)
- [**Telegram 頻道** 取得版本更新與專案動態](https://t.me/argustask)
- [**GitHub 問題回報** 回報缺陷或提出功能建議](https://github.com/Ray-lea/Argus/issues/new/choose)
- [**安全回報** 私下回報安全漏洞](https://argustask.com/argus/zh-TW/security/)

**Argus**專案支持 & 特別致謝 [bronyaicu](https://github.com/bronyaicu)

Argus 的持續開發得益於這份支持，謹致謝忱。

## 常見問題

**Argus 可取代 Windows 工作管理員嗎？**

可以。在「設定 → 權限」開啟取代後，Ctrl+Shift+Esc、工作列功能表與 taskmgr 都會開啟 Argus。此功能需要選用的特殊權限服務與一次系統管理員授權；關閉後還原工作管理員。

[詳細說明](https://argustask.com/en/docs/architecture/task-manager/)

**開啟取代後，安全性軟體為什麼提示風險？**

取代功能透過 IFEO 的 Debugger 值把 taskmgr.exe 的啟動交給 Argus，部分惡意程式也使用這個機制，因此卡巴斯基、Malwarebytes 等可能回報該登錄值。依檔案或資料夾新增的排除項目不涵蓋這類偵測。可向廠商回報誤判，或在「設定 → 權限」還原 Windows 工作管理員，改用全域快速鍵（預設 Ctrl+Alt+Esc）開啟 Argus。

[詳細說明](https://argustask.com/en/docs/guide/settings/task-manager/#antivirus-interference)

**是否需要以系統管理員身分執行？**

標準權限即可查看處理程序與資源使用量。選用的特殊權限服務負責需要額外權限的操作與資料擷取，包括控制服務及擷取各處理程序的網路流量。安裝服務需要系統管理員授權，介面可維持標準權限。

[詳細說明](https://argustask.com/en/docs/guide/settings/permissions/)

**支援哪些 Windows 版本？**

Windows 10 22H2（組建 19045）及更新版本，包含 Windows 11，支援 x64 與 ARM64 架構；需要支援 DirectX 11 的圖形裝置與驅動程式。

[詳細說明](https://argustask.com/en/docs/guide/hardware-data/#system-compatibility)

**常駐執行會使用多少資源？**

常駐系統匣與最小化狀態預設每 5 秒取樣一次，隱藏較久後自動釋放介面快取，閒置資源佔用極低。開啟桌面監控或工作列監控時，取樣跟隨前景更新頻率。

[詳細說明](https://argustask.com/en/docs/guide/resident-mode/)

**為何未顯示 CPU 溫度？**

Windows 未直接提供處理器溫度。在「設定 → 權限」開啟核心感測器後，Argus 透過特殊權限服務與已簽署的 PawnIO 驅動程式讀取溫度、功耗及各核心數值。

[詳細說明](https://argustask.com/en/docs/guide/hardware-data/)

**AI 用戶端能讀取哪些資料？**

開啟「設定 → AI 存取」後，僅可唯讀查詢處理程序、效能、歷程記錄、服務與啟動項目。命令列、帳戶名稱、網路連線與 SMART 等敏感欄位不會提供，完整清單見使用說明。

[詳細說明](https://argustask.com/en/docs/guide/settings/ai-access/)

**Argus 是否會上傳資料？**

處理程序清單、歷程記錄與設定保留於本機。Argus 未內建使用遙測、廣告追蹤或自動當機回報。網路存取用於更新檢查與下載、按需下載 PawnIO，以及主動開啟的外部連結。更新檢查可在設定中改為手動。開啟 AI 存取後，AI 用戶端讀取的資料是否上傳，取決於該用戶端。

[詳細說明](https://argustask.com/argus/zh-TW/privacy/)

**安裝版或免安裝版如何選擇？**

需要應用程式內更新與開始功能表捷徑請選安裝版，只需單一執行檔請選免安裝版（手動更新）；兩者共用設定與歷程資料。

[詳細說明](https://argustask.com/argus/zh-TW/download/)

**安裝到其他位置後，為什麼 Program Files 中仍有 Argus 的資料夾？**

特殊權限服務、「以系統管理員身分執行」與核心感測器的程式不需每次確認，即以 SYSTEM 或系統管理員身分執行，因此無論 Argus 安裝在哪裡，這些檔案都存放在只有系統管理員能修改的 Program Files，僅在開啟這些功能後建立。

[詳細說明](https://argustask.com/en/docs/guide/settings/permissions/)

## 取得 Argus

免費且開放原始碼。安裝版於背景下載更新，安裝前驗證簽章。

[下載安裝版](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [免安裝版與總和檢查碼](https://argustask.com/argus/zh-TW/download/)

v0.9.2 · Windows 10 22H2（組建 19045）及更新版本（含 Windows 11），支援 x64 與 ARM64 架構 · [Documentation](https://argustask.com/docs/)
