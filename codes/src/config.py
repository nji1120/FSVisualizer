"""
設定ファイル

アプリケーション全体で使用する定数や設定値を管理
"""

from dataclasses import dataclass


@dataclass
class UIConfig:
    """UI関連の設定"""
    PRIMARY_COLOR: str = "#2e2e2e"      # 背景色
    SECONDARY_COLOR: str = "#3a3a3a"    # カード背景
    TEXT_COLOR: str = "#e0e0e0"         # テキスト
    ACCENT_COLOR: str = "#4a9eff"       # アクセントカラー
    
    PAGE_TITLE: str = "FSVisualizer"
    PAGE_ICON: str = "📁"
    LAYOUT: str = "wide"


@dataclass
class AppConfig:
    """アプリケーション全体の設定"""
    MAX_FILE_COUNT: int = 10000
    DATE_FORMAT: str = "%Y-%m-%d"
    DATETIME_FORMAT: str = "%Y-%m-%d %H:%M:%S"


# シングルトンインスタンス
ui_config = UIConfig()
app_config = AppConfig()
