# Project Brief

一份自己用的通用 AI Agent Skill 與工作流程式庫。

## 📂 工作流與暫存檔案管理規範 (Workflow & Artifacts)
- **規劃與進度 (Plans)**：如需進行需求分析、執行規劃 (Plan) 或工作拆解，請將計畫與進度記錄寫至 `.agents/plans/` 底下（建議檔名格式：`[專案名稱]-[任務名稱]-plan.md` 或於 `.agents/plans/<專案名稱>/` 子目錄內）。
- **過渡與暫存檔 (Implements)**：執行過程中的過渡檔案、臨時除錯腳本、驗證草稿請一律存放於 `.agents/implements/` 底下，避免污染專案目錄。

## 🛠️ 可用技能路由 (Skills Routing)
- **GitLab API Manager**：當使用者要求操作 GitLab API (Issues、Merge Requests、Pipeline 等) 時使用。自動偵測 GitLab 相關請求或手動觸發。請載入並遵循 [`skills/productivity/gitlab-api-manager/SKILL.md`](skills/productivity/gitlab-api-manager/SKILL.md)。
- **GitHub API Manager**：當使用者要求操作 GitHub API (Issues、Pull Requests、Actions 等) 時使用。自動偵測 GitHub 相關請求或手動觸發。請載入並遵循 [`skills/productivity/github-api-manager/SKILL.md`](skills/productivity/github-api-manager/SKILL.md)。
- **Git 資產與附件管理 (Git Asset Manager)**：當使用者要求上傳、管理或附加檔案至 GitHub/GitLab (Release Assets、Issue/PR/MR 附件等) 時使用。請載入並遵循 [`skills/productivity/git-asset-manager/SKILL.md`](skills/productivity/git-asset-manager/SKILL.md)。
- **Python UV 環境管理**：當需要在專案中使用 Python 時，自動使用 uv 管理虛擬環境與依賴包。請載入並遵循 [`skills/engineering/python-uv-environment/SKILL.md`](skills/engineering/python-uv-environment/SKILL.md)。
- **撰寫/修訂 AI 技能 (Skills)**：當使用者要求新增、重構或優化 Skill SOP 時，請載入並遵循 [`skills/productivity/write-great-skill/SKILL.md`](skills/productivity/write-great-skill/SKILL.md)。
- **STM32G4 底層驅動開發 (STM32G4 Bare-Metal Driver)**：當使用者要求設計、撰寫或審查 STM32G4 (Cortex-M4F) 的底層韌體與驅動時，請載入並遵循 [`skills/engineering/stm32g4-bare-metal-driver/SKILL.md`](skills/engineering/stm32g4-bare-metal-driver/SKILL.md)。
- **撰寫 Git Commit Message (Git Commit Message Generator)**：當使用者要求撰寫、生成或審查 Git Commit Message 時，請載入並遵循 [`skills/productivity/git-commit-message/SKILL.md`](skills/productivity/git-commit-message/SKILL.md)。
- **Git 分支策略管理 (Git Branch Strategy)**：當使用者要求建立 Git 分支、合併分支或執行版本控制流程時，請載入並遵循 [`skills/productivity/git-branch-strategy/SKILL.md`](skills/productivity/git-branch-strategy/SKILL.md)。
- **PyQt6 / PySide6 Desktop GUI Generator**：當使用者要求設計、撰寫或重構 PyQt6 / PySide6 桌面應用程式 GUI 畫面與架構時，請載入並遵循 [`skills/engineering/pyside6-gui-generator/SKILL.md`](skills/engineering/pyside6-gui-generator/SKILL.md)。
- **產品需求與流程規劃 (Product Grill Me)**：當使用者在規劃產品需求、釐清非程式碼的工作流，或是撰寫新 Skill 時，請載入並遵循 [`skills/productivity/grillme/SKILL.md`](skills/productivity/grillme/SKILL.md)。
- **工程需求與除錯 (Engineering Grill Me)**：當使用者在開發新功能、規劃程式架構，或是遇到複雜 Bug 需要討論與釐清盲點時，請載入並遵循 [`skills/engineering/grillme/SKILL.md`](skills/engineering/grillme/SKILL.md)。
- **Python GUI 潔淨架構與 DDD (Python Clean Architecture GUI)**：當使用者要求設計、撰寫或重構 Python GUI (PySide6 / PyQt) 且需遵循 Clean Architecture 與 DDD 原則時，請載入並遵循 [`skills/engineering/python-clean-architecture-gui/SKILL.md`](skills/engineering/python-clean-architecture-gui/SKILL.md)。
- **C 語言韌體潔淨架構 (C Clean Architecture Firmware)**：當使用者要求設計、重構或審查 C 語言韌體 (Bare-metal 或 RTOS) 的分層架構、將業務邏輯與 HAL/RTOS 解耦、設計 VTABLE / port 介面或讓韌體邏輯可在 PC 上單元測試時，請載入並遵循 [`skills/engineering/c-clean-architecture-firmware/SKILL.md`](skills/engineering/c-clean-architecture-firmware/SKILL.md)。
- **TI C2000 F28P 底層驅動開發 (TI C2000 F28P Driver)**：當使用者要求設計、撰寫或審查 TI C2000 F28P 系列 (如 F28P550x、F28P650x) 的底層韌體與驅動時，請載入並遵循 [`skills/engineering/ti-c2000-f28p-driver/SKILL.md`](skills/engineering/ti-c2000-f28p-driver/SKILL.md)。
- **專案技能環境初始化 (Setup Alfred Skills)**：當使用者要求在專案中初始化 Alfred Skills 配置、設定 AGENTS.md 或配置 VS Code Copilot 規則時使用。請載入並遵循 [`skills/productivity/setup-alfred-skills/SKILL.md`](skills/productivity/setup-alfred-skills/SKILL.md)。
- **PowerPoint 簡報處理 (PPTX)**：當使用者要求建立、分析、編輯或讀取 PowerPoint (.pptx / .potx) 簡報時使用。請載入並遵循 [`skills/productivity/pptx/SKILL.md`](skills/productivity/pptx/SKILL.md)。
- **Excel 試算表處理 (XLSX)**：當使用者要求建立、分析、編輯、計算公式或清洗 Excel/CSV/TSV (.xlsx / .xlsm / .csv) 試算表時使用。請載入並遵循 [`skills/productivity/xlsx/SKILL.md`](skills/productivity/xlsx/SKILL.md)。
- **Word 文件處理 (DOCX)**：當使用者要求建立、分析、編輯、排版或讀取 Word (.docx / .dotx) 文件時使用。請載入並遵循 [`skills/productivity/docx/SKILL.md`](skills/productivity/docx/SKILL.md)。
- **PDF 文件處理 (PDF)**：當使用者要求讀取、分析、合併、分割、旋轉、填寫表單或產生 PDF (.pdf) 文件時使用。請載入並遵循 [`skills/productivity/pdf/SKILL.md`](skills/productivity/pdf/SKILL.md)。
- **C 語言 Unity + FFF 測試驅動開發 (C Unity FFF TDD)**：當使用者要在 C 語言或嵌入式韌體專案中進行 TDD (Test-Driven Development)、使用 Unity 與 FFF (Fake Function Framework) 撰寫單元測試或設計 Mock 邊界時使用。請載入並遵循 [`skills/engineering/c-unity-fff-tdd/SKILL.md`](skills/engineering/c-unity-fff-tdd/SKILL.md)。
- **語意化版本管理 (Semantic Release Version)**：當使用者準備提交程式碼、發佈版本、或變更涉及 feat/fix/breaking change 需晉升語意化版本號時使用。請載入並遵循 [`skills/productivity/semantic-release-version/SKILL.md`](skills/productivity/semantic-release-version/SKILL.md)。
- **前端 UI 品味與反粗糙設計 (UI Taste)**：當使用者要求設計、實作、重構、審查或潤飾 Web 或 iOS 使用者介面 (UI/UX) 且需遵循高質感 anti-ui-slop 規範時使用。請載入並遵循 [`skills/engineering/ui-taste/SKILL.md`](skills/engineering/ui-taste/SKILL.md)。
- **前端視覺風格與介面設計 (Frontend Design)**：當使用者要求設計新 UI 或重塑既有介面、追求具識別度的視覺風格、自訂調色盤、字體排版、設計系統並避免範本化/AI 預設外觀時使用。請載入並遵循 [`skills/engineering/frontend-design/SKILL.md`](skills/engineering/frontend-design/SKILL.md)。
- **UI/UX 設計智慧庫 (UI/UX Pro Max)**：當使用者設計、建置、審查或修復 Web、Mobile 與 Desktop 介面，需要搜尋風格、配色方案、字體配對、圖表、無障礙與互動規範時使用。請載入並遵循 [`skills/engineering/ui-ux-pro-max/SKILL.md`](skills/engineering/ui-ux-pro-max/SKILL.md)。
- **Issue 驅動開發與 ADR 收斂工作流 (Issue-Driven Workflow)**：當使用者要進行以 GitHub / GitLab Issue 為核心的開發流程（專案 Issue 範本初始化、開單/接單、開發追蹤，以及在 PR/MR 合併或結案前將討論收斂至 `docs/adr/`）時使用。請載入並遵循 [`skills/productivity/issue-driven-workflow/SKILL.md`](skills/productivity/issue-driven-workflow/SKILL.md)。


