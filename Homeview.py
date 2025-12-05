import flet as ft

class Homevista:
    def __init__(self, page: ft.Page, usuario: str):
        self.page = page
        self.page.title = "UTJ - Inicio"
        self.page.clean()

        primary_color = "#2442D9"    # Azul UTJ
        secondary_color = "#54C587"  # Verde
        fondo_color = "#FFFFFF"

        # ---------------------------
        # 🔵 ENCABEZADO (texto + ilustración)
        # ---------------------------
        header = ft.Container(
            width=360,
            height=240,
            padding=20,
            bgcolor=primary_color,
            border_radius=0,
            content=ft.Row(
                [
                    ft.Column(
                        [
                            ft.Text(
                                f"¡Bienvenido de nuevo, {usuario}!",
                                size=22,
                                weight=ft.FontWeight.W_600,
                                color="white",
                            ),
                        ],
                        expand=True,
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    ft.Image(
                        # Ilustración estilo la referencia
                        src="https://cdn-icons-png.flaticon.com/512/4712/4712100.png",
                        width=95,
                        height=95,
                        fit=ft.ImageFit.CONTAIN
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            )
        )

        # ---------------------------
        # 🔵 DESCRIPCIÓN (más padding para parecerse a la referencia)
        # ---------------------------
        descripcion = ft.Container(
            padding=ft.padding.symmetric(horizontal=22),
            content=ft.Text(
                "Medicapp, de la UTJ, es una plataforma institucional diseñada para cursos de medicina y primeros auxilios, "
                "así como para contenidos básicos de la disciplina. Además, ofrece un medio seguro para justificar tus faltas, "
                "las cuales serán verificadas directamente por la doctora.",
                size=15,
                text_align=ft.TextAlign.JUSTIFY,
                color="#333333",
            )
        )

        # ---------------------------
        # 🔵 TARJETA DEL TEST (Práctica diaria)
        # ---------------------------
        card_test = ft.Container(
            width=320,
            padding=15,
            bgcolor="white",
            border_radius=12,
            shadow=ft.BoxShadow(blur_radius=10, color="#999999"),
            content=ft.Column(
                [
                    ft.Text("Práctica diaria", size=18, weight=ft.FontWeight.BOLD),
                    ft.Text("3 preguntas • 9 XP", size=14, color="#666"),
                    ft.ElevatedButton(
                        text="Empezar →",
                        bgcolor=primary_color,
                        color="white",
                        width=140,
                        height=42,
                        # 👉 Aquí NO agrego rutas nuevas, NO cambio nada.
                        #    Tú puedes poner lo que quieras después.
                        #    Si ya tienes la ruta, solo la activas aquí.
                    )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.START,
                spacing=8,
            )
        )

        flecha_scroll = ft.Icon(
            name=ft.Icons.KEYBOARD_ARROW_DOWN,
            color=secondary_color,
            size=28
        )

        # ---------------------------
        # 🔵 BOTONES (NO TOCO RUTAS)
        # ---------------------------
        boton_productos = ft.ElevatedButton(
            text="Ir al Inicio",
            icon=ft.Icons.SHOPPING_BAG,
            bgcolor=primary_color,
            color="white",
            width=250,
            on_click=lambda e: page.go(f"/productos?user={usuario}")  # 🔥 NO SE MODIFICA
        )

        boton_logout = ft.TextButton(
            text="Cerrar sesión",
            icon=ft.Icons.LOGOUT,
            style=ft.ButtonStyle(color={"": secondary_color}),
            on_click=lambda e: page.go("/")   # 🔥 NO SE MODIFICA
        )

        # ---------------------------
        # 🔵 CONTENIDO CON SCROLL
        # ---------------------------
        contenido_scroll = ft.Column(
            controls=[
                header,
                descripcion,
                card_test,      # 🔥 AGREGADO AQUÍ SIN ROMPER NADA
                flecha_scroll,
                boton_productos,
                boton_logout
            ],
            alignment=ft.MainAxisAlignment.START,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            scroll=ft.ScrollMode.AUTO
        )

        # ---------------------------
        # 🔵 TARJETA PRINCIPAL
        # ---------------------------
        card = ft.Container(
            content=contenido_scroll,
            bgcolor="white",
            padding=0,
            border_radius=15,
            shadow=ft.BoxShadow(blur_radius=8, color="#AAA"),
            width=360,
            height=520
        )

        # ---------------------------
        # 🔵 FONDO GLOBAL
        # ---------------------------
        self.page.add(
            ft.Container(
                content=ft.Column(
                    [card],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                ),
                bgcolor=fondo_color,
                expand=True
            )
        )
