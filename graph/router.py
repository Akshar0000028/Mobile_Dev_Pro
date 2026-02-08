def route_agent(state):
    text = state["input"].lower()

    if any(k in text for k in ["generate", "write code", "create", "build"]):
        return "codegen"
    if "kotlin" in text or "android" in text:
        return "kotlin"
    if "swift" in text or "ios" in text:
        return "swift"
    if "react" in text:
        return "react_native"
    if "flutter" in text or "dart" in text:
        return "flutter"

    return "codegen"
