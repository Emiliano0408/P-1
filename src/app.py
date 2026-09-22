import flet as ft
from lenguajes import prefijos, sufijos, subcadenas, cerradura_kleene, cerradura_positiva

def main(page: ft.Page):
    page.title = "Operaciones sobre Lenguajes y Autómatas"
    page.scroll = "adaptive"

    entrada = ft.TextField(label="Ingresa una cadena o alfabeto (separado por comas)")
    n_max = ft.TextField(label="N (Solo para Kleene/Positiva)", value="3")
    salida = ft.Text(selectable=True)

    def btn_prefijos(e):
        res = prefijos(entrada.value)
        salida.value = f"Prefijos ({len(res)}): " + ", ".join(res)
        page.update()

    def btn_sufijos(e):
        res = sufijos(entrada.value)
        salida.value = f"Sufijos ({len(res)}): " + ", ".join(res)
        page.update()

    def btn_subcadenas(e):
        res = subcadenas(entrada.value)
        salida.value = f"Subcadenas ({len(res)}): " + ", ".join(res)
        page.update()

    def btn_kleene(e):
        try:
            alf = [x.strip() for x in entrada.value.split(",") if x.strip()]
            res = cerradura_kleene(alf, int(n_max.value))
            salida.value = f"Kleene ({len(res)}): " + ", ".join(res)
        except ValueError as err:
            salida.value = str(err)
        page.update()

    def btn_positiva(e):
        try:
            alf = [x.strip() for x in entrada.value.split(",") if x.strip()]
            res = cerradura_positiva(alf, int(n_max.value))
            salida.value = f"Positiva ({len(res)}): " + ", ".join(res)
        except ValueError as err:
            salida.value = str(err)
        page.update()

    botones = ft.Row([
        ft.ElevatedButton("Prefijos", on_click=btn_prefijos),
        ft.ElevatedButton("Sufijos", on_click=btn_sufijos),
        ft.ElevatedButton("Subcadenas", on_click=btn_subcadenas),
        ft.ElevatedButton("C. Kleene", on_click=btn_kleene),
        ft.ElevatedButton("C. Positiva", on_click=btn_positiva),
    ], wrap=True)

    page.add(
        ft.Text("Operaciones de Teoría de la Computación", size=24, weight="bold"),
        entrada, n_max, botones, ft.Divider(), salida
    )

ft.run(main)