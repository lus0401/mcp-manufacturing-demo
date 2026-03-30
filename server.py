"""
MCP Demo Server - 제조 데이터 조회 툴
면접용 MCP 서버 경험 데모
"""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("manufacturing-data-server")

# 가상 제조 데이터
ASSETS = {
    "asset-001": {"name": "CNC 머신 A", "status": "running", "line": "LINE-1"},
    "asset-002": {"name": "용접 로봇 B", "status": "idle",    "line": "LINE-1"},
    "asset-003": {"name": "검사 카메라 C","status": "error",  "line": "LINE-2"},
}

SENSOR_DATA = {
    "asset-001": {"temperature": 72.3, "vibration": 0.12, "rpm": 3200},
    "asset-002": {"temperature": 45.1, "vibration": 0.05, "rpm": 0},
    "asset-003": {"temperature": 38.9, "vibration": 0.02, "rpm": 0},
}


@mcp.tool()
def list_assets(line: str = None) -> dict:
    """
    등록된 설비 목록을 조회합니다.
    line: 라인 필터 (예: 'LINE-1'). 없으면 전체 조회.
    """
    result = ASSETS
    if line:
        result = {k: v for k, v in ASSETS.items() if v["line"] == line}
    return {"assets": result, "total": len(result)}


@mcp.tool()
def get_sensor_data(asset_id: str) -> dict:
    """
    특정 설비의 실시간 센서 데이터를 조회합니다.
    asset_id: 설비 ID (예: 'asset-001')
    """
    if asset_id not in ASSETS:
        return {"error": f"설비 '{asset_id}'를 찾을 수 없습니다."}

    asset = ASSETS[asset_id]
    sensors = SENSOR_DATA[asset_id]

    return {
        "asset_id": asset_id,
        "name": asset["name"],
        "status": asset["status"],
        "sensors": sensors,
    }


@mcp.tool()
def get_anomaly_assets() -> dict:
    """
    현재 이상(error/warning) 상태인 설비 목록을 반환합니다.
    """
    anomalies = {
        k: v for k, v in ASSETS.items()
        if v["status"] in ("error", "warning")
    }
    return {
        "anomaly_count": len(anomalies),
        "assets": anomalies,
    }


if __name__ == "__main__":
    mcp.run()
