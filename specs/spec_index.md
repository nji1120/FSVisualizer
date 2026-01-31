# index.md 記入形式仕様書

**バージョン**: 1.0.0  
**作成日**: 2026-01-31  
**対象アプリケーション**: FSVisualizer

---

## 1. 概要

### 1.1 目的
`index.md`は、FSVisualizerで読み込むファイル情報の一覧を記述するためのMarkdownファイルです。  
ディレクトリ配下のファイル情報を一覧表形式で記載し、FSVisualizerがこれをパースして表示・フィルタリングを行います。

### 1.2 配置場所
任意のディレクトリに配置可能です。  
通常は、管理対象のファイル群のルートディレクトリに配置します。

```
例:
プロジェクトルート/
├── index.md          ← この位置に配置
├── docs/
│   ├── api.md
│   └── guide.md
├── ideas/
│   └── feature.md
└── specs/
    └── design.md
```

---

## 2. ファイルフォーマット

### 2.1 基本構造

`index.md`はMarkdownテーブル形式で記述します。

```markdown
| path | file_name | memo | created_at | updated_at | tags |
|------|-----------|------|------------|------------|------|
| ./docs/api.md | api.md | API仕様書 | 2026-01-01 | 2026-01-15 | [開発,API] |
| ./ideas/feature.md | feature.md | 新機能案 | 2026-01-10 | 2026-01-20 | [アイデア] |
```

### 2.2 必須カラム

以下の6つのカラムは必須です。順序は自由ですが、推奨順序は以下の通りです。

| カラム名 | データ型 | 説明 | 例 |
|---------|---------|------|-----|
| `path` | string | ファイルの相対パス | `./docs/api.md` |
| `file_name` | string | ファイル名 | `api.md` |
| `memo` | string | ファイルの説明・メモ | `API仕様書` |
| `created_at` | date | ファイルの作成日 | `2026-01-01` |
| `updated_at` | date | ファイルの更新日 | `2026-01-15` |
| `tags` | array | タグのリスト | `[開発,API,ドキュメント]` |

---

## 3. 各カラムの詳細仕様

### 3.1 path (ファイルパス)

**説明**: ファイルの相対パスを記載します。  
**形式**: `./ディレクトリ名/ファイル名`  
**必須**: ✅

**記入例**:
```markdown
./docs/architecture.md
./ideas/brainstorming.md
./specs/database_schema.md
```

**注意点**:
- 必ず `./` から始めてください
- パスはindex.mdからの相対パスで記載
- パスにスペースが含まれる場合も、そのまま記載してOK

### 3.2 file_name (ファイル名)

**説明**: ファイル名（拡張子込み）を記載します。  
**形式**: `ファイル名.拡張子`  
**必須**: ✅

**記入例**:
```markdown
api_reference.md
feature_request.md
2026-01-20.md
```

**注意点**:
- 拡張子は必ず含めてください（`.md`など）
- ファイル名とpathの末尾は一致させてください

### 3.3 memo (メモ・説明)

**説明**: ファイルの内容や目的を簡潔に説明するメモを記載します。  
**形式**: 自由なテキスト  
**必須**: ✅ (空文字列でも可)

**記入例**:
```markdown
システムアーキテクチャの設計ドキュメント
新機能のアイデア集
定例ミーティング議事録
```

**注意点**:
- 長文も記載可能（FSVisualizerが自動で折り返し表示）
- 特殊文字（`|`など）を含む場合はエスケープ不要
- 改行を含めたい場合は、テーブル内では`<br>`タグを使用

### 3.4 created_at (作成日)

**説明**: ファイルが作成された日付を記載します。  
**形式**: `YYYY-MM-DD`  
**必須**: ✅

**記入例**:
```markdown
2026-01-01
2026-01-15
2026-01-31
```

**注意点**:
- ISO 8601形式（`YYYY-MM-DD`）で記載してください
- 時刻は不要（日付のみ）
- 月・日は2桁でゼロ埋めしてください（例: `2026-01-05`）

