
from pages.PageWelcome import create as create_welcome
from nicegui import ui
from utils.Auth import isAuthenticated

@ui.page('/')
async def render_main():
    await create_welcome(isAuthenticated())
