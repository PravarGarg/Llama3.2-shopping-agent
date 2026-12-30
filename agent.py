import sys

from ollama import ResponseError, chat
from tools import search_products, get_reviews

MODEL = "llama3.2"
OPTIONS = {"num_ctx": 8192, "temperature": 0}  # more room, steadier answers
MAX_TOOL_ROUNDS = 5  # stops the model from calling tools forever

TOOLS = {"search_products": search_products, "get_reviews": get_reviews}

SYSTEM_PROMPT = (
    "You are a shopping assistant. Prices are in rupees. "
    "You can only help with phones, smartwatches and earphones. "
    "If the user has not given a product type and a budget, ask for them. "
    "Never guess the budget. "
    "Once you know both, call search_products with category set to exactly "
    "'phone', 'smartwatch' or 'earphones'. Then call get_reviews with the "
    "id of the most promising products. "
    "Recommend one or two products, giving the name, price, rating and reasons "
    "based on the specs and reviews. "
    "Only mention products and facts returned by the tools."
)


def run_tool(call) -> str:
    """Run one tool the model asked for and return the result as text."""
    name = call.function.name
    args = dict(call.function.arguments or {})
    print(f"  [tool] {name}({args})")

    if name not in TOOLS:
        return f"Error: unknown tool {name}. Available: {', '.join(TOOLS)}"
    try:
        result = TOOLS[name](**args)
    except Exception as e:
        # send the error to the model so it can correct its arguments
        return f"Error: {e}"
    return str(result) if result else "No products found"


def ask(messages: list) -> str:
    """Run tools until the model gives a final answer, and return that answer."""
    for _ in range(MAX_TOOL_ROUNDS):
        response = chat(model=MODEL, messages=messages,
                        tools=list(TOOLS.values()), options=OPTIONS)
        messages.append(response.message)

        if not response.message.tool_calls:
            return response.message.content

        for call in response.message.tool_calls:
            messages.append({"role": "tool", "tool_name": call.function.name,
                             "content": run_tool(call)})

    # too many rounds: without tools the model has to answer
    response = chat(model=MODEL, messages=messages, options=OPTIONS)
    messages.append(response.message)
    return response.message.content


def main():
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    print("Shopping assistant for phones, smartwatches and earphones. "
          "Type 'quit' to stop.")

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if user_input.lower() in {"quit", "exit"}:
            break
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})
        try:
            print("\nAgent:", ask(messages))
        except ConnectionError:
            sys.exit("Cannot reach Ollama. Install it from "
                     "https://ollama.com/download and make sure it is running.")
        except ResponseError as e:
            sys.exit(f"Ollama error: {e.error}\n"
                     f"If the model is missing, run: ollama pull {MODEL}")


if __name__ == "__main__":
    main()
    