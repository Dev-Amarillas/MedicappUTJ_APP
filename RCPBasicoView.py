import flet as ft

def RCPBasicoView(page: ft.Page):
    page.clean()
    page.bgcolor = "#F3F5FF"

    # Secciones organizadas en tarjetas
    secciones = [
        {
            "icon": "favorite",
            "titulo": "¿Qué es la RCP Básica?",
            "texto": (
                "La Reanimación Cardiopulmonar (RCP) básica consiste en mantener la vía aérea, la respiración "
                "y la circulación sin equipos especializados. Se utiliza cuando una persona deja de respirar "
                "o pierde el pulso. Aplicarla rápidamente aumenta mucho las probabilidades de supervivencia."
            )
        },
        {
            "icon": "hub",
            "titulo": "Cadena de Supervivencia",
            "texto": (
                "1. Reconocimiento precoz y pedir ayuda.\n"
                "2. Iniciar RCP inmediatamente.\n"
                "3. Desfibrilación precoz con DEA.\n"
                "4. Soporte vital avanzado.\n"
                "5. Cuidados post-resucitación."
            )
        },
        {
            "icon": "shield",
            "titulo": "1. Garantizar la seguridad",
            "texto": (
                "Antes de actuar, asegúrate de que tú, la víctima y los presentes están en un entorno seguro."
            )
        },
        {
            "icon": "schedule",
            "titulo": "Importancia del tiempo",
            "texto": (
                "Cada minuto sin RCP reduce las probabilidades de supervivencia entre un 7% y 10%. "
                "Una RCP inmediata puede duplicar o triplicar las posibilidades de sobrevivir."
            )
        },
        {
            "icon": "pan_tool",
            "titulo": "2. Iniciar compresiones torácicas",
            "texto": (
                "Coloca el talón de una mano en el centro del pecho (mitad inferior del esternón). "
                "Coloca la otra mano encima y entrelaza los dedos. Mantén los brazos rectos."
            )
        },
        {
            "icon": "vertical_align_center",
            "titulo": "3. Compresiones de calidad",
            "texto": (
                "Compresiones rápidas y profundas:\n"
                "• Frecuencia: 100-120 por minuto.\n"
                "• Profundidad: 5-6 cm en adultos.\n"
                "• Permitir expansión completa del pecho.\n"
                "• Minimizar interrupciones."
            )
        }
    ]

    # Crear tarjetas visuales
    tarjetas = []
    for s in secciones:
        tarjetas.append(
            ft.Container(
                content=ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Icon(s["icon"], color="#4655F9"),
                                ft.Text(
                                    s["titulo"],
                                    weight=ft.FontWeight.BOLD,
                                    color="#4655F9",
                                    size=16
                                ),
                            ]
                        ),
                        ft.Text(s["texto"], size=14, color="#333333"),
                    ],
                    spacing=8
                ),
                padding=15,
                bgcolor="#FFFFFF",
                border_radius=12,
                border=ft.border.all(1, "#A0B0F8"),
                shadow=ft.BoxShadow(
                    blur_radius=8,
                    spread_radius=1,
                    color="#00000015"
                ),
                width=page.window_width * 0.87,
            )
        )

    # Estructura general de la vista
    page.add(
        ft.Column(
            [
                # HEADER
                ft.Row(
                    [
                        ft.IconButton(
                            icon="arrow_back",
                            icon_color="#0D47A1",
                            on_click=lambda _: page.go("/cursos/primeros_auxilios")
                        ),
                        ft.Text(
                            "RCP Básico",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color="#0D47A1"
                        )
                    ],
                    alignment=ft.MainAxisAlignment.START
                ),

                ft.Divider(),

                # TITULO SECCIÓN
                ft.Text(
                    "Guía de RCP Básico",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color="#0D47A1"
                ),

                # TARJETAS
                ft.Column(
                    tarjetas,
                    spacing=15,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
            ],
            spacing=20,
            scroll=ft.ScrollMode.AUTO,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )
