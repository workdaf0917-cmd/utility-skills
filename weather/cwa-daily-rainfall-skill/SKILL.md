---
name: cwa-daily-rainfall-api-skill
description: 中央氣象署地面測站每日雨量資料查詢，可查詢全台約38個署屬有人氣象站的每日降雨量紀錄
version: "1.0"
---

# 中央氣象署地面測站每日雨量資料 API Skill

## 描述
此 skill 提供存取中央氣象署（CWA）開放資料平台的「地面測站每日雨量資料」API（資料集編號 C-B0025-001），可查詢全台各地面氣象測站的每日降雨量紀錄，包含日累積雨量、降雨時數等資訊。

## 觸發條件
當用戶需要：
- 查詢特定測站的每日雨量資料
- 分析某地區歷史降雨趨勢
- 取得集水區周邊測站降雨紀錄
- 比較不同測站的降雨差異
- 製作降雨統計報表

## API 基本資訊

### Base URL
```
https://opendata.cwa.gov.tw/api/v1/rest/datastore/C-B0025-001
```

### ⚠️ 需要 API Key（授權碼）
此 API **需要授權碼**，請至中央氣象署開放資料平台申請：
- 申請網址：https://opendata.cwa.gov.tw/userLogin
- 註冊帳號後，於「會員中心」→「取得授權碼」取得 API Key
- 授權碼格式範例：`CWA-XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX`

建議將授權碼存放於環境變數 `CWA_API_KEY` 中，**切勿硬編碼於程式碼中**。

## 地面測站每日雨量 API

### 端點
```
GET /api/v1/rest/datastore/C-B0025-001
```

### 查詢參數
| 參數 | 類型 | 必填 | 說明 |
|------|------|------|------|
| Authorization | string | **是** | 授權碼（API Key） |
| format | string | 否 | 回傳格式，`JSON` 或 `XML`，預設 JSON |
| StationID | string | 否 | 測站代碼（注意大寫 D），可多站以逗號分隔，如 `467441,467480` |
| StationName | string | 否 | 測站名稱（中文），如 `高雄` |
| parameter | string | 否 | 指定回傳欄位（逗號分隔） |

### 回應結構
```json
{
  "success": "true",
  "result": {
    "resource_id": "C-B0025-001",
    "fields": [
      {"id": "StationID", "type": "String"},
      {"id": "StationName", "type": "String"},
      {"id": "Date", "type": "String"},
      {"id": "Precipitation", "type": "String"}
    ]
  },
  "records": {
    "location": [
      {
        "station": {
          "StationID": "467441",
          "StationName": "高雄",
          "StationNameEN": "Kaohsiung",
          "StationAttribute": "署屬有人氣象站"
        },
        "stationObsTimes": {
          "stationObsTime": [
            {
              "Date": "2026-01-01",
              "weatherElements": {
                "Precipitation": "12.5"
              }
            },
            {
              "Date": "2026-01-02",
              "weatherElements": {
                "Precipitation": "0.0"
              }
            }
          ]
        }
      }
    ]
  }
}
```

### 回應欄位說明
| 欄位路徑 | 說明 | 單位 |
|----------|------|------|
| `records.location[]` | 測站陣列 | - |
| `station.StationID` | 測站代碼 | - |
| `station.StationName` | 測站名稱 | - |
| `station.StationAttribute` | 測站屬性 | - |
| `stationObsTimes.stationObsTime[]` | 每日觀測資料陣列 | - |
| `stationObsTime[].Date` | 觀測日期 | yyyy-MM-dd |
| `stationObsTime[].weatherElements.Precipitation` | 當日累積雨量 | 毫米 (mm) |

> **資料範圍**：每次查詢回傳約最近 2 個月的每日雨量資料。
> **特殊值**：`T` 代表微量降雨（trace，< 0.5 mm）；`-998`、`-999` 代表缺測。
> **測站數**：僅含約 38 個署屬有人氣象站，不含自動氣象站。

## 可用測站列表（全台 38 站）

此資料集僅含署屬有人氣象站，不含自動氣象站。南部區域相關測站：

| 測站名稱 | 測站代碼 | 備註 |
|----------|----------|------|
| 高雄 | 467441 | 距阿公店水庫最近的署屬站 |
| 台南 | 467410 | 區域參考 |
| 永康 | 467420 | 區域參考 |
| 嘉義 | 467480 | 區域參考 |
| 恆春 | 467590 | 南端參考 |
| 屏東 | C2R170 | 區域參考 |

> **重要提示**：阿公店水庫集水區內的自動氣象站（如 C0V750 阿公店、C0V770 田寧）**不在此資料集中**。
> 若需集水區精確雨量，建議搭配「水利署阿公店水庫即時水情」技能之 `basinrainfall`（集水區平均雨量）欄位。

## 使用範例

### 範例 1: cURL 快速查詢
```bash
# 查詢高雄測站每日雨量
curl -s "https://opendata.cwa.gov.tw/api/v1/rest/datastore/C-B0025-001?Authorization=YOUR_API_KEY&format=JSON&StationID=467441"

# 查詢多個測站
curl -s "https://opendata.cwa.gov.tw/api/v1/rest/datastore/C-B0025-001?Authorization=YOUR_API_KEY&format=JSON&StationID=467441,467410"
```

