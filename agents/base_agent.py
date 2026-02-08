import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from mcp.client import call_mcp_tool

load_dotenv()


class BaseAgent:
    def __init__(
        self,
        system_prompt: str,
        model: str = "gemini-2.5-flash",
        temperature: float = 0.2,
    ):
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise EnvironmentError("GOOGLE_API_KEY is not set")

        self.llm = ChatGoogleGenerativeAI(
            model=model,
            temperature=temperature,
            google_api_key=api_key,
            streaming=True,
        )

        self.prompt = ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                ("human", "{input}"),
            ]
        )

        self.chain = self.prompt | self.llm

    def run(self, text: str) -> str:
        result = self.chain.invoke({"input": text})
        return result.content if result else ""

    def stream(self, text: str):
        for chunk in self.chain.stream({"input": text}):
            if chunk and chunk.content:
                yield chunk.content

    def analyze_with_mcp(self, tool_name: str, code: str) -> str:
        try:
            return call_mcp_tool(tool_name, {"code": code})
        except Exception as e:
            return f"MCP tool error: {str(e)}"
