# 原始檔

這裡是產生網頁用的程式，不是給學生開的頁面。

- `kit/build2.py`、`kit2.js`、`kit2.css`、`skinb.css`：新版單元（筆記本版面）的共用外框
- `kit/sp2.py`：新版「速率」，產生 `new/speed.html`
- `kit/rt2.py`：新版「比與比值」，產生 `new/ratio.html`（圖和小工具接用 `sp2.py`）
- `kit/hub2.py`：新版主頁（校園），產生 `new/index.html`；單元清單在 `units.json`
- `kit/build.py`、`kit.js`、`kit.css` 和其他 `*.py`：目前正式網站各單元（米色版面）
- `tps.py`、`tpr.py`、`bk.py`、`tsv.py`、`tsc.py`、`ov.py`、`rtv.py`、`trg.py`、`ls.py`：檢查用的程式（查比與比值時前面加 `U=ratio`；`tsc.py` 查練習三段，`ov.py` 查版面有沒有超出）

程式裡的路徑是 `/home/claude/...`，換地方執行要先改。`new/` 為正式入口；舊版工具目錄保留於 `catalog.html`。修改前請讀根目錄 `DESIGN.md`。
