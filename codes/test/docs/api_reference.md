---
title: API仕様書
date: 2026-01-20
tags: [開発, API, ドキュメント]
description: API仕様書
---

# API仕様書

## エンドポイント一覧

### ファイル操作API

#### GET /api/files
ファイル一覧を取得

**レスポンス**
```json
{
  "files": [
    {
      "path": "./docs/sample.md",
      "name": "sample.md",
      "created_at": "2026-01-01"
    }
  ]
}
```

#### POST /api/files/filter
ファイルをフィルタリング

**リクエスト**
```json
{
  "tags": ["開発"],
  "search_text": "API"
}
```
