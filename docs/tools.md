# 本機工具

在 repo 根目錄用 Python 3.10+ 執行。Windows 若管線輸出繁中亂碼，可用 python -X utf8 取代 python。每個新輸出目錄須尚未存在。已有工作區跳過 init。每次 cards 和 audit 改用新版本目錄，保留上次的人工紀錄。

```sh
python tools/campus.py init ../film
python tools/campus.py check ../film/plan.json
python tools/campus.py cards ../film/plan.json ../film/qa/r001
python tools/campus.py audit ../film/plan.json ../film/delivery/final.mp4 ../film/qa/check-r001
```

| 指令 | 產物或檢查 |
|---|---|
| init | 在 repo 外建私有目錄。assets、voices 存參考與乾音，jobs 放派工，native 放原生片，tracks 放分軌，delivery 放成片，qa 放驗收。覆核並替換所有兩鏡示例資料 |
| check | 驗算從第 0 格開始、連續無重疊、總格數、鏡號、台詞與介紹 ID 唯一性和台詞總段數。同層有 lines.csv 時一併核對 ID、所屬鏡號、講者、聲線及文字非空 |
| cards | 每鏡生成一份附前後狀態的 Markdown 驗收表。前一鏡尾和下一鏡首須人工核實，另為插鏡複製表格 |
| audit | 需 ffmpeg 與 ffprobe 在 PATH。針對首條影像和首條聲音，核對尺寸、格率、解碼格數、逐格時間戳、取樣率與聲道數，可取得時檢查音軌長度。輸出 result.json、SHA-256 及首尾 PNG。失敗退出非零，部分輸出不可當作通過 |

### 資料約定

- [plan.json](../templates/plan.json) 以交付成片為準，使用整數固定 fps，第一格 0，end 指下一鏡起格。例 [0,120) 在 30 fps 為 4 秒。審核輸出預期從 PTS 0 開始，容許偏差 1 ms，音軌時長容差 50 ms。變動格率、非整數格率或非零起始需調整工具。
- S、D、I 後面至少兩位數。每個 D 指定一個主要歸屬鏡，跨鏡聲音用 lines.csv 全片毫秒欄記錄，字幕可以一段多行。I 代表一次登場事件。無對白用空陣列。asset_id、voice_id 和 speaker 對應需人工核對。CSV 欄內含半形逗號時加雙引號。
- [案例](../examples/film05.json) 不附私人媒體與完整台詞表。check 可獨立驗算，cards 可輸出 11 份練習用鏡卡。audit 需另有同版交付檔。它不會驗出人臉漂移、音色、講錯字、字幕遮臉或未授權使用，仍須[實際看聽](qc.md)。
- 使用 init 前確認目的地為私有目錄。本 repo 的忽略規則僅供輔助，不能取代人工查核或阻止其他同步工具。
