---
title: "隱私權政策 · Argus"
description: "Argus 的資料儲存與更新服務連線方式。"
url: "https://argustask.com/zh-TW/privacy/"
---

# 隱私權政策

Argus 的資料儲存與更新服務連線方式。

Argus 在本機處理處理程序、硬體、網路連線與資源使用資訊。設定、歷程記錄（預設保留 30 天）、程式檔案的數位簽章驗證結果及診斷記錄均保留於裝置上。Argus 未內建使用遙測、廣告追蹤或自動當機回報，也不會自動上傳處理程序清單、命令列、帳戶名稱、檔案內容或歷程記錄。

### 網路功能與控制

| 功能 | 連線時機、接收方與傳送資料 | 控制方式 |
| --- | --- | --- |
| 更新檢查與下載 | 預設開啟自動檢查：啟動約 1 分鐘後檢查一次，之後每天檢查；失敗時約 6 小時後重試。Argus 從 GitHub Releases 及其資產分發網域請求清單與安裝程式，安裝版會自動下載新版本。支援官方鏡像的版本預設依序嘗試 GitHub、由 Cloudflare 託管的 update.argustask.com 與 dl.argustask.com，再嘗試設定的 Proxy 及內建 Proxy `gh-proxy.com`、`gh-proxy.org`、`ghfast.top`。接收請求的服務可取得 IP 位址、請求時間、資源 URL 與 `Argus/<version>` User-Agent；URL 可識別更新通道、下載版本或更新內容的語言。 | 關閉「設定 → 更新 → 自動檢查更新」後，後續改為手動檢查；已開始的下載可能繼續完成。「下載線路 → 僅連線 GitHub」可停用 Proxy 後備連線，也可選取 Proxy。免安裝版亦會檢查更新，並透過瀏覽器下載。 |
| 安裝或升級 PawnIO | 手動開啟核心感測器並授權安裝或升級驅動程式後，Argus 會從 PawnIO 官方 GitHub Releases 及資產分發網域下載所需安裝程式。接收請求的服務可取得 IP 位址、請求時間、檔案 URL 與 Argus 版本。 | 核心感測器為選用功能，維持關閉即可避免此下載。還原已儲存的設定不會自動下載或安裝驅動程式。 |
| 外部連結與意見反應 | 按一下專案、發行頁、PawnIO、QQ 群組、Discord 伺服器或 Telegram 頻道連結，會開啟瀏覽器或關聯應用程式。提交問題、群組訊息、記錄檔或擷圖，會將提交內容及相關帳戶資訊提供給接收方。從硬體支援報告開啟 GitHub 表單時，網址包含處理器名稱與硬體特徵碼，不包含報告。 | 外部連結、附件選取及內容提交均由使用者主動操作。記錄檔可能包含系統、硬體資訊及發生錯誤的路徑，包括使用者目錄名稱；提交前可檢查並移除敏感內容。硬體支援報告包含硬體型號、BIOS 版本與感測器原始資料，不含序號、帳戶名稱與路徑；尚未支援的磁碟另含 SMART 屬性，如通電時間與累計寫入量；全文在複製前顯示，由使用者自行貼上。公開問題及其附件可由其他人查看。 |

AI 存取預設關閉。開啟後，本機同一 Windows 使用者的 AI 用戶端可讀取處理程序、效能、歷程記錄、服務與啟動項目資料；Argus 不提供命令列、帳戶名稱、網路連線與位址。AI 用戶端可能將讀取的資料傳送給其使用的模型服務，適用該用戶端的隱私權規範。說明見 [AI 存取](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/ai-access.md)（簡體中文）。

官網、文件與下載由 Cloudflare 提供服務，可能處理 IP 位址、請求時間、資源路徑及瀏覽器或用戶端識別資訊。文件搜尋於瀏覽器內執行。Cloudflare 會將寄給專案的郵件轉寄給維護者。詳見 [Cloudflare 隱私權政策](https://www.cloudflare.com/privacypolicy/)。

官網頁面載入後，瀏覽器直接從 GitHub API 讀取專案的星標與分支複製數，GitHub 可得知 IP 位址、請求時間與瀏覽器識別資訊；請求不附帶 Cookie 與來源頁面位址。

第三方服務依各自的隱私權政策處理請求資料：

- GitHub 更新下載、PawnIO 安裝程式下載、官網的星標與分支複製數讀取及問題回報：[GitHub 隱私權聲明](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)。
- `gh-proxy.com` 及目前重新導向至該站的 `gh-proxy.org`：[GH-Proxy 隱私權政策](https://gh-proxy.com/privacy)。`ghfast.top` 的服務資訊見[營運方網站](https://ghfast.top/)；自訂 Proxy 由營運方公布隱私權政策，各服務由對應營運方管理。選取僅連線 GitHub 可避免向 Proxy 傳送更新請求。
- QQ 群組及 QQ 服務：適用[騰訊產品政策](https://www.tencent.com/zh-cn/policies/)所連結的 QQ 隱私保護指引。
- [Discord 隱私權政策](https://discord.com/privacy).
- Telegram 頻道：[Telegram 隱私權政策](https://telegram.org/privacy)。手動開啟的其他網站依其公布的隱私權政策處理資料。

操作說明見 [更新設定](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/updates.md) 與 [核心感測器](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/kernel-sensors.md)（簡體中文）。隱私權問題可透過 [GitHub 問題回報](https://github.com/Ray-lea/Argus/issues) 聯絡維護者；漏洞或敏感資料請透過 [私密安全回報](https://github.com/Ray-lea/Argus/security/advisories/new) 提交。
