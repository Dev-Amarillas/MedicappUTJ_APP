import flet as ft

def CursosView(page):

    def ir_a_primeros_auxilios(e):
        page.go("/cursos/primeros_auxilios")

    # --------- TARJETA RESPONSIVA ---------
    def tarjeta_curso(emoji, titulo, descripcion, on_click):
        cont = ft.Container(
            content=ft.Row(
                [
                    ft.Text(emoji, size=38),
                    ft.Column(
                        [
                            ft.Text(
                                titulo,
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color="#0D47A1"
                            ),
                            ft.Text(
                                descripcion,
                                size=15,
                                color="#333333"
                            ),
                        ],
                        spacing=5,
                        expand=True
                    ),
                ],
                alignment=ft.MainAxisAlignment.START,
                spacing=15
            ),
            padding=20,
            border_radius=15,
            bgcolor="#E3F2FD",
            border=ft.border.all(1, "#B0BEC5"),
            ink=True,
            on_click=on_click,
            width=page.window_width * 0.92,   # RESPONSIVE
        )

        # Hover bonito
        def hover_effect(e):
            if e.data == "true":
                cont.bgcolor = "#BBDEFB"
                cont.border = ft.border.all(2, "#90A4AE")
            else:
                cont.bgcolor = "#E3F2FD"
                cont.border = ft.border.all(1, "#B0BEC5")
            cont.update()

        cont.on_hover = hover_effect
        return cont

    # -------- PÁGINA --------

    page.clean()
    page.bgcolor = "#F3F5FF"

    page.add(
        ft.Column(
            [
                # Título con flecha
                ft.Row(
                    [
                        ft.TextButton(
                            icon="arrow_back",
                            style=ft.ButtonStyle(color="#0D47A1", padding=0),
                            on_click=lambda _: page.go("/productos"),
                        ),
                        ft.Text(
                            "Cursos",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color="#0D47A1",
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.START
                ),

                ft.Container(height=20),

                # Lista de cursos (100% responsiva)
                ft.Column(
                    [
                        tarjeta_curso(
                            "🩺",
                            "Curso de Primeros Auxilios",
                            "Aprende técnicas básicas para responder ante emergencias.",
                            ir_a_primeros_auxilios
                        ),

                        tarjeta_curso(
                            "🛡️",
                            "Curso de Seguridad",
                            "Protocolos esenciales para mantener un entorno seguro.",
                            lambda _: print("otro curso luego")
                        ),

                        tarjeta_curso(
                            "🔥",
                            "Prevención de Incendios",
                            "Aprende cómo actuar ante un incendio y cómo prevenirlo.",
                            lambda _: print("falta ruta")
                        ),

                        tarjeta_curso(
                            "💊",
                            "Atención Prehospitalaria",
                            "Conceptos clave antes de que llegue ayuda médica.",
                            lambda _: print("falta ruta")
                        ),
                    ],
                    spacing=18,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                ),

                ft.Container(height=25),
            ],
            spacing=20,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            scroll=ft.ScrollMode.AUTO
        )
    )
