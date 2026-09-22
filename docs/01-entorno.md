# Ejercicio 1. Entorno de trabajo

Durante la configuración del entorno para esta práctica, investigué y apliqué los siguientes conceptos:

**1. Sistema de control de versiones y el problema que resuelve**
Un sistema de control de versiones es una herramienta que registra y gestiona los cambios en el código a lo largo del tiempo. En un trabajo de equipo resuelve el caos de sobreescribir archivos por accidente; nos permite trabajar en paralelo y saber quién hizo qué cambio y cuándo, y revertirlos si algo se rompe.

**2. Diferencia entre Git y GitHub**
Git es el software que corre localmente en mi terminal para gestionar el control de versiones. GitHub, por otro lado, es una plataforma en la nube que sirve para alojar esos repositorios de Git en internet, facilitando la colaboración visual y el respaldo.

**3. Definiciones clave**
* **Repositorio:** Es la carpeta maestra que contiene todos los archivos del proyecto y su historial oculto. *Ejemplo:* La carpeta `practica1-tc` de esta entrega.
* **Commit:** Es una "captura" permanente de los cambios que hice en un momento dado.
* **Branch (Rama):** Es una línea de tiempo alterna. *Ejemplo:* Creé la rama `feature/interfaz` para no romper el núcleo mientras programaba Flet.
* **Merge:** Es el acto de unir los cambios de una rama a otra.
* **Conflicto de fusión:** Pasa cuando dos personas modifican la misma línea exacta de código y Git pide que un humano decida qué versión conservar.
* **Pull Request:** Es una petición en GitHub para que mi equipo revise mis cambios antes de hacerles *merge* a la rama principal.
* **.gitignore:** Un archivo donde enlisto lo que Git debe ignorar, como la carpeta `venv/`.
* **README:** La portada del proyecto en formato Markdown.

**4. Contenedor vs Máquina Virtual**
Un contenedor empaqueta el código y sus dependencias compartiendo el *kernel* de mi sistema operativo base. Por eso arranca en segundos, pesa apenas unos megas y está muy aislado. Una máquina virtual trae un sistema operativo completo huésped, pesa gigabytes y es mucho más lenta.

**5. Conceptos de Docker**
* **Imagen:** Es la plantilla estática e inmutable (como un "plano").
* **Contenedor:** Es la instancia "viva" y en ejecución creada a partir de esa imagen.
* **Volumen:** Es un puente entre la carpeta de mi compu y la del contenedor, para que mis cambios se reflejen en tiempo real sin tener que reconstruir la imagen.
* **Puerto publicado:** Es mapear un puerto interno del contenedor (como el 8550 de Flet) a un puerto de mi computadora, para poder acceder desde el navegador.

**6. Entorno virtual de Python**
Es una carpeta aislada donde se instalan librerías para evitar choques entre proyectos. No altera la versión original del intérprete porque en realidad hace un enlace (o copia) al intérprete global que usé al crearlo (por eso el profe pide tres contenedores distintos, no tres entornos virtuales en uno solo).

**7. Imagen python:3.12-slim vs python:latest**
Fijamos `3.12-slim` para evitar que en el futuro `latest` apunte a una versión como la 3.15 que podría dejar obsoleto nuestro código, garantizando que el entorno sea 100% reproducible siempre.