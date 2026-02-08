from agents.base_agent import BaseAgent


class ReactNativeAgent(BaseAgent):
    def __init__(self):
        super().__init__("You are a senior React Native developer.")

    def fix_code(self, code: str) -> str:
        analysis = self.analyze_with_mcp("react_native_analyze", code)
        prompt = f"""
React Native code:
{code}

Analyzer output:
{analysis}

Fix all issues and return corrected React Native code only.
"""
        return self.run(prompt)
