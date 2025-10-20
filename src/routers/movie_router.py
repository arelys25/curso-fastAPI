from fastapi import FastAPI, Body, Path, Query, APIRouter
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, RedirectResponse, FileResponse
from typing import Optional as opt
from typing import List
from src.models.movie_model import Movie, MovieCreate, MovieUpdate

movie_router = APIRouter()

movies: List[Movie] = []

# ____ Parametros de codigo ______
# 200 - Todo bien
# 404 - NO se encontró
# 201 - CReación de 
# 303 - Redireccion 

# AGregar endpoints a un mismo tag 
# crear una nueva ruta que también pertenezca a come

# el status_code en esta parte indica que se espera como resultado un codigo 500
# el response_description hace que cambies la descripcion del codigo a recibir 

@movie_router.get('/', tags=['Movies'], status_code= 200, response_description="Esto debe devolver una respuesta exitosa")
# funcion que ejecutará el codigo al acceder a la ruta
def get_movies() -> List[Movie]: # List es un metodo importado, para especificar qué tipo de dato ira en el array
    #return HTMLResponse('<h1>Hola, este es el home</h1>')
    content = [movie.model_dump() for movie in movies]

    # status_code sirve para modificar el codigo de error al enviar o recibir una peticion de un cliente
    return JSONResponse(content=content, status_code=200)
    

# PARAMETRO DE RUTA
# Valores que pasamos en la URL para identificarlo y acceder a él, para ello se usa '/{}'

@movie_router.get('/{id}', tags=['Movies'])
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
@movie_router.get('/by-category', tags=['Movies'])
# funcion que ejecutará el codigo al acceder a la ruta
# agregar validaciones de query
def get_movie_by_category(category: str =  Query(min_length=5, max_length=20)) -> Movie | dict: # indica que el valor a retornar es de tipo Movie o tipo diccionario, por si no regresa nada
    for movie in movies:
        if movie.category == category:
            content = movie.model_dump() # convertir pelicula a diccionario con modeldump
            return JSONResponse(content=content , status_code=200)
        
    return JSONResponse(content={}, status_code=404)


# METODO POST

@movie_router.post('/', tags=['Movies'])
def create_movie(movie: MovieCreate) -> List[Movie]:
    
    # agregar valores a la pelicula en forma de diccionario una vez mandando a llamar la clase MOvie
    movies.append(movie)

    # convertir la pelicula en diccionario con model dumb por cada pelicula en la lista de peliculas
    content = movie.model_dump() # convertir pelicula a diccionario con modeldump
    return JSONResponse(content=content , status_code=201)

    # que redireccione hacia un url creado | 303 es para que detecte que lo que esta haciendo es una redireccion 
    #return RedirectResponse('/movies', status_code=303)

# actualizar los valores de la pelicula basados en el id que se nos proporcione en el query
@movie_router.put('/{id}', tags=['Movies'])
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
@movie_router.delete('/{id}', tags=['Movies'])
def delete_movie(id:int) -> List[Movie]:
    for movie in movies:
        if movie.id == id:
            movies.remove(movie)

    content = [movie.model_dump() for movie in movies]
    return JSONResponse(content=content , status_code=200)

