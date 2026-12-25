# usrlinebot2

東吳大學 USR 計畫的 LINE 聊天機器人，介紹芝山巖慶讚中元與四角頭。

- `linebotfunc_2.py`：Flask 服務與 LINE webhook（`/callback`）
- `replies.py`：每個關鍵字要回覆的文字、圖片與按鈕，修改內容只需要改這裡

## 環境變數

| 名稱 | 用途 |
| --- | --- |
| `LINE_CHANNEL_ACCESS_TOKEN` | LINE Channel access token，未設定無法啟動 |
| `LINE_CHANNEL_SECRET` | LINE Channel secret，未設定無法啟動 |
| `OPENAI_API_KEY` | `gpt:` 開頭的訊息使用 |

## 測試

```bash
python -m unittest
```
