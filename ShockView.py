import flet as ft

def ShockView(page: ft.Page):
    page.clean()
    page.bgcolor = "#F4F7FF"

    # Colores
    azul = "#0D47A1"
    texto_color = "#1A237E"
    blanco = "#FFFFFF"
    fondo_tarjeta = "#FFFFFF"
    sombra = ft.BoxShadow(blur_radius=20, spread_radius=2, color="#00000022")

    # ------------------- COMPONENTES -------------------

    def card(emoji, title, content):
        return ft.Container(
            bgcolor=fondo_tarjeta,
            padding=20,
            border_radius=16,
            shadow=sombra,
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Text(emoji, size=32),
                            ft.Text(
                                title,
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color=azul,
                            ),
                        ],
                        spacing=10,
                        alignment=ft.MainAxisAlignment.START
                    ),
                    ft.Text("", size=4),
                    content
                ],
                spacing=10
            ),
            width=page.window_width * 0.92,
        )

    def paragraph(text):
        return ft.Text(
            text,
            size=16,
            color=texto_color,
            selectable=True,
        )

    # ------------------- CONTENIDO -------------------

    intro = paragraph(
        "El shock es una condición potencialmente mortal donde el cuerpo no recibe el flujo sanguíneo necesario "
        "para mantener sus funciones vitales. Las hemorragias graves son una de las causas más comunes."
    )

    tipos_shock = paragraph(
        "• Hipovolémico: Por hemorragias, quemaduras o deshidratación severa.\n"
        "• Cardiogénico: Asociado a infarto o insuficiencia cardíaca.\n"
        "• Distributivo: Incluye shock séptico, anafiláctico y neurogénico.\n"
        "• Obstructivo: Por taponamiento cardíaco o neumotórax a tensión."
    )

    sintomas = paragraph(
        "• Piel fría y pálida\n"
        "• Pulso débil y rápido\n"
        "• Respiración superficial\n"
        "• Presión arterial baja\n"
        "• Confusión o somnolencia\n"
        "• Sed intensa\n"
        "• Mareos o desmayos"
    )

    tratamiento = paragraph(
        "1. Identificar los signos rápidamente.\n"
        "2. Llamar a emergencias.\n"
        "3. Acostar al paciente y elevar piernas (si no hay lesiones).\n"
        "4. Controlar hemorragias visibles.\n"
        "5. Proteger del frío.\n"
        "6. Vigilar respiración y pulso."
    )

    tipos_hemorragias = paragraph(
        "• Arterial: Roja brillante y a chorros.\n"
        "• Venosa: Roja oscura y constante.\n"
        "• Capilar: Goteo superficial."
    )

    metodos_control = paragraph(
        "• Presión directa por 10–15 min.\n"
        "• Elevar la extremidad (si no se sospecha fractura).\n"
        "• Uso de puntos de presión.\n"
        "• Torniquete: Solo en hemorragias masivas y como último recurso."
    )

    hemorragias_internas = paragraph(
        "Signos de alerta: dolor intenso, abdomen rígido, hematomas grandes, vómito con sangre, "
        "heces negras, signos de shock sin sangre visible."
    )

    actuacion = paragraph(
        "• Sospechar en accidentes graves.\n"
        "• Llamar de inmediato a emergencias.\n"
        "• Mantener al paciente inmóvil.\n"
        "• No dar comida ni bebida.\n"
        "• Vigilar respiración y consciencia."
    )

    # ------------------- UI PRINCIPAL -------------------

    top_bar = ft.Row(
        [
            ft.IconButton(
                icon="arrow_back",
                icon_color=azul,
                on_click=lambda _: page.go("/cursos/primeros_auxilios"),
            ),
            ft.Text(
                "Shock y Hemorragias",
                size=28,
                weight=ft.FontWeight.BOLD,
                color=azul,
            ),
        ],
        alignment=ft.MainAxisAlignment.START,
        spacing=10,
    )

    page.add(
        ft.Column(
            [
                top_bar,
                ft.Divider(),

                card("⚠️", "Información General", intro),
                card("🫀", "Tipos de Shock", tipos_shock),
                card("🚨", "Signos y Síntomas", sintomas),
                card("💊", "Tratamiento", tratamiento),
                card("🩸", "Tipos de Hemorragias", tipos_hemorragias),
                card("🧰", "Control de Hemorragias", metodos_control),
                card("❗", "Hemorragias Internas", hemorragias_internas),
                card("🧑‍⚕️", "Actuación Recomendada", actuacion),

                ft.Container(height=40),
            ],
            spacing=25,
            scroll=ft.ScrollMode.AUTO,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )
