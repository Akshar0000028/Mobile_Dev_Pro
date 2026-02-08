from agents.base_agent import BaseAgent


class SwiftAgent(BaseAgent):
    def __init__(self):
        super().__init__("You are a senior iOS/Swift developer.")

    def fix_code(self, code: str) -> str:
        analysis = self.analyze_with_mcp("swift_analyze", code)
        prompt = f"""
Swift code:
{code}

Analyzer output:
{analysis}

Fix all issues and return corrected Swift code only.
"""
        return self.run(prompt)
