"""
パーサー実装

Single Responsibility Principle: ファイル読み込みとパース処理を分離
Open/Closed Principle: 新しいパーサータイプの追加が容易
"""

import re
from pathlib import Path
from typing import List
from datetime import datetime
from interfaces import IFileLoader, IParser
from models import FileInfo


class FileLoader(IFileLoader):
    """ファイル読み込みクラス"""
    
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
        file_path = Path(path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"ファイルが見つかりません: {path}")
        
        if not file_path.is_file():
            raise ValueError(f"指定されたパスはファイルではありません: {path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()


class MarkdownTableParser(IParser):
    """
    Markdownテーブル形式のパーサー
    
    期待される形式:
    | path | file_name | memo | created_at | updated_at | tags |
    |------|-----------|------|------------|------------|------|
    | ./docs/sample.md | sample.md | サンプル | 2026-01-01 | 2026-01-15 | [開発,メモ] |
    """
    
    def parse(self, content: str) -> List[FileInfo]:
        """
        MarkdownテーブルをパースしてFileInfoリストに変換
        
        Args:
            content: Markdownテーブルの内容
            
        Returns:
            FileInfoオブジェクトのリスト
        """
        file_infos = []
        lines = content.strip().split('\n')
        
        # ヘッダー行を検索
        header_idx = self._find_header_line(lines)
        if header_idx == -1:
            raise ValueError("テーブルヘッダーが見つかりません")
        
        # ヘッダーのカラム名を取得
        headers = self._parse_header(lines[header_idx])
        
        # データ行をパース (ヘッダー + セパレータの2行をスキップ)
        for line in lines[header_idx + 2:]:
            if not line.strip() or not line.strip().startswith('|'):
                continue
            
            file_info = self._parse_data_row(line, headers)
            if file_info:
                file_infos.append(file_info)
        
        return file_infos
    
    def _find_header_line(self, lines: List[str]) -> int:
        """
        ヘッダー行のインデックスを検索
        
        Args:
            lines: 行のリスト
            
        Returns:
            ヘッダー行のインデックス (見つからない場合は-1)
        """
        for idx, line in enumerate(lines):
            if '|' in line and 'path' in line.lower():
                return idx
        return -1
    
    def _parse_header(self, header_line: str) -> List[str]:
        """
        ヘッダー行をパースしてカラム名リストを取得
        
        Args:
            header_line: ヘッダー行の文字列
            
        Returns:
            カラム名のリスト
        """
        # パイプで分割し、前後の空白を削除
        columns = [col.strip() for col in header_line.split('|')]
        # 空の要素を除去
        return [col for col in columns if col]
    
    def _parse_data_row(self, row_line: str, headers: List[str]) -> FileInfo:
        """
        データ行をパースしてFileInfoオブジェクトに変換
        
        Args:
            row_line: データ行の文字列
            headers: ヘッダーのカラム名リスト
            
        Returns:
            FileInfoオブジェクト (パース失敗時はNone)
        """
        # パイプで分割し、前後の空白を削除
        values = [val.strip() for val in row_line.split('|')]
        # 空の要素を除去
        values = [val for val in values if val != '']
        
        if len(values) != len(headers):
            return None
        
        # カラム名と値を対応付け
        data = dict(zip(headers, values))
        
        try:
            # 日付をパース
            created_at = self._parse_date(data.get('created_at', ''))
            updated_at = self._parse_date(data.get('updated_at', ''))
            
            # タグをパース
            tags = self._parse_tags(data.get('tags', ''))
            
            # FileInfoオブジェクトを生成
            file_path = Path(data.get('path', ''))
            
            return FileInfo(
                path=str(file_path),
                file_name=file_path.name if file_path.name else data.get('file_name', ''),
                dir_name=file_path.parent.name if file_path.parent != Path('.') else '',
                memo=data.get('memo', ''),
                created_at=created_at,
                updated_at=updated_at,
                tags=tags
            )
        except Exception as e:
            print(f"データ行のパースに失敗: {row_line}, エラー: {e}")
            return None
    
    def _parse_date(self, date_str: str) -> datetime:
        """
        日付文字列をdatetimeオブジェクトに変換
        
        Args:
            date_str: 日付文字列
            
        Returns:
            datetimeオブジェクト
        """
        if not date_str:
            return datetime.now()
        
        # 複数の日付フォーマットに対応
        formats = [
            "%Y-%m-%d",
            "%Y-%m-%d %H:%M:%S",
            "%Y/%m/%d",
            "%Y/%m/%d %H:%M:%S"
        ]
        
        for fmt in formats:
            try:
                return datetime.strptime(date_str, fmt)
            except ValueError:
                continue
        
        # パースできない場合は現在時刻を返す
        print(f"日付のパースに失敗: {date_str}")
        return datetime.now()
    
    def _parse_tags(self, tags_str: str) -> List[str]:
        """
        タグ文字列をリストに変換
        
        Args:
            tags_str: タグ文字列 (例: "[開発,メモ]" or "開発,メモ")
            
        Returns:
            タグのリスト
        """
        if not tags_str:
            return []
        
        # ブラケットを削除
        tags_str = tags_str.strip('[]')
        
        # カンマで分割し、前後の空白を削除
        tags = [tag.strip() for tag in tags_str.split(',')]
        
        # 空のタグを除去
        return [tag for tag in tags if tag]
