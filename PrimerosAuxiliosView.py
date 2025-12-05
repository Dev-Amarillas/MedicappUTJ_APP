import flet as ft

def PrimerosAuxiliosView(page):

    # Lista de temas con emoji
    temas = [
        {"emoji": "💙", "titulo": "Soporte vital básico", "descripcion": "Introducción al soporte vital básico y manejo inicial de emergencias.", "ruta": "/cursos/primeros_auxilios/soporte_vital"},
        {"emoji": "❤️", "titulo": "RCP Básico", "descripcion": "Aprende la técnica correcta de reanimación cardiopulmonar.", "ruta": "/cursos/primeros_auxilios/rcp_basico"},
        {"emoji": "⚡", "titulo": "Shock", "descripcion": "Identificación, causas y primeros auxilios ante un estado de shock.", "ruta": "/cursos/primeros_auxilios/shock"},
        {"emoji": "🩸", "titulo": "Hemorragias", "descripcion": "Cómo controlar hemorragias externas e internas de manera segura.", "ruta": "/cursos/primeros_auxilios/hemorragias"},
        {"emoji": "🩹", "titulo": "Heridas", "descripcion": "Tipos de heridas y cómo brindar atención inicial adecuada.", "ruta": "/cursos/primeros_auxilios/heridas"},
        {"emoji": "🦴", "titulo": "Fracturas", "descripcion": "Identificación y atención primaria de fracturas y lesiones óseas.", "ruta": "/cursos/primeros_auxilios/fracturas"},
        {"emoji": "🔥", "titulo": "Quemaduras", "descripcion": "Clasificación de quemaduras y cómo brindar primeros auxilios.", "ruta": "/cursos/primeros_auxilios/quemaduras"}
    ]

    # --- item estilo lista ---
    def item_tema(tema):
        return ft.Container(
            width=page.width,  # responsive
            padding=10,
            content=ft.Row(
                [
                    ft.Container(
                        width=50,
                        height=50,
                        bgcolor="white",
                        border_radius=100,
                        border=ft.border.all(1, "#E0E0E0"),
                        alignment=ft.alignment.center,
                        content=ft.Text(tema["emoji"], size=28),
                    ),
                    ft.Container(
                        expand=True,
                        content=ft.Column(
                            [
                                ft.Text(
                                    tema["titulo"],
                                    size=17,
                                    weight="bold",
                                    color="#212121",
                                ),
                                ft.Text(
                                    tema["descripcion"],
                                    size=14,
                                    color="#757575",
                                    no_wrap=False,     # permite que el texto haga wrap
                                )
                            ],
                            spacing=3,
                        )
                    )
                ],
                vertical_alignment="center",
            ),
            on_click=lambda e: page.go(tema["ruta"])
        )

    page.clean()
    page.add(
        ft.Column(
            width=page.width,
            scroll="auto",
            controls=[
                # Header
                ft.Row(
                    [
                        ft.IconButton(
                            icon="arrow_back",
                            icon_color="#0D47A1",
                            icon_size=28,
                            on_click=lambda _: page.go("/cursos"),
                        ),
                        ft.Text(
                            "Primeros Auxilios",
                            size=26,
                            weight="bold",
                            color="#0D47A1",
                        ),
                    ],
                    alignment="start",
                ),

                # Categoría verde
                ft.Container(
                    width=page.width,
                    padding=10,
                    bgcolor="#C8E6C9",
                    content=ft.Text(
                        "PRIMEROS AUXILIOS",
                        size=16,
                        weight="bold",
                        color="#1B5E20",
                    ),
                ),

                # Subcategoría gris
                ft.Container(
                    width=page.width,
                    padding=10,
                    bgcolor="#EEEEEE",
                    content=ft.Text(
                        "TEMAS DISPONIBLES",
                        size=13,
                        weight="bold",
                        color="#616161",
                    ),
                ),

                # Lista
                ft.Column(
                    width=page.width,
                    spacing=10,
                    controls=[item_tema(t) for t in temas],
                ),
            ],
        )
    )
