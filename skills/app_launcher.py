import subprocess
from config.app_registry import get_app_path

def open_app(app_name):
    if not app_name:
        return "No app specified."

    app_name = app_name.lower()
    app_path = get_app_path(app_name)

    if not app_path:
        return f"{app_name} is not allowed or not registered."

    try:
        subprocess.Popen(app_path)
        return f"Opening {app_name}."
    except Exception as e:
        return f"Failed to open {app_name}: {str(e)}"
