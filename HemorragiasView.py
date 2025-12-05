import flet as ft

def HemorragiasView(page: ft.Page):
    page.clean()

    # ---- Colores y estilos ----
    azul_titulo = "#0D47A1"
    bg_card = "#FFFFFF"
    sombra_color = "#D1D9FF"

    sombra = ft.BoxShadow(
        blur_radius=18,
        spread_radius=1,
        color=sombra_color,
    )

    # ---- Contenido ----
    info_general = (
        "Las hemorragias pueden ser externas o internas y representan una de las causas más frecuentes "
        "de shock hipovolémico. Es fundamental identificar el tipo de sangrado y actuar rápidamente "
        "para evitar la pérdida masiva de sangre."
    )

    tipos_vaso = [
        "Arterial: sangre roja brillante que sale en chorros o pulsos.",
        "Venosa: sangre rojo oscuro que fluye de forma continua.",
        "Capilar: sangrado superficial en forma de goteo.",
    ]

    contencion_presion = (
        "Aplicar presión firme durante 10–15 minutos sobre la herida con gasas o tela limpia. "
        "Si las gasas se empapan, no retirarlas; colocar más encima."
    )

    contencion_elevacion = (
        "Elevar la extremidad afectada por encima del nivel del corazón si no hay sospecha de fractura."
    )

    contencion_puntos = [
        "Arteria braquial: para hemorragias en brazo.",
        "Arteria femoral: para hemorragias en pierna.",
    ]

    torniquete_info = (
        "Usar solo si la hemorragia es severa y no responde a presión directa. "
        "Colocar 5–7 cm por encima de la herida, evitando articulaciones. Registrar la hora."
    )

    precauciones_torniquete = [
        "No aflojar el torniquete una vez colocado.",
        "No cubrirlo con ropa.",
        "Marcar una 'T' en la frente indicando su colocación.",
    ]

    signos_internas = [
        "Dolor localizado o inflamación.",
        "Abdomen rígido.",
        "Hematomas extensos.",
        "Vómitos con sangre.",
        "Heces negras (melenas).",
        "Signos de shock sin sangrado visible.",
    ]

    accion_internas = [
        "Asumir hemorragia interna en traumatismos graves.",
        "Llamar inmediatamente a emergencias.",
        "Mantener al paciente en reposo.",
        "No administrar alimentos ni bebidas.",
        "Monitorear signos vitales.",
    ]

    # ---- Componentes reutilizables ----
    def bullet_list(items):
        return ft.Column(
            [
                ft.Row(
                    [
                        ft.Container(
                            width=8,
                            height=8,
                            border_radius=20,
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
            shadow=sombra,
            content=ft.Column(
                [
                    ft.Text(
                        title,
                        size=19,
                        color=azul_titulo,
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Container(height=10),
                    content,
                ],
                spacing=8,
            ),
        )

    # ---- Barra superior ----
    top_bar = ft.Row(
        [
            ft.IconButton(
                icon="arrow_back",
                icon_color=azul_titulo,
                on_click=lambda _: page.go("/cursos/primeros_auxilios"),
            ),
            ft.Text(
                "Hemorragias",
                size=30,
                weight=ft.FontWeight.BOLD,
                color=azul_titulo,
            ),
        ],
        alignment=ft.MainAxisAlignment.START,
        spacing=10,
    )

    # ---- Layout Principal ----
    page.add(
        ft.Container(
            padding=20,
            content=ft.Column(
                [
                    top_bar,

                    card("Información General", ft.Text(info_general, size=15)),
                    card("Tipos de Hemorragias (según vaso afectado)", bullet_list(tipos_vaso)),

                    card("Presión Directa", ft.Text(contencion_presion, size=15)),
                    card("Elevación", ft.Text(contencion_elevacion, size=15)),
                    card("Puntos de Presión", bullet_list(contencion_puntos)),

                    card("Torniquete (último recurso)", ft.Text(torniquete_info, size=15)),
                    card("Precauciones con el Torniquete", bullet_list(precauciones_torniquete)),

                    card("Hemorragias Internas – Signos", bullet_list(signos_internas)),
                    card("Acciones ante Hemorragia Interna", bullet_list(accion_internas)),

                    ft.Container(height=40),
                ],
                scroll=ft.ScrollMode.AUTO,
                spacing=25,
                width=page.window_width * 0.92,
            ),
        )
    )
