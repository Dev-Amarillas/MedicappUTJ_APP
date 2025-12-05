# Loginview.py
import flet as ft
from loginControl import loginControl

class Loginvista:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "UTJ - Iniciar sesión"
        self.page.clean()

        primary_color = "#2442D9"
        secondary_color = "#54C587"
        fondo_color = "#FFFFFF"

        # Logo 
        logo = ft.Image(
            src="assets/logo.png",
            width=140,
            height=140,
            fit=ft.ImageFit.CONTAIN
        )

        self.usuario = ft.TextField(
            label="Usuario",
            prefix_icon=ft.Icon(name="person"),
            border_color=primary_color,
            width=280
        )
        self.password = ft.TextField(
            label="Contraseña",
            password=True,
            can_reveal_password=True,
            prefix_icon=ft.Icon(name="lock"),
            border_color=primary_color,
            width=280
        )

        # Función login
        def login_click(e):
            if not self.usuario.value or not self.password.value:
                self._mensaje("Por favor llena todos los campos", "orange")
                return

            control = loginControl()
            if control.authenticate(self.usuario.value, self.password.value):
                self._mensaje(f"Bienvenido {self.usuario.value} 😄", secondary_color)
                self.page.go(f"/home?user={self.usuario.value}")
            else:
                self._mensaje("Usuario o contraseña incorrectos", primary_color)

        # Botones
        btn_login = ft.ElevatedButton(
            "Iniciar sesión",
            icon=ft.Icon(name="login"),
            bgcolor=secondary_color,
            color="white",
            on_click=login_click,
            width=280
        )

        btn_registro = ft.TextButton(
            "Crear cuenta nueva",
            icon=ft.Icon(name="person_add"),
            on_click=lambda e: self.page.go("/register")
        )

        # el contenedor central
        card = ft.Container(
            content=ft.Column(
                [
                    logo,
                    ft.Text("Bienvenido a UTJ", size=22, weight="bold", color=primary_color),
                    self.usuario,
                    self.password,
                    btn_login,
                    btn_registro
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20
            ),
            bgcolor="white",
            padding=25,
            border_radius=15,
            shadow=ft.BoxShadow(blur_radius=8, color="#BBB"),
        )

        # el fondo
        self.page.add(
            ft.Container(
                content=ft.Column(
                    [card],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                bgcolor=fondo_color,
                expand=True
            )
        )

    # Función de mensaje
    def _mensaje(self, texto, color):
        self.page.snack_bar = ft.SnackBar(ft.Text(texto), bgcolor=color)
        self.page.snack_bar.open = True
        self.page.update()


        


