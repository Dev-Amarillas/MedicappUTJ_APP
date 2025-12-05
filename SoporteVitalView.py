import flet as ft

def SoporteVitalView(page: ft.Page):
    page.clean()
    page.bgcolor = "#F3F5FF"

    # --- PALETA IDENTICA A HERIDAS ---
    azul_titulo = "#0D47A1"
    bg_card = "#FFFFFF"
    sombra = ft.BoxShadow(blur_radius=18, spread_radius=1, color="#D1D9FF")

    # ------------------- COMPONENTES REUTILIZABLES -------------------

    def bullet_list(items):
        return ft.Column(
            [
                ft.Row(
                    [
                        ft.Container(width=8, height=8, border_radius=20, bgcolor=azul_titulo),
                        ft.Text(text, size=15),
                    ],
                    spacing=12,
                )
                for text in items
            ],
            spacing=10,
        )

    def card(title, content):
        return ft.Container(
            bgcolor=bg_card,
            padding=20,
            border_radius=18,
            shadow=sombra,
            content=ft.Column(
                [
                    ft.Text(title, size=19, color=azul_titulo, weight=ft.FontWeight.BOLD),
                    ft.Container(height=10),
                    content,
                ],
                spacing=8,
            ),
        )

    # ------------------- CONTENIDO -------------------

    intro_text = ft.Text(
        "El soporte vital básico (SVB) permite identificar víctimas en paro cardíaco, alertar a los "
        "servicios de emergencia y sustituir temporalmente las funciones respiratoria y circulatoria.",
        size=15
    )

    # Principios tipo tarjetas pequeñas como en Heridas
    principios_items = [
        ("PROTEGER", "Evalúa la seguridad del entorno antes de actuar. No te expongas a peligros."),
        ("ALERTAR", "Activa el sistema de emergencias (911) de forma inmediata."),
        ("SOCORRER", "Brinda asistencia siguiendo protocolos y dentro de tus capacidades."),
    ]

    principios_cards = [
        ft.Container(
            bgcolor="#F9FBFF",
            padding=15,
            border_radius=10,
            shadow=ft.BoxShadow(blur_radius=10, spread_radius=1, color="#00000010"),
            content=ft.Column(
                [
                    ft.Text(titulo, size=17, weight=ft.FontWeight.BOLD, color=azul_titulo),
                    ft.Text(texto, size=15),
                ],
                spacing=5,
            )
        )
        for titulo, texto in principios_items
    ]

    eval_escena = [
        "Identificar peligros como tráfico, cables, estructuras inestables o sustancias tóxicas.",
        "Determinar el mecanismo de lesión.",
        "Contar cuántas víctimas hay.",
        "Identificar recursos disponibles: botiquín, ayuda cercana, personal capacitado.",
    ]

    abcd_items = [
        "A - Vía aérea: comprobar obstrucciones.",
        "B - Respiración: observar, escuchar y sentir por 10 segundos.",
        "C - Circulación: verificar pulso y controlar hemorragias.",
        "D - Discapacidad: evaluar consciencia (AVDN).",
        "E - Exposición: revisar lesiones manteniendo privacidad y temperatura.",
    ]

    secundaria_items = [
        "Cabeza y cuello: buscar lesiones.",
        "Tórax: evaluar expansión.",
        "Abdomen: detectar rigidez o dolor.",
        "Pelvis: comprobar estabilidad.",
        "Extremidades: revisar movilidad y pulsos.",
        "Espalda: examinar manteniendo alineación cervical.",
    ]

    # ------------------- HEADER UNIFICADO -------------------

    header = ft.Row(
        [
            ft.IconButton(
                icon="arrow_back",
                icon_color=azul_titulo,
                on_click=lambda _: page.go("/cursos/primeros_auxilios"),
            ),
            ft.Text(
                "Soporte Vital Básico",
                size=30,
                weight=ft.FontWeight.BOLD,
                color=azul_titulo,
            ),
        ],
        alignment=ft.MainAxisAlignment.START,
        spacing=10,
    )

    # ------------------- LAYOUT FINAL -------------------

    page.add(
        ft.Container(
            padding=20,
            content=ft.Column(
                [
                    header,

                    card("¿Qué es el Soporte Vital Básico?", intro_text),

                    card(
                        "Principios de Emergencia",
                        ft.Column(principios_cards, spacing=12)
                    ),

                    card("Evaluación de la Escena", bullet_list(eval_escena)),

                    card("Evaluación del Paciente – ABCDE", bullet_list(abcd_items)),

                    card("Evaluación Secundaria", bullet_list(secundaria_items)),

                    ft.Container(height=40),
                ],
                spacing=25,
                scroll=ft.ScrollMode.AUTO,
            ),
        )
    )
