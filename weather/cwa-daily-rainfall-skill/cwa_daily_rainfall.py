#!/usr/bin/env python3
"""
中央氣象署地面測站每日雨量查詢工具
資料來源：中央氣象署開放資料平台
API 端點：https://opendata.cwa.gov.tw/api/v1/rest/datastore/C-B0025-001
資料集：地面測站每日雨量資料

使用前請先設定環境變數 CWA_API_KEY，或於呼叫時傳入 api_key 參數。
授權碼申請：https://opendata.cwa.gov.tw/userLogin
"""

import os
import requests
from typing import Optional, List, Dict, Any


# API 常數
CWA_DAILY_RAINFALL_URL = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/C-B0025-001"
DATASET_NAME = "地面測站每日雨量資料"

# 南部區域署屬有人氣象站（此資料集不含自動站）
SOUTH_STATIONS = {
    "467441": "高雄",
    "467410": "臺南",
    "467420": "永康",
}


def _get_api_key(api_key: Optional[str] = None) -> str:
    """取得 API Key，優先使用傳入值，其次環境變數"""
    if api_key:
        return api_key
    key = os.environ.get("CWA_API_KEY")
    if not key:
        raise ValueError(
            "請設定環境變數 CWA_API_KEY 或傳入 api_key 參數。\n"
            "授權碼申請：https://opendata.cwa.gov.tw/userLogin"
        )
    return key


def _parse_precipitation(value: str) -> Optional[float]:
    """
    解析降雨量字串，處理特殊值。
    
    Returns:
        float 雨量值，或 None（缺測）
    """
    if value is None or value in ("-998", "-999", "N/A", ""):
        return None
    if value == "T":
        return 0.1  # 微量降雨 trace < 0.5 mm
    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def get_station_rainfall(
    station_id: str = "467441",
    api_key: Optional[str] = None
) -> Optional[List[Dict[str, Any]]]:
    """
    查詢指定測站的每日雨量資料（回傳約最近 2 個月每日資料）。
    
    Args:
        station_id: 測站代碼（注意大寫 D），可用逗號分隔多站，如 "467441,467410"
        api_key: CWA API 授權碼
    
    Returns:
        測站每日雨量資料列表
    """
    key = _get_api_key(api_key)

    try:
        response = requests.get(
            CWA_DAILY_RAINFALL_URL,
            params={
                "Authorization": key,
                "format": "JSON",
                "StationID": station_id,
            },
            timeout=15,
        )
        response.raise_for_status()
        data = response.json()

        if data.get("success") != "true":
            print(f"API 回應失敗: {data}")
            return None

        locations = data.get("records", {}).get("location", [])
        results = []

        for loc in locations:
            station = loc.get("station", {})
            obs_list = loc.get("stationObsTimes", {}).get("stationObsTime", [])

            for obs in obs_list:
                precip_str = obs.get("weatherElements", {}).get("Precipitation")
                results.append({
                    "測站名稱": station.get("StationName"),
                    "測站代碼": station.get("StationID"),
                    "測站屬性": station.get("StationAttribute"),
                    "日期": obs.get("Date"),
                    "日雨量_mm": _parse_precipitation(precip_str),
                    "日雨量_原始": precip_str,
                })

        return results

    except requests.RequestException as e:
        print(f"API 請求錯誤: {e}")
        return None
    except (ValueError, KeyError) as e:
        print(f"資料解析錯誤: {e}")
        return None


def get_south_stations_rainfall(
    api_key: Optional[str] = None
) -> Optional[List[Dict[str, Any]]]:
    """
    查詢南部區域署屬測站的每日雨量。
    
    Args:
        api_key: CWA API 授權碼
    
    Returns:
        南部測站每日雨量資料列表
    """
    station_ids = ",".join(SOUTH_STATIONS.keys())
    return get_station_rainfall(station_ids, api_key)


def get_all_stations_rainfall(
    api_key: Optional[str] = None,
) -> Optional[List[Dict[str, Any]]]:
    """
    查詢全台測站每日雨量（約 38 個署屬有人氣象站）。
    
    Args:
        api_key: CWA API 授權碼
    
    Returns:
        全台測站每日雨量資料列表
    """
    return get_station_rainfall("", api_key)  # 不指定站碼則回傳全部


def format_rainfall_report(results: List[Dict[str, Any]]) -> str:
    """
    將雨量查詢結果格式化為報告字串。
    按測站分組顯示每日雨量。
    
    Args:
        results: get_station_rainfall 回傳的資料列表
    
    Returns:
        格式化報告字串
    """
    if not results:
        return "無雨量資料"

    # 按測站分組
    stations: Dict[str, List[Dict]] = {}
    for r in results:
        name = r.get("測站名稱", "未知")
        if name not in stations:
            stations[name] = []
        stations[name].append(r)

    lines = []
    lines.append("═" * 50)
    lines.append("  地面測站每日雨量查詢結果")
    lines.append("═" * 50)

    for name, records in stations.items():
        sid = records[0].get("測站代碼", "")
        lines.append(f"\n  【{name}】({sid})")
        lines.append("  " + "─" * 40)

        total = 0.0
        rainy_days = 0
        for r in records:
            date = r.get("日期", "N/A")
            precip = r.get("日雨量_mm")
            raw = r.get("日雨量_原始", "N/A")
            lines.append(f"    {date} | {raw:>8} mm")
            if precip is not None and precip > 0:
                total += precip
                rainy_days += 1

        lines.append("  " + "─" * 40)
        lines.append(f"    合計: {total:.1f} mm | 降雨天數: {rainy_days} 天")

    lines.append("\n" + "═" * 50)
    return "\n".join(lines)


def main():
    """主程式：查詢高雄測站每日雨量"""
    print("正在查詢高雄測站每日雨量...")

    try:
        results = get_station_rainfall("467441")
        if results:
            print(format_rainfall_report(results))
        else:
            print("無法取得雨量資料，請確認 API Key 是否正確設定。")
    except ValueError as e:
        print(f"錯誤: {e}")


if __name__ == "__main__":
    main()