### 範例 2: Python 查詢單一測站每日雨量
```python
import os
import requests

def get_daily_rainfall(station_id: str = "467441", api_key: str = None):
    """
    查詢地面測站每日雨量（回傳約最近 2 個月每日資料）

    Args:
        station_id: 測站代碼（預設為高雄 467441）
        api_key: CWA API 授權碼，未提供則從環境變數 CWA_API_KEY 讀取
    """
    if api_key is None:
        api_key = os.environ.get("CWA_API_KEY")
        if not api_key:
            raise ValueError("請設定環境變數 CWA_API_KEY 或傳入 api_key 參數")

    url = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/C-B0025-001"
    params = {
        "Authorization": api_key,
        "format": "JSON",
        "StationID": station_id   # 注意大寫 D
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()
    data = response.json()

    if data.get("success") != "true":
        print("API 回應失敗")
        return None

    locations = data.get("records", {}).get("location", [])
    results = []
    for loc in locations:
        station = loc.get("station", {})
        obs_list = loc.get("stationObsTimes", {}).get("stationObsTime", [])
        for obs in obs_list:
            precip = obs.get("weatherElements", {}).get("Precipitation", "N/A")
            results.append({
                "測站名稱": station.get("StationName"),
                "測站代碼": station.get("StationID"),
                "日期": obs.get("Date"),
                "日雨量_mm": precip,
            })

    return results

# 使用範例
results = get_daily_rainfall("467441")
if results:
    name = results[0]['測站名稱']
    print(f"【{name}】每日雨量")
    for r in results:
        print(f"  {r['日期']} : {r['日雨量_mm']} mm")
```

### 範例 3: Python 查詢高雄測站近期雨量統計
```python
import os
import requests

def get_kaohsiung_rainfall_summary(api_key: str = None):
    """查詢高雄測站近期每日雨量並統計"""
    if api_key is None:
        api_key = os.environ.get("CWA_API_KEY")

    url = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/C-B0025-001"
    params = {
        "Authorization": api_key,
        "format": "JSON",
        "StationID": "467441"   # 高雄站
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()
    data = response.json()

    locations = data.get("records", {}).get("location", [])
    if not locations:
        print("無資料")
        return

    station = locations[0]["station"]
    obs_list = locations[0]["stationObsTimes"]["stationObsTime"]

    print(f"═" * 50)
    print(f"  {station['StationName']}({station['StationID']}) 每日雨量")
    print(f"═" * 50)

    total = 0.0
    rainy_days = 0
    for obs in obs_list:
        date = obs["Date"]
        precip_str = obs["weatherElements"]["Precipitation"]

        if precip_str == "T":
            precip = 0.1
        elif precip_str in ("-998", "-999", None):
            precip = None
        else:
            precip = float(precip_str)

        if precip is not None and precip > 0:
            rainy_days += 1
            total += precip

        print(f"  {date} | {precip_str:>8} mm")

    print(f"─" * 50)
    print(f"  合計雨量: {total:.1f} mm | 降雨天數: {rainy_days} 天")
    print(f"═" * 50)

get_kaohsiung_rainfall_summary()
```

### 範例 4: Python 查詢全台測站最近一日雨量排名
```python
import os
import requests

def get_latest_rainfall_ranking(api_key: str = None, top_n: int = 10):
    """查詢全台測站最近一日雨量排名"""
    if api_key is None:
        api_key = os.environ.get("CWA_API_KEY")

    url = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/C-B0025-001"
    params = {"Authorization": api_key, "format": "JSON"}

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    locations = data.get("records", {}).get("location", [])
    results = []

    for loc in locations:
        station = loc["station"]
        obs_list = loc.get("stationObsTimes", {}).get("stationObsTime", [])
        if not obs_list:
            continue

        # 取最後一筆（最新日期）
        latest = obs_list[-1]
        precip_str = latest["weatherElements"]["Precipitation"]

        if precip_str in ("-998", "-999", None):
            continue
        precip = 0.1 if precip_str == "T" else float(precip_str)

        results.append({
            "name": station["StationName"],
            "id": station["StationID"],
            "date": latest["Date"],
            "precipitation": precip
        })

    results.sort(key=lambda x: x["precipitation"], reverse=True)

    print(f"全台測站 {results[0]['date']} 雨量排名 (Top {top_n}):")
    for i, r in enumerate(results[:top_n], 1):
        print(f"  {i:2d}. {r['name']:6s} ({r['id']}) : {r['precipitation']:.1f} mm")

    return results

get_latest_rainfall_ranking(top_n=10)
```

## 資料特性

### 更新頻率
- 每日更新
- 每次查詢回傳約最近 **2 個月**的每日雨量資料

### 資料品質
- 官方署屬有人氣象站觀測資料
- 部分測站可能因維修或故障出現缺測值（-998/-999）
- `T` 代表微量降雨（trace，< 0.5 mm）

### 資料範圍
- 全台約 38 個署屬有人氣象站
- **不含自動氣象站**（如 C0V750 等）

## 注意事項
1. **需要 API Key**：請至 https://opendata.cwa.gov.tw/userLogin 申請
2. **安全存放授權碼**：建議使用環境變數 `CWA_API_KEY`，勿硬編碼
3. **請求頻率限制**：避免過於頻繁呼叫，建議每次查詢間隔至少 1 秒
4. **缺測值處理**：降雨量 `-998`、`-999` 為缺測，程式中應過濾
5. **微量降雨**：`T` 代表 trace（< 0.5 mm），程式中可視為 0 或 0.1 mm
6. **歷史資料**：此端點提供的是當前/近期資料。如需長期歷史資料，可搭配氣候資料集

## 相關資源
- **氣象署開放資料平台**：https://opendata.cwa.gov.tw/
- **API 線上說明文件**：https://opendata.cwa.gov.tw/dist/opendata-swagger.html
- **資料集說明頁**：https://opendata.cwa.gov.tw/dataset/climate/C-B0025-001
- **授權碼申請**：https://opendata.cwa.gov.tw/userLogin

---

**版本**: 1.0
**最後更新**: 2026-02-26
**資料來源**: 中央氣象署開放資料平台
