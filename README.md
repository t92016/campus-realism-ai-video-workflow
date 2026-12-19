# 校園寫實風 AI 影片工作流

**[▶ 看成片《相互尊重，親師合作》｜YouTube](https://www.youtube.com/watch?v=xFS9Dgz_pBw)**

一場碰落鉛筆盒的意外，片中演了兩次。第二次沿用同一段落物畫面和碰撞聲，只改學生的反應。這是這套工作流的核心做法之一。先固定角色、場景與事件，再用表情、停頓和剪接說故事。

本專案把 88 秒、11 鏡、7 位角色、15 句對白與 1 段旁白的製作經驗，整理成能交給另一位 AI agent 的繁體中文流程。新片可以自行設定片長、角色數、格率和分鏡。**校園寫實風**採自然人體比例、柔和窗光、低飽和色彩與克制的數位筆觸，重視臺灣校園日常和說話時的細微反應。

## 可直接複製的製片提示詞

點選下方文字區塊右上角的複製按鈕，貼到新的 Session 或其他 AI Agent，再附上這次的影片主題、腳本或素材位置。

```text
請使用我建立的「校園寫實風 AI 影片工作流」製作這次的影片。

GitHub 專案網址
https://github.com/t92016/campus-realism-ai-video-workflow

請先完整閱讀 AGENTS.md、README.md、docs 資料夾內的製作手冊、角色與聲線盤點、生成派工、品質驗收及影片05實際製作案例。

請以《相互尊重，親師合作》的成片品質作為製作基準，沿用校園寫實風的角色設計、場景光影、人物比例、固定聲線、動態角色介紹、繁體中文字幕、配樂及音效製作方式。

使用這個工作流建立本次影片的專屬角色資產表、聲線表、逐鏡製作表、品質驗收表及跨 Session 交接紀錄。

請嚴格執行原生影格、角色身份、動作連續性、視線、嘴型、音效對點、字幕及首尾幀銜接的品質檢查。未通過的問題由你主動修正，完成後集中提供審閱。

全程使用繁體中文工作。涉及付費運算資源時，先依工作流確認當輪授權範圍。
```

## 給下一個 session

把下段直接交給能讀取檔案的 agent。沒有自動載入 AGENTS.md 的工具也適用。

> 請讀 [AGENTS.md](AGENTS.md)、[製作手冊](docs/production.md) 和 [校園案例](docs/case-study.md)。使用繁體中文。先判斷新作或續作，核對私有工作區的交接紀錄、定稿與資產授權。盤點缺項後先完成能在本機處理的前製。依鏡號建立逐鏡表和驗收證據，先測最難的一鏡，再批次生成。付費運算須先確認本輪資源範圍。交接時寫明已採用、退件、未驗項及下一個可執行動作。

| 想做什麼 | 入口 |
|---|---|
| 瞭解兩個 session、六個批次和各鏡實際切點 | [製作復盤](docs/case-study.md) · [可驗算時間軸](examples/film05.json) |
| 查每個角色、聲線、場景、模型和執行位置 | [資產與環境](docs/inventory.md) |
| 產生新片、設計提示、固定畫面與聲音 | [製作手冊](docs/production.md) · [鏡頭提示與派工](docs/render.md) |
| 檢查肩點、步態、對嘴、字幕、混音與局部修補 | [驗收手冊](docs/qc.md) · [工具](docs/tools.md) |
| 查看山獅霸及其他來源與使用界線 | [來源與權利說明](SOURCES.md) |

## 先在本機試跑

需要 Python 3.10 以上。時間軸檢查和建立新片只用標準函式庫。影片檢查另需 FFmpeg、ffprobe。以下指令不會開機、下載模型或上傳檔案。

```sh
python tools/campus.py check examples/film05.json
python tools/campus.py init ../my-school-film
python tools/campus.py check ../my-school-film/plan.json
python -m unittest discover -s tests
```

新工作區包含可替換的兩鏡示例、角色與聲線表、逐鏡驗收單、交接檔和私有素材目錄。請在 **repo 外** 放工作區。這裡提供可執行的製片規劃、拆鏡、查核與交接工具。出圖、語音和影片生成仍需另備有權使用的素材、模型和運算環境。

## 實際分工

| 工序 | 本片做法 |
|---|---|
| 定妝、空景、構圖與實拍修臉 | Codex 內建 Image Gen，精確後端版號未記錄 |
| 試音和正式配音 | Colab 上的 BreezyVoice、VoxCPM2，另以 Qwen3-TTS VoiceDesign 試音 |
| 動態分鏡與對嘴 | Colab L4 上的 MiniMax H3 與 ComfyUI，固定首幀及已選乾音 |
| 追蹤、音樂音效、字幕、剪輯與交付 | 本機 Python、NumPy、Pillow、FFmpeg 等，保存分軌與可重剪片段，另驗證雲端副本 |

製片參考 **山獅霸的多重宇宙（mathruffian-dot）** 分享的 [Colab 工作流](https://github.com/mathruffian-dot/shanshiba-workflow-colab/tree/c66f267c1fb10807fb80ea431c0324bac2251f9a)。本機 32 GB VRAM 版作配置對照。這份公開整理重新撰寫工作表和工具，沒有附原片真人照片、聲音樣本、上游程式、模型或雲端憑證。
