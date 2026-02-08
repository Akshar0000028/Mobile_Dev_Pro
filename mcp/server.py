from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any

from mcp.tools import TOOL_REGISTRY

app = FastAPI(title="MCP Server")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ToolRequest(BaseModel):
    tool_name: str
    payload: Dict[str, Any]


@app.post("/execute")
def execute_tool(req: ToolRequest):
    tool = TOOL_REGISTRY.get(req.tool_name)

    if not tool:
        return {
            "success": False,
            "error": f"Tool '{req.tool_name}' not found"
        }

    try:
        result = tool(req.payload)
        return {
            "success": True,
            "result": result
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
