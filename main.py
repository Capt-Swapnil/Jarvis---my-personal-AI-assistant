from core.brain import decide_action
from core.executor import execute
from core.memory import Memory

def run_jarvis():
    print("Jarvis is online. Type 'exit' to quit.\n")

    memory = Memory()

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Jarvis shutting down.")
            break

        memory.add("user", user_input)

        action_json = decide_action(user_input, memory)
        #print("RAW (JSON):", action_json)
        result = execute(action_json,memory)

        memory.add("assistant_action", action_json)
        memory.add("assistant", result)

        print("Jarvis:", result)


if __name__ == "__main__":
    run_jarvis()
