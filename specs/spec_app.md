# FSVisualizer アプリケーション仕様書

**バージョン**: 1.0.0 (最終版)  
**作成日**: 2026-01-31  
**ステータス**: ✅ 実装完了

---

## 1. 概要

### 1.1 目的
ローカルファイルシステムのファイル情報を、Notionのテーブルビューのように一覧表示し、高度なフィルタリング機能を提供するWebアプリケーション。

### 1.2 技術スタック
- **フレームワーク**: Python 3.8+ + Streamlit 1.30.0+
- **UI/UXテーマ**: Notionダークモードスタイル
- **主要ライブラリ**:
  - `streamlit`: Webアプリケーションフレームワーク
  - `streamlit-aggrid`: 高度なテーブル表示・インタラクション
  - `pyyaml`: YAML frontmatterのパース
  - `pandas`: データテーブル処理
  - `python-dateutil`: 日付処理

---

## 2. データ構造

### 2.1 入力データ: index.md
- **場所**: ユーザーが指定する任意のディレクトリ内
- **フォーマット**: Markdown形式
- **内容**: 配下のファイル情報を含むテーブル

#### 2.1.1 index.mdの想定構造
```markdown
| path | file_name | memo | created_at | updated_at | tags |
|------|-----------|------|------------|------------|------|
| ./docs/sample.md | sample.md | サンプルドキュメント | 2026-01-01 | 2026-01-15 | [開発,メモ] |
| ./ideas/idea1.md | idea1.md | アイデア1 | 2026-01-10 | 2026-01-20 | [アイデア] |
```

または、各ファイルのfrontmatterから抽出された情報が記載されている形式

#### 2.1.2 frontmatterの例
```yaml
---
title: サンプルドキュメント
date: 2026-01-15
tags: [開発, メモ]
description: これはサンプルです
---
```

### 2.2 データモデル

#### 2.2.1 FileInfoクラス
```python
@dataclass
class FileInfo:
    path: str              # ファイルの相対パス
    file_name: str         # ファイル名
    dir_name: str          # 親ディレクトリ名
    memo: str              # メモ・説明文 (frontmatterのdescription等)
    created_at: datetime   # 作成日時
    updated_at: datetime   # 更新日時
    tags: List[str]        # タグリスト
```

#### 2.2.2 FilterCriteriaクラス
```python
@dataclass
class FilterCriteria:
    search_text: str                    # 検索テキスト
    search_columns: List[str]           # 検索対象カラム（新規追加）
    selected_tags: List[str]            # 選択されたタグ
    created_date_start: datetime        # 作成日の開始日
    created_date_end: datetime          # 作成日の終了日
    updated_date_start: datetime        # 更新日の開始日
    updated_date_end: datetime          # 更新日の終了日
```

**追加フィールド**:
- `search_columns`: テキスト検索の対象カラムを指定
  - デフォルト値: `['path', 'file_name', 'dir_name', 'memo']`
  - ユーザーが選択したカラムのみを検索対象とする

---

## 3. 機能仕様

### 3.1 入力機能

#### 3.1.1 index.mdパス入力
- **UI要素**: `st.text_input` または `st.file_uploader`
- **実装内容**:
  - ユーザーがindex.mdのパスを入力
  - ファイルの存在チェック
  - エラーハンドリング (ファイルが存在しない場合)

```python
def load_index_md(path: str) -> str:
    """
    index.mdファイルを読み込む
    
    Args:
        path: index.mdのファイルパス
        
    Returns:
        index.mdの内容（文字列）
        
    Raises:
        FileNotFoundError: ファイルが存在しない場合
    """
```

### 3.2 パース機能

#### 3.2.1 index.mdパーサー
```python
def parse_index_md(content: str) -> List[FileInfo]:
    """
    index.mdの内容をパースしてFileInfoリストに変換
    
    Args:
        content: index.mdの内容
        
    Returns:
        FileInfoオブジェクトのリスト
    """
```

