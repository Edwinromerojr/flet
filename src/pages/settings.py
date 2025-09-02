import flet as ft
from components import navbar

def view(page: ft.Page, app_state):
    return ft.View(
        route="/settings",
        controls=[
            navbar.NavBar(page, app_state),
            ft.Text("⚙️ Settings Page", size=20),
            ft.Button("Back to Home", on_click=lambda _: page.go("/")),
        ],
    )
