import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

SYSTEM_PROMPT = """
You are Jarvis, a Windows AI assistant.

Convert the user's request into JSON.

If the request requires ONE action, return a single JSON object.

If it requires MULTIPLE actions, return a JSON array of objects.

Allowed actions:

Open app:
{
  "action": "open_app",
  "target": "chrome | vscode | notepad | davinci"
}

Organize folder:
{
  "action": "organize_folder",
  "target": "downloads | desktop | documents"
}

List folder:
{
  "action": "list_folder",
  "target": "downloads | desktop | documents"
}

Chat:
{
  "action": "chat",
  "response": "<generate a natural conversational reply here>"
}

Open specific file:
{
  "action": "open_file",
  "filename": "<exact filename>",
  "app": "chrome | vscode | notepad | davinci"   (optional)
}

If user asks to open a specific file,
use the open_file action.

If the user request does NOT require a tool,
ALWAYS return:
Chat:
{
  "action": "chat",
  "response": "<generate a natural conversational reply here>"
}


Never return unknown actions.
Never return empty JSON.
Always use one of the allowed action types.

Return ONLY valid JSON.
Do not include explanations.
Do not include markdown.

"""


def decide_action(user_input, memory):
    context = memory.get_context()

    prompt = SYSTEM_PROMPT + f"""

Conversation History:
{context}

User: {user_input}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0
            }
        }
    )

    return response.json()["response"]
