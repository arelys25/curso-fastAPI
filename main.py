# importar libreria 
from fastapi import FastAPI, Body

from fastapi.responses import HTMLResponse

# crear instancia (con eso ya se crea la aplicacion)
app = FastAPI()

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
def get_movies():
    #return HTMLResponse('<h1>Hola, este es el home</h1>')
    return movies

# PARAMETRO DE RUTA
# Valores que pasamos en la URL para identificarlo y acceder a él, para ello se usa '/{}'

@app.get('/movies/{id}', tags=['Movies'])
# funcion que ejecutará el codigo al acceder a la ruta
def get_movie(id: int):
    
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
def get_movie_by_category(category: str, year:int):
    for movie in movies:
        if movie['category'] == category:
            return movie
        
    return []

# METODO POST

@app.post('/movies', tags=['Movies'])
# para que los parametros no sean recibidos como un query, sino como un parametro dentro de la peticion usamos la funcion Body()
def create_movie(id: int = Body(), 
    title: str = Body(), 
    overview: str = Body(), 
    year: int = Body(), 
    rating:str = Body(), 
    category: str = Body()):
    
    # agregar valores a la pelicula 
    movies.append({
        'id':id,
        'title': title,
        'overview': overview,
        'year': year,
        'rating': rating,
        'category': category
    })

    return movies

# actualizar los valores de la pelicula basados en el id que se nos proporcione en el query
@app.put('/movies/{id}', tags=['Movies'])
def update_movie(
    id: int,
    title: str = Body(), 
    overview: str = Body(), 
    year: int = Body(), 
    rating:str = Body(), 
    category: str = Body()
):
    # sustituir con los nuevos valores 
    for movie in movies:
        if movie['id'] == id:
            movie['title'] = title
            movie['overview'] = overview
            movie['year'] = year
            movie['rating'] = rating
            movie['category'] = category

    return movies
    
# borrar una pelicula del array basado en el id 
@app.delete('/movies/{id}', tags=['Movies'])
def delete_movie(id:int):
    for movie in movies:
        if movie['id'] == id:
            movies.remove(movie)

    return movies