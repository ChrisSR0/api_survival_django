# Survive the Outbreak API 🧟‍♂️

Esta es una API REST desarrollada con **Django** y **Django REST Framework** para simular un juego de supervivencia en medio de un brote. Los jugadores deben tomar decisiones estratégicas para mantener su vida y energía mientras gestionan recursos.

## 🛠️ Requisitos Técnicos
- Python 3.8+
- Django 6.0+
- Django REST Framework

## 🚀 Instrucciones de Ejecución Local

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/TU_USUARIO/survival_api.git
   cd survival_api
   ```

2. **Instalar dependencias (si aplica, en entorno virtual):**
   ```bash
   pip install django djangorestframework
   ```

3. **Ejecutar migraciones:**
   ```bash
   python manage.py migrate
   ```

4. **Cargar datos iniciales (acciones del juego):**
   Abre la consola interactiva de Django:
   ```bash
   python manage.py shell
   ```
   Y ejecuta lo siguiente:
   ```python
   from game.models import Accion
   Accion.objects.create(nombre="buscar_comida", impacto_base=15)
   Accion.objects.create(nombre="descansar", impacto_base=10)
   Accion.objects.create(nombre="explorar", impacto_base=-5)
   Accion.objects.create(nombre="construir_refugio", impacto_base=5)
   exit()
   ```

5. **Iniciar el servidor web:**
   ```bash
   python manage.py runserver
   ```
   La API estará disponible en `http://127.0.0.1:8000/`.

---

## 📡 Endpoints Implementados

### 1. Usuarios
- **Crear usuario**
  - `POST /api/usuario/crear/`
  - Body: `{"username": "tu_usuario", "password": "tu_password"}`
  - Descripción: Crea un usuario y simultáneamente le asigna un estado inicial en el juego.

- **Consultar estado actual**
  - `GET /api/usuario/<username>/`
  - Descripción: Retorna la vida, energía, recursos y días sobrevividos del jugador consultado. Hace uso de la relación One-To-One en la base de datos.

### 2. Juego
- **Ejecutar una acción**
  - `POST /api/juego/accion/`
  - Body: `{"username": "tu_usuario", "accion": "buscar_comida"}`
  - Descripción: Ejecuta una acción que altera el estado (vida, energía, recursos) del jugador e implementa un componente aleatorio en los resultados. Si la vida o energía llega a 0, el jugador pierde.

### 3. Ranking
- **Ver Ranking Global**
  - `GET /api/ranking/`
  - Descripción: Lista todos los estados de los jugadores ordenados de mayor a menor según los `dias_sobrevividos`.

---
*Desarrollado para la presentación académica.*
