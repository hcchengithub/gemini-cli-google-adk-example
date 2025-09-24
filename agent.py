from google.adk.agents import Agent

def add(a: float, b: float) -> dict:
    """Adds two numbers."""
    return {"status": "success", "result": a + b}

def subtract(a: float, b: float) -> dict:
    """Subtracts two numbers."""
    return {"status": "success", "result": a - b}

def multiply(a: float, b: float) -> dict:
    """Multiplies two numbers."""
    return {"status": "success", "result": a * b}

def divide(a: float, b: float) -> dict:
    """Divides two numbers."""
    if b == 0:
        return {"status": "error", "error_message": "Cannot divide by zero."}
    return {"status": "success", "result": a / b}

root_agent = Agent(
    name="calculator_agent",
    model="gemini-1.5-flash",
    description="Agent that can perform basic arithmetic operations.",
    instruction="You are a helpful agent who can perform calculations.",
    tools=[add, subtract, multiply, divide],
)
