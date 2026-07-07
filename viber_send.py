"""viber_send.py — Send a message into the open Viber chat (Windows/UIA).

See README.md for usage and environment requirements.
"""

import sys

from pywinauto import Application

WINDOW_TITLE = r"Rakuten Viber"
COMPOSE_TOKEN = "QQuickTextEdit"     # automation_id token of the compose box


def _aid(wrapper):
    try:
        return wrapper.element_info.automation_id or ""
    except Exception:
        return ""


def send(text):
    app = Application(backend="uia").connect(title_re=WINDOW_TITLE)
    win = app.window(title_re=WINDOW_TITLE)

    compose = next(e for e in win.descendants(control_type="Edit")
                   if COMPOSE_TOKEN in _aid(e))
    compose.set_edit_text(text)
    compose.type_keys("{ENTER}")


if __name__ == "__main__":
    send(sys.argv[1])
