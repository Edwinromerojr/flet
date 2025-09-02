import flet as ft

def NavBar(page: ft.Page, app_state):
    def handle_logout(e):
        app_state.logout()
        page.go("/login")

    def toggle_theme(e):
        page.theme_mode = "dark" if page.theme_mode == "light" else "light"
        page.update()

    return ft.Row(
        alignment="spaceBetween",
        vertical_alignment="center",
        controls=[
            ft.Text("POS System", size=20, weight="bold"),
            ft.Row(
                spacing=10,
                controls=[
                    ft.IconButton(
                        icon=ft.Icons.DARK_MODE if page.theme_mode == "dark" else ft.Icons.LIGHT_MODE,
                        tooltip="Toggle theme",
                        on_click=toggle_theme,
                    ),
                    ft.Button("Logout", on_click=handle_logout),
                ],
            ),
        ],
    )
