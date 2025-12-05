import flet as ft
from pymongo import MongoClient
from bson import ObjectId
import base64

# ============================
# CONEXIÓN A MONGO
# ============================
client = MongoClient("mongodb+srv://2124300359_db_user:brenda103@cluster0.xfinndp.mongodb.net/?retryWrites=true&w=majority")
db = client["UTJ"]
users_collection = db["users"]     # ← Asegúrate de que tu colección sea "users"


class EditProfileView:
    def __init__(self, page: ft.Page, user_data, actualizar_product_view):
        self.page = page
        self.user_data = user_data
        self.actualizar_product_view = actualizar_product_view

        self.page.clean()

        primary_color = "#2442D9"
        secondary_color = "#54C587"

        # ============================
        # CAMPOS
        # ============================
        self.name_field = ft.TextField(
            label="Nombre",
            value=user_data.get("nombre", ""),
            width=280
        )

        self.email_field = ft.TextField(
            label="Correo",
            value=user_data.get("correo", ""),
            width=280
        )

        # ============================
        # CONTENEDOR DE FOTO (sin avatar)
        # ============================
        self.photo_container = ft.Container(
            width=140,
            height=140,
            bgcolor="white",
            border=ft.border.all(2, primary_color),
            border_radius=100,
            alignment=ft.alignment.center
        )

        # Si ya tiene foto guardada
        if user_data.get("foto"):
            self.photo_container.content = ft.Image(
                src_base64=user_data["foto"],
                width=140,
                height=140,
                fit=ft.ImageFit.COVER,
                border_radius=100
            )

        # ============================
        # FILE PICKER
        # ============================
        self.file_picker = ft.FilePicker(on_result=self.on_file_picked)
        page.overlay.append(self.file_picker)

        btn_subir = ft.TextButton(
            "Subir foto",
            icon=ft.Icon(name="upload"),
            on_click=lambda e: self.file_picker.pick_files(
                allow_multiple=False,
                allowed_extensions=["png", "jpg", "jpeg"]
            )
        )

        # ============================
        # BOTÓN GUARDAR
        # ============================
        def guardar(e):
            nombre = self.name_field.value
            correo = self.email_field.value

            if not nombre or not correo:
                self.mensaje("Todos los campos son obligatorios", "orange")
                return

            try:
                users_collection.update_one(
                    {"_id": ObjectId(self.user_data["_id"])},
                    {"$set": {
                        "nombre": nombre,
                        "correo": correo,
                        "foto": self.user_data.get("foto", "")
                    }}
                )
            except Exception as error:
                print("Error Mongo:", error)
                self.mensaje("Error guardando en Mongo", "red")
                return

            # Actualizar memoria local
            self.user_data["nombre"] = nombre
            self.user_data["correo"] = correo

            if self.actualizar_product_view:
                self.actualizar_product_view()

            self.mensaje("Cambios guardados correctamente ✔", secondary_color)

        btn_guardar = ft.ElevatedButton(
            "Guardar cambios",
            icon=ft.Icon(name="save"),
            bgcolor=secondary_color,
            color="white",
            on_click=guardar,
            width=280
        )

        # ============================
        # LAYOUT
        # ============================
        self.page.add(
            ft.Column(
                [
                    ft.Text("Editar Perfil", size=22, weight="bold", color=primary_color),
                    self.photo_container,
                    btn_subir,
                    self.name_field,
                    self.email_field,
                    btn_guardar
                ],
                alignment=ft.MainAxisAlignment.START,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20
            )
        )

    # ============================
    # SUBIR FOTO
    # ============================
    def on_file_picked(self, e):
        if not e.files:
            return

        file = e.files[0]

        with open(file.path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()

        self.user_data["foto"] = b64

        self.photo_container.content = ft.Image(
            src_base64=b64,
            width=140,
            height=140,
            fit=ft.ImageFit.COVER,
            border_radius=100
        )
        self.page.update()

    # ============================
    # SNACKBAR
    # ============================
    def mensaje(self, txt, color):
        self.page.snack_bar = ft.SnackBar(ft.Text(txt), bgcolor=color)
        self.page.snack_bar.open = True
        self.page.update()