**実装要件**:
- Markdownテーブル形式のパース
- 各行を解析してFileInfoオブジェクトに変換
- 日付文字列をdatetimeオブジェクトに変換
- タグ文字列をリストに変換 (例: "[開発,メモ]" → ["開発", "メモ"])

#### 3.2.2 frontmatterパーサー (将来的な拡張用)
```python
def parse_frontmatter(file_path: str) -> dict:
    """
    Markdownファイルのfrontmatterを抽出
    
    Args:
        file_path: Markdownファイルのパス
        
    Returns:
        frontmatterの辞書
    """
```

### 3.3 表示機能

#### 3.3.1 テーブルビュー
- **UI要素**: `st.dataframe` または `st.data_editor`
- **表示カラム**:
  1. `path`: ファイルパス
  2. `file_name`: ファイル名
  3. `dir_name`: ディレクトリ名
  4. `memo`: メモ
  5. `created_at`: 作成日
  6. `updated_at`: 更新日
  7. `tags`: タグ

**実装要件**:
- DataFrameへの変換
- カラムの並び順制御
- セルの表示形式設定 (日付フォーマット、タグの表示方法)
- ソート機能 (Streamlitのデフォルト機能)

```python
def display_table(file_infos: List[FileInfo], filtered: bool = False) -> None:
    """
    ファイル情報をテーブル形式で表示
    
    Args:
        file_infos: 表示するFileInfoリスト
        filtered: フィルタリング済みかどうか
    """
```

### 3.4 フィルタリング機能

#### 3.4.1 タグフィルタ
- **UI要素**: `st.multiselect`
- **実装内容**:
  - 全タグの抽出 (重複なし)
  - マルチセレクトによる複数タグ選択
  - OR条件でフィルタリング (選択されたタグのいずれかを持つファイルを表示)

```python
def extract_all_tags(file_infos: List[FileInfo]) -> List[str]:
    """
    全ファイルからユニークなタグリストを抽出
    
    Args:
        file_infos: FileInfoリスト
        
    Returns:
        ソート済みのユニークなタグリスト
    """

def filter_by_tags(file_infos: List[FileInfo], selected_tags: List[str]) -> List[FileInfo]:
    """
    選択されたタグでフィルタリング (OR条件)
    
    Args:
        file_infos: FileInfoリスト
        selected_tags: 選択されたタグリスト
        
    Returns:
        フィルタリングされたFileInfoリスト
    """
```

#### 3.4.2 テキスト検索フィルタ
- **UI要素**: `st.text_input` + `st.multiselect`
- **検索対象カラム選択機能**:
  - ユーザーが検索対象カラムを選択可能
  - 選択可能カラム: `path`, `file_name`, `dir_name`, `memo`
  - デフォルト: 全カラムを検索対象（常に表示）
- **検索方式**: 部分一致 (大文字小文字を区別しない)

```python
def filter_by_text(file_infos: List[FileInfo], search_text: str, search_columns: List[str]) -> List[FileInfo]:
    """
    テキスト検索でフィルタリング
    
    Args:
        file_infos: FileInfoリスト
        search_text: 検索テキスト
        search_columns: 検索対象カラムリスト
        
    Returns:
        フィルタリングされたFileInfoリスト
    """
```

**実装要件**:
- 検索対象カラムの選択UIを常に表示（検索テキスト入力の有無に関わらず）
- デフォルトで全カラムを選択済み
- 選択されたカラムのみを検索対象とする
- 複数カラムの場合はOR条件で検索

#### 3.4.3 日付フィルタ
- **UI要素**: `st.date_input` (範囲選択)
- **フィルタ対象**:
  - 作成日 (`created_at`)
  - 更新日 (`updated_at`)
- **選択方式**: 開始日〜終了日の範囲指定