### 3.5 updated_at (更新日)

**説明**: ファイルが最後に更新された日付を記載します。  
**形式**: `YYYY-MM-DD`  
**必須**: ✅

**記入例**:
```markdown
2026-01-20
2026-01-25
2026-01-31
```

**注意点**:
- `created_at`と同じ形式で記載
- `updated_at`は`created_at`以降の日付にしてください
- 更新がない場合は`created_at`と同じ日付でOK

### 3.6 tags (タグ)

**説明**: ファイルを分類するためのタグをリスト形式で記載します。  
**形式**: `[タグ1,タグ2,タグ3]`  
**必須**: ✅ (空の場合は`[]`)

**記入例**:
```markdown
[開発,設計,ドキュメント]
[アイデア,機能]
[ミーティング,議事録]
[調査,AI,ツール]
[]
```

**注意点**:
- 必ず角括弧`[]`で囲んでください
- 複数タグはカンマ`,`で区切ってください
- タグ間にスペースは不要（`[開発,API]`）
- タグが0個の場合は空配列`[]`と記載
- 日本語タグもOK

---

## 4. 完全な記入例

### 4.1 標準的なindex.md

```markdown
| path | file_name | memo | created_at | updated_at | tags |
|------|-----------|------|------------|------------|------|
| ./docs/architecture.md | architecture.md | システムアーキテクチャの設計ドキュメント | 2026-01-01 | 2026-01-15 | [開発,設計,ドキュメント] |
| ./docs/api_reference.md | api_reference.md | API仕様書 | 2026-01-05 | 2026-01-20 | [開発,API,ドキュメント] |
| ./docs/user_guide.md | user_guide.md | ユーザーガイド | 2026-01-10 | 2026-01-25 | [ドキュメント,ユーザー] |
| ./ideas/feature_request.md | feature_request.md | 新機能のアイデア集 | 2026-01-12 | 2026-01-28 | [アイデア,機能] |
| ./ideas/brainstorming.md | brainstorming.md | ブレインストーミングメモ | 2026-01-15 | 2026-01-30 | [アイデア,メモ] |
| ./specs/database_schema.md | database_schema.md | データベーススキーマ定義 | 2026-01-08 | 2026-01-22 | [開発,設計,データベース] |
| ./specs/ui_design.md | ui_design.md | UI/UXデザイン仕様 | 2026-01-11 | 2026-01-26 | [開発,設計,UI] |
| ./meeting/2026-01-20.md | 2026-01-20.md | 定例ミーティング議事録 | 2026-01-20 | 2026-01-20 | [ミーティング,議事録] |
| ./meeting/2026-01-27.md | 2026-01-27.md | プロジェクトレビュー | 2026-01-27 | 2026-01-27 | [ミーティング,レビュー] |
| ./research/ai_tools.md | ai_tools.md | AI開発ツールの調査 | 2026-01-18 | 2026-01-29 | [調査,AI,ツール] |
```

### 4.2 最小構成のindex.md

```markdown
| path | file_name | memo | created_at | updated_at | tags |
|------|-----------|------|------------|------------|------|
| ./sample.md | sample.md | サンプル | 2026-01-01 | 2026-01-01 | [] |
```

---

## 5. index.mdの作成方法

### 5.1 手動作成
テキストエディタやMarkdownエディタで直接編集して作成します。

### 5.2 自動生成（推奨）
ディレクトリ配下のMarkdownファイルから自動的にindex.mdを生成することを推奨します。

**生成方法の例**:
1. **Cursor AIを使用**:
   - プロンプト例: 「このディレクトリ配下の.mdファイルをスキャンして、各ファイルのfrontmatterを読み取り、index.mdを生成してください」

2. **Pythonスクリプト**:
   ```python
   import os
   import yaml
   from pathlib import Path
   
   def generate_index_md(root_dir):
       files = []
       for md_file in Path(root_dir).rglob("*.md"):
           if md_file.name == "index.md":
               continue
           
           with open(md_file, 'r', encoding='utf-8') as f:
               content = f.read()
               # frontmatterを抽出
               # ...
       
       # index.mdに書き込み
       # ...
   ```

