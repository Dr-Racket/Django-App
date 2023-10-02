# Usa la imagen base de Python 3.8
FROM python:3.8

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia el archivo de requisitos a la imagen
COPY requirements.txt .

# Instala las dependencias desde el archivo de requisitos
Run pip install --upgrade pip
RUN pip install -r requirements.txt

# Copia todo el contenido de tu proyecto Django al contenedor
COPY . .

# Ejecuta el servidor de desarrollo de Django al iniciar el contenedor
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]