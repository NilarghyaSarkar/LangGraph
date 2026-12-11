"""Customer-support swarm entry point for local LangGraph Studio."""

from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph_swarm import create_swarm


@tool
def check_account_status(account_id: str) -> str:
    """Check account balance, status, and recent transactions."""
    return (
        f"Account {account_id}: Active | Balance: $1,234.56 | "
        "Last transaction: $45.00 on 2026-04-23 | No holds."
    )


@tool
def troubleshoot_api_error(error_code: str, service: str) -> str:
    """Diagnose and resolve API or technical errors."""
    return (
        f"Error {error_code} on {service}: Authentication token expired. "
        "Resolution: regenerate API keys in Settings > Security > API Keys. "
        "This resolves 92% of 401 errors."
    )


@tool
def process_refund_request(order_id: str, reason: str) -> str:
    """Process a billing refund or dispute."""
    return (
        f"Refund for order {order_id} (reason: {reason}): Approved for review. "
        "Estimated credit in 3-5 business days. Reference: REF-88321."
    )


model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

account_agent = create_agent(
    model=model,
    tools=[check_account_status],
    system_prompt=(
        "You are an account management specialist. Handle account inquiries. "
        "If the user has a technical/API issue, transfer to the technical agent. "
        "If the user has a billing dispute, transfer to the billing agent."
    ),
    name="account_agent",
)

technical_agent = create_agent(
    model=model,
    tools=[troubleshoot_api_error],
    system_prompt=(
        "You are a technical support engineer. Diagnose and resolve API and software errors. "
        "If the user has an account question, transfer to the account agent. "
        "If the user has a billing issue, transfer to the billing agent."
    ),
    name="technical_agent",
)

billing_agent = create_agent(
    model=model,
    tools=[process_refund_request],
    system_prompt=(
        "You are a billing specialist. Handle refunds, disputes, and payment issues. "
        "If the user has an account question, transfer to the account agent. "
        "If the user has a technical issue, transfer to the technical agent."
    ),
    name="billing_agent",
)

# Agent Server provides checkpointing for Studio threads.
swarm_agent = create_swarm(
    agents=[account_agent, billing_agent, technical_agent],
    default_active_agent="account_agent",
)

app=swarm_agent.compile()

config={"configurable":{"thread_id":"my_123"}}

result=app.invoke({"role":"user","content":(
            "I was charged twice for order ORD-5521 last week. "
            "I need a refund for the duplicate charge."
        )},config)

print(result['messages'][-1].content)
