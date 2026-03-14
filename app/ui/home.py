import flet as ft
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("OWM_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
MAP_URL = "https://www.openstreetmap.org/export/embed.html?bbox={lon}%2C{lat}%2C{lon}%2C{lat}&layer=mapnik"

def main(page: ft.Page):
    page.title = "Modern Weather"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 30
    # A deep blue gradient background to give it that "Sky" feel
    # page.bgcolor = ft.Colors.BLUE_900 

    # --- UI Components ---
    
    # 1. Big Temperature Display
    temp_text = ft.Text("24°", size=70, weight=ft.FontWeight.W_300)
    city_text = ft.Text("New York", size=30, weight=ft.FontWeight.BOLD)
    condition_text = ft.Text("Partly Cloudy", size=18, color=ft.Colors.BLUE_200)

    # 2. Detailed Info Cards (Humidity, Wind, etc.)
    def info_card(label, value, icon):
        return ft.Container(
            content=ft.Column([
                ft.Icon(icon, color=ft.Colors.BLUE_200),
                ft.Text(label, size=12, color=ft.Colors.BLUE_100),
                ft.Text(value, size=16, weight="bold"),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.WHITE),
            padding=15,
            border_radius=20,
            expand=True
        )

    # 3. Search Input
    city_input = ft.TextField(
        label="Enter City",
        border_radius=15,
        border_color=ft.Colors.BLUE_400,
        suffix_icon=ft.Icons.SEARCH,
        on_submit=lambda e: update_weather(city_input.value)
    )

    def update_weather(city):
        # Your logic here: fetch data from API
        # temp_text.value = f"{new_temp}°"
        # city_text.value = city
        page.update()

    # --- Layout Construction ---
    page.add(
        ft.Column([
            city_input,
            ft.VerticalDivider( color=ft.Colors.TRANSPARENT),  # height=20,
            # Hero Section
            ft.Column([
                city_text,
                temp_text,
                condition_text,
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0),
            
            ft.Divider(height=40, color=ft.Colors.TRANSPARENT),
            
            # Details Grid
            ft.Row([
                info_card("Humidity", "65%", ft.Icons.WATER_DROP),
                info_card("Wind", "12 km/h", ft.Icons.AIR),
            ], spacing=20),
            
            ft.Row([
                info_card("Visibility", "10 km", ft.Icons.REMOVE_RED_EYE),
                info_card("Pressure", "1012 hPa", ft.Icons.COMPRESS),
            ], spacing=20),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    )

ft.run(main=main)