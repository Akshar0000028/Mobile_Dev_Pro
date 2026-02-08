def flutter_analyze(payload: dict) -> str:
    """
    Analyze Flutter / Dart code for common issues.
    """
    code = payload.get("code", "")

    if not code.strip():
        return "No Flutter code provided."

    if "String message;" in code:
        return (
            " Uninitialized non-nullable variable detected.\n"
            "Dart requires variables to be initialized or marked nullable."
        )

    if "StatelessWidget" in code and "setState(" in code:
        return (
            " setState used inside StatelessWidget.\n"
            "Convert to StatefulWidget."
        )

    if "new " in code:
        return (
            " 'new' keyword is unnecessary in modern Dart.\n"
            "Consider removing it."
        )

    return "Flutter analysis passed. No critical issues found."
