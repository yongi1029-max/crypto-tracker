# 加密貨幣行情追蹤與分析

網址：https://yongi1029-max.github.io/crypto-tracker/

靜態網站，資料是固定時間點的快照，每個區塊都標示來源與擷取時間。**非投資建議。**

## 內容
總覽、行情（市值前 50）、衍生品（資金費率、未平倉、爆倉、比特幣 ETF 資金流）、新聞、個幣分析（K 線與技術指標）、比較、比特幣週期、熱力圖、持倉試算（只存在你的瀏覽器）、工具、資料來源。

## 檔案
- `index.html`：網頁本體
- `data.json`：所有資料
- `lwc.js`：TradingView Lightweight Charts 4.1.3（Apache-2.0）

## 資料來源
Alpha Vantage（日線、匯率）、CoinGecko（市值、衍生品）、alternative.me（恐懼貪婪指數）、CoinGlass（未平倉、爆倉）、Farside（ETF 資金流）、Cointelegraph 等媒體（新聞，以繁體中文改寫）。

## 每日更新
每天台北時間 09:30 左右更新一次 `data.json` 與頁面文字。抓不到的資料保留舊值，並標示舊的時間，不會編造數字。

### 更新步驟
1. 日線：Alpha Vantage `DIGITAL_CURRENCY_DAILY`（market=USD），依序 BTC ETH XRP SOL DOGE ADA AVAX DOT LTC LINK，一次一個（免費版每秒 1 次、每天 25 次）。
2. 匯率：Alpha Vantage `CURRENCY_EXCHANGE_RATE` USD→TWD。
3. 市值前 50、總市值、主導率：CoinGecko 首頁（漲跌幅沒有正負號時不顯示）。
4. 恐懼貪婪：alternative.me。
5. 衍生品：CoinGecko 衍生品頁、CoinGlass 比特幣未平倉與爆倉頁、Farside 比特幣 ETF 頁。
6. 新聞：挑最近 2–3 天 10–15 則，以繁體中文改寫；只連結實際讀過的頁面。
7. 重建 `data.json`，更新頁面中「市場解析」「衍生品解讀」「本週重點」三段文字與日期。
8. 自動測試頁面沒有錯誤後，推送到 `main`，GitHub Pages 會自動更新。