```python
def filter_by_date(
    file_infos: List[FileInfo], 
    date_type: str,  # "created" or "updated"
    start_date: datetime, 
    end_date: datetime
) -> List[FileInfo]:
    """
    日付範囲でフィルタリング
    
    Args:
        file_infos: FileInfoリスト
        date_type: フィルタ対象の日付タイプ
        start_date: 開始日
        end_date: 終了日
        
    Returns:
        フィルタリングされたFileInfoリスト
    """
```

#### 3.4.4 複合フィルタ
- 全てのフィルタをAND条件で組み合わせ
- フィルタの適用順序: タグ → テキスト → 日付

```python
def apply_filters(
    file_infos: List[FileInfo],
    tag_filter: List[str],
    text_filter: str,
    date_filter: dict
) -> List[FileInfo]:
    """
    全フィルタを適用
    
    Args:
        file_infos: FileInfoリスト
        tag_filter: 選択されたタグ
        text_filter: 検索テキスト
        date_filter: 日付フィルタ設定
        
    Returns:
        フィルタリングされたFileInfoリスト
    """
```

### 3.5 表示機能の拡張

#### 3.5.1 検索結果ハイライト機能（✅ 実装済み）

**概要**:  
検索にマッチしたテキストと選択されたタグを視覚的に強調表示し、ユーザーが結果を素早く把握できるようにする。

**実装技術**:
- `streamlit-aggrid`の`JsCode`を使用したカスタムセルレンダラー
- HTML/CSS によるインライン部分ハイライト

**検索テキストのハイライト**:
- 検索にマッチしたテキスト部分を蛍光ペン風に強調表示
- ハイライトカラー: 黄色系 `#ffd60a`
- スタイル: `padding: 2px 4px; border-radius: 3px; font-weight: 500;`
- 対象: 検索対象として選択されたカラム内のマッチテキスト
- 大文字小文字を区別しない部分一致

**選択タグのハイライト**:
- フィルタで選択されたタグを強調表示
- ハイライトカラー: 青系 `#4a9eff`
- スタイル: `padding: 2px 6px; border-radius: 4px; font-weight: 500; color: #fff;`
- 対象: タグカラム内の選択されたタグ

**テキスト自動折り返し・高さ調整**:
- `autoHeight=True`: セルの高さをコンテンツに合わせて自動調整
- `whiteSpace: 'normal'`: テキストを自動折り返し
- `wordWrap: 'break-word'`: 長い単語も折り返し
- `lineHeight: 1.5`: 読みやすい行間

```python
# JsCodeによるカスタムセルレンダラー実装例
highlight_renderer = JsCode(f"""
    class HighlightRenderer {{
        init(params) {{
            this.eGui = document.createElement('div');
            this.eGui.style.whiteSpace = 'normal';
            this.eGui.style.wordWrap = 'break-word';
            this.eGui.style.lineHeight = '1.5';
            this.eGui.style.padding = '8px 4px';
            
            let value = params.value ? params.value.toString() : '';
            const searchText = {search_text_escaped};
            
            if (searchText && value) {{
                const regex = new RegExp('(' + searchText.replace(/[.*+?^${{}}()|[\\]\\\\]/g, '\\\\$&') + ')', 'gi');
                value = value.replace(regex, '<span style="background-color: #ffd60a; color: #000; padding: 2px 4px; border-radius: 3px; font-weight: 500;">$1</span>');
            }}
            
            this.eGui.innerHTML = value;
        }}
        getGui() {{
            return this.eGui;
        }}
    }}
""")
```

---

## 4. UI/UXデザイン

### 4.1 レイアウト構成

