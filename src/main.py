import flet as ft
from state.app_state import AppState
from pages import login, register, home, about, settings

def main(page: ft.Page):
    page.title = "POS System with Auth"
    page.window_width = 800
    page.window_height = 600

    page.theme_mode = "light"

    app_state = AppState()

    def route_change(e):
        page.views.clear()

        if app_state.current_user is None and page.route not in ["/login", "/register"]:
            page.go("/login")
            return

        if page.route == "/login":
            page.views.append(login.view(page, app_state))
        elif page.route == "/register":
            page.views.append(register.view(page, app_state))
        elif page.route == "/":
            page.views.append(home.view(page, app_state))
        elif page.route == "/about":
            page.views.append(about.view(page, app_state))
        elif page.route == "/settings":
            page.views.append(settings.view(page, app_state))
        else:
            page.views.append(ft.View("/", [ft.Text("404 - Page not found")]))
        page.update()

    def view_pop(e):
        page.views.pop()
        page.go(page.views[-1].route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go("/login")

ft.run(main, assets_dir="assets")
