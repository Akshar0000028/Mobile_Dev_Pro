from agents.base_agent import BaseAgent

SYSTEM_PROMPT = """
You are a world-class senior software engineer.
Generate clean, production-quality code.
Follow best practices, security, and scalability.
"""


class CodeGenAgent(BaseAgent):
    def __init__(self):
        super().__init__(SYSTEM_PROMPT, temperature=0.3)

    def generate(self, prompt: str) -> str:
        return self.run(prompt)

    def stream_generate(self, prompt: str):
        return self.stream(prompt)
