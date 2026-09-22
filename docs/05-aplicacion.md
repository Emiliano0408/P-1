# Ejercicio 5. Aplicación con interfaz gráfica

## Arquitectura de la Aplicación
Para cumplir con el requerimiento de separar el núcleo de la interfaz y permitir la automatización de pruebas, el proyecto se dividió en dos módulos principales:
1. **`src/lenguajes.py`:** Módulo que contiene exclusivamente funciones puras sin dependencias de Flet (cálculo de prefijos, sufijos, subcadenas, cerradura de Kleene y cerradura positiva)[cite: 1].
2. **`src/app.py`:** Módulo encargado de la interfaz gráfica de usuario desarrollada con el framework **Flet**, el cual permite servir la aplicación de forma web en un contenedor Docker sin requerir un servidor gráfico nativo[cite: 1].

## Análisis de las Operaciones
* **Prefijos y Sufijos:** Una cadena de longitud $n$ tiene exactamente $n + 1$ prefijos y $n + 1$ sufijos (contando la cadena vacía $\lambda$). Respecto a las subcadenas, una cadena de longitud $n$ puede tener como máximo $\frac{n(n+1)}{2} + 1$ subcadenas distintas (incluyendo $\lambda$). La convención adoptada en este programa incluye explícitamente a la cadena vacía $\lambda$ tanto en prefijos como en sufijos, ya que matemáticamente el conjunto de prefijos de cualquier cadena siempre comienza con el elemento neutro de la concatenación.
* **Cerradura de Kleene ($\Sigma^*) y Positiva ($\Sigma^+$):** El crecimiento del número de cadenas obedece a una progresión exponencial basada en la potencia del alfabeto. Para prevenir problemas de desbordamiento de memoria y sobrecarga en la interfaz, el programa incorpora una validación estricta que rechaza cualquier combinación que intente generar más de **200,000 cadenas**, mostrando un mensaje de advertencia claro al usuario tal como lo solicita la práctica[cite: 1].

## Pruebas Automatizadas y Ejecución en Contenedores
La suite de pruebas unitarias implementada con `pytest` cubre la cadena vacía, alfabetos de un solo símbolo, prefijos/sufijos de longitud 1 y la diferencia fundamental entre $\Sigma^*$ y $\Sigma^+$ para la longitud cero[cite: 1]. 

Esta suite fue ejecutada exitosamente en los tres entornos Docker requeridos:
* `docker compose run --rm py311 pytest -q`[cite: 1]
* `docker compose run --rm py312 pytest -q`[cite: 1]
* `docker compose run --rm py313 pytest -q`[cite: 1]

Todas las pruebas aprobaron de forma idéntica en las versiones 3.11, 3.12 y 3.13 de Python, sin presentar discrepancias de comportamiento. La interfaz gráfica se verificó exitosamente levantando el servicio `py312` mediante `docker compose up py312` y accediendo desde el navegador a `http://localhost:8550`[cite: 1]. Las evidencias visuales se encuentran en `evidencias/app/`.