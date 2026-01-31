"""
インターフェース定義

Interface Segregation Principle & Dependency Inversion Principle:
具象クラスではなく抽象インターフェースに依存する
"""

from abc import ABC, abstractmethod
from typing import List
from models import FileInfo, FilterCriteria


class IFileLoader(ABC):
    """ファイル読み込みインターフェース"""
    
    @abstractmethod
    def load(self, path: str) -> str:
        """
        ファイルを読み込む
        
        Args:
            path: ファイルパス
            
        Returns:
            ファイルの内容
            
        Raises:
            FileNotFoundError: ファイルが存在しない場合
        """
        pass


class IParser(ABC):
    """パーサーインターフェース"""
    
    @abstractmethod
    def parse(self, content: str) -> List[FileInfo]:
        """
        コンテンツをパースしてFileInfoリストに変換
        
        Args:
            content: パース対象のコンテンツ
            
        Returns:
            FileInfoオブジェクトのリスト
        """
        pass


class IFilter(ABC):
    """フィルターインターフェース"""
    
    @abstractmethod
    def filter(self, file_infos: List[FileInfo], criteria: FilterCriteria) -> List[FileInfo]:
        """
        フィルタ条件に基づいてファイル情報をフィルタリング
        
        Args:
            file_infos: フィルタリング対象のFileInfoリスト
            criteria: フィルタ条件
            
        Returns:
            フィルタリングされたFileInfoリスト
        """
        pass


class IDataPresenter(ABC):
    """データ表示インターフェース"""
    
    @abstractmethod
    def to_dataframe(self, file_infos: List[FileInfo]):
        """
        FileInfoリストをDataFrameに変換
        
        Args:
            file_infos: FileInfoリスト
            
        Returns:
            pandas DataFrame
        """
        pass
