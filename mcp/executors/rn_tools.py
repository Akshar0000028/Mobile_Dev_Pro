def react_native_analyze(payload: dict) -> str:
    """
    Analyze React Native code for common issues.
    """
    code = payload.get("code", "")

    if not code.strip():
        return "No React Native code provided."

    if "useState()" in code:
        return (
            " useState initialized without a default value.\n"
            "This may cause undefined or NaN issues."
        )

    if "useEffect(" in code and "[]" not in code:
        return (
            " useEffect without dependency array detected.\n"
            "This may cause infinite re-renders."
        )

    return " React Native analysis passed. No critical issues found."
