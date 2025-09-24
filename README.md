# Google ADK Arithmetic Agent

This project is a simple Google ADK agent that can perform basic arithmetic operations.

## Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/gemini-cli-google-adk-example.git
    cd gemini-cli-google-adk-example
    ```

2.  **Install dependencies with uv:**

    ```bash
    uv pip install -e . 
    ```

3.  **Set up your API key:**

    Create a `.env` file in the root of the project and add your Google API key:

    ```
    GOOGLE_GENAI_USE_VERTEXAI=FALSE
    GOOGLE_API_KEY=PASTE_YOUR_ACTUAL_API_KEY_HERE
    ```

## Usage

**重要提示：** `adk` 指令必須在您專案的 **父目錄** (也就是包含 `gemini-cli-google-adk-example` 資料夾的那個目錄) 中執行，**而不是**在專案資料夾內部。

以這個專案為例，您應該先位於 `C:\Users\8304018\OneDrive\Documents\GitHub\Batch runner` 目錄下，然後再執行以下指令。

有兩種方式可以執行您的 Agent：

*   **Web UI:**

    ```bash
    adk web
    ```

    Open `http://localhost:8000` in your browser, select `gemini-cli-google-adk-example` from the dropdown, and start chatting.

*   **Terminal:**

    ```bash
    adk run gemini-cli-google-adk-example
    ```

## Example Prompts

*   `1 + 2`
*   `5 - 3`
*   `4 * 6`
*   `10 / 2`
*   `What is 123 plus 456?`
*   `Calculate 9 multiplied by 7`

---

## 學習心得報告

### **標題：學習 Google Gemini CLI 多步驟任務實戰心得報告**

#### **前言與總結**

本次學習旨在跟隨 Simon Chan 先生在 Medium 上發表的文章《Gemini CLI (Google ADK) AI Agent》，親身體驗並實作一個具備多步驟任務執行能力的 AI Agent。整個過程不僅成功複製了文章中的四則運算 Agent，更意外地演變成一場 Gemini CLI 與 Codex CLI 的協同作戰，深刻體會到新時代 AI 工具如何改變開發者工作流程。

我的初步感想是：「當老闆真好，動動嘴什麼都好了。」這句話精準地描繪了這次的體驗。開發者的角色從傳統的「程式碼撰寫者」轉變為「任務指揮官」，負責定義目標、審核結果、並在關鍵時刻做出決策，而繁瑣的實作細節則交由 AI Agent 高效完成。

#### **第一部分：使用 Gemini CLI 實作核心功能**

學習之初，我向 Gemini CLI 下達了一個清晰的多步驟指令：

1.  **研究** Google ADK 的入門文件。
2.  **建立**一個名為 `gemini-cli-google-adk-example` 的專案資料夾。
3.  **產生**四則運算的 Agent 相關 Python 程式碼 (`agent.py`, `__init__.py`)。
4.  **說明**如何安裝與使用這個專案。

Gemini CLI 的表現堪稱完美，它精準地理解了我的意圖，並將其拆解為一系列具體的工具調用：

*   **`WebFetch`**: 首先，它使用此工具讀取我提供的 URL，迅速掌握了 Google ADK 的核心概念。
*   **`mkdir` & `WriteFile`**: 接著，它有條不紊地建立資料夾、撰寫 `agent.py` 的四則運算函式、建立 `__init__.py`，並為 `.env` 檔案預留了位置。程式碼品質優良，結構清晰。
*   **提供說明**: 完成檔案建立後，它主動提供了非常詳盡的 `README` 式說明，包括如何安裝 `google-adk`、如何設定 API 金鑰、以及如何透過 `adk web` (網頁介面) 和 `adk run` (終端機) 兩種方式啟動 Agent。

這個階段展現了 Gemini CLI 作為一個「任務執行者」的強大能力。對於目標明確、步驟清晰的任務，它能提供極高的自動化程度，省去了大量手動建立檔案和撰寫樣板程式碼的時間。

#### **第二部分：使用 Codex CLI 處理周邊環境設定**

在準備執行專案時，我意識到 Python 虛擬環境的設定問題。這是一個較為開放且涉及個人開發習慣的「周邊任務」。我決定切換到另一個終端機，讓專精於程式碼與開發環境的 Codex CLI 來處理。

我的需求是：

