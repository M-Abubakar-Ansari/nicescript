INIT_UI = """
from nicegui import ui, app
from ENV import THEME_DEFAULT

def INIT_THEME():
    colors = ui.colors(**THEME_DEFAULT)
    mode = app.storage.user.get("dark")
    moder = ui.dark_mode(mode)
    def change_theme(value: bool):
        moder.value = value
    return colors, moder, change_theme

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
    return ui.html(f'<a href="{link}" {'target="_blank"'*new_tab}>{text}</a>').classes(clas).props(props).style(styles)

def LinkBtn(
        text: str = "",
        link: str = "",
        new_tab: bool = False,
        clas: str|None = "", 
        props: str|None = "",
        styles: str|None = "",
    ):
    return ui.html(
        f'<a href="{link}" {'target="_blank"'*new_tab}>{text}</a>',
        sanitize=False
        ).classes(clas
        ).props(props
        ).style(styles
        ).classes(
            "px-3 py-2 text-white rounded-md shadow-md " \
            "bg-btn shadow-md transition-all duration-200"
        )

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
