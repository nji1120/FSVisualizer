"""
データプレゼンター

Single Responsibility Principle: データの表示形式変換に特化
"""

from typing import List
import pandas as pd
import re
from interfaces import IDataPresenter
from models import FileInfo
from config import app_config


class DataFramePresenter(IDataPresenter):
    """DataFrameへの変換を担当するプレゼンター"""
    
    def to_dataframe(self, file_infos: List[FileInfo]) -> pd.DataFrame:
        """
        FileInfoリストをDataFrameに変換
        
        Args:
            file_infos: FileInfoリスト
            
        Returns:
            pandas DataFrame
        """
        if not file_infos:
            return pd.DataFrame()
        
        # FileInfoオブジェクトを辞書に変換
        data = [info.to_dict() for info in file_infos]
        
        # DataFrameを生成
        df = pd.DataFrame(data)
        
        # カラムの順序を指定
        columns_order = [
            'path',
            'file_name',
            'dir_name',
            'memo',
            'created_at',
            'updated_at',
            'tags'
        ]
        
        # 存在するカラムのみ選択
        existing_columns = [col for col in columns_order if col in df.columns]
        df = df[existing_columns]
        
        # 日付フォーマットを統一
        if 'created_at' in df.columns:
            df['created_at'] = pd.to_datetime(df['created_at']).dt.strftime(app_config.DATE_FORMAT)
        
        if 'updated_at' in df.columns:
            df['updated_at'] = pd.to_datetime(df['updated_at']).dt.strftime(app_config.DATE_FORMAT)
        
        return df
    
    def apply_highlight_for_aggrid(self, df: pd.DataFrame, search_text: str, selected_tags: List[str]) -> pd.DataFrame:
        """
        AgGrid用のハイライトを適用（現在は不使用、セルスタイルで対応）
        
        Args:
            df: DataFrame
            search_text: 検索テキスト
            selected_tags: 選択されたタグ
            
        Returns:
            元のDataFrame（ハイライトはJavaScriptで実装）
        """
        # AgGridではJavaScriptのcellStyleでハイライトを実装するため、
        # ここでは何も加工せずに返す
        return df
    
    def apply_highlight(self, df: pd.DataFrame, search_text: str, selected_tags: List[str]) -> pd.DataFrame:
        """
        検索テキストと選択タグにハイライトを適用（HTML用）
        
        Args:
            df: DataFrame
            search_text: 検索テキスト
            selected_tags: 選択されたタグ
            
        Returns:
            ハイライト適用済みのDataFrame
        """
        return self.apply_highlight_for_aggrid(df, search_text, selected_tags)
    
    def _highlight_text(self, text: str, search_text: str) -> str:
        """
        テキスト内の検索文字列をハイライト
        
        Args:
            text: 対象テキスト
            search_text: 検索文字列
            
        Returns:
            ハイライト適用済みテキスト
        """
        if not search_text or not text:
            return text
        
        # 大文字小文字を区別しない置換
        pattern = re.compile(re.escape(search_text), re.IGNORECASE)
        highlighted = pattern.sub(
            lambda m: f'<span style="background-color: #ffd60a; color: #000; padding: 2px 4px; border-radius: 3px; font-weight: 500;">{m.group(0)}</span>',
            text
        )
        return highlighted
    
    def _highlight_tags(self, tags_text: str, selected_tags: List[str]) -> str:
        """
        タグテキスト内の選択タグをハイライト
        
        Args:
            tags_text: タグテキスト（カンマ区切り）
            selected_tags: 選択されたタグリスト
            
        Returns:
            ハイライト適用済みタグテキスト
        """
        if not selected_tags or not tags_text:
            return tags_text
        
        # タグを分割
        tags = [tag.strip() for tag in tags_text.split(',')]
        
        # 選択されたタグをハイライト
        highlighted_tags = []
        for tag in tags:
            if tag in selected_tags:
                highlighted_tags.append(f'<span style="background-color: #4a9eff; color: #fff; padding: 2px 6px; border-radius: 4px; font-weight: 500;">{tag}</span>')
            else:
                highlighted_tags.append(tag)
        
        return ', '.join(highlighted_tags)
    
    def get_column_config(self) -> dict:
        """
        Streamlitのカラム設定を取得
        
        Returns:
            カラム設定の辞書
        """
        return {
            'path': {
                'label': 'パス',
                'width': 'medium'
            },
            'file_name': {
                'label': 'ファイル名',
                'width': 'medium'
            },
            'dir_name': {
                'label': 'ディレクトリ',
                'width': 'small'
            },
            'memo': {
                'label': 'メモ',
                'width': 'large'
            },
            'created_at': {
                'label': '作成日',
                'width': 'small'
            },
            'updated_at': {
                'label': '更新日',
                'width': 'small'
            },
            'tags': {
                'label': 'タグ',
                'width': 'medium'
            }
        }
