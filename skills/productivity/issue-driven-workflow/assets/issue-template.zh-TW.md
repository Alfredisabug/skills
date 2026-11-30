---
name: Feature / Architecture Task
about: 結構化開發任務單（對遠端協作與 AI Agent 友好）
labels: []
---

## 1. 背景與問題 (Context)
<!-- 為什麼需要這個變更？目前遇到什麼痛點、限制或需求？ -->


## 2. 驗收條件 (Acceptance Criteria)
<!-- 具體可驗證的完成標準，Agent 與 Reviewer 將以此作為交付依據 -->
- [ ] 
- [ ] 

## 3. 影響範圍與約束 (Scope & Constraints)
<!-- 受影響的模組/檔案、不可破壞的相容性、效能或硬體限制等 -->
- 相關模組 / 檔案：
- 限制條件：

## 4. 架構影響評估
- [ ] 涉及架構分層、API/通訊協定、資料格式或外部依賴變更（**若勾選，請加上 `needs-adr` 標籤**，合併前須收斂至 `docs/adr/`）

## 5. AI Agent 執行提示 (Agent Directives)
<!-- 給接單 Agent 的明確工作指引，可依任務增刪 -->
- 開始實作前，請先掃描 `docs/adr/` 確認現有架構決策，避免產生衝突。
- 若驗收條件或設計權衡不明確，請先在 Issue 留言釐清，勿自行假設。
- 開發完成發送 PR/MR 時，請於描述中關聯本 Issue（`Closes #<id>`）；若帶有 `needs-adr` 標籤，請先執行 `issue-driven-workflow` Phase 3 產出 ADR 並一同提交。
