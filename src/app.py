import flet as ft
from lenguajes import prefijos, sufijos, subcadenas, cerradura_kleene, cerradura_positiva

def main(page: ft.Page):
    page.title = "Operaciones sobre Lenguajes y Autómatas - TC"
    page.scroll = "adaptive"
    page.padding = 20

    # Elementos de entrada
    entrada = ft.TextField(
        label="Ingresa una cadena o alfabeto (separado por comas)",
        border_color=ft.colors.BLUE_400,
        focused_border_color=ft.colors.BLUE_700
    )
    n_max = ft.TextField(
        label="N (Longitud máxima para Kleene / Positiva)",
        value="3",
        width=300
    )
    salida = ft.Text(
        selectable=True,
        size=14,
        weight=ft.FontWeight.W_500
    )

    def mostrar_resultado(titulo, resultado):
        if isinstance(resultado, list):
            salida.value = f"--- {titulo} ({len(resultado)} elementos) ---\n" + ", ".join(str(x) for x in resultado)
        else:
            salida.value = str(resultado)
        page.update()

    def btn_prefijos(e):
        if not entrada.value:
            salida.value = "Por favor ingresa una cadena válida."
            page.update()
            return
        res = prefijos(entrada.value)
        mostrar_resultado("Prefijos", res)

    def btn_sufijos(e):
        if not entrada.value:
            salida.value = "Por favor ingresa una cadena válida."
            page.update()
            return
        res = sufijos(entrada.value)
        mostrar_resultado("Sufijos", res)

    def btn_subcadenas(e):
        if not entrada.value:
            salida.value = "Por favor ingresa una cadena válida."
            page.update()
            return
        res = subcadenas(entrada.value)
        mostrar_resultado("Subcadenas", res)

    def btn_kleene(e):
        try:
            alf = [x.strip() for x in entrada.value.split(",") if x.strip()]
            max_val = int(n_max.value)
            res = cerradura_kleene(alf, max_val)
            mostrar_resultado("Cerradura de Kleene (Σ*)", res)
        except ValueError as err:
            salida.value = f"Error: {err}"
            page.update()

    def btn_positiva(e):
        try:
            alf = [x.strip() for x in entrada.value.split(",") if x.strip()]
            max_val = int(n_max.value)
            res = cerradura_positiva(alf, max_val)
            mostrar_resultado("Cerradura Positiva (Σ+)", res)
        except ValueError as err:
            salida.value = f"Error: {err}"
            page.update()

    # Botones de operación
    botones = ft.Row([
        ft.ElevatedButton("Prefijos", on_click=btn_prefijos, color=ft.colors.WHITE, bgcolor=ft.colors.BLUE_600),
        ft.ElevatedButton("Sufijos", on_click=btn_sufijos, color=ft.colors.WHITE, bgcolor=ft.colors.BLUE_600),
        ft.ElevatedButton("Subcadenas", on_click=btn_subcadenas, color=ft.colors.WHITE, bgcolor=ft.colors.BLUE_600),
        ft.ElevatedButton("C. Kleene", on_click=btn_kleene, color=ft.colors.WHITE, bgcolor=ft.colors.GREEN_600),
        ft.ElevatedButton("C. Positiva", on_click=btn_positiva, color=ft.colors.WHITE, bgcolor=ft.colors.GREEN_600),
    ], wrap=True, spacing=10)

    # Estructura principal de la página
    page.add(
        ft.Text("Práctica 1: Operaciones Básicas sobre Lenguajes", size=22, weight=ft.FontWeight.BOLD),
        ft.Text("Alumno: Acosta Rojano Gustavo Emiliano (Boleta: 2025630654)", size=14, italic=True),
        ft.Divider(),
        entrada,
        n_max,
        ft.Container(height=10),
        botones,
        ft.Divider(),
        ft.Container(
            content=salida,
            padding=15,
            bgcolor=ft.colors.GREY_100,
            border_radius=8,
            expand=True
        )
    )

if __name__ == "__main__":
    ft.run(main)