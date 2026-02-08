from agents.base_agent import BaseAgent


class ValidatorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            system_prompt=(
                "You are a strict code reviewer. "
                "Reply ONLY with PASS or FAIL."
            ),
            temperature=0.0,
        )

    def validate(self, code: str) -> str:
        return self.run(code)
