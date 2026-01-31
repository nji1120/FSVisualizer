"""
FSVisualizer メインアプリケーション

SOLID原則に基づいたクリーンアーキテクチャ:
- Single Responsibility: 各クラスは単一の責任
- Open/Closed: 拡張に開いて修正に閉じている
- Liskov Substitution: インターフェース実装による置換可能性
- Interface Segregation: 適切なインターフェース分離
- Dependency Inversion: 抽象への依存
"""

import sys
from pathlib import Path

# srcディレクトリをパスに追加
sys.path.append(str(Path(__file__).parent.parent / "src"))

import streamlit as st
from parser import FileLoader, MarkdownTableParser
from filters import FilterService
from presenter import DataFramePresenter
from service import FileSystemService, ApplicationService
from ui import UIManager


class FSVisualizerApp:
    """
    FSVisualizerアプリケーションのメインクラス
    
    依存性の注入とアプリケーションフローを管理
    """
    
    def __init__(self):
        """依存性を注入してアプリケーションを初期化"""
        # サービス層の構築
        file_loader = FileLoader()
        parser = MarkdownTableParser()
        fs_service = FileSystemService(file_loader, parser)
        filter_service = FilterService()
        
        self.app_service = ApplicationService(fs_service, filter_service)
        
        # プレゼンテーション層の構築
        presenter = DataFramePresenter()
        self.ui_manager = UIManager(presenter)
    
    def run(self) -> None:
        """アプリケーションを実行"""
        # ページ設定
        self.ui_manager.setup_page_config()
        self.ui_manager.apply_custom_css()
        
        # タイトル表示
        self.ui_manager.render_title()
        
        # ファイル入力
        file_path, load_button = self.ui_manager.render_file_input()
        
        # ファイル読み込み処理
        if load_button and file_path:
            self._handle_file_load(file_path)
        
        # データが読み込まれている場合、フィルタと表示
        if 'file_infos' in st.session_state:
            self._render_data_view()
    
    def _handle_file_load(self, file_path: str) -> None:
        """
        ファイル読み込み処理
        
        Args:
            file_path: 読み込むファイルのパス
        """
        try:
            # ファイル情報を読み込み
            file_infos = self.app_service.load_file_info(file_path)
            
            # セッションステートに保存
            st.session_state['file_infos'] = file_infos
            
            # 成功メッセージ
            self.ui_manager.show_success(
                f"{len(file_infos)}件のファイル情報を読み込みました"
            )
            
        except FileNotFoundError as e:
            self.ui_manager.show_error(f"ファイルが見つかりません: {e}")
        except ValueError as e:
            self.ui_manager.show_error(f"データの解析に失敗しました: {e}")
        except Exception as e:
            self.ui_manager.show_error(f"予期しないエラーが発生しました: {e}")
    
    def _render_data_view(self) -> None:
        """データビューを表示"""
        file_infos = st.session_state['file_infos']
        
        # 全タグを取得
        all_tags = self.app_service.get_all_tags(file_infos)
        
        # フィルタUIを表示
        criteria = self.ui_manager.render_filter_section(file_infos, all_tags)
        
        # フィルタリング実行
        filtered_infos = self.app_service.filter_file_info(file_infos, criteria)
        
        # 結果ヘッダーを表示
        self.ui_manager.render_results_header(
            len(filtered_infos),
            len(file_infos)
        )
        
        # データテーブルを表示（ハイライト付き）
        self.ui_manager.render_data_table(
            filtered_infos,
            search_text=criteria.search_text,
            selected_tags=criteria.selected_tags
        )


def main():
    """アプリケーションエントリーポイント"""
    app = FSVisualizerApp()
    app.run()


if __name__ == "__main__":
    main()
