from agents.base_agent import BaseAgent


class FlutterAgent(BaseAgent):
    def __init__(self):
        super().__init__("You are a senior Flutter/Dart developer.")

    def fix_code(self, code: str) -> str:
        analysis = self.analyze_with_mcp("flutter_analyze", code)
        prompt = f"""
Flutter code:
{code}

Analyzer output:
{analysis}

Fix all issues and return corrected Flutter code only.
"""
        return self.run(prompt)
