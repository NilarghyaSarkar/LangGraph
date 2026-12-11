from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI


@tool
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


agent = create_agent(
    model=ChatOpenAI(model="gpt-4o-mini", temperature=0),
    tools=[add],
    system_prompt="Use the add tool whenever the user asks you to add numbers.",
)

if __name__ == "__main__":
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "Use the add tool to add 17 and 25."}]},
        config={"run_name": "addition-agent-test"},
    )
    print(result["messages"][-1].content)
