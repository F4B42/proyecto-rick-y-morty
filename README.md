# DESCRIPCIÓN DEL PROYECTO

Este sistema es una aplicación web desarrollada con Django para la gestión integral de personajes del universo de Rick & Morty; desarrollado por Fabián García Sánchez. El proyecto permite la sincronización de datos mediante el consumo de una API externa, la administración de registros en una base de datos local y la manipulación de archivos multimedia.

# CARACTERÍSTICAS PRINCIPALES

+ Sincronización API: Funcionalidad para poblar la base de datos local consumiendo servicios externos.
+ Operaciones CRUD: Gestión completa (Creación, Lectura, Actualización y Eliminación) de personajes y ubicaciones.
+ Gestión de Multimedia: Soporte dual para imágenes mediante URLs externas o carga de archivos locales al servidor.
+ Sistema de Notificaciones: Implementación de Django Messages Framework para confirmar acciones del usuario.
+ Interfaz Adaptativa: Diseño modular con separación de hojas de estilo globales y específicas por módulo.

# REQUISITOS TÉCNICOS

+ Python 3.10 o superior
+ Django 5.0 o superior
+ Pillow (Librería para procesamiento de imágenes)
+ Requests (Librería para consumo de APIs)

# GUÍA DE INSTALACIÓN

1. Clonación del Repositorio: Descargue el código fuente en su máquina local.
	git clone https://github.com/F4B42/proyecto-rick-y-morty
2. Configuración del Entorno Virtual: Se recomienda el uso de un entorno virtual para aislar las dependencias (venv, pipenv).
Windows:
	python -m venv venv
	venv\Scripts\activate
Linux / macOS:
	python3 -m venv venv
	source venv/bin/activate
3. Instalación de Dependencias: Instale los paquetes necesarios listados anteriormente en REQUISITOS TÉCNICOS.
4. Migración de Base de Datos: Prepare el esquema de la base de datos ejecutando las migraciones:
	python manage.py makemigrations
	python manage.py migrate
5. Ejecución del Sistema: Para iniciar el servidor de desarrollo, cambie de directorio a 'proyectorickymorty' y ejecute el siguiente commando.
	python manage.py runserver
Una vez iniciado, el sistema será accesible a través de la dirección: http://127.0.0.1:8000/
6. Uso de de la interfaz:
   + Carga de personajes: Presione el botón 'CARGAR PERSONAJES' de la interfaz principal. Tardará un rato.
   + Detalles de personajes: Haga clic sobre la imagen del personaje del que quiere ver sus detalles, esto le llevará a la pantalla de detalles del respective personaje.
   + Eliminar personajes: Desde la pantalla principal, presione el botón 'Eliminar' de la tarjeta del personaje al que desee eliminar, un mensaje aparecerá pidiendo una confirmación antes de eliminar definitivamente al respective personaje. Desde la pantalla de detalles del personaje, haga clic en el botón 'Eliminar del Registro' para tener el mismo resultado.
   + Editar personajes: Desde la pantalla principal, presione el botón 'Editar' de la tarjeta del personaje al que desee editar, esto le llevará a la pantalla de edición de personaje, donde puede cambiar los datos como más prefiera, incluyendo su imagen subiendo un archive. Cuando esté feliz con los cambios haga clic en el botón 'Guardar Cambios Genéticos'. Desde la pantalla de detalles del personaje, haga clic en el botón 'Editar Sujeto' para tener el mismo resultado.
   + Crear personajes: Haga clic en el botón 'Agregar Personaje' de la esquina superior derecha, esto le llevará a la pantalla de creación desde la cual puede ingresar datos para este nuevo personaje junto a su imagen correspondiente. Cuando esté feliz con los cambios haga clic en el botón 'Guardar Cambios Genéticos'.
