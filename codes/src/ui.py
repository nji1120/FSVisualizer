"""
UI表示機能

Single Responsibility Principle: UI表示に特化したクラス
"""

import streamlit as st
from st_aggrid import AgGrid, GridOptionsBuilder, JsCode
from typing import List, Tuple, Optional
from datetime import date
from models import FileInfo, FilterCriteria
from presenter import DataFramePresenter
from config import ui_config


class UIManager:
    """
    UI管理クラス
    
    Streamlit UIの構築と管理を担当
    """
    
    def __init__(self, presenter: DataFramePresenter):
        """
        Args:
            presenter: データプレゼンター
        """
        self.presenter = presenter
    
    def setup_page_config(self) -> None:
        """ページ設定を初期化"""
        st.set_page_config(
            page_title=ui_config.PAGE_TITLE,
            page_icon=ui_config.PAGE_ICON,
            layout=ui_config.LAYOUT
        )
    
    def apply_custom_css(self) -> None:
        """カスタムCSSを適用"""
        css = f"""
        <style>
        /* Notionダークモード風のスタイル */
        .stApp {{
            background-color: {ui_config.PRIMARY_COLOR};
        }}
        
        .stDataFrame {{
            background-color: {ui_config.SECONDARY_COLOR};
        }}
        
        /* フィルタセクションのスタイル */
        .filter-section {{
            background-color: {ui_config.SECONDARY_COLOR};
            padding: 1rem;
            border-radius: 8px;
            margin-bottom: 1rem;
        }}
        
        /* テーブルヘッダーのスタイル */
        thead tr th {{
            background-color: {ui_config.SECONDARY_COLOR} !important;
            color: {ui_config.TEXT_COLOR} !important;
        }}
        
        /* アクセントカラー */
        .stButton>button {{
            background-color: {ui_config.ACCENT_COLOR};
            color: white;
        }}
        
        /* カスタムテーブルスタイル - StreamlitのDataFrameに合わせる */
        .custom-table {{
            width: 100%;
            border-collapse: collapse;
            font-family: "Source Sans Pro", sans-serif;
            font-size: 14px;
            background-color: rgb(38, 39, 48);
            color: rgb(250, 250, 250);
            border-radius: 4px;
            overflow: hidden;
        }}
        
        .custom-table thead {{
            background-color: rgb(38, 39, 48);
            border-bottom: 1px solid rgb(49, 51, 63);
        }}
        
        .custom-table thead th {{
            padding: 0.5rem 0.75rem;
            text-align: left;
            font-weight: 600;
            color: rgb(250, 250, 250);
            border-bottom: 1px solid rgb(49, 51, 63);
            white-space: nowrap;
            cursor: pointer;
            user-select: none;
            position: relative;
        }}
        
        .custom-table thead th:hover {{
            background-color: rgb(49, 51, 63);
        }}
        
        .custom-table thead th::after {{
            content: ' ⇅';
            font-size: 10px;
            color: rgb(150, 150, 150);
            margin-left: 5px;
        }}
        
        .custom-table thead th.sort-asc::after {{
            content: ' ↑';
            color: rgb(74, 158, 255);
        }}
        
        .custom-table thead th.sort-desc::after {{
            content: ' ↓';
            color: rgb(74, 158, 255);
        }}
        
        .custom-table tbody tr {{
            border-bottom: 1px solid rgb(49, 51, 63);
            transition: background-color 0.15s ease;
        }}
        
        .custom-table tbody tr:hover {{
            background-color: rgb(49, 51, 63);
        }}
        
        .custom-table tbody td {{
            padding: 0.5rem 0.75rem;
            color: rgb(250, 250, 250);
            vertical-align: middle;
        }}
        
        .custom-table tbody tr:last-child {{
            border-bottom: none;
        }}
        
        /* ハイライト表示 */
        .highlight-text {{
            background-color: #ffd60a;
            color: #000;
            padding: 2px 4px;
            border-radius: 3px;
            font-weight: 500;
        }}
        
        .highlight-tag {{
            background-color: #4a9eff;
            color: #fff;
            padding: 2px 6px;
            border-radius: 4px;
            font-weight: 500;
        }}
        
        /* テーブルコンテナ */
        .table-container {{
            width: 100%;
            overflow-x: auto;
            border: 1px solid rgb(49, 51, 63);
            border-radius: 4px;
            background-color: rgb(38, 39, 48);
        }}
        </style>
        """
        st.markdown(css, unsafe_allow_html=True)
    
    def render_title(self) -> None:
        """タイトルを表示"""
        st.title(f"{ui_config.PAGE_ICON} {ui_config.PAGE_TITLE}")
        st.markdown("---")
    
    def render_file_input(self) -> Tuple[str, bool]:
        """
        ファイル入力UIを表示
        
        Returns:
            (ファイルパス, ロードボタンが押されたか)
        """
        col1, col2 = st.columns([4, 1])
        
        with col1:
            file_path = st.text_input(
                "📁 index.mdのパス",
                value="",
                placeholder="例: ./data/index.md"
            )
        
        with col2:
            st.write("")  # 垂直位置調整
            st.write("")  # 垂直位置調整
            load_button = st.button("Load", use_container_width=True)
        
        return file_path, load_button
    
    def render_filter_section(self, file_infos: List[FileInfo], all_tags: List[str]) -> FilterCriteria:
        """
        フィルタセクションを表示
        
        Args:
            file_infos: FileInfoリスト
            all_tags: 全タグリスト
            
        Returns:
            フィルタ条件
        """
        st.subheader("🔍 フィルタ")
        
        criteria = FilterCriteria()
        
        # 2カラムレイアウト
        col1, col2 = st.columns(2)
        
        with col1:
            # テキスト検索
            criteria.search_text = st.text_input(
                "🔍 テキスト検索",
                placeholder="検索テキストを入力..."
            )
            
            # 検索対象カラム選択（常に表示）
            criteria.search_columns = st.multiselect(
                "🎯 検索対象カラム",
                options=['path', 'file_name', 'dir_name', 'memo'],
                default=['path', 'file_name', 'dir_name', 'memo'],
                help="検索する対象のカラムを選択してください"
            )
            
            # タグフィルタ
            criteria.selected_tags = st.multiselect(
                "🏷️ タグ",
                options=all_tags,
                default=[]
            )
        
        with col2:
            # 作成日フィルタ
            st.write("📅 作成日範囲")
            created_dates = st.date_input(
                "作成日",
                value=[],
                label_visibility="collapsed"
            )
            if created_dates and len(created_dates) == 2:
                criteria.created_date_start = created_dates[0]
                criteria.created_date_end = created_dates[1]
            
            # 更新日フィルタ
            st.write("📅 更新日範囲")
            updated_dates = st.date_input(
                "更新日",
                value=[],
                label_visibility="collapsed"
            )
            if updated_dates and len(updated_dates) == 2:
                criteria.updated_date_start = updated_dates[0]
                criteria.updated_date_end = updated_dates[1]
        
        st.markdown("---")
        
        return criteria
    
    def render_results_header(self, filtered_count: int, total_count: int) -> None:
        """
        結果ヘッダーを表示
        
        Args:
            filtered_count: フィルタ後の件数
            total_count: 全体の件数
        """
        if filtered_count == total_count:
            st.subheader(f"📊 結果: {total_count}件")
        else:
            st.subheader(f"📊 結果: {filtered_count}件 / 全{total_count}件")
    
    def render_data_table(self, file_infos: List[FileInfo], search_text: str = "", selected_tags: List[str] = None) -> None:
        """
        データテーブルを表示（AgGrid + JsCode でハイライト）
        
        Args:
            file_infos: 表示するFileInfoリスト
            search_text: 検索テキスト（ハイライト用）
            selected_tags: 選択されたタグ（ハイライト用）
        """
        if not file_infos:
            st.info("表示するデータがありません")
            return
        
        # DataFrameに変換
        df = self.presenter.to_dataframe(file_infos)
        
        # AgGridの設定
        gb = GridOptionsBuilder.from_dataframe(df)
        
        # 基本設定
        gb.configure_default_column(
            resizable=True,
            filterable=True,
            sortable=True,
            editable=False,
            wrapText=True,
            autoHeight=True  # セルの高さを自動調整
        )
        
        # 検索テキストでハイライト
        if search_text:
            import json
            search_text_escaped = json.dumps(search_text)
            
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
            
            # 検索対象カラムにレンダラーを適用
            for col in ['path', 'file_name', 'dir_name', 'memo']:
                if col in df.columns:
                    gb.configure_column(col, cellRenderer=highlight_renderer)
        
        # タグでハイライト
        if selected_tags and 'tags' in df.columns:
            import json
            selected_tags_escaped = json.dumps(selected_tags)
            
            tag_highlight_renderer = JsCode(f"""
                class TagHighlightRenderer {{
                    init(params) {{
                        this.eGui = document.createElement('div');
                        this.eGui.style.whiteSpace = 'normal';
                        this.eGui.style.wordWrap = 'break-word';
                        this.eGui.style.lineHeight = '1.5';
                        this.eGui.style.padding = '8px 4px';
                        
                        let value = params.value ? params.value.toString() : '';
                        const selectedTags = {selected_tags_escaped};
                        
                        if (selectedTags && selectedTags.length > 0 && value) {{
                            for (let tag of selectedTags) {{
                                const regex = new RegExp('(' + tag.replace(/[.*+?^${{}}()|[\\]\\\\]/g, '\\\\$&') + ')', 'gi');
                                value = value.replace(regex, '<span style="background-color: #4a9eff; color: #fff; padding: 2px 6px; border-radius: 4px; font-weight: 500;">$1</span>');
                            }}
                        }}
                        
                        this.eGui.innerHTML = value;
                    }}
                    getGui() {{
                        return this.eGui;
                    }}
                }}
            """)
            
            gb.configure_column('tags', cellRenderer=tag_highlight_renderer)
        
        # 選択不可
        gb.configure_selection(selection_mode='disabled')
        
        # グリッドオプション
        gb.configure_grid_options(
            domLayout='normal',
            suppressRowClickSelection=True
        )
        
        grid_options = gb.build()
        
        # AgGridで表示
        AgGrid(
            df,
            gridOptions=grid_options,
            height=600,
            theme='streamlit',
            allow_unsafe_jscode=True,
            fit_columns_on_grid_load=False
        )
    
    def show_success(self, message: str) -> None:
        """成功メッセージを表示"""
        st.success(f"✅ {message}")
    
    def show_error(self, message: str) -> None:
        """エラーメッセージを表示"""
        st.error(f"❌ {message}")
    
    def show_info(self, message: str) -> None:
        """情報メッセージを表示"""
        st.info(f"ℹ️ {message}")