### 5.3 frontmatterからの情報抽出

各Markdownファイルに以下のようなfrontmatterを記載しておくと、自動生成が容易です。

```yaml
---
title: API仕様書
description: RESTful APIの仕様を定義したドキュメント
date: 2026-01-15
created: 2026-01-01
tags: [開発, API, ドキュメント]
---

# API仕様書

...
```

**frontmatterフィールドとindex.mdカラムの対応**:

| frontmatterフィールド | index.mdカラム | 備考 |
|---------------------|---------------|------|
| ファイルパス（自動取得） | `path` | 相対パスで取得 |
| ファイル名（自動取得） | `file_name` | ファイル名を取得 |
| `description` または `title` | `memo` | 説明文を使用 |
| `created` | `created_at` | 作成日 |
| `date` または `updated` | `updated_at` | 更新日 |
| `tags` | `tags` | タグリスト |

---

## 6. FSVisualizerでの読み込み

### 6.1 読み込み手順

1. FSVisualizerアプリを起動
2. 「index.mdのパス」入力欄にindex.mdのパスを入力
   - 例: `C:\Users\YourName\Projects\MyProject\index.md`
   - または: `/Users/yourname/projects/myproject/index.md`
3. 「読込」ボタンをクリック
4. ファイル情報が一覧表示される

### 6.2 エラーが発生した場合

**エラー例とその対処法**:

| エラーメッセージ | 原因 | 対処法 |
|---------------|------|-------|
| `FileNotFoundError` | ファイルが存在しない | パスが正しいか確認 |
| `パース失敗` | テーブル形式が不正 | カラムの並び順、区切り文字を確認 |
| `日付フォーマットエラー` | 日付形式が不正 | `YYYY-MM-DD`形式で記載 |
| `タグパースエラー` | タグ形式が不正 | `[タグ1,タグ2]`形式で記載 |

---

## 7. ベストプラクティス

### 7.1 メンテナンス性を高めるために

1. **定期的な更新**:
   - ファイルを追加・変更したらindex.mdも更新
   - 自動生成スクリプトを使うと更新漏れを防げる

2. **タグの統一**:
   - タグ名を統一して管理
   - 例: 「開発」と「development」を混在させない

3. **説明文の充実**:
   - `memo`には検索しやすいキーワードを含める
   - 「何のためのファイルか」を明確に記載

### 7.2 大規模プロジェクトでの運用

- **ディレクトリごとにindex.mdを分ける**:
  ```
  project/
  ├── index.md          # ルートのindex.md
  ├── docs/
  │   └── index.md      # docsのindex.md
  └── specs/
      └── index.md      # specsのindex.md
  ```

- **集約用スクリプトの作成**:
  複数のindex.mdを1つにマージするスクリプトを用意

---

## 8. サンプルデータ

FSVisualizerには、`codes/test/index.md`にサンプルデータが含まれています。  
実際のフォーマットや記載内容の参考にしてください。

```
codes/test/
├── index.md              ← サンプルindex.md
├── README.md             ← テストデータの説明
└── [各種mdファイル]      ← テスト用のMarkdownファイル
```

---

## 9. まとめ

- `index.md`はMarkdownテーブル形式で記載
- 6つのカラム（`path`, `file_name`, `memo`, `created_at`, `updated_at`, `tags`）が必須
- 日付は`YYYY-MM-DD`形式、タグは`[タグ1,タグ2]`形式
- 自動生成スクリプトやCursor AIを使うと効率的
- FSVisualizerで読み込んで、フィルタリング・検索を活用

---

**関連ドキュメント**:
- [spec_app.md](./spec_app.md): FSVisualizerアプリケーション仕様書
- [codes/test/README.md](../codes/test/README.md): テストデータの説明
- [codes/QUICKSTART.md](../codes/QUICKSTART.md): クイックスタートガイド
