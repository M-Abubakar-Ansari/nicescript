INIT_PAGES = """"""
PageWelcome = """from UI import Label,Header, LinkBtn, RawRow
from UI import INIT_THEME

# --------------------- Components --------------------- #
def createHeader(isAuthed: bool):
    with Header(clas="flex justify-between items-center"):
        Label("NiceStart", clas="text-xl font-bold text-white")
        with RawRow(clas="w-fit gap-2"):
            LinkBtn("Welcome", link="/")
            if not isAuthed:
                LinkBtn("Sign Up", link='/signup',)
                LinkBtn("Log In", link='/login')

# --------------------- Entry Point --------------------- #
async def create(isAuthed: bool):
    theme_colors, theme_changer, theme_change = INIT_THEME()
    createHeader(isAuthed)
    Label("NiceStart 👌", clas="text-5xl text-center font-extrabold w-full")
"""

page_files = {
    "__init__": INIT_PAGES,
    "PageWelcome": PageWelcome
}
