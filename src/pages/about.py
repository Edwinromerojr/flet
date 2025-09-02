import flet as ft
from components.navbar import NavBar

def view(page: ft.Page, app_state):
    return ft.View(
        route="/about",
        controls=[
            NavBar(page, app_state),
            ft.Text("ℹ️ This is the About Page", size=20),
            ft.Button("Back to Home", on_click=lambda _: page.go("/")),
        ],
    )
