import requests


def call_mcp_tool(tool_name, payload):
    r = requests.post(
        "http://127.0.0.1:8001/execute",
        json={"tool_name": tool_name, "payload": payload},
        timeout=10
    )

    data = r.json()

    if not data.get("success"):
        return f"MCP error: {data.get('error', 'Unknown error')}"

    return data["result"]
