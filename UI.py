INIT_UI = """from nicegui import ui, app
from ENV import THEME_DEFAULT

def INIT_THEME():
    if not app.storage.user.get('theme'):
        app.storage.user.update({"theme": THEME_DEFAULT.copy()})
    theme = app.storage.user.get('theme', THEME_DEFAULT)
    colors = ui.colors(**theme)
    mode = app.storage.user.get('dark', None)
    moder = ui.dark_mode(mode)
    def change(value):
        moder.value = value
    return colors, moder, change

def Label(
        text: str = "", 
        clas: str|None = "", 
        props: str|None = "",
        styles: str|None = "",
        config: dict|None = None
    ):
    if not config: config = {}
    return ui.label(text=text, **config).classes(clas).props(props).style(styles)

def Header(
        clas: str|None = "", 
        props: str|None = "",
        styles: str|None = "",
        config: dict|None = None
    ):
    if not config: config = {}
    return ui.header(**config).classes(clas).props(props).style(styles)

def Link(
        text: str = "",
        link: str = "",
        new_tab: bool = False,
        clas: str|None = "", 
        props: str|None = "",
        styles: str|None = "",
    ):
    target = ' target="_blank"'*new_tab
    return ui.html(f'<a href="{link}"{target}>{text}</a>').classes(clas).props(props).style(styles)

def LinkBtn(
        text: str = "",
        link: str = "",
        new_tab: bool = False,
        clas: str|None = "", 
        props: str|None = "",
        styles: str|None = "",
    ):
    return Link(
        text=text, 
        link=link, 
        new_tab=new_tab, 
        clas="px-3 py-2 text-white rounded-md shadow-md bg-btn shadow-md transition-all duration-200",
        props=props,
        styles=styles,
        ).classes(clas)

def RawButton(
        text: str = "",
        on_click = lambda: (),
        clas: str|None = "", 
        props: str|None = "",
        styles: str|None = "",
    ):
    elem = ui.element("button"
        ).on('click', on_click
        ).classes(clas
        ).style(styles
        ).props(props)
    elem._text = text
    return elem

def RawRow(
        clas: str|None = "", 
        props: str|None = "",
        styles: str|None = "",
    ):
    return ui.element().classes("flex flex-row").classes(clas).props(props).style(styles)
"""

UI_files = {
    "__init__": INIT_UI
}
