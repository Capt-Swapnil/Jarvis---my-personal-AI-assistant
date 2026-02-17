import json
from skills.app_launcher import open_app
from skills.file_manager import organize_folder, list_folder, open_file

def execute(action_json,memory):
    try:
        if action_json.strip().isdigit() and memory.get_file_choices():
            choice_index = int(action_json.strip()) - 1
            choices = memory.get_file_choices()

            if 0 <= choice_index < len(choices):
                selected_path = choices[choice_index]
                memory.clear_file_choices()
                return open_file(selected_path)
            else:
                return "Invalid selection."
        parsed = json.loads(action_json)

# Case 1: Wrapper with "actions"
        if isinstance(parsed, dict) and "actions" in parsed:
            parsed = parsed["actions"]

# Case 2: Wrapper with "action" containing a list
        elif isinstance(parsed, dict) and isinstance(parsed.get("action"), list):
            parsed = parsed["action"]

# Case 3: Single object
        elif isinstance(parsed, dict):
            parsed = [parsed]

        
        results = []

        for action in parsed:
            action_type = action.get("action")

            if action_type == "open_app":
                results.append(open_app(action.get("target")))

            elif action_type == "organize_folder":
                results.append(organize_folder(action.get("target")))

            elif action_type == "list_folder":
                results.append(list_folder(action.get("target")))

            elif action_type == "chat":
                results.append(action.get("response"))

            elif action_type == "open_file":
                result = open_file(
                    action.get("filename"),
                    action.get("app")
                )

                # If multiple matches found
                if isinstance(result, dict) and result.get("multiple"):
                    memory.set_file_choices(result["choices"])
                    results.append(result["message"])
                else:
                    results.append(str(result))



            else:
                results.append("Understood.")

        return "\n".join(results)

    except Exception as e:
        return f"Execution error: {str(e)}"
