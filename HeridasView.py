import flet as ft

def HeridasView(page: ft.Page):
    page.clean()

    azul_titulo = "#0D47A1"
    bg_card = "#FFFFFF"
    sombra = ft.BoxShadow(blur_radius=18, spread_radius=1, color="#D1D9FF")

    # ---- CONTENIDO ----

    descripcion = (
        "Una herida es una lesión que afecta los tejidos del cuerpo. Puede ser superficial o profunda, "
        "y su manejo adecuado evita infecciones, complicaciones y pérdida excesiva de sangre. "
        "El primer paso es limpiar, detener el sangrado y cubrir con un vendaje estéril."
    )

    tipos_heridas = [
        "Incisas o cortantes: Producidas por objetos afilados, bordes limpios.",
        "Contusas: Golpes que rompen piel y dañan tejidos, bordes irregulares.",
        "Punzantes: Causadas por objetos puntiagudos; pueden ser profundas.",
        "Abrasivas: Raspones por fricción; afectan la piel superficial.",
        "Laceradas: Irregulares, con desgarro de tejidos.",
        "Avulsivas: Arrancamiento parcial o total de un área de piel.",
    ]

    # NUEVO: Tipos por contaminación
    tipos_contaminacion = [
        "Limpias: No hay contaminación y tienen bajo riesgo de infección.",
        "Contaminadas: Sucias con tierra, saliva, metales u otros agentes externos.",
        "Infectadas: Presentan pus, mal olor, enrojecimiento avanzado y dolor intenso.",
    ]

    primeros_auxilios = [
        "Lavar manos o usar guantes antes de tocar la herida.",
        "Limpiar con agua potable o solución salina durante 2–5 minutos.",
        "Retirar cuerpos extraños pequeños (como tierra).",
        "Detener el sangrado presionando con gasa estéril.",
        "Cubrir con vendaje sin apretar demasiado.",
        "Cambiar el vendaje diariamente o si se humedece.",
        "Evitar ungüentos caseros como café, pasta de dientes o aceites.",
    ]

    signos_infeccion = [
        "Enrojecimiento que aumenta.",
        "Dolor progresivo o punzante.",
        "Calor en la zona.",
        "Supuración de pus o mal olor.",
        "Fiebre o malestar general.",
        "Líneas rojas que avanzan desde la herida (infección grave).",
    ]

    cuando_ir_medico = [
        "Sangrado abundante que no cede con presión.",
        "Herida profunda o causada por objeto oxidado.",
        "Heridas en rostro, articulaciones, manos o genitales.",
        "Sospecha de cuerpo extraño incrustado.",
        "Heridas por mordedura humana o animal.",
        "Heridas que necesitan puntos de sutura.",
        "Signos de infección en aumento.",
    ]

    # NUEVO: Manejo de heridas especiales
    heridas_especiales = [
        "Mordeduras: Alto riesgo de infección → lavar profundamente y acudir a médico.",
        "Objetos incrustados: NO retirar; estabilizar y acudir a urgencias.",
        "Aplastamiento: Riesgo de daño interno → mantener inmóvil y buscar atención médica.",
        "Heridas profundas en el tórax o abdomen: Cubrir sin presionar y pedir ayuda urgente.",
    ]

    # NUEVO: Qué NO hacer
    que_no_hacer = [
        "No usar algodón directamente (deja fibras dentro).",
        "No soplar la herida.",
        "No aplicar alcohol, limón o sustancias irritantes.",
        "No cerrar la herida si aún sangra profusamente.",
        "No intentar retirar objetos grandes incrustados.",
    ]

    # NUEVO: Prevención
    prevencion = [
        "Mantener herramientas afiladas y superficies limpias.",
        "Usar guantes al manipular objetos punzantes.",
        "Mantener Tétanos actualizado cada 10 años.",
        "Evitar correr o jugar con objetos afilados en mano.",
    ]

    # ---- COMPONENTES ----

    def bullet_list(items):
        return ft.Column(
            [
                ft.Row(
                    [
                        ft.Container(width=8, height=8, border_radius=20, bgcolor=azul_titulo),
                        ft.Text(text, size=15, expand=True),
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

    # ---- HEADER ----
    header = ft.Row(
        [
            ft.IconButton(
                icon="arrow_back",
                icon_color=azul_titulo,
                on_click=lambda _: page.go("/cursos/primeros_auxilios"),
            ),
            ft.Text("Heridas", size=30, weight=ft.FontWeight.BOLD, color=azul_titulo),
        ],
        alignment=ft.MainAxisAlignment.START,
        spacing=10,
    )

    # ---- LAYOUT PRINCIPAL ----
    page.add(
        ft.Container(
            padding=20,
            content=ft.Column(
                [
                    header,

                    card("Descripción General", ft.Text(descripcion, size=15)),
                    card("Tipos de Heridas (según su origen)", bullet_list(tipos_heridas)),
                    card("Tipos según contaminación", bullet_list(tipos_contaminacion)),
                    card("Primeros Auxilios en Heridas", bullet_list(primeros_auxilios)),
                    card("Signos de Infección", bullet_list(signos_infeccion)),
                    card("¿Cuándo acudir al médico?", bullet_list(cuando_ir_medico)),
                    card("Manejo de Heridas Especiales", bullet_list(heridas_especiales)),
                    card("Qué NO hacer", bullet_list(que_no_hacer)),
                    card("Prevención", bullet_list(prevencion)),

                    ft.Container(height=40),
                ],
                spacing=25,
                scroll=ft.ScrollMode.AUTO,
            ),
        )
    )
