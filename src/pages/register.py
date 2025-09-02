import flet as ft
from services.auth import register_user

def view(page: ft.Page, app_state):
    username = ft.TextField(label="Username", width=300)
    password = ft.TextField(label="Password", password=True, can_reveal_password=True, width=300)
    confirm_password = ft.TextField(label="Confirm Password", password=True, can_reveal_password=True, width=300)
    msg = ft.Text("", color="red")

    def handle_register(e):
        if not username.value or not password.value:
            msg.value = "⚠️ All fields required"
            msg.color = "red"
        elif password.value != confirm_password.value:
            msg.value = "❌ Passwords do not match"
            msg.color = "red"
        elif register_user(username.value, password.value):
            msg.value = "✅ Registration successful! Please login."
            msg.color = "green"
        else:
            msg.value = "❌ Username already exists"
            msg.color = "red"
        page.update()

    return ft.View(
        route="/register",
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
                            ft.Text("📝 Register", size=30, weight="bold"),
                            username,
                            password,
                            confirm_password,
                            ft.Button("Register", on_click=handle_register),
                            ft.TextButton("Back to Login", on_click=lambda _: page.go("/login")),
                            msg,
                        ],
                    )
                ],
            )
        ],
    )
