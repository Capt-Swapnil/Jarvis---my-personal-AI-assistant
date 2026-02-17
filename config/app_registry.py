import os

APP_REGISTRY = {
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "vscode": r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "notepad": "notepad.exe",
    "davinci": r"C:\Program Files\Blackmagic Design\DaVinci Resolve\Resolve.exe"
}

def get_app_path(app_name):
    if app_name in APP_REGISTRY:
        return os.path.expandvars(APP_REGISTRY[app_name])
    return None
