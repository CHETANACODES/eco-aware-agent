from src.agent_logic import run_agent_thought_process

if __name__ == "__main__":
    print("--- Eco-Aware Agent Started (Type 'quit' to exit) ---")
    while True:
        user_input = input("\nWhat would you like to ask? ")
        if user_input.lower() == 'quit':
            break
        print(run_agent_thought_process(user_input))