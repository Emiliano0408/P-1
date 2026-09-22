ARG PYTHON_VERSION=3.12
FROM python:${PYTHON_VERSION}-slim

# Creamos el entorno virtual aislado fuera de /app
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

WORKDIR /app

# Instalamos dependencias primero para optimizar la caché de Docker
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
 && pip install --no-cache-dir -r requirements.txt

# Variables de entorno para que Flet sirva como web
ENV FLET_FORCE_WEB_SERVER=true
ENV FLET_SERVER_PORT=8550

CMD ["python", "src/app.py"]