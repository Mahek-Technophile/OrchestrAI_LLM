from mcp.server.fastmcp import FastMCP
from calendar_service import create_meet_event
import datetime

# ----------------------------------------
# 🚀 Setup FastMCP Server
# ----------------------------------------
mcp = FastMCP("orchestrai-server")

# ✅ Example tool
@mcp.tool()
def multiply(a: int, b: int):
    """Multiply two numbers (test tool)."""
    return a * b

# ----------------------------------------
# 🏁 Helper Function: Create a Test Meet
# ----------------------------------------
def create_test_meet():
    """Creates a sample Google Meet event to verify Calendar API works."""
    meet_link = create_meet_event(
        summary="Team Sync Test",
        start_time="2025-08-03T15:00:00+05:30",
        end_time="2025-08-03T15:30:00+05:30",
        attendees=["test@example.com"]
    )
    print("✅ Google Meet Created! Link:", meet_link)

# ----------------------------------------
# 📌 Main Entry Point
# ----------------------------------------
def main():
    print("🔵 Starting OrchestrAI MCP Server...")
    
    # 🔍 Optional: run a quick Meet creation test ONCE at startup
    create_test_meet()
    
    # 🏃 Run MCP server (listens for tools/prompts)
    mcp.run()

# ----------------------------------------
# ▶ Run Script
# ----------------------------------------
if __name__ == "__main__":
    main()

# ----------------------------------------
# 💡 Future Prompt Function (Natural Language Commands)
# ----------------------------------------
# @mcp.prompt()
# def prompt(user_query: str) -> str:
#     """
#     Processes natural language queries and can route them to tools.
#     Example: 'Multiply 4 5' → calls multiply(4,5).
#     """
#     user_query = user_query.lower()
#     if "multiply" in user_query:
#         try:
#             parts = user_query.split()
#             num1 = int(parts[parts.index("multiply") + 1])
#             num2 = int(parts[parts.index("multiply") + 2])
#             result = multiply(num1, num2)
#             return f"The product is {result}"
#         except (ValueError, IndexError):
#             return "❗ Please provide two numbers after 'multiply'."
#     return f"ℹ I received your query: '{user_query}'. No matching tool yet."
