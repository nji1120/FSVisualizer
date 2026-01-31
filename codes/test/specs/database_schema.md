---
title: データベーススキーマ
date: 2026-01-22
tags: [開発, 設計, データベース]
description: データベーススキーマ定義
---

# データベーススキーマ

## テーブル定義

### files テーブル

| カラム名 | 型 | 制約 | 説明 |
|---------|-----|------|------|
| id | INTEGER | PRIMARY KEY | ファイルID |
| path | TEXT | NOT NULL | ファイルパス |
| file_name | TEXT | NOT NULL | ファイル名 |
| dir_name | TEXT | | ディレクトリ名 |
| memo | TEXT | | メモ |
| created_at | DATETIME | NOT NULL | 作成日時 |
| updated_at | DATETIME | NOT NULL | 更新日時 |

### tags テーブル

| カラム名 | 型 | 制約 | 説明 |
|---------|-----|------|------|
| id | INTEGER | PRIMARY KEY | タグID |
| name | TEXT | NOT NULL UNIQUE | タグ名 |

### file_tags テーブル

| カラム名 | 型 | 制約 | 説明 |
|---------|-----|------|------|
| file_id | INTEGER | FOREIGN KEY | ファイルID |
| tag_id | INTEGER | FOREIGN KEY | タグID |

## インデックス

- files.path にインデックス
- tags.name にインデックス
- file_tags (file_id, tag_id) に複合インデックス
