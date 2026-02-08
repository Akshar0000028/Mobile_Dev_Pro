def swift_analyze(payload: dict) -> str:
    """
    Analyze Swift / iOS code for common issues.
    """
    code = payload.get("code", "")

    if not code.strip():
        return "No Swift code provided."

    if "String =" in code and "nil" in code:
        return (
            " Swift optional misuse detected.\n"
            "Use 'String?' instead of 'String' when assigning nil."
        )

    if "!" in code and "String!" in code:
        return (
            " Implicitly unwrapped optional detected.\n"
            "This can lead to runtime crashes if nil."
        )

    return " Swift analysis passed. No critical issues found."
