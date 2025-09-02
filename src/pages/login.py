import flet as ft

def view(page: ft.Page, app_state):
    username = ft.TextField(label="Username", width=300)
    password = ft.TextField(label="Password", password=True, can_reveal_password=True, width=300)
    error_msg = ft.Text("", color="red")

    def handle_login(e):
        if app_state.login(username.value, password.value):
            page.go("/")
        else:
            error_msg.value = "❌ Invalid username or password"
            page.update()

    return ft.View(
        route="/login",
        controls=[
            ft.Row(
                alignment="center",
                vertical_alignment="center",
                expand=True,
                controls=[
                    ft.Column(
                        alignment="center",
                        horizontal_alignment="center",
                        controls=[
                            ft.Text("🔐 Login", size=30, weight="bold"),
                            username,
                            password,
                            ft.Button("Login", on_click=handle_login),
                            ft.TextButton("Register", on_click=lambda _: page.go("/register")),
                            error_msg,
                        ],
                    )
                ],
            )
        ],
    )
