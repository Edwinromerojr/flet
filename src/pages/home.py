import flet as ft
from components.navbar import NavBar

def view(page: ft.Page, app_state):
    return ft.View(
        route="/",
        controls=[
            NavBar(page, app_state),
            ft.Text(f"🏠 Welcome {app_state.current_user['username']}!", size=25),
            ft.Button("Go to About", on_click=lambda _: page.go("/about")),
            ft.Button("Go to Settings", on_click=lambda _: page.go("/settings"))
        ],
    )
