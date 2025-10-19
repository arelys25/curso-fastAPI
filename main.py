# importar libreria 
from fastapi import FastAPI, Body

from fastapi.responses import HTMLResponse

from pydantic import BaseModel

from typing import Optional as opt
from typing import List


# crear instancia (con eso ya se crea la aplicacion)
app = FastAPI()

# creacion de una clase como si fuera una interfaz
class Movie(BaseModel):
    # se importa la funcion optional para que un parametro sea opcional
    id: int
    title: str
    overview: str 
    year: int
    rating:str
    category: str


# clase exclusiva sin id solo para funcion update
class MovieUpdate(BaseModel):
    # se importa la funcion optional para que un parametro sea opcional
    # se borra para que no sea opcion al llamar esta clase
    # id: opt[int] = None

    title: str
    overview: str 
    year: int
    rating:str
    category: str




movies = [
    {
        'id': 1,
        'title': 'Avatar',
        'overview': 'En un exhuberante planeta llamado Pandora viven los Navi, seres que...',
        'year': '2009',
        'rating': 7.8,
        'category': 'Accion'
    },
    {
        'id': 2,
        'title': 'Hombre Araña',
        'overview': 'En un exhuberante planeta llamado Pandora viven los Navi, seres que...',
        'year': '2015',
        'rating': 8.5,
        'category': 'Comedy'
    }
]

#ruta que irá al root de la aplicacion
# tags es el nombre que le vamos a otorgar al endpoint
@app.get('/', tags=['Home'])
# funcion que ejecutará el codigo al acceder a la ruta
def home():
    return "Hello World, this is my home"


# AGregar endpoints a un mismo tag 
# crear una nueva ruta que también pertenezca a come

@app.get('/movies', tags=['Movies'])
# funcion que ejecutará el codigo al acceder a la ruta
def get_movies() -> List[Movie]: # List es un metodo importado, para especificar qué tipo de dato ira en el array
    #return HTMLResponse('<h1>Hola, este es el home</h1>')
    return movies

# PARAMETRO DE RUTA
# Valores que pasamos en la URL para identificarlo y acceder a él, para ello se usa '/{}'

@app.get('/movies/{id}', tags=['Movies'])
# funcion que ejecutará el codigo al acceder a la ruta
def get_movie(id: int) -> Movie: # indica que el valor a retornar es de tipo Movie
    
    # buscar el id en el array 
    for movie in movies:
        if movie['id'] == id:
            return movie
        
    return []

# PARAMETROS QUERY 
# ej. localhost:5000/movies/?id=123

# se le deja la barra al final de movies/ para indicar que tendra parametros query y que no seconfunda con laotra ruta
@app.get('/movies/', tags=['Movies'])
# funcion que ejecutará el codigo al acceder a la ruta
def get_movie_by_category(category: str, year:int) -> Movie:
    for movie in movies:
        if movie['category'] == category:
            return movie
        
    return []

# METODO POST

@app.post('/movies', tags=['Movies'])
def create_movie(movie: Movie) -> List[Movie]:
    
    # agregar valores a la pelicula en forma de diccionario una vez mandando a llamar la clase MOvie
    movies.append(movie.model_dump())

    return movies

# actualizar los valores de la pelicula basados en el id que se nos proporcione en el query
@app.put('/movies/{id}', tags=['Movies'])
def update_movie(id: int, movie: MovieUpdate) -> List[Movie]:
    # sustituir con los nuevos valores 
    for item in movies:
        if item['id'] == id:
            item['title'] = movie.title
            item['overview'] = movie.overview
            item['year'] = movie.year
            item['rating'] = movie.rating
            item['category'] = movie.category

    return movies
    
# borrar una pelicula del array basado en el id 
@app.delete('/movies/{id}', tags=['Movies'])
def delete_movie(id:int) -> List[Movie]:
    for movie in movies:
        if movie['id'] == id:
            movies.remove(movie)

    return movies