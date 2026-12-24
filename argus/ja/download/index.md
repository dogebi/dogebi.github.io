---
title: "Windows 版 Argus をダウンロード"
description: "Windows x64 または ARM64 向けの Argus インストーラー版またはポータブル版をダウンロードし、動作環境、リリース ノート、SHA-256 チェックサムを確認できます。"
url: "https://argustask.com/ja/download/"
---

# Argus をダウンロード

無料・オープンソースの Windows タスク マネージャー。インストーラー版とポータブル版を用意しています。

- [v0.9.2](https://github.com/Ray-lea/Argus/releases/tag/v0.9.2)
- 公開日 2026年12月21日
- Windows 10 / 11 · x64 · ARM64
- AGPL-3.0

## インストーラー

推奨

- すべてのユーザー向けに Program Files へインストール
- スタートメニューに追加、Windows の設定からアンインストール
- アプリ内更新、バックグラウンドダウンロード

[インストーラーをダウンロード (x64) 15.3 MiB](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe)

Argus_0.9.2_x64-setup.exe

**SHA-256**

`4a8300aa0024393802b7b45d343e3532ed9e901860906a0e5ab1279aa2fbbb38`

[インストーラーをダウンロード (ARM64) 13.1 MiB](https://dl.argustask.com/v0.9.2/Argus_0.9.2_arm64-setup.exe)

Argus_0.9.2_arm64-setup.exe

**SHA-256**

`7f093c6cca01d2ad90fedd7d7747d1cec885ff68b370a531422f794ffde9d596`

## ポータブル版

- 単一の実行ファイル、インストール不要
- インストール版と設定・履歴を共有
- 新バージョンを通知、更新は手動

[ポータブル版をダウンロード (x64) 60.8 MiB](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64.exe)

Argus_0.9.2_x64.exe

**SHA-256**

`839be7cef06f5ce3321eb036329ff177396bd10995528fd63c2571c21d61eb1f`

[ポータブル版をダウンロード (ARM64) 54.8 MiB](https://dl.argustask.com/v0.9.2/Argus_0.9.2_arm64.exe)

Argus_0.9.2_arm64.exe

**SHA-256**

`0375369c7f4e1148324c49e0c0088f4eb6b1fd41f7a40bdb796fa14bdf45732b`

## インストール後

簡単な設定で、いつでもショートカットから開けます。

1. ### Argus を起動
   インストーラー版はインストール後に起動し、ポータブル版はそのまま実行します。
2. ### 初回設定を完了
   言語、外観、通知領域とショートカット、更新、任意の特権サービスを設定します。各手順はスキップできます。
3. ### いつでも開く
   Ctrl+Alt+Esc で表示・非表示を切り替えます。「設定 → 権限」で置き換えを有効にすると、Ctrl+Shift+Esc でも開けます。

## v0.9.2 更新内容

[更新履歴をすべて表示](https://argustask.com/argus/ja/changelog/#v0.9.2)

v0.9.2 では、プロセス名の横のマーク、デジタル署名の検証、プロセス ページの「分布」表示、タスク バー モニターの「2 段の曲線」スタイルを追加し、マウス ホイールとタッチパッドでのスクロールの操作感を改善しました。また、一部のマザーボードでカーネル センサーを有効にした後にシステムがフリーズするリスクを下げ、さまざまなタスク バーのレイアウトでのタスク バー モニターの位置を修正しました。特権サービスまたは AI アクセスを使用している場合は、先に「アップデート時の注意」をお読みください。

新機能 16 · 修正 19

### 過去のリリース

- [v0.9.1](https://argustask.com/argus/ja/changelog/#v0.9.1) 2026年12月17日
- [v0.9.0](https://argustask.com/argus/ja/changelog/#v0.9.0) 2026年12月17日
- [v0.8.0](https://argustask.com/argus/ja/changelog/#v0.8.0) 2026年12月7日
- [v0.7.0](https://argustask.com/argus/ja/changelog/#v0.7.0) 2026年11月27日
- [v0.6.0](https://argustask.com/argus/ja/changelog/#v0.6.0) 2026年11月23日
- [v0.5.0](https://argustask.com/argus/ja/changelog/#v0.5.0) 2026年11月12日
- [v0.4.0](https://argustask.com/argus/ja/changelog/#v0.4.0) 2026年11月6日
- [v0.3.4](https://argustask.com/argus/ja/changelog/#v0.3.4) 2026年10月26日
- [v0.3.3](https://argustask.com/argus/ja/changelog/#v0.3.3) 2026年10月26日
- [v0.3.2](https://argustask.com/argus/ja/changelog/#v0.3.2) 2026年10月23日
- [v0.3.1](https://argustask.com/argus/ja/changelog/#v0.3.1) 2026年10月23日 公開取り下げ
- [v0.3.0](https://argustask.com/argus/ja/changelog/#v0.3.0) 2026年10月22日
- [v0.2.0](https://argustask.com/argus/ja/changelog/#v0.2.0) 2026年10月18日
- [v0.1.0](https://argustask.com/argus/ja/changelog/#v0.1.0) 2026年10月16日

過去のバージョンは GitHub から入手できます。

## 動作環境

- **OS**：Windows 10 22H2（ビルド 19045）以降、Windows 11 を含む。x64 および ARM64 に対応。
- **グラフィックス**：DirectX 11 に対応したグラフィックス デバイスとドライバー。

確認済みの Windows バージョン、機能差、権限要件は、[互換性の説明](https://argustask.com/en/docs/dev/guide/hardware-data/#system-compatibility)（英語）を参照してください。

[SHA256SUMS.txt](https://dl.argustask.com/v0.9.2/SHA256SUMS.txt) [GitHub のソースコード](https://github.com/Ray-lea/Argus)