```
+--------------------------------------------------+
|  📁 FSVisualizer                                 |
+--------------------------------------------------+
|  📂 index.mdのパス: [___________________] [読込] |
+--------------------------------------------------+
|  🔍 フィルタ                                      |
|  +----------------------------------------------+ |
|  | 🔍 検索: [_____________]                     | |
|  | 🎯 検索対象: [☑path ☑file_name ☑dir_name   | |
|  |              ☑memo]                          | |
|  | 🏷️  タグ: [▼ 開発 ▼ 設計 ▼ API ...]         | |
|  | 📅 作成日: [開始日] 〜 [終了日]               | |
|  | 📅 更新日: [開始日] 〜 [終了日]               | |
|  +----------------------------------------------+ |
+--------------------------------------------------+
|  📊 結果: 10件 / 全50件                           |
+--------------------------------------------------+
|  ┌─────────────────────────────────────────┐   |
|  │ path          │ file_name │ memo │ tags  │   |
|  ├───────────────┼───────────┼──────┼───────┤   |
|  │ ./docs/api.md │ api.md    │ API  │ 開発, │   |
|  │               │           │ 仕様  │ API   │   |
|  │               │           │ (ハイライト)  │   |
|  └─────────────────────────────────────────┘   |
|  (AgGrid: ソート可能、ハイライト付き、自動折返し)  |
+--------------------------------------------------+
```

**レイアウトの特徴**:
- Notionダークモード風のシンプルで洗練されたデザイン
- フィルタセクションは常に表示（固定/非固定の切り替えは不要）
- 検索対象カラム選択は常に表示（デフォルト全選択）
- AgGridによる高度なテーブル表示（ソート、ハイライト、自動折り返し）

### 4.2 カラースキーム (Notionダークモード風)
```python
# Streamlit config.toml または st.set_page_config での設定
PRIMARY_COLOR = "#2e2e2e"      # 背景色
SECONDARY_COLOR = "#3a3a3a"    # カード背景
TEXT_COLOR = "#e0e0e0"         # テキスト
ACCENT_COLOR = "#4a9eff"       # アクセントカラー

# ハイライト用カラー
HIGHLIGHT_TEXT_COLOR = "#ffd60a"   # 検索テキストハイライト（黄色系）
HIGHLIGHT_TAG_COLOR = "#4a9eff"    # タグハイライト（青系）
```

### 4.3 インタラクション
- **ファイルパスクリック**: 該当ファイルを開く (将来的な拡張)
- **ホバー**: 行全体をハイライト
- **レスポンシブ**: 画面幅に応じてカラム幅を調整

---

## 5. アプリケーション構造

### 5.1 ファイル構成（✅ 実装完了）
```
FSVisualizer/
├── codes/
│   ├── main/
│   │   └── app.py              # メインアプリケーション (Streamlitエントリーポイント)
│   ├── src/
│   │   ├── models.py           # データモデル (FileInfo, FilterCriteria)
│   │   ├── parser.py           # パーサー関連機能
│   │   ├── filters.py          # フィルタリング機能 (SOLID準拠)
│   │   ├── presenter.py        # データ変換・表示準備
│   │   ├── ui.py               # UI表示関連機能
│   │   └── config.py           # 設定ファイル
│   ├── test/                   # テストデータ
│   │   ├── index.md            # サンプルindex.md
│   │   ├── README.md           # テストデータ説明
│   │   └── [各種mdファイル]    # テスト用Markdownファイル
│   ├── requirements.txt        # 依存パッケージ
│   ├── README.md               # プロジェクト概要
│   ├── QUICKSTART.md           # クイックスタートガイド
│   └── CHANGELOG.md            # 変更履歴
├── specs/
│   ├── spec_app.md             # アプリケーション仕様書（本ドキュメント）
│   └── spec_index.md           # index.md記入形式仕様書
└── idea/
    └── アイデア.md              # アイデアメモ
```

### 5.2 アーキテクチャ設計 (SOLID原則準拠)

**Single Responsibility Principle (単一責任の原則)**:
- `parser.py`: ファイル読み込みとパースのみ
- `filters.py`: フィルタリングロジックのみ
- `presenter.py`: データ変換と表示準備のみ
- `ui.py`: UI構築と表示のみ

**Open/Closed Principle (開放/閉鎖の原則)**:
- `filters.py`: `BaseFilter`抽象クラスを継承して新しいフィルタを追加可能
- `FilterService`: 新しいフィルタの追加が既存コードに影響しない

