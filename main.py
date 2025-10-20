# importar libreria 
from fastapi import FastAPI, Body, Path, Query

from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, RedirectResponse, FileResponse

from pydantic import BaseModel, Field, field_validator

from typing import Optional as opt
from typing import List
import datetime


# crear instancia (con eso ya se crea la aplicacion)
app = FastAPI()

# creacion de una clase como si fuera una interfaz
class Movie(BaseModel):
    id: int
    title: str
    overview: str 
    year: int
    rating:float
    category: str

class MovieCreate(BaseModel):
    id: int
    # agregar validaciones 
    title: str
    overview: str = Field(min_length=15, max_length=50)
    year: int = Field(le=datetime.date.today().year, ge=1900) # menor o igual al año actual | mayor o igual a 1900
    rating:float = Field(ge=0, le=10)
    category: str = Field(min_length=5, max_length=20)

    # establecer valores por defecto
    model_config = {
        'json_schema_extra': {
            'example':{
                'id': 1,
                'title': 'my movie',
                'overview': 'Esta pelicula trata sobre...',
                'year':2023,
                'rating':5,
                'category': 'Drama'

            }
        }
    }

    # agregar más validaciones al campo de titulo (aqui se pueden personalizar errores)
    @field_validator('title')
    # como parametros esta la clase (siempre debe decir cls) y el valor 
    def validate_title(cls, value):
        if len(value) < 5: # si el titulo es menor a 5 caracteres
            raise ValueError('El titulo debe tener un minimo de 5 caracteres')
        elif len(value) > 15: # si el titulo es menor a 5 caracteres
            raise ValueError('El titulo debe tener un maximo de 15 caracteres')

        return value

# Validaciones 
# gt - greater than (mayor que)
# ge greader than or equal (mayor o igual a)
# lt less than (menor que)
# le less than or equal (menor o igual a)


# clase exclusiva sin id solo para funcion update
class MovieUpdate(BaseModel):
    # se importa la funcion optional para que un parametro sea opcional
    # se borra para que no sea opcion al llamar esta clase
    # id: opt[int] = None

    title: str
    overview: str 
    year: int
    rating:float
    category: str




movies: List[Movie] = []

#ruta que irá al root de la aplicacion
# tags es el nombre que le vamos a otorgar al endpoint
@app.get('/', tags=['Home'])
# funcion que ejecutará el codigo al acceder a la ruta
def home():
    # PLainTextResponse nos devuelve el texto sin ningun tipo de formato
    return PlainTextResponse(content='Home', status_code=200)

# ____ Parametros de codigo ______
# 200 - Todo bien
# 404 - NO se encontró
# 201 - CReación de 
# 303 - Redireccion 

# AGregar endpoints a un mismo tag 
# crear una nueva ruta que también pertenezca a come

# el status_code en esta parte indica que se espera como resultado un codigo 500
# el response_description hace que cambies la descripcion del codigo a recibir 
@app.get('/movies', tags=['Movies'], status_code= 200, response_description="Esto debe devolver una respuesta exitosa")
# funcion que ejecutará el codigo al acceder a la ruta
def get_movies() -> List[Movie]: # List es un metodo importado, para especificar qué tipo de dato ira en el array
    #return HTMLResponse('<h1>Hola, este es el home</h1>')
    content = [movie.model_dump() for movie in movies]

    # status_code sirve para modificar el codigo de error al enviar o recibir una peticion de un cliente
    return JSONResponse(content=content, status_code=200)
    

# PARAMETRO DE RUTA
# Valores que pasamos en la URL para identificarlo y acceder a él, para ello se usa '/{}'

@app.get('/movies/{id}', tags=['Movies'])
# funcion que ejecutará el codigo al acceder a la ruta

# path sirve para hacer validaciones con parametros de ruta
def get_movie(id: int = Path(gt=0)) -> Movie | dict: # indica que el valor a retornar es de tipo Movie o tipo diccionario, por si no regresa nada
    
    # buscar el id en el array 
    for movie in movies:
        if movie.id == id:
            content = movie.model_dump() # convertir pelicula a diccionario con modeldump
            return JSONResponse(content=content, status_code=200)
        
        
    return JSONResponse(content={}, status_code=404)

# PARAMETROS QUERY 
# ej. localhost:5000/movies/?id=123

# se le deja la barra al final de movies/ para indicar que tendra parametros query y que no seconfunda con laotra ruta
@app.get('/movies/', tags=['Movies'])
# funcion que ejecutará el codigo al acceder a la ruta
# agregar validaciones de query
def get_movie_by_category(category: str =  Query(min_length=5, max_length=20)) -> Movie | dict: # indica que el valor a retornar es de tipo Movie o tipo diccionario, por si no regresa nada
    for movie in movies:
        if movie.category == category:
            content = movie.model_dump() # convertir pelicula a diccionario con modeldump
            return JSONResponse(content=content , status_code=200)
        
    return JSONResponse(content={}, status_code=404)


# METODO POST

@app.post('/movies', tags=['Movies'])
def create_movie(movie: MovieCreate) -> List[Movie]:
    
    # agregar valores a la pelicula en forma de diccionario una vez mandando a llamar la clase MOvie
    movies.append(movie)

    # convertir la pelicula en diccionario con model dumb por cada pelicula en la lista de peliculas
    content = movie.model_dump() # convertir pelicula a diccionario con modeldump
    return JSONResponse(content=content , status_code=201)

    # que redireccione hacia un url creado | 303 es para que detecte que lo que esta haciendo es una redireccion 
    #return RedirectResponse('/movies', status_code=303)

# actualizar los valores de la pelicula basados en el id que se nos proporcione en el query
@app.put('/movies/{id}', tags=['Movies'])
def update_movie(id: int, movie: MovieUpdate) -> List[Movie]:
    # sustituir con los nuevos valores 
    for item in movies:
        if item.id == id:
            item.title = movie.title
            item.overview = movie.overview
            item.year = movie.year
            item.rating = movie.rating
            item.category = movie.category

    content = [movie.model_dump() for movie in movies]
    return JSONResponse(content=content , status_code=200)


    
# borrar una pelicula del array basado en el id 
@app.delete('/movies/{id}', tags=['Movies'])
def delete_movie(id:int) -> List[Movie]:
    for movie in movies:
        if movie.id == id:
            movies.remove(movie)

    content = [movie.model_dump() for movie in movies]
    return JSONResponse(content=content , status_code=200)

