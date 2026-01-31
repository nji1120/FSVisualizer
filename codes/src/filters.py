"""
フィルタリング機能

Single Responsibility Principle: 各フィルタクラスは単一のフィルタリング責任を持つ
Open/Closed Principle: 新しいフィルタタイプの追加が容易
"""

from typing import List
from datetime import datetime
from interfaces import IFilter
from models import FileInfo, FilterCriteria


class TagFilter(IFilter):
    """タグによるフィルタリング (OR条件)"""
    
    def filter(self, file_infos: List[FileInfo], criteria: FilterCriteria) -> List[FileInfo]:
        """
        選択されたタグでフィルタリング
        
        Args:
            file_infos: FileInfoリスト
            criteria: フィルタ条件
            
        Returns:
            フィルタリングされたFileInfoリスト
        """
        if not criteria.selected_tags:
            return file_infos
        
        return [
            info for info in file_infos
            if any(tag in info.tags for tag in criteria.selected_tags)
        ]


class TextSearchFilter(IFilter):
    """テキスト検索によるフィルタリング"""
    
    def filter(self, file_infos: List[FileInfo], criteria: FilterCriteria) -> List[FileInfo]:
        """
        テキスト検索でフィルタリング
        
        Args:
            file_infos: FileInfoリスト
            criteria: フィルタ条件
            
        Returns:
            フィルタリングされたFileInfoリスト
        """
        if not criteria.search_text:
            return file_infos
        
        search_text_lower = criteria.search_text.lower()
        search_columns = criteria.search_columns if criteria.search_columns else ['path', 'file_name', 'dir_name', 'memo']
        
        filtered = []
        for info in file_infos:
            match = False
            for column in search_columns:
                value = getattr(info, column, '')
                if value and search_text_lower in str(value).lower():
                    match = True
                    break
            if match:
                filtered.append(info)
        
        return filtered


class DateFilter(IFilter):
    """日付範囲によるフィルタリング"""
    
    def filter(self, file_infos: List[FileInfo], criteria: FilterCriteria) -> List[FileInfo]:
        """
        日付範囲でフィルタリング
        
        Args:
            file_infos: FileInfoリスト
            criteria: フィルタ条件
            
        Returns:
            フィルタリングされたFileInfoリスト
        """
        filtered = file_infos
        
        # 作成日フィルタ
        if criteria.created_date_start and criteria.created_date_end:
            filtered = [
                info for info in filtered
                if criteria.created_date_start <= info.created_at.date() <= criteria.created_date_end
            ]
        
        # 更新日フィルタ
        if criteria.updated_date_start and criteria.updated_date_end:
            filtered = [
                info for info in filtered
                if criteria.updated_date_start <= info.updated_at.date() <= criteria.updated_date_end
            ]
        
        return filtered


class CompositeFilter(IFilter):
    """
    複合フィルタ
    
    複数のフィルタをAND条件で組み合わせる
    """
    
    def __init__(self, filters: List[IFilter]):
        """
        Args:
            filters: 適用するフィルタのリスト
        """
        self.filters = filters
    
    def filter(self, file_infos: List[FileInfo], criteria: FilterCriteria) -> List[FileInfo]:
        """
        全フィルタを順次適用
        
        Args:
            file_infos: FileInfoリスト
            criteria: フィルタ条件
            
        Returns:
            フィルタリングされたFileInfoリスト
        """
        result = file_infos
        
        for f in self.filters:
            result = f.filter(result, criteria)
        
        return result


class FilterService:
    """
    フィルタリングサービス
    
    フィルタの管理と実行を担当
    """
    
    def __init__(self):
        """複合フィルタを初期化"""
        self.composite_filter = CompositeFilter([
            TagFilter(),
            TextSearchFilter(),
            DateFilter()
        ])
    
    def apply_filters(self, file_infos: List[FileInfo], criteria: FilterCriteria) -> List[FileInfo]:
        """
        全フィルタを適用
        
        Args:
            file_infos: FileInfoリスト
            criteria: フィルタ条件
            
        Returns:
            フィルタリングされたFileInfoリスト
        """
        if criteria.is_empty():
            return file_infos
        
        return self.composite_filter.filter(file_infos, criteria)
    
    @staticmethod
    def extract_all_tags(file_infos: List[FileInfo]) -> List[str]:
        """
        全ファイルからユニークなタグリストを抽出
        
        Args:
            file_infos: FileInfoリスト
            
        Returns:
            ソート済みのユニークなタグリスト
        """
        all_tags = set()
        for info in file_infos:
            all_tags.update(info.tags)
        
        return sorted(list(all_tags))
