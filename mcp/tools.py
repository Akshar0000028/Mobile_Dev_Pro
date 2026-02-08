from typing import Dict, Callable

from mcp.executors.kotlin_tools import kotlin_analyze
from mcp.executors.swift_tools import swift_analyze
from mcp.executors.flutter_tools import flutter_analyze
from mcp.executors.rn_tools import react_native_analyze



TOOL_REGISTRY: Dict[str, Callable[[dict], str]] = {
    "kotlin_analyze": kotlin_analyze,
    "swift_analyze": swift_analyze,
    "flutter_analyze": flutter_analyze,
    "react_native_analyze": react_native_analyze,
}