## 🔒 僅限手動/顯式調用技能 (Manual-Only Skills)
以下技能**嚴禁由 Agent 自動匹配或自主觸發**。僅當使用者在對話中**明確指名調用**時，方可載入並遵循：
- **qwen35-coding-limitation** (Qwen35-CodingLimitation)：高防禦性程式碼缺陷診斷、邊界審查與最小手術式修復（零副作用、禁止自主重構、零外部依賴膨脹）。僅當使用者明確要求時，請載入並遵循 [`skills/engineering/qwen35-coding-limitation/SKILL.md`](skills/engineering/qwen35-coding-limitation/SKILL.md)。
- **improve-codebase-architecture** (Improve Codebase Architecture)：掃描代碼庫中的架構摩擦與淺模組（Shallow Modules），提議深模組（Deep Modules）重構契機，產生視覺化 HTML 報告並深入對齊架構決策。僅當使用者明確要求時，請載入並遵循 [`skills/engineering/improve-codebase-architecture/SKILL.md`](skills/engineering/improve-codebase-architecture/SKILL.md)。
- **alfred-web-asset-workflow** (Alfred Web Asset Workflow)：新建或改版需搭配生成圖片素材的網頁時，執行三階段人工確認工作流（規劃風格與素材清單 -> 逐張生圖驗收 -> 素材全數通過後才寫網頁程式碼）。僅當使用者明確要求時，請載入並遵循 [`skills/personal/alfred-web-asset-workflow/SKILL.md`](skills/personal/alfred-web-asset-workflow/SKILL.md)。


## 📌 技能版本與清冊管理規範 (Skills Manifest & Versioning Protocol)
- 本儲存庫根目錄維護單一權威技能清冊：[`manifest.json`](manifest.json)。
- **強制規範**：當任何技能（`SKILL.md` 或其目錄下的相依資源/腳本）有新增、修改、重構或缺陷修復時，**必須同步更新 `manifest.json` 中對應技能的版號 (`version`)、更新日期 (`updated_at`) 與相關描述**。
- 此清冊供下游生態與桌面工具（如 OmniBridge AI）進行遠端版本嗅探、安裝狀態比對與一鍵差異升級。



