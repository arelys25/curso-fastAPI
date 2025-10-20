# --- IMPORTACIONES NECESARIAS ---

# Importamos las clases principales de FastAPI y Starlette que vamos a utilizar.
from fastapi import FastAPI, Request, Response, status

# JSONResponse nos permite crear respuestas en formato JSON de manera sencilla.
from fastapi.responses import JSONResponse

# BaseHTTPMiddleware es la clase fundamental que debemos heredar para crear nuestro propio middleware.
from starlette.middleware.base import BaseHTTPMiddleware


# __________ CREACIÓN DE UN MIDDLEWARE PERSONALIZADO __________
# Un middleware es una función que se ejecuta ANTES de que la petición llegue a tu endpoint
# y DESPUÉS de que tu endpoint genere una respuesta.
# En este caso, lo usaremos para "envolver" la ejecución y capturar cualquier error que ocurra.

class HTTPErrorHandler(BaseHTTPMiddleware):
    """
    Este middleware captura cualquier excepción no controlada que ocurra durante
    el procesamiento de una petición y devuelve una respuesta de error en formato JSON
    en lugar de dejar que la aplicación se bloquee.
    """
    
    # El método constructor (__init__) se llama cuando se instancia la clase.
    # Aquí, simplemente inicializamos la clase padre (BaseHTTPMiddleware).
    def __init__(self, app: FastAPI):
        # `super().__init__(app)` llama al constructor de la clase `BaseHTTPMiddleware`,
        # pasándole la aplicación de FastAPI. Esto es necesario para que el middleware se
        # integre correctamente con el ciclo de vida de la aplicación.
        super().__init__(app)
    
    # El método `dispatch` es el corazón del middleware. Se ejecuta para CADA petición
    # que recibe la aplicación.
    async def dispatch(self, request: Request, call_next) -> Response | JSONResponse:
        """
        Procesa la petición. Intenta ejecutarla normalmente y si ocurre un error,
        lo captura y devuelve una respuesta JSON estandarizada.

        Args:
            request (Request): El objeto de la petición entrante.
            call_next: Una función que se debe llamar para pasar la petición al
                       siguiente paso (otro middleware o el endpoint final).

        Returns:
            Response | JSONResponse: La respuesta generada por el endpoint o una
                                    respuesta de error JSON si ocurre una excepción.
        """
        # El bloque try...except es la clave aquí.
        try:
            # `await call_next(request)` le dice a FastAPI: "Continúa con el flujo normal".
            # Esto ejecutará el siguiente middleware en la cadena o, si no hay más,
            # el código de tu endpoint (por ejemplo, `get_movies`, `create_movie`, etc.).
            # Si todo va bien, la respuesta generada por el endpoint se retorna aquí.
            response = await call_next(request)
            return response
        except Exception as e:
            # Si CUALQUIER error (Excepción) ocurre durante la ejecución de `call_next`,
            # el código salta a este bloque `except` en lugar de fallar.
            # La variable `e` contiene la información del error que ocurrió.
            
            # Preparamos el contenido de la respuesta de error.
            # En un caso real, podrías querer registrar este error en un archivo o servicio de logging.
            content = f'Ocurrió un error inesperado en el servidor: {e}'
            
            # Definimos el código de estado HTTP. 500 Internal Server Error es el estándar
            # para errores genéricos del servidor que no fueron previstos.
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR

            # En lugar de dejar que la app crashee, creamos y devolvemos una respuesta
            # controlada en formato JSON. Esto es mucho más profesional para una API.
            return JSONResponse(content={'detail': content}, status_code=status_code)
