# 加密貨幣行情追蹤與分析

網址：https://yongi1029-max.github.io/crypto-tracker/

靜態網站，資料是固定時間點的快照，每個區塊都標示來源與擷取時間。**非投資建議。**

## 內容
總覽、行情（市值前 50）、衍生品（資金費率、未平倉、爆倉、比特幣 ETF 資金流）、新聞、個幣分析（K 線與技術指標）、比較、比特幣週期、熱力圖、持倉試算（只存在你的瀏覽器）、工具、資料來源。

## 檔案
- `index.html`：網頁本體
- `data.json`：所有資料
- `lwc.js`：TradingView Lightweight Charts 4.1.3（Apache-2.0）
- `tools/`：每日更新用的程式與步驟

## 資料來源
Alpha Vantage（日線、匯率）、CoinGecko（市值、衍生品）、alternative.me（恐懼貪婪指數）、CoinGlass（未平倉、爆倉）、Farside（ETF 資金流）、Cointelegraph 等媒體（新聞，以繁體中文改寫）。

## 每日更新
每天台北時間 09:30 左右更新一次 `data.json` 與頁面文字。抓不到的資料保留舊值，並標示舊的時間，不會編造數字。

### 更新步驟
完整步驟與工具都在 `tools/`：
- `tools/UPDATE.md`：每日更新步驟
- `tools/merge.py`：把當天擷取的資料合併進 `data.json`
- `tools/stats.py`：計算報酬、均線、RSI、波動，供撰寫解讀
- `tools/test.js`：用 jsdom 檢查頁面沒有錯誤

「市場解析」「衍生品解讀」「本週重點」三段文字放在 `data.json` 的 `notes`，網頁載入時顯示。
