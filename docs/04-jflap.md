# Ejercicio 4. Autómatas finitos en JFLAP

Para este ejercicio se empleó la herramienta JFLAP para diseñar, simular e implementar los autómatas finitos correspondientes a las listas de problemas asignadas (Listas 2 y 3).

## Proceso de Diseño y Justificación
Cada autómata se estructuró analizando la información del prefijo leído en cada estado:
1. **Identificación del patrón:** Se determinaron las condiciones de aceptación y los estados transitorios necesarios para recordar la historia de los símbolos consumidos.
2. **Minimización de estados:** Se ajustaron los estados para evitar redundancias, garantizando un comportamiento determinista (AFD) o no determinista (AFN) según correspondiera al enunciado.
3. **Exportación:** Una vez validadas las cadenas de prueba dentro de la interfaz gráfica de JFLAP, los archivos se exportaron con la extensión **`.jff`** y se guardaron en la carpeta `automatas/` del repositorio, tal como lo exige la práctica.

## Casos de Prueba y Validación
Para verificar el correcto funcionamiento de los autómatas implementados, se realizaron pruebas exhaustivas utilizando la opción de simulación paso a paso (*Stepping*) de JFLAP:
* **Cadenas válidas (Aceptadas):** Se probaron al menos tres cadenas que cumplen estrictamente con la condición del lenguaje, comprobando que el autómata finalice en un estado de aceptación $F$.
* **Cadenas inválidas (Rechazadas):** Se probaron tres cadenas que violan la regla del lenguaje, verificando que el autómata termine en un estado de rechazo o no finalice en aceptación.
* **Casos frontera:** Se evaluó el comportamiento ante la cadena vacía ($\lambda$), la cadena más corta posible que es aceptada, y cadenas situadas justo por debajo del umbral indicado en los enunciados.

Las capturas de pantalla de la simulación paso a paso y de la ejecución de JFLAP se encuentran resguardadas en la ruta `evidencias/jflap/`.