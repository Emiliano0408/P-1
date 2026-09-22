# Práctica 1: Operaciones Básicas sobre Lenguajes

**Unidad de Aprendizaje:** Teoría de la Computación
**Nombre:** Acosta Rojano Gustavo Emiliano
**Boleta:** 2025630654
**Grupo:** 4CM4
**Carrera:** Ingeniería en Sistemas Computacionales (ESCOM - IPN)
**Fecha de entrega:** 22 de septiembre de 2026

## Índice de la práctica
1. [Entorno de trabajo](docs/01-entorno.md)
2. [Investigación: Teoría de la Computación](docs/02-investigacion.md)
3. [Estado del arte](docs/03-estado-del-arte.md)
4. [Diseño en JFLAP](docs/04-jflap.md)
5. [Aplicación y Pruebas](docs/05-aplicacion.md)

## Instrucciones de ejecución
Para levantar el entorno con la interfaz gráfica en Python 3.12, ingresa a la carpeta `entorno/` y ejecuta:
`docker compose up py312`
Luego abre tu navegador en `http://localhost:8550`.

Para correr las pruebas automatizadas en los 3 contenedores:
`docker compose run --rm py311 pytest -q`
`docker compose run --rm py312 pytest -q`
`docker compose run --rm py313 pytest -q`