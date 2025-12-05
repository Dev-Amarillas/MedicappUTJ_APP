import flet as ft

class JustificantesView:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Justificantes"
        self.page.scroll = "auto"

        # ===========================================
        # DATE PICKERS (compatibles con Flet viejo)
        # ===========================================
        self.fecha_envio_picker = ft.DatePicker()
        self.fecha_inicio_picker = ft.DatePicker()
        self.fecha_final_picker = ft.DatePicker()

        page.overlay.append(self.fecha_envio_picker)
        page.overlay.append(self.fecha_inicio_picker)
        page.overlay.append(self.fecha_final_picker)

        self.fecha_envio_picker.on_change = lambda e: self._set_fecha_envio()
        self.fecha_inicio_picker.on_change = lambda e: self._set_fecha_inicio()
        self.fecha_final_picker.on_change = lambda e: self._set_fecha_final()

        # ===========================================
        # ENTRADAS DE TEXTO
        # ===========================================
        self.id_input = ft.TextField(label="ID", width=350, bgcolor="#FFFFFF")
        self.tutor_input = ft.TextField(label="Nombre del tutor", width=350, bgcolor="#FFFFFF")

        self.fecha_envio_field = ft.TextField(
            label="Fecha de envío", read_only=True, width=350, bgcolor="#E0E0E0"
        )

        self.fecha_inicio_field = ft.TextField(
            label="Fecha inicial a justificar", read_only=True, width=350, bgcolor="#E0E0E0"
        )

        self.fecha_final_field = ft.TextField(
            label="Fecha final a justificar", read_only=True, width=350, bgcolor="#E0E0E0"
        )

        # ===========================================
        # BOTONES PARA FECHAS
        # ===========================================
        btn_fecha_envio = ft.ElevatedButton(
            "Seleccionar fecha de envío",
            on_click=lambda _: self._abrir_fecha_envio(),
            bgcolor="#1976D2",
            color="white",
            width=250
        )

        btn_fecha_inicio = ft.ElevatedButton(
            "Seleccionar fecha inicial",
            on_click=lambda _: self._abrir_fecha_inicio(),
            bgcolor="#1976D2",
            color="white",
            width=250
        )

        btn_fecha_final = ft.ElevatedButton(
            "Seleccionar fecha final",
            on_click=lambda _: self._abrir_fecha_final(),
            bgcolor="#1976D2",
            color="white",
            width=250
        )

        # ===========================================
        # FILE PICKERS
        # ===========================================
        self.img_obligatoria_picker = ft.FilePicker(on_result=self._img_obligatoria)
        page.overlay.append(self.img_obligatoria_picker)

        self.img_opcional_picker = ft.FilePicker(on_result=self._img_opcional)
        page.overlay.append(self.img_opcional_picker)

        self.img_obligatoria_text = ft.Text("Ninguna imagen seleccionada", size=13)
        self.img_opcional_text = ft.Text("Ninguna imagen seleccionada", size=13)

        # ===========================================
        # FORMULARIO (NO LO MODIFIQUÉ)
        # ===========================================
        formulario = ft.Container(
            padding=20,
            bgcolor="#F5F5F5",
            border_radius=10,
            content=ft.Column(
                [
                    ft.Text("Subir Justificantes", size=26, weight="bold", color="#212121"),
                    ft.Text(
                        "Sube tus justificantes para ser evaluados por la doctora.",
                        size=14,
                        color="#424242"
                    ),

                    ft.Divider(),

                    self.id_input,
                    self.tutor_input,

                    ft.Text("Fecha de envío", weight="bold", size=15),
                    btn_fecha_envio,
                    self.fecha_envio_field,

                    ft.Text("Fechas a justificar", weight="bold", size=15),
                    btn_fecha_inicio,
                    self.fecha_inicio_field,
                    btn_fecha_final,
                    self.fecha_final_field,

                    ft.Text("Imágenes del justificante", size=18, weight="bold"),

                    ft.Text("1. Imagen obligatoria", weight="bold"),
                    ft.ElevatedButton(
                        "Subir imagen obligatoria",
                        bgcolor="#388E3C",
                        color="white",
                        width=250,
                        on_click=lambda _: self.img_obligatoria_picker.pick_files(allow_multiple=False)
                    ),
                    self.img_obligatoria_text,

                    ft.Text("2. Imagen opcional"),
                    ft.ElevatedButton(
                        "Subir imagen opcional",
                        bgcolor="#757575",
                        color="white",
                        width=250,
                        on_click=lambda _: self.img_opcional_picker.pick_files(allow_multiple=False)
                    ),
                    self.img_opcional_text,

                    ft.Divider(),

                    ft.ElevatedButton(
                        "Enviar justificante",
                        width=350,
                        bgcolor="#1565C0",
                        color="white"
                    ),

                    ft.ElevatedButton(
                        "Volver",
                        on_click=lambda _: page.go("/productos"),
                        width=350,
                        bgcolor="#9E9E9E",
                        color="white"
                    )
                ],
                spacing=15
            )
        )

        page.add(
            ft.Column(
                [formulario],
                horizontal_alignment="center"
            )
        )

    # ============================================================
    # DATE PICKER FUNCTIONS
    # ============================================================
    def _abrir_fecha_envio(self):
        self.fecha_envio_picker.open = True
        self.page.update()

    def _abrir_fecha_inicio(self):
        self.fecha_inicio_picker.open = True
        self.page.update()

    def _abrir_fecha_final(self):
        self.fecha_final_picker.open = True
        self.page.update()

    def _set_fecha_envio(self):
        if self.fecha_envio_picker.value:
            self.fecha_envio_field.value = str(self.fecha_envio_picker.value)
            self.page.update()

    def _set_fecha_inicio(self):
        if self.fecha_inicio_picker.value:
            self.fecha_inicio_field.value = str(self.fecha_inicio_picker.value)
            self.page.update()

    def _set_fecha_final(self):
        if self.fecha_final_picker.value:
            self.fecha_final_field.value = str(self.fecha_final_picker.value)
            self.page.update()

    # ============================================================
    # IMAGES
    # ============================================================
    def _img_obligatoria(self, e):
        if e.files:
            self.img_obligatoria_text.value = f"Imagen seleccionada: {e.files[0].name}"
        else:
            self.img_obligatoria_text.value = "No se seleccionó ninguna imagen"
        self.page.update()

    def _img_opcional(self, e):
        if e.files:
            self.img_opcional_text.value = f"Imagen seleccionada: {e.files[0].name}"
        else:
            self.img_opcional_text.value = "No se seleccionó ninguna imagen"
        self.page.update()