1.  使用 `uv` 來初始化專案。
2.  使用 `uv` 且與我現有的 Miniconda 虛擬環境結合使用，以節省空間。

Codex CLI 在此展現了其作為「技術顧問」的價值：

*   **`uv init`**: 它迅速地執行了初始化指令，建立了 `pyproject.toml` 等設定檔。 但是不做 **`uv venv`** 因為要用 Miniconda. 
*   **提供專業建議**: 當我提出混合使用 Conda 和 `uv` 的想法時，它沒有直接執行，而是先給出了詳盡的分析，說明了這種做法的可行性、潛在的版本衝突風險，以及與完全隔離的 `.venv` 環境的優劣比較。這種顧問式的互動非常有價值。
*   **解決環境差異**: 它注意到我的 Conda 環境是 Python 3.10，而 `pyproject.toml` 預設為 `>3.13`，於是主動（在我批准後）修改了 `pyproject.toml` 和 `.python-version` 檔案，使專案設定與我的實際環境保持一致。

#### **第三部分：AI 協作與偵錯**

環境設定妥當後，我回到 Gemini CLI 繼續完善專案。這個階段的互動，完美展示了人與 AI 之間的協作與修正循環。

1.  **情境感知與修正**: 我要求 Gemini 更新 `pyproject.toml` 和 `README.md`。起初，它因為快取或情境範圍問題，找不到 Codex CLI 剛剛建立的檔案。在我提醒「重新掃描」後，它立刻修正了自己的認知，找到了檔案並為先前的混淆致歉。這展現了良好的錯誤修正與適應能力。

2.  **接受使用者回饋並改進**: 在 Gemini 產生 `README.md` 的安裝說明後，我發現其指令 `uv pip install -r requirements.txt` 不適用於使用 `pyproject.toml` 的專案。我提出「re-consider the 'Install dependencies with uv'」，Gemini 立刻理解了我的意思，承認錯誤並將指令修正為正確的 `uv pip install -e .`。這是一個非常亮眼的表現，證明它不僅能執行指令，還能理解指令背後的邏輯並進行修正。

3.  **根本原因分析與偵錯**: 當我最終執行專案並遇到 `No module named 'gemini_cli_google_adk_example'` 錯誤時，Gemini 再次扮演了偵錯專家的角色。它準確地推斷出問題的根本原因——執行 `adk web` 指令的目錄不正確，並給出了清晰的解決方案（應在專案的上一層目錄執行）。它甚至還貼心地在我提到 `main.py` 遺失時，主動為我生成了該檔案的內容。

#### **綜合心得與反思**

這次的學習歷程，讓我深刻體會到以下幾點：

1.  **AI Agent 的角色分工**: Gemini CLI 如同一位一絲不苟的專案執行者，擅長處理目標明確的端到端任務。Codex CLI 則像一位經驗豐富的技術顧問，適合在需要權衡和專業知識的環節提供建議。在實際工作中，靈活切換或組合使用不同的 AI 工具，能達到 1+1 > 2 的效果。

2.  **開發者角色的轉變**: 整個過程中，我幾乎沒有親手撰寫程式碼。我的工作變成了：
    *   **定義需求**: 清晰地描述我想要什麼。
    *   **監督執行**: 觀察 AI 的每一步操作是否符合預期。
    *   **審核與品管 (QA)**: 檢查 AI 產出的程式碼和文件，並提出修正意見。
    *   **決策**: 在 AI 提供選項時（如 Conda vs. venv），做出最終決定。
    這正是從「工匠」到「指揮官」或「架構師」的角色轉變。

3.  **互動式修正的重要性**: AI 並非萬能，它會犯錯，也會有情境感知延遲。但一個優秀的 AI Agent 具備強大的「可修正性」。透過與使用者的對話，它能不斷調整、學習、並最終達成目標。這次 Gemini CLI 在 `README.md` 和偵錯環節的表現，完美詮釋了這一點。

#### **結論**

這次跟隨教學文章的實作，其收穫遠超預期。它不僅讓我學會了 Google ADK 的基本用法，更讓我親身體驗了 AI Agent 驅動的開發新範式。這種將開發者從繁瑣的體力勞動中解放出來，專注於更高層次的思考、設計與決策的工作模式，無疑是未來軟體工程的發展方向。這次成功的體驗，讓我對 AI 協同開發的未來充滿了期待。
