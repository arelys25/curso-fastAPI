# importar libreria 
from fastapi import FastAPI, Body, Path, Query
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, RedirectResponse, FileResponse
from typing import Optional as opt
from src.routers.movie_router import movie_router


# crear instancia (con eso ya se crea la aplicacion)
app = FastAPI()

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
