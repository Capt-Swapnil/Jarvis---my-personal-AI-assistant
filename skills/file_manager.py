import os
from pathlib import Path

def get_desktop():
    possible_paths = [
        Path.home() / "Desktop",
        Path.home() / "OneDrive" / "Desktop"
    ]

    for path in possible_paths:
        if path.exists():
            return str(path)

    return str(Path.home() / "Desktop")


SAFE_FOLDERS = {
    "downloads": str(Path.home() / "Downloads"),
    "desktop": get_desktop(),
    "documents": str(Path.home() / "Documents")
}

def organize_folder(folder_key):
    folder_key = folder_key.lower()

    if folder_key not in SAFE_FOLDERS:
        return "Folder not allowed."

    folder_path = SAFE_FOLDERS[folder_key]

    try:
        for file in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file)

            if os.path.isfile(file_path) and "." in file:
                ext = file.split(".")[-1]
                new_folder = os.path.join(folder_path, ext.upper())

                os.makedirs(new_folder, exist_ok=True)
                os.rename(file_path, os.path.join(new_folder, file))

        return f"{folder_key.capitalize()} organized successfully."

    except Exception as e:
        return f"Error organizing folder: {str(e)}"


def list_folder(folder_key):
    folder_key = folder_key.lower()

    if folder_key not in SAFE_FOLDERS:
        return "Folder not allowed."

    folder_path = SAFE_FOLDERS[folder_key]

    try:
        files = os.listdir(folder_path)

        if not files:
            return "Folder is empty."

        return "\n".join(files[:20])

    except Exception as e:
        return f"Error listing folder: {str(e)}"

import subprocess
from config.app_registry import get_app_path

def find_files(filename, search_paths):
    matches = []

    for base_path in search_paths:
        for root, dirs, files in os.walk(base_path):
            if filename in files:
                matches.append(os.path.join(root, filename))

    return matches


def open_file(filename, app=None):
    # If full path provided and exists, open directly
    if os.path.exists(filename):
        file_path = filename
    else:
        search_paths = SAFE_FOLDERS.values()
        matches = find_files(filename, search_paths)

        if not matches:
            return f"File '{filename}' not found in safe folders."

        if len(matches) > 1:
            from core.memory import Memory
    # we will not import memory directly here long term
    # but for now we pass matches back to executor

            response = "Multiple files found:\n"
            for i, path in enumerate(matches):
                response += f"{i+1}. {path}\n"
            response += "Please type the number of the file to open."
    
            return {"multiple": True, "choices": matches, "message": response}


        file_path = matches[0]

    try:
        if app:
            app_path = get_app_path(app.lower())
            if not app_path:
                return f"App '{app}' not allowed."
            subprocess.Popen([app_path, file_path])
        else:
            os.startfile(file_path)

        return f"Opening {file_path}."

    except Exception as e:
        return f"Error opening file: {str(e)}"