**Liskov Substitution Principle (リスコフの置換原則)**:
- すべてのフィルタは`BaseFilter`を継承し、同じインターフェースを提供

**Interface Segregation Principle (インターフェース分離の原則)**:
- 各クラスは必要最小限のメソッドのみを公開

**Dependency Inversion Principle (依存性逆転の原則)**:
- 高レベルモジュール（`app.py`）は低レベルモジュール（各種サービス）の抽象に依存

### 5.2 メインフロー (app.py)

```python
def main():
    # 1. ページ設定
    st.set_page_config(
        page_title="FSVisualizer",
        page_icon="📁",
        layout="wide"
    )
    
    # 2. タイトル表示
    st.title("📁 FSVisualizer")
    
    # 3. index.mdパス入力
    index_path = st.text_input("index.mdのパス", value="")
    
    if st.button("Load") and index_path:
        try:
            # 4. ファイル読み込み
            content = load_index_md(index_path)
            
            # 5. パース
            file_infos = parse_index_md(content)
            
            # セッションステートに保存
            st.session_state['file_infos'] = file_infos
            st.success(f"✅ {len(file_infos)}件のファイル情報を読み込みました")
            
        except Exception as e:
            st.error(f"❌ エラー: {e}")
    
    # 6. フィルタUI表示
    if 'file_infos' in st.session_state:
        file_infos = st.session_state['file_infos']
        
        # フィルタ設定
        st.subheader("フィルタ")
        
        col1, col2 = st.columns(2)
        with col1:
            search_text = st.text_input("🔍 検索", "")
            all_tags = extract_all_tags(file_infos)
            selected_tags = st.multiselect("🏷️ タグ", all_tags)
        
        with col2:
            st.write("📅 作成日")
            created_date_range = st.date_input("作成日範囲", [])
            st.write("📅 更新日")
            updated_date_range = st.date_input("更新日範囲", [])
        
        # 7. フィルタリング適用
        filtered_infos = apply_filters(
            file_infos,
            selected_tags,
            search_text,
            {
                'created': created_date_range,
                'updated': updated_date_range
            }
        )
        
        # 8. 結果表示
        st.subheader(f"結果: {len(filtered_infos)}件 / 全{len(file_infos)}件")
        display_table(filtered_infos)

if __name__ == "__main__":
    main()
```

---

## 6. 実装ステップ

### Phase 1: 基本機能実装
1. **プロジェクト初期化**
   - ディレクトリ構造作成
   - requirements.txt作成
   - 基本ファイル作成

2. **データモデル実装** (`models.py`)
   - FileInfoクラス定義

3. **パーサー実装** (`parser.py`)
   - `load_index_md`関数
   - `parse_index_md`関数

4. **基本UI実装** (`app.py`)
   - ファイル読み込みUI
   - テーブル表示

### Phase 2: フィルタリング機能
1. **フィルタ機能実装** (`filters.py`)
   - タグフィルタ
   - テキスト検索フィルタ
   - 日付フィルタ
   - 複合フィルタ

2. **UIにフィルタ追加**
   - フィルタセクションの実装
   - リアルタイムフィルタリング

### Phase 3: UI/UX改善
1. **スタイリング**
   - Notionダークモード風のスタイル適用
   - カスタムCSS追加

2. **UX改善**
   - エラーハンドリング強化
   - ローディング表示
   - 結果カウント表示

### Phase 4: テスト・最適化
1. **テストコード作成**
   - 単体テスト
   - 統合テスト

2. **パフォーマンス最適化**
   - 大量データ対応
   - キャッシング実装

---

## 7. 非機能要件

### 7.1 パフォーマンス
- **データ量**: 最大10,000件のファイル情報を処理可能
- **応答時間**: フィルタリング実行時1秒以内

