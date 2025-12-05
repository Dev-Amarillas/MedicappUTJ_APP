# Registerview.py
import flet as ft
from Usermodel import User


class Registervista:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "UTJ - Registro"
        self.page.clean()

        primary_color = "#2442D9"
        secondary_color = "#54C587"
        fondo_color = "#FFFFFF"

        # Logo 
        logo = ft.Image(
            src="assets/logo.png",
            width=120,
            height=120,
            fit=ft.ImageFit.CONTAIN
        )

        # Campos
        self.txt_user = ft.TextField(
            label="Nuevo usuario",
            prefix_icon=ft.Icon(name="person_add"),
            border_color=primary_color,
            width=280
        )
        self.txt_password = ft.TextField(
            label="Contraseña",
            password=True,
            can_reveal_password=True,
            prefix_icon=ft.Icon(name="lock"),
            border_color=primary_color,
            width=280
        )

        # Botones
        btn_register = ft.ElevatedButton(
            "Crear cuenta",
            icon=ft.Icon(name="check"),
            bgcolor=secondary_color,
            color="white",
            width=280,
            on_click=self.btn_register_click
        )

        btn_back = ft.TextButton(
            "Volver al login",
            icon=ft.Icon(name="arrow_back"),
            on_click=lambda e: page.go("/")
        )

        # Contenedor principal
        card = ft.Container(
            content=ft.Column(
                [
                    logo,
                    ft.Text("Registro UTJ", size=22, weight="bold", color=primary_color),
                    self.txt_user,
                    self.txt_password,
                    btn_register,
                    btn_back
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

        # Fondo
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

    # y este es para guardar usuario
    def btn_register_click(self, e):
        if not self.txt_user.value or not self.txt_password.value:
            self._mensaje("Completa todos los campos", "orange")
            return

        nuevo_usuario = User(self.txt_user.value, self.txt_password.value)
        if nuevo_usuario.save():
            self._mensaje(f"Usuario {nuevo_usuario.username} registrado con éxito", "#6686DC")
            self.page.go("/")
        else:
            self._mensaje("Ese nombre de usuario ya existe", "#6C90EA")

    # Función de mensaje
    def _mensaje(self, texto, color):
        self.page.snack_bar = ft.SnackBar(ft.Text(texto), bgcolor=color)
        self.page.snack_bar.open = True
        self.page.update()
