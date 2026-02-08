from agents.kotlin_agent import KotlinAgent

agent = KotlinAgent()

code = """
fun main() {
    val name: String = null
    println(name.length)
}
"""

result = agent.fix_code(
    code=code,
    user_request="Fix the null pointer issue"
)

print(result)
