INIT_AUTH = ""

Auth = """
from nicegui import app

def isAuthenticated():
    return app.storage.user.get("auth", False)

"""

utils_files = {
    "__init__": INIT_AUTH,
    "Auth": Auth
}
