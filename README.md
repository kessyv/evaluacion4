## Seguridad

### Herramienta y prompt
- **Herramienta de IA:** Claude (Anthropic)
- **Prompt:** "Tengo una API REST en Django REST Framework con TokenAuthentication, un endpoint /login (AllowAny) y /logout. Usa MariaDB. ¿Qué recomendaciones de seguridad me das para mejorarla, sin romper los endpoints existentes?"

### Recomendaciones obtenidas

| # | Recomendación | Riesgo que mitiga |
|---|---|---|
| 1 | `SECRET_KEY` y credenciales de BD en variables de entorno (`python-dotenv`) | Filtración de secretos en GitHub o en el historial de commits. |
| 2 | Throttling en `/login` | Fuerza bruta y *credential stuffing* sobre el único endpoint público. |
| 3 | `DEBUG = False` y `ALLOWED_HOSTS` restringido en producción | Exposición de rutas, configuración y datos internos en pantallas de error. |
| 4 | HTTPS obligatorio | Intercepción del token en el header `Authorization`. |
| 5 | Tokens con expiración | Un token filtrado sería válido indefinidamente. |
| 6 | Mensajes de error genéricos en el login | Enumeración de usuarios válidos. |
| 7 | Usuario de BD con mínimos privilegios | Daño amplio si la aplicación es comprometida. |

### Recomendación implementada: variables de entorno (#1)

**Archivos modificados:** `evaluacion4/settings.py`, `.env`, `.env.example`, `.gitignore`, `requirements.txt`

**Motivo:** el repositorio se entrega por GitHub. Dejar `SECRET_KEY` y la contraseña de MariaDB escritas en `settings.py` las expondría en el historial de commits, y aunque se borren después, siguen visibles en commits anteriores. Es la medida con mayor impacto y la que menos riesgo tiene de romper `/login` y `/logout`.

**Cómo se implementó:**

1. Se instaló `python-dotenv` y se agregó a `requirements.txt`.
2. Se creó el archivo `.env` (no se sube a Git) con `SECRET_KEY`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` y `DB_PORT`.
3. En `settings.py` se leen esos valores con `load_dotenv()` y `os.getenv()`:
   ```python
   import os
   from dotenv import load_dotenv

   load_dotenv()
   SECRET_KEY = os.getenv('SECRET_KEY')

   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': os.getenv('DB_NAME'),
           'USER': os.getenv('DB_USER'),
           'PASSWORD': os.getenv('DB_PASSWORD'),
           'HOST': os.getenv('DB_HOST'),
           'PORT': os.getenv('DB_PORT'),
       }
   }
   ```
4. Se agregó `.env` a `.gitignore` y se incluyó un `.env.example` con las claves vacías para que quien clone el proyecto sepa qué configurar.

**Verificación:** tras el cambio se probaron `/login` (200, 400 y 401) y `/logout` (202 y 401) en Bruno/Postman y siguieron funcionando igual.

### Recomendación ya cubierta por el diseño (#6)
---El login responde siempre 401 con un mismo mensaje cuando las credenciales no son válidas, sin distinguir entre usuario inexistente y contraseña incorrecta.

### Pendientes (no implementadas)
Throttling del login, `DEBUG = False`, HTTPS, expiración de tokens y usuario de BD con mínimos privilegios quedan como mejoras para un despliegue en producción.