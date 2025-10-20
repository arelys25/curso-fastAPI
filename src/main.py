# importar libreria 
from fastapi import FastAPI, Request, Response
from fastapi.responses import  JSONResponse, PlainTextResponse
from src.routers.movie_router import movie_router
from src.utils.http_error_handler import HTTPErrorHandler


# crear instancia (con eso ya se crea la aplicacion)
app = FastAPI()

# Agregar el middleware
#app.add_middleware(HTTPErrorHandler)

@app.middleware('http')
async def http_error_handler(request: Request, call_next)-> Response | JSONResponse:
    print('Middleware is running!')

    # al intentar acceder a una ruta, se ejecutara el middleware y se ira al router a get_movies
    return await call_next(request)

#ruta que irá al root de la aplicacion
# tags es el nombre que le vamos a otorgar al endpoint
@app.get('/', tags=['Home'])
# funcion que ejecutará el codigo al acceder a la ruta
def home():
    # PLainTextResponse nos devuelve el texto sin ningun tipo de formato
    return PlainTextResponse(content='Home', status_code=200)

# importar las rutas de las peliculas para que no salgan en el /docs
# prefix es el prefijo que dice que cada una de las rutas que inicien con "/movies" se quitaran
app.include_router(prefix='/movies' ,router=movie_router)