### 7.2 エラーハンドリング
- ファイルが存在しない場合の適切なエラーメッセージ
- パース失敗時のエラーメッセージ
- 不正なデータ形式への対応

### 7.3 拡張性
- 将来的なカラム追加に対応可能な設計
- プラグイン機能の追加可能性を考慮

---

## 8. 依存パッケージ (requirements.txt)

```txt
streamlit>=1.30.0
pyyaml>=6.0
pandas>=2.0.0
python-dateutil>=2.8.0
streamlit-aggrid>=0.3.4
```

**パッケージ詳細**:
- `streamlit`: Webアプリケーションフレームワーク
- `pyyaml`: YAML形式のfrontmatterパース
- `pandas`: データ操作・変換
- `python-dateutil`: 日付のパース・変換
- `streamlit-aggrid`: 高度なテーブル表示機能（ハイライト、ソート、フィルタ）

---

## 10. 実装状況

### 10.1 実装完了機能 ✅

すべての計画機能が実装完了しています。

**Phase 1: 基本機能** ✅
- [x] プロジェクト初期化（SOLID原則に準拠したディレクトリ構造）
- [x] データモデル実装（`FileInfo`, `FilterCriteria`）
- [x] パーサー実装（index.mdの読み込み・パース）
- [x] 基本UI実装（ファイル読み込み、テーブル表示）

**Phase 2: フィルタリング機能** ✅
- [x] タグフィルタ（マルチセレクト、OR条件）
- [x] テキスト検索フィルタ（部分一致、大文字小文字区別なし）
- [x] **検索対象カラム選択機能**（path, file_name, dir_name, memoから選択可能）
- [x] 日付フィルタ（作成日・更新日の範囲指定）
- [x] 複合フィルタ（全フィルタをAND条件で組み合わせ）

**Phase 3: UI/UX改善** ✅
- [x] Notionダークモード風スタイリング
- [x] **検索テキストハイライト機能**（黄色系 #ffd60a）
- [x] **選択タグハイライト機能**（青系 #4a9eff）
- [x] **テキスト自動折り返し・セル高さ自動調整**（`autoHeight=True`）
- [x] AgGridによる高度なテーブル表示（ソート、フィルタ、ハイライト）
- [x] エラーハンドリング強化
- [x] 結果カウント表示

**Phase 4: ドキュメント整備** ✅
- [x] README.md（プロジェクト概要）
- [x] QUICKSTART.md（クイックスタートガイド）
- [x] CHANGELOG.md（変更履歴）
- [x] spec_app.md（アプリケーション仕様書）
- [x] spec_index.md（index.md記入形式仕様書）
- [x] テストデータ作成（`codes/test/`）

### 10.2 技術的ハイライト

**1. JsCodeによるカスタムセルレンダラー**:
```javascript
// 部分ハイライトを実現するHTML/CSSレンダリング
class HighlightRenderer {
    init(params) {
        this.eGui = document.createElement('div');
        this.eGui.style.whiteSpace = 'normal';      // 自動折り返し
        this.eGui.style.wordWrap = 'break-word';    // 単語の途中でも折り返し
        this.eGui.style.lineHeight = '1.5';         // 読みやすい行間
        
        // 正規表現で検索テキストをマッチ＆ハイライト
        const regex = new RegExp('(' + searchText.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi');
        value = value.replace(regex, '<span style="background-color: #ffd60a; ...">$1</span>');
        
        this.eGui.innerHTML = value;
    }
}
```

**2. SOLID原則に準拠したフィルタ設計**:
```python
# BaseFilterを継承した各種フィルタ
class BaseFilter(ABC):
    @abstractmethod
    def filter(self, file_infos: List[FileInfo], criteria: FilterCriteria) -> List[FileInfo]:
        pass

class TagFilter(BaseFilter): ...
class TextSearchFilter(BaseFilter): ...
class DateFilter(BaseFilter): ...

# FilterServiceで統合管理
class FilterService:
    def apply_all_filters(self, file_infos, criteria):
        for filter in self.filters:
            file_infos = filter.filter(file_infos, criteria)
        return file_infos
```

