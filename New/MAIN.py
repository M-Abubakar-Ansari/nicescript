
from ENV import FAVICON, APP_NAME, HOST, PORT, SECRET
import routes
import os
from nicegui import ui

ui.run(
    favicon=FAVICON, title=APP_NAME,
    host=HOST, port=PORT,
    storage_secret = SECRET
    )
