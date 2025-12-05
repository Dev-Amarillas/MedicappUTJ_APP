import flet as ft

def QuemadurasView(page: ft.Page):
    page.clean()
    page.bgcolor = "#F3F5FF"

    # Colores unificados
    azul = "#0D47A1"
    texto_color = "#1A237E"
    blanco = "#FFFFFF"
    sombra = ft.BoxShadow(blur_radius=18, spread_radius=2, color="#00000020")

    # ------------------- COMPONENTES REUTILIZABLES -------------------

    def card(title, emoji, content):
        return ft.Container(
            bgcolor=blanco,
            padding=20,
            border_radius=12,
            shadow=sombra,
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Text(emoji, size=30),
                            ft.Text(
                                title,
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=azul,
                            ),
                        ],
                        spacing=10,
                        alignment=ft.MainAxisAlignment.START,
                    ),
                    ft.Text("", size=4),
                    ft.Text(
                        content,
                        size=15,
                        color=texto_color,
                        selectable=True,
                    ),
                ],
                spacing=12,
            ),
            width=page.window_width * 0.92,
        )

    # ------------------- CONTENIDO -------------------

    descripcion = (
        "Las quemaduras son lesiones causadas por calor, frío, electricidad, sustancias químicas o radiación. "
        "Su gravedad depende de la profundidad, la extensión y la zona afectada. Un tratamiento rápido y correcto "
        "puede evitar complicaciones graves."
    )

    tipos = (
        "🔥 Primer grado: Afecta solo la capa superficial. Dolor, enrojecimiento.\n"
        "🔥 Segundo grado: Daño parcial de la dermis. Ampollas dolorosas.\n"
        "🔥 Tercer grado: Piel blanca, negra o carbonizada. No hay dolor inicial.\n"
        "🔥 Cuarto grado: Afecta músculos, tendones y huesos."
    )

    gravedad = (
        "📏 Extensión corporal afectada (Regla de los 9 / palma = 1%).\n"
        "⚠️ Zonas críticas: cara, manos, pies, genitales y articulaciones.\n"
        "👶👵 Mayor gravedad en niños, adultos mayores o personas con enfermedades previas."
    )

    tratamiento = (
        "🧯 Alejar a la persona de la fuente de calor.\n"
        "🚿 Enfriar la zona con agua por 15–20 minutos (no usar hielo).\n"
        "💍 Retirar objetos ajustados antes de que inflame.\n"
        "🩹 Cubrir con apósito estéril o paño limpio.\n"
        "🚫 No aplicar cremas, aceites o remedios caseros.\n"
        "❌ No reventar ampollas."
    )

    especiales = (
        "🧪 Químicas: Enjuagar con agua por 20–30 minutos.\n"
        "⚡ Eléctricas: Desconectar la corriente antes de actuar.\n"
        "🌫️ Inhalación de humo: Vigilar signos de dificultad respiratoria."
    )

    # ------------------- UI PRINCIPAL -------------------

    top_bar = ft.Row(
        [
            ft.TextButton(
                icon="arrow_back",
                style=ft.ButtonStyle(
                    color=azul,
                    padding=0,
                    bgcolor="transparent",
                ),
                on_click=lambda _: page.go("/cursos/primeros_auxilios"),
            ),
            ft.Text(
                "Quemaduras",
                size=26,
                weight=ft.FontWeight.BOLD,
                color=azul,
            ),
        ],
        alignment=ft.MainAxisAlignment.START,
        spacing=20,
    )

    page.add(
        ft.Column(
            [
                top_bar,
                ft.Divider(),

                card("Descripción general", "🔥", descripcion),
                card("Tipos de quemaduras", "⚡", tipos),
                card("Factores de gravedad", "📏", gravedad),
                card("Tratamiento inicial", "🩹", tratamiento),
                card("Casos especiales", "🚨", especiales),

                ft.Container(height=25),
            ],
            spacing=25,
            scroll=ft.ScrollMode.AUTO,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            width=page.window_width * 0.95,
        )
    )
