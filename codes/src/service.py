"""
アプリケーションサービス層

Single Responsibility Principle: ビジネスロジックの調整に特化
Dependency Inversion Principle: インターフェースに依存
"""

from typing import List
from interfaces import IFileLoader, IParser
from models import FileInfo, FilterCriteria
from filters import FilterService


class FileSystemService:
    """
    ファイルシステムサービス
    
    ファイル読み込みとパース処理を統合
    """
    
    def __init__(self, loader: IFileLoader, parser: IParser):
        """
        Args:
            loader: ファイルローダー
            parser: パーサー
        """
        self.loader = loader
        self.parser = parser
    
    def load_and_parse(self, file_path: str) -> List[FileInfo]:
        """
        ファイルを読み込んでパース
        
        Args:
            file_path: ファイルパス
            
        Returns:
            FileInfoオブジェクトのリスト
            
        Raises:
            FileNotFoundError: ファイルが存在しない場合
            ValueError: パースに失敗した場合
        """
        # ファイル読み込み
        content = self.loader.load(file_path)
        
        # パース
        file_infos = self.parser.parse(content)
        
        if not file_infos:
            raise ValueError("パースされたデータが空です")
        
        return file_infos


class ApplicationService:
    """
    アプリケーション全体のサービス
    
    各サービスを統合して高レベルの操作を提供
    """
    
    def __init__(
        self,
        fs_service: FileSystemService,
        filter_service: FilterService
    ):
        """
        Args:
            fs_service: ファイルシステムサービス
            filter_service: フィルタサービス
        """
        self.fs_service = fs_service
        self.filter_service = filter_service
    
    def load_file_info(self, file_path: str) -> List[FileInfo]:
        """
        ファイル情報を読み込む
        
        Args:
            file_path: index.mdのパス
            
        Returns:
            FileInfoリスト
        """
        return self.fs_service.load_and_parse(file_path)
    
    def filter_file_info(
        self,
        file_infos: List[FileInfo],
        criteria: FilterCriteria
    ) -> List[FileInfo]:
        """
        ファイル情報をフィルタリング
        
        Args:
            file_infos: FileInfoリスト
            criteria: フィルタ条件
            
        Returns:
            フィルタリングされたFileInfoリスト
        """
        return self.filter_service.apply_filters(file_infos, criteria)
    
    def get_all_tags(self, file_infos: List[FileInfo]) -> List[str]:
        """
        全タグを取得
        
        Args:
            file_infos: FileInfoリスト
            
        Returns:
            タグリスト
        """
        return self.filter_service.extract_all_tags(file_infos)
