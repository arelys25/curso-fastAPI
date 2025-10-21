# importar libreria 
from fastapi import FastAPI, Request, Response
from fastapi.responses import  JSONResponse, PlainTextResponse
from src.routers.movie_router import movie_router
from src.utils.http_error_handler import HTTPErrorHandler
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os


# _____ CONFIGURACION DE TEMPLATES Y ARCHIVOS ESTATICOS 
# crear instancia (con eso ya se crea la aplicacion)
app = FastAPI()

# Definir donde estan ubicados los archivos estaticos y los de template
# unir 2 directorios 
# parametro 1 (directorio actual), parámetro 2
static_path = os.path.join(os.path.dirname(__file__), 'static/')
templates_path = os.path.join(os.path.dirname(__file__), 'templates/')

# configuracion para guardar archivos 
# direccion de la carpeta | variable del directorio | nombre
app.mount('/static', StaticFiles(directory=static_path), 'static')

templates = Jinja2Templates(directory=templates_path)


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
def home(request: Request):
    # PLainTextResponse nos devuelve el texto sin ningun tipo de formato
    #return PlainTextResponse(content='Home', status_code=200)

     # 2. SE PASA el objeto request en el diccionario de contexto.
    return templates.TemplateResponse('index.html', {'request': request, 'message': 'Welcome'})

# importar las rutas de las peliculas para que no salgan en el /docs
# prefix es el prefijo que dice que cada una de las rutas que inicien con "/movies" se quitaran
app.include_router(prefix='/movies' ,router=movie_router)
