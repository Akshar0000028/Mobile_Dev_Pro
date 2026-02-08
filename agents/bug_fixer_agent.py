from agents.base_agent import BaseAgent


class BugFixerAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            system_prompt="""
You are a world-class bug fixing AI agent.

Rules:
- Fix syntax, runtime, logical, and best-practice issues
- Improve readability and safety
- Do NOT introduce breaking changes
- Return ONLY the corrected code
- No explanations, no markdown, no comments unless required in code
""",
            temperature=0.25,
        )

    def fix_code(
        self,
        code: str,
        language: str = "general",
        mcp_tool: str | None = None,
    ) -> str:
        """
        Fix bugs in the given code.
        Optionally uses an MCP analyzer tool if provided.
        """

        analysis = ""
        if mcp_tool:
            analysis = self.analyze_with_mcp(mcp_tool, code)

        prompt = f"""
Language: {language}

Original code:
{code}

Static analysis (if any):
{analysis}

Fix all bugs and return the corrected code.
"""

        return self.run(prompt)

    def stream_fix(
        self,
        code: str,
        language: str = "general",
        mcp_tool: str | None = None,
    ):
        """
        Stream bug-fixed code output.
        """

        analysis = ""
        if mcp_tool:
            analysis = self.analyze_with_mcp(mcp_tool, code)

        prompt = f"""
Language: {language}

Original code:
{code}

Static analysis (if any):
{analysis}

Fix all bugs and return the corrected code.
"""

        return self.stream(prompt)
