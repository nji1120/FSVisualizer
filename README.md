# FSVisualizer

ローカルファイルシステムのファイル情報を、Notionのテーブルビューのように一覧表示・フィルタリングするWebアプリケーション。

## 実行方法
~/codes/main/fsvis.batを作成 & 環境パスを通している  
以下のコマンドで実行可能
```bash
fsvis
```

## 特徴

- **SOLID原則に基づいたクリーンアーキテクチャ**
- Notionダークモード風のモダンなUI
- 強力なフィルタリング機能（タグ、テキスト検索、日付範囲）
- 拡張性の高い設計

## ディレクトリ構成

```
codes/
├── main/                  # メインアプリケーション
│   └── app.py            # エントリーポイント
├── src/                   # ソースコード
│   ├── __init__.py
│   ├── config.py         # 設定
│   ├── models.py         # データモデル
│   ├── interfaces.py     # インターフェース定義
│   ├── parser.py         # パーサー
│   ├── filters.py        # フィルター
│   ├── presenter.py      # プレゼンター
│   ├── service.py        # サービス層
│   └── ui.py             # UI管理
├── test/                  # テストデータ
│   ├── index.md          # サンプルインデックス
│   ├── docs/             # サンプルドキュメント
│   ├── ideas/            # サンプルアイデア
│   ├── specs/            # サンプル仕様書
│   ├── meeting/          # サンプル議事録
│   └── research/         # サンプル調査レポート
├── requirements.txt       # 依存パッケージ
└── README.md             # このファイル
```

## インストール

```bash
cd codes
pip install -r requirements.txt
```

## 使い方

### 1. アプリケーションの起動

```bash
cd main
streamlit run app.py
```

### 2. テストデータで試す

1. ブラウザでアプリが開いたら、index.mdのパスを入力:
   ```
   ../test/index.md
   ```
   または絶対パス:
   ```
   C:\Users\3meko\Dev\FSVisualizer\codes\test\index.md
   ```

2. "Load"ボタンをクリック

3. フィルタリングを試す:
   - テキスト検索: "API" や "アイデア" で検索
   - タグフィルタ: [開発]、[ドキュメント]、[アイデア] などを選択
   - 日付フィルタ: 2026-01-01 〜 2026-01-31 の範囲で絞り込み

### 3. 独自データの準備

以下の形式でMarkdownテーブルを作成:

```markdown
| path | file_name | memo | created_at | updated_at | tags |
|------|-----------|------|------------|------------|------|
| ./docs/sample.md | sample.md | サンプルドキュメント | 2026-01-01 | 2026-01-15 | [開発,メモ] |
```

## アーキテクチャ

### SOLID原則の適用

1. **Single Responsibility Principle (単一責任の原則)**
   - 各クラスは単一の責任を持つ
   - `FileLoader`: ファイル読み込みのみ
   - `MarkdownTableParser`: パース処理のみ
   - `FilterService`: フィルタリングのみ

2. **Open/Closed Principle (開放閉鎖の原則)**
   - インターフェースを使用し、拡張に開いている
   - 新しいパーサーやフィルタの追加が容易

3. **Liskov Substitution Principle (リスコフの置換原則)**
   - インターフェース実装により、具象クラスの置換が可能

4. **Interface Segregation Principle (インターフェース分離の原則)**
   - `IFileLoader`, `IParser`, `IFilter`, `IDataPresenter` で責任を分離

5. **Dependency Inversion Principle (依存性逆転の原則)**
   - 高レベルモジュールは抽象に依存
   - 依存性の注入パターンを使用

### レイヤー構造

```
┌─────────────────────────────────────┐
│  Presentation Layer (UI)            │
│  - UIManager                        │
│  - DataFramePresenter               │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│  Service Layer                      │
│  - ApplicationService               │
│  - FileSystemService                │
│  - FilterService                    │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│  Domain Layer                       │
│  - FileInfo (Model)                 │
│  - FilterCriteria (Model)           │
└─────────────────────────────────────┘
              ↓
┌─────────────────────────────────────┐
│  Infrastructure Layer               │
│  - FileLoader                       │
│  - MarkdownTableParser              │
│  - Filters (Tag, Text, Date)        │
└─────────────────────────────────────┘
```

## 拡張方法

### 新しいパーサーの追加

```python
from interfaces import IParser

class CustomParser(IParser):
    def parse(self, content: str) -> List[FileInfo]:
        # カスタムパース処理
        pass
```

### 新しいフィルタの追加

```python
from interfaces import IFilter

class CustomFilter(IFilter):
    def filter(self, file_infos: List[FileInfo], criteria: FilterCriteria) -> List[FileInfo]:
        # カスタムフィルタ処理
        pass
```

### サービス層での組み込み

```python
# main/app.py で新しいパーサーやフィルタを注入
custom_parser = CustomParser()
fs_service = FileSystemService(file_loader, custom_parser)
```

## 設計パターン

- **Strategy Pattern**: フィルタリング処理
- **Composite Pattern**: 複合フィルタ
- **Dependency Injection**: サービス層
- **Factory Pattern**: モデル生成 (`FileInfo.from_dict`)

## ライセンス

MIT License

## 参考

- [Streamlit公式ドキュメント](https://docs.streamlit.io/)
- [SOLID原則](https://en.wikipedia.org/wiki/SOLID)
- [Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
