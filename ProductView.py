import flet as ft
import flet_map as map

class ProductView:
    def __init__(self, page: ft.Page, usuario="Usuario"):
        self.page = page
        self.usuario = usuario
        self.foto_usuario = "https://i.pravatar.cc/300"

        self.page.title = "MEDICAPP UTJ"
        self.page.bgcolor = "#F4F6FA"
        self.page.padding = 0
        self.page.scroll = ft.ScrollMode.AUTO

        # RESPONSIVIDAD ACTIVADA
        self.page.on_resize = self.hacer_responsivo

        primary_color = "#3B82F6"
        texto_color = "#1F2937"

        # Drawer lateral (YA NO SE USA)
        self.drawer = self.crear_menu_lateral(primary_color, texto_color)

        # ============================
        #   MENÚ DESPLEGABLE PERFIL
        # ============================
        self.menu_perfil = ft.PopupMenuButton(
            items=[
                ft.PopupMenuItem(text="Editar perfil", on_click=self.mostrar_editar_perfil),
                ft.PopupMenuItem(text="Cerrar sesión", on_click=self.cerrar_sesion),
            ]
        )

        # AppBar
        self.page.appbar = ft.AppBar(
            leading=ft.IconButton(icon=ft.Icons.MENU),
            title=ft.Text("MEDICAPP UTJ", size=22, weight=ft.FontWeight.BOLD),
            center_title=True,
            bgcolor="white",
            actions=[
                ft.Row(
                    [
                        ft.CircleAvatar(
                            radius=14,
                            foreground_image_src=self.foto_usuario
                        ),
                        self.menu_perfil
                    ],
                    spacing=0
                )
            ],
        )

        # CONTENIDO PRINCIPAL
        self.contenido_area = ft.Column(expand=True)
        self.mostrar_inicio(None)

        # ==========================
        #   FOOTER CON EMOJIS
        # ==========================

        # GUARDAMOS REFERENCIAS PARA RESPONSIVIDAD
        self.btn_inicio = ft.IconButton(
            content=ft.Text("🏠", size=22),
            tooltip="Inicio",
            on_click=lambda e: self.mostrar_inicio(e)
        )
        self.btn_cursos = ft.IconButton(
            content=ft.Text("📘", size=22),
            tooltip="Cursos",
            on_click=lambda e: self.ir_cursos(e)
        )
        self.btn_justificantes = ft.IconButton(
            content=ft.Text("📄", size=22),
            tooltip="Justificantes",
            on_click=lambda e: self.ir_justificantes(e)
        )
        self.btn_contacto = ft.IconButton(
            content=ft.Text("📞", size=22),
            tooltip="Contacto",
            on_click=lambda e: self.toggle_contacto(e)
        )

        self.footer = ft.Container(
            bgcolor="white",
            padding=ft.padding.symmetric(vertical=8),
            content=ft.Row(
                [
                    ft.Column([self.btn_inicio, ft.Text("Inicio", size=10)], alignment=ft.MainAxisAlignment.CENTER),
                    ft.Column([self.btn_cursos, ft.Text("Cursos", size=10)], alignment=ft.MainAxisAlignment.CENTER),
                    ft.Column([self.btn_justificantes, ft.Text("Justificantes", size=10)], alignment=ft.MainAxisAlignment.CENTER),
                    ft.Column([self.btn_contacto, ft.Text("Contacto", size=10)], alignment=ft.MainAxisAlignment.CENTER),
                ],
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                expand=True
            ),
            border=ft.border.only(top=ft.border.BorderSide(1, "#E5E7EB"))
        )

        # AGREGAR A PAGE
        self.page.add(
            ft.Column(
                [
                    ft.Container(content=self.contenido_area, expand=True, padding=20),
                    self.footer
                ],
                expand=True
            )
        )

        # LLAMAR RESPONSIVIDAD INICIAL
        self.hacer_responsivo(None)

    # ===================================================
    # RESPONSIVIDAD DINÁMICA
    # ===================================================
    def hacer_responsivo(self, e):

        ancho = self.page.width

        # Tamaños base
        if ancho < 400:            # Teléfono pequeño
            titulo = 20
            texto = 12
            emoji = 20
        elif ancho < 800:          # Tableta
            titulo = 24
            texto = 14
            emoji = 24
        else:                      # Laptop / PC
            titulo = 28
            texto = 16
            emoji = 26

        # Actualizar textos principales
        try:
            self.page.appbar.title.size = titulo
        except:
            pass

        # Actualizar tamaño de emojis del footer
        self.btn_inicio.content.size = emoji
        self.btn_cursos.content.size = emoji
        self.btn_justificantes.content.size = emoji
        self.btn_contacto.content.size = emoji

        # Ajustar ancho del mapa si está en pantalla
        for c in self.contenido_area.controls:
            if isinstance(c, ft.Column):
                for ctrl in c.controls:
                    if isinstance(ctrl, ft.Container) and hasattr(ctrl, "content"):
                        if isinstance(ctrl.content, map.Map):
                            ctrl.width = min(ancho - 40, 350)

        self.page.update()

    # ===================================================
    # MENÚ LATERAL ORIGINAL (NO SE USA PERO NO LO BORRO)
    # ===================================================
    def crear_menu_lateral(self, primary_color, texto_color):
        opciones = [
            ("🏠 Inicio", self.mostrar_inicio),
            ("📘 Cursos", self.ir_cursos),
            ("📄 Justificantes", self.ir_justificantes),
            ("📞 Contacto", self.toggle_contacto),
        ]

        items = []
        for texto, funcion in opciones:
            items.append(
                ft.ListTile(
                    title=ft.Text(texto, size=16, weight=ft.FontWeight.BOLD),
                    on_click=funcion
                )
            )

        return ft.NavigationDrawer(
            controls=[
                ft.Container(height=40),
                *items
            ]
        )

    # ===================================================
    # RUTAS
    # ===================================================
    def ir_cursos(self, e):
        self.page.go("/cursos")

    def ir_justificantes(self, e):
        self.page.go("/justificantes")

    # ===================================================
    # INICIO
    # ===================================================
    def mostrar_inicio(self, e):
        self.contenido_area.controls.clear()

        texto_intro = ft.Text(
            "Este manual integral de primeros auxilios representa un recurso educativo avanzado diseñado "
            "para profesionales de la salud...",
            size=14,
            color="#374151"
        )

        card_metodologia = ft.Container(
            bgcolor="white",
            padding=15,
            border_radius=12,
            shadow=ft.BoxShadow(blur_radius=20, spread_radius=1, color="#D1D5DB"),
            content=ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.INFO, color="#2563EB"),
                    ft.Text("Metodología y Enfoque", size=18, weight=ft.FontWeight.BOLD, color="#2563EB"),
                ]),
                ft.Text(
                    "Este manual interactivo ha sido desarrollado siguiendo metodología basada en evidencia...",
                    size=14
                ),
                ft.Text("• Fundamentos científicos actualizados"),
                ft.Text("• Algoritmos de decisión clínica"),
                ft.Text("• Casos clínicos reales"),
            ])
        )

        card_consideraciones = ft.Container(
            bgcolor="white",
            padding=15,
            border_radius=12,
            shadow=ft.BoxShadow(blur_radius=20, spread_radius=1, color="#D1D5DB"),
            content=ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.WARNING, color="#F59E0B"),
                    ft.Text("Consideraciones Clínicas", size=18, weight=ft.FontWeight.BOLD, color="#2563EB"),
                ]),
                ft.Text("Este recurso debe usarse junto con formación práctica y protocolos oficiales."),
                ft.Text("• Evaluación continua"),
                ft.Text("• Actualización constante"),
            ])
        )

        self.contenido_area.controls.append(
            ft.Column([
                ft.Text("Inicio", size=26, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                texto_intro,
                card_metodologia,
                card_consideraciones
            ], spacing=20)
        )

        self.page.update()

    # ===================================================
    # CONTACTO
    # ===================================================
    def toggle_contacto(self, e):
        self.contenido_area.controls.clear()

        mapa_container = ft.Container(
            content=map.Map(
                initial_center=map.MapLatitudeLongitude(latitude=20.673, longitude=-103.347),
                initial_zoom=16,
                layers=[
                    map.TileLayer(
                        url_template="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                    ),
                    map.MarkerLayer(
                        markers=[
                            map.Marker(
                                content=ft.Icon(ft.Icons.LOCATION_ON, color="#FF0000"),
                                coordinates=map.MapLatitudeLongitude(latitude=20.673, longitude=-103.347),
                            )
                        ]
                    ),
                ],
                width=self.page.width - 40,
                height=250,
            ),
            bgcolor="white",
            padding=10,
            border_radius=10
        )

        self.contenido_area.controls.append(
            ft.Column([
                ft.Text("Contacto", size=22, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Text("Ubicación actual:", size=16),
                mapa_container
            ])
        )

        self.page.update()

    # ===================================================
    # EDITAR PERFIL
    # ===================================================
    def mostrar_editar_perfil(self, e):
        self.contenido_area.controls.clear()

        subir_foto = ft.FilePicker(on_result=self.actualizar_foto)
        self.page.overlay.append(subir_foto)

        boton_subir = ft.ElevatedButton(
            "Cambiar foto",
            icon=ft.Icons.UPLOAD,
            on_click=lambda _: subir_foto.pick_files(allow_multiple=False)
        )

        self.foto_preview = ft.CircleAvatar(
            radius=50,
            foreground_image_src=self.foto_usuario
        )

        self.nombre_input = ft.TextField(label="Nombre", value=self.usuario)

        guardar_btn = ft.ElevatedButton("Guardar cambios", on_click=self.guardar_perfil)

        self.contenido_area.controls.append(
            ft.Column([
                ft.Text("Editar Perfil", size=22, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                self.foto_preview,
                boton_subir,
                self.nombre_input,
                guardar_btn
            ], spacing=20)
        )

        self.page.update()

    def actualizar_foto(self, e: ft.FilePickerResultEvent):
        if e.files:
            nuevo_src = e.files[0].path
            self.foto_usuario = nuevo_src
            self.foto_preview.foreground_image_src = nuevo_src

            try:
                self.page.appbar.actions[0].controls[0].foreground_image_src = nuevo_src
            except Exception:
                pass

        self.page.update()

    def guardar_perfil(self, e):
        self.usuario = self.nombre_input.value
        self.mostrar_inicio(None)

    # ===================================================
    # CERRAR SESIÓN
    # ===================================================
    def cerrar_sesion(self, e):
        self.page.go("/")
