"""
データモデル

Single Responsibility Principle: 各クラスは単一のデータ構造を表現
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List
from pathlib import Path


@dataclass
class FileInfo:
    """
    ファイル情報を表現するデータクラス
    
    Attributes:
        path: ファイルの相対パス
        file_name: ファイル名
        dir_name: 親ディレクトリ名
        memo: メモ・説明文
        created_at: 作成日時
        updated_at: 更新日時
        tags: タグリスト
    """
    path: str
    file_name: str
    dir_name: str
    memo: str
    created_at: datetime
    updated_at: datetime
    tags: List[str] = field(default_factory=list)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'FileInfo':
        """
        辞書からFileInfoインスタンスを生成
        
        Args:
            data: ファイル情報を含む辞書
            
        Returns:
            FileInfoインスタンス
        """
        # パスからファイル名とディレクトリ名を抽出
        file_path = Path(data.get('path', ''))
        file_name = file_path.name
        dir_name = file_path.parent.name if file_path.parent != Path('.') else ''
        
        return cls(
            path=data.get('path', ''),
            file_name=file_name,
            dir_name=dir_name,
            memo=data.get('memo', ''),
            created_at=data.get('created_at', datetime.now()),
            updated_at=data.get('updated_at', datetime.now()),
            tags=data.get('tags', [])
        )
    
    def to_dict(self) -> dict:
        """
        FileInfoインスタンスを辞書に変換
        
        Returns:
            ファイル情報を含む辞書
        """
        return {
            'path': self.path,
            'file_name': self.file_name,
            'dir_name': self.dir_name,
            'memo': self.memo,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'tags': ', '.join(self.tags) if self.tags else ''
        }


@dataclass
class FilterCriteria:
    """
    フィルタリング条件を表現するデータクラス
    
    Attributes:
        search_text: テキスト検索文字列
        search_columns: 検索対象カラムのリスト
        selected_tags: 選択されたタグリスト
        created_date_start: 作成日の開始日
        created_date_end: 作成日の終了日
        updated_date_start: 更新日の開始日
        updated_date_end: 更新日の終了日
    """
    search_text: str = ""
    search_columns: List[str] = field(default_factory=lambda: ['path', 'file_name', 'dir_name', 'memo'])
    selected_tags: List[str] = field(default_factory=list)
    created_date_start: datetime = None
    created_date_end: datetime = None
    updated_date_start: datetime = None
    updated_date_end: datetime = None
    
    def is_empty(self) -> bool:
        """
        フィルタ条件が空かどうかを判定
        
        Returns:
            全ての条件が未設定の場合True
        """
        return (
            not self.search_text and
            not self.selected_tags and
            self.created_date_start is None and
            self.created_date_end is None and
            self.updated_date_start is None and
            self.updated_date_end is None
        )
