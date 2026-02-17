import json
import os
from random import choices
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

class Memory:
    def __init__(self, filepath="memory.json", max_recent=10):
        self.pending_file_choices = []
        self.filepath = filepath
        self.max_recent = max_recent
        self.summary = ""
        self.recent = []
        self.load()

    def add(self, role, content):
        self.recent.append({"role": role, "content": content})

        if len(self.recent) > self.max_recent:
            self.compress_memory()

        self.save()

    def get_context(self):
        context = ""

        if self.summary:
            context += f"Summary of past interactions:\n{self.summary}\n\n"

        for item in self.recent:
            context += f"{item['role']}: {item['content']}\n"

        return context

    def compress_memory(self):
        old_content = ""
        for item in self.recent:
            old_content += f"{item['role']}: {item['content']}\n"

        prompt = f"""
Summarize the following conversation briefly but retain important facts,
names, preferences, and ongoing tasks.

Conversation:
{old_content}

Return only the summary.
"""

        try:
            response = requests.post(
                OLLAMA_URL,
                json={
                    "model": MODEL,
                    "prompt": prompt,
                    "stream": False,
                    "options": {"temperature": 0}
                }
            )

            new_summary = response.json()["response"].strip()

            if self.summary:
                self.summary += " " + new_summary
            else:
                self.summary = new_summary

            self.recent = []

        except:
            pass

    def save(self):
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump({
                    "summary": self.summary,
                    "recent": self.recent
                }, f, indent=2)
        except:
            pass

    def load(self):
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.summary = data.get("summary", "")
                    self.recent = data.get("recent", [])
            except:
                self.summary = ""
                self.recent = []
    def set_file_choices(self, choices):
        self.pending_file_choices = choices

    def get_file_choices(self):
        return self.pending_file_choices

    def clear_file_choices(self):
        self.pending_file_choices = []

