from agents.base_agent import BaseAgent


class KotlinAgent(BaseAgent):
    def __init__(self):
        super().__init__("You are a senior Kotlin Android engineer.")

    def fix_code(self, code: str) -> str:
        analysis = self.analyze_with_mcp("kotlin_analyze", code)
        prompt = f"""
Kotlin code:
{code}

Analyzer output:
{analysis}

Fix all issues and return corrected Kotlin code only.
"""
        return self.run(prompt)