**3. Streamlit AgGridの活用**:
- `GridOptionsBuilder`でカラムごとの設定を細かく制御
- `JsCode`で動的なJavaScriptコードを注入
- `allow_unsafe_jscode=True`でカスタムレンダラーを有効化
- `autoHeight=True`でコンテンツに応じた行の高さ自動調整

### 10.3 使用技術スタック（最終版）

| カテゴリ | 技術 | バージョン | 用途 |
|---------|------|-----------|------|
| 言語 | Python | 3.8+ | アプリケーション開発 |
| フレームワーク | Streamlit | >=1.30.0 | Webアプリケーション |
| テーブルUI | streamlit-aggrid | >=0.3.4 | 高度なテーブル表示 |
| データ処理 | pandas | >=2.0.0 | データ操作・変換 |
| パース | pyyaml | >=6.0 | YAMLフロントマター |
| 日付処理 | python-dateutil | >=2.8.0 | 日付パース・変換 |

---

## 11. クイックスタート

### 11.1 インストール

```bash
# リポジトリのクローン（またはダウンロード）
cd FSVisualizer/codes

# 依存パッケージのインストール
pip install -r requirements.txt
```

### 11.2 起動

```bash
# メインディレクトリに移動
cd main

# Streamlitアプリを起動
streamlit run app.py
```

### 11.3 使い方

1. ブラウザで `http://localhost:8501` を開く
2. 「index.mdのパス」にパスを入力（例: `../test/index.md`）
3. 「読込」ボタンをクリック
4. フィルタを使って絞り込み
   - 🔍 検索: キーワードを入力
   - 🎯 検索対象: 検索するカラムを選択
   - 🏷️ タグ: タグで絞り込み
   - 📅 日付: 作成日・更新日で絞り込み
5. 結果テーブルでソート・確認

詳細は`QUICKSTART.md`を参照してください。

---

## 12. 将来的な拡張案

1. **ファイル自動インデックス機能**
   - 指定ディレクトリ配下のmdファイルを自動スキャン
   - frontmatterから情報抽出してindex.md生成

2. **エクスポート機能**
   - フィルタリング結果をCSV/Excel出力

3. **ファイル編集機能**
   - アプリ内でメモやタグを直接編集

4. **カスタムビュー**
   - カラムの表示/非表示切り替え
   - カスタムソート保存

5. **グラフ・統計機能**
   - タグごとのファイル数グラフ
   - 時系列でのファイル作成トレンド
   - ファイルタイプ別の統計

### 12.2 パフォーマンス改善

- データのキャッシング機能
- 遅延ロード（Lazy Loading）
- 検索インデックスの構築

### 12.3 UI/UX改善

- ダークモード/ライトモードの切り替え
- カスタムテーマ設定
- キーボードショートカット
- ファイルプレビュー機能

---

## 13. 参考情報

### 13.1 公式ドキュメント
- [Streamlit公式ドキュメント](https://docs.streamlit.io/)
- [streamlit-aggrid公式](https://github.com/PablocFonseca/streamlit-aggrid)
- [pandas公式ドキュメント](https://pandas.pydata.org/docs/)

### 13.2 デザイン参考
- [Notion UI](https://www.notion.so/)
- [AG Grid公式サイト](https://www.ag-grid.com/)

### 13.3 関連ドキュメント
- [spec_index.md](./spec_index.md): index.md記入形式仕様書
- [codes/README.md](../codes/README.md): プロジェクト概要
- [codes/QUICKSTART.md](../codes/QUICKSTART.md): クイックスタートガイド
- [codes/CHANGELOG.md](../codes/CHANGELOG.md): 変更履歴

---

**ドキュメント履歴**:
- 2026-01-31: v1.0.0 - 最終版完成（全機能実装完了）
- 2026-01-31: 初版作成
