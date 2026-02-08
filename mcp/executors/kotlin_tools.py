def kotlin_analyze(payload: dict) -> str:
    """
    Analyze Kotlin / Android code for common issues.
    """
    code = payload.get("code", "")

    if not code.strip():
        return "No Kotlin code provided."

    if "String =" in code and "null" in code:
        return (
            " Possible NullPointerException detected.\n"
            "Kotlin non-nullable types cannot be assigned null. "
            "Use String? or safe calls (?.)."
        )

    if "!!" in code:
        return (
            " Usage of '!!' operator detected.\n"
            "This can cause runtime NullPointerException."
        )

    return " Kotlin analysis passed. No critical issues found."
