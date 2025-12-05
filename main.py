import flet as ft
import threading
import time

from Loginview import Loginvista
from Homeview import Homevista
from Registerview import Registervista
from ProductView import ProductView
from CursosView import CursosView
from JustificantesView import JustificantesView
from PrimerosAuxiliosView import PrimerosAuxiliosView
from SoporteVitalView import SoporteVitalView  
from RCPBasicoView import RCPBasicoView 
from ShockView import ShockView
from HemorragiasView import HemorragiasView
from HeridasView import HeridasView
from FracturasView import FracturasView
from QuemadurasView import QuemadurasView


def main(page: ft.Page):
    page.title = "UTJ App"
    page.window_width = 420
    page.window_height = 720
    page.window_resizable = False
    page.bgcolor = "#FFFFFF"

    # ---------------- SPLASH SCREEN ----------------
    def mostrar_splash():
        page.clean()

        splash = ft.Column(
            [
                ft.Container(
                    content=ft.Image(
                        src="assets/logo.png",
                        width=200,
                        height=200,
                        fit=ft.ImageFit.CONTAIN,
                    ),
                    alignment=ft.alignment.center,
                    padding=20,
                ),
                ft.Text(
                    "Universidad Tecnológica de Jalisco",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color="#0D47A1",
                    text_align="center",
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
        )

        page.add(splash)
        page.update()

        time.sleep(2)   # duración del splash

        page.go("/")    # va al login automáticamente

    threading.Thread(target=mostrar_splash).start()
    # ------------------------------------------------

    # -------------------- RUTAS ---------------------

    def route_change(e):
        page.clean()

        if page.route == "/":
            Loginvista(page)

        elif page.route.startswith("/home"):
            usuario = ""
            if "?user=" in page.route:
                usuario = page.route.split("?user=")[1]
            Homevista(page, usuario)

        elif page.route == "/register":
            Registervista(page)

        elif page.route.startswith("/productos"):
            usuario = ""
            if "?user=" in page.route:
                usuario = page.route.split("?user=")[1]
            ProductView(page, usuario)

        elif page.route == "/cursos":
            CursosView(page)

        elif page.route == "/cursos/primeros_auxilios":
            PrimerosAuxiliosView(page)

        elif page.route == "/cursos/primeros_auxilios/soporte_vital":
            SoporteVitalView(page)

        elif page.route == "/cursos/primeros_auxilios/rcp_basico":
            RCPBasicoView(page)

        elif page.route == "/cursos/primeros_auxilios/shock":
            ShockView(page)

        elif page.route == "/cursos/primeros_auxilios/hemorragias":
            HemorragiasView(page)

        elif page.route == "/cursos/primeros_auxilios/heridas":
            HeridasView(page)

        elif page.route == "/cursos/primeros_auxilios/fracturas":
            FracturasView(page)

        elif page.route == "/cursos/primeros_auxilios/quemaduras":
            QuemadurasView(page)

        elif page.route == "/justificantes":
            JustificantesView(page)

        else:
            page.add(
                ft.Column(
                    [
                        ft.Text("404 - Página no encontrada", size=20, color="red"),
                        ft.ElevatedButton(
                            "Volver al inicio",
                            icon="home",
                            on_click=lambda _: page.go("/")
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                )
            )

    page.on_route_change = route_change

    # ---------------------------------------------------

ft.app(target=main, assets_dir="assets")
