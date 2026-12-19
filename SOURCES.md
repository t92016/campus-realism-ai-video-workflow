# 來源、署名與使用範圍

## 山獅霸的多重宇宙（mathruffian-dot）

原製片計畫以 [shanshiba-workflow-colab](https://github.com/mathruffian-dot/shanshiba-workflow-colab) 為主要參考。原案有人稱為「三師爸」，此處採 GitHub 專案實際署名。取用基準為 [c66f267c1fb10807fb80ea431c0324bac2251f9a](https://github.com/mathruffian-dot/shanshiba-workflow-colab/tree/c66f267c1fb10807fb80ea431c0324bac2251f9a)。原作者與本整理版分別維護。

- **企劃與先導**。前製交接列入 [shanshiba-drama](https://github.com/mathruffian-dot/shanshiba-workflow-colab/blob/c66f267c1fb10807fb80ea431c0324bac2251f9a/agent/skills/shanshiba-drama/SKILL.md)，參考短劇開發與生成前試映。影片 05 使用委託人核准的 V2.0 稿。
- **雲端架構**。參考 [cloud 說明](https://github.com/mathruffian-dot/shanshiba-workflow-colab/blob/c66f267c1fb10807fb80ea431c0324bac2251f9a/cloud/README.md)，將高負載推論送到 Colab，按批次取回成果。機型、地域查核、資源限制、恢復流程依實際工作站和當次授權調整。
- **實際派工**。批次 worker 呼叫專案內的 [h3_shot.py 同系工具](https://github.com/mathruffian-dot/shanshiba-workflow-colab/blob/c66f267c1fb10807fb80ea431c0324bac2251f9a/tools/h3_shot.py)，傳入首幀、人物、固定聲軌及動作。沒有假設本片工作副本和上游逐位元相同。
- [32 GB VRAM／64 GB RAM 版](https://github.com/mathruffian-dot/shanshiba-workflow-32gvram-64gram) 只用於本機配置比較。沒有把其他技能或該頻道的角色、劇本、聲音列為本片素材。

**本次重新整理**涵蓋校園寫實定妝、同教室反打、七人聲線、逐字介紹、跨鏡共用道具、局部換鏡、分軌與交接。工具與表單為此次重寫。原案內含的上游快照、技能原文及生成程式均未隨附。

## 使用前核對

- Copyright (c) 2026 山獅霸的多重宇宙 (mathruffian-dot)。上游[程式授權與例外](https://github.com/mathruffian-dot/shanshiba-workflow-colab/blob/c66f267c1fb10807fb80ea431c0324bac2251f9a/LICENSE)、[文件與素材 CC BY-NC 4.0](https://github.com/mathruffian-dot/shanshiba-workflow-colab/blob/c66f267c1fb10807fb80ea431c0324bac2251f9a/LICENSE-docs.md)、[第三方說明](https://github.com/mathruffian-dot/shanshiba-workflow-colab/blob/c66f267c1fb10807fb80ea431c0324bac2251f9a/THIRD_PARTY_NOTICES.md) 各有範圍。如另行取用，請依實際檔案保留聲明，注意非商業條件。
- Powered by [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) 指案例的動態影片推論。執行、部署和展示前核對[原授權與地域範圍](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE)，包括輸出使用限制。公開包未附模型、H3 程式碼或生成影格。
- 相關工具入口：[BreezyVoice](https://github.com/mtkresearch/BreezyVoice)、[VoxCPM](https://github.com/OpenBMB/VoxCPM)、[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)、[Whisper](https://github.com/openai/whisper)、[FFmpeg](https://ffmpeg.org/)。模型權重、程式與字型分別核對。
- [YouTube 示範片](https://www.youtube.com/watch?v=xFS9Dgz_pBw) 供觀看。此處未授予影片、真人肖像、聲音或學校識別的再利用權，也未替權利人指定新的開源授權。另作散布或商用前請確認相關權利。
