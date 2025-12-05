import flet as ft

def FracturasView(page: ft.Page):
    page.clean()

    # Colores principales
    azul_titulo = "#0D47A1"
    bg_card = "#FFFFFF"
    sombra = "#CCD5FF"

    # ---- CONTENIDO ----
    descripcion = (
        "Una fractura es la pérdida de continuidad normal del hueso. Su gravedad depende del hueso afectado, "
        "el tipo de fractura, el desplazamiento y si es abierta o cerrada. Un manejo adecuado evita complicaciones "
        "y favorece una recuperación óptima."
    )

    tipos_fracturas = [
        "Cerradas: La piel permanece intacta.",
        "Abiertas: Hay una herida que comunica con el exterior, con riesgo de infección."
    ]

    trazos = [
        "Transversal: Línea perpendicular al eje del hueso.",
        "Oblicua: Línea inclinada.",
        "Espiroidea: Trazo en espiral.",
        "Conminuta: Múltiples fragmentos.",
        "Por compresión: El hueso se aplasta.",
        "Por avulsión: Un fragmento es arrancado por un tendón o ligamento."
    ]

    sintomas = (
        "Dolor intenso, inflamación, hematoma, deformidad, movilidad anormal, crepitación, incapacidad funcional "
        "y en fracturas abiertas, herida con posible exposición ósea."
    )

    tratamiento_inicial = (
        "Inmoviliza evitando daños adicionales. Evalúa pulsos, sensibilidad y color; no muevas innecesariamente; "
        "no intentes reducir la fractura; inmoviliza articulaciones por encima y por debajo; en fracturas abiertas, "
        "cubre con gasas sin presionar el hueso. Vigila la circulación distal."
    )

    tecnicas = [
        "Miembros superiores: Cabestrillo, férulas rígidas acolchadas, vendaje en ocho para clavícula.",
        "Miembros inferiores: Férulas rígidas, férula de tracción (solo personal capacitado), inmovilización anatómica."
    ]

    precauciones = [
        "No retirar la inmovilización.",
        "Retirar accesorios antes de inflamación.",
        "Elevar la extremidad.",
        "Aplicar frío 15–20 minutos cada 1–2 h.",
        "Vigilar circulación distal.",
        "Buscar ayuda médica si hay compromiso neurovascular."
    ]

    # ---- COMPONENTES ----

    def bullet_list(items):
        return ft.Column(
            [
                ft.Row(
                    [
                        ft.Container(
                            width=8,
                            height=8,
                            border_radius=10,
                            bgcolor=azul_titulo,
                        ),
                        ft.Text(item, size=15, expand=True),
                    ],
                    spacing=10,
                )
                for item in items
            ],
            spacing=10,
        )

    def card(title, content):
        return ft.Container(
            bgcolor=bg_card,
            padding=20,
            border_radius=18,
            shadow=ft.BoxShadow(
                blur_radius=16,
                spread_radius=1,
                color=sombra,
            ),
            content=ft.Column(
                [
                    ft.Text(
                        title,
                        size=19,
                        weight=ft.FontWeight.BOLD,
                        color=azul_titulo,
                    ),
                    ft.Divider(height=10, color="transparent"),
                    content,
                ],
                spacing=8,
            ),
        )

    # ---- ESTRUCTURA PRINCIPAL ----
    page.add(
        ft.Container(
            padding=20,
            content=ft.Column(
                [
                    # ---- Encabezado ----
                    ft.Row(
                        [
                            ft.IconButton(
                                icon="arrow_back",
                                icon_color=azul_titulo,
                                on_click=lambda _: page.go("/cursos/primeros_auxilios"),
                            ),
                            ft.Text(
                                "Fracturas",
                                size=32,
                                weight=ft.FontWeight.BOLD,
                                color=azul_titulo,
                            ),
                        ],
                        spacing=15,
                        alignment=ft.MainAxisAlignment.START,
                    ),

                    ft.Container(height=5),

                    # ---- Tarjetas ----
                    card("Descripción", ft.Text(descripcion, size=15)),
                    card("Tipos de fracturas", bullet_list(tipos_fracturas)),
                    card("Según el trazo", bullet_list(trazos)),
                    card("Signos y síntomas", ft.Text(sintomas, size=15)),
                    card("Tratamiento inicial", ft.Text(tratamiento_inicial, size=15)),
                    card("Técnicas de inmovilización", bullet_list(tecnicas)),
                    card("Precauciones", bullet_list(precauciones)),

                    ft.Container(height=40),
                ],
                scroll=ft.ScrollMode.AUTO,
                spacing=25,
            ),
        )
    )
