# MCP Demo Server - 제조 데이터 조회

## 셋업 (5분)

```bash
# 1. 의존성 설치
pip install mcp[cli]

# 2. 서버 동작 확인
python server.py

# 3. MCP Inspector로 테스트 (선택)
mcp dev server.py
```

## Cursor 연결

Cursor 설정 → MCP → 아래 내용 추가:

```json
{
  "mcpServers": {
    "manufacturing-data": {
      "command": "python",
      "args": ["/절대경로/server.py"]
    }
  }
}
```

경로는 `pwd` 로 확인해서 넣기!

## 제공 툴 (Tools)

| Tool | 설명 |
|------|------|
| `list_assets` | 전체 설비 목록 조회. `line` 파라미터로 필터 가능 |
| `get_sensor_data` | 특정 설비 센서 데이터 조회 |
| `get_anomaly_assets` | 이상 상태 설비 목록 반환 |

## 면접에서 이렇게 말하면 됩니다

> "MCP는 Cursor와 Claude 환경에서 클라이언트로 사용해봤고,
> 구조를 이해한 뒤 직접 Python으로 간단한 서버도 만들어봤습니다.
> tool description이 LLM의 tool 선택에 직접 영향을 준다는 걸
> 직접 체감했습니다."
