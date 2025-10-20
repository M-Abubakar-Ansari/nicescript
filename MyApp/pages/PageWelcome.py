
from UI import Label,Header, Link, RawRow

# --------------------- Components --------------------- #
def createHeader(isAuthed: bool):
    with Header():
        Label("NiceStart 👌", clas="text-lg font-bold text-white")
        with RawRow(clas="w-fit gap-2"):
            Link("Welcome", link="/")
            if not isAuthed:
                Link("SignUp", link='/signup')
                Link("LogIn", link='/login')

# --------------------- Entry Point --------------------- #
async def create(isAuthed: bool):
    createHeader(isAuthed)
    Label("NiceStart 👌", clas="text-5xl underline text-center font-extrabold w-full")
