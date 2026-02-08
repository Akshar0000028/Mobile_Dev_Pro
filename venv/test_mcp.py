import requests

response = requests.post(
    "http://127.0.0.1:8000/execute",
    json={
        "tool_name": "kotlin_analyze",
        "payload": {"code": "val x: String = null"}
    }
)

print(response.json())
