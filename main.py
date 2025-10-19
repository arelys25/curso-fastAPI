# importar libreria 
from fastapi import FastAPI

from fastapi.responses import HTMLResponse

# crear instancia (con eso ya se crea la aplicacion)
app = FastAPI()

movies = [
    {
        'id': 1,
        'tittle': 'Avatar',
        'overview': 'En un exhuberante planeta llamado Pandora viven los Navi, seres que...',
        'year': '2009',
        'rating': 7.8,
        'category': 'Accion'
    },
    {
        'id': 2,
        'tittle': 'Hombre Araña',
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

@app.get('/movies', tags=['Home'])
# funcion que ejecutará el codigo al acceder a la ruta
def get_movies():
    #return HTMLResponse('<h1>Hola, este es el home</h1>')
    return movies

# PARAMETRO DE RUTA
# Valores que pasamos en la URL para identificarlo y acceder a él, para ello se usa '/{}'

@app.get('/movies/{id}', tags=['Home'])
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
@app.get('/movies/', tags=['Home'])
# funcion que ejecutará el codigo al acceder a la ruta
def get_movie_by_category(category: str, year:int):
    for movie in movies:
        if movie['category'] == category:
            return movie
        
    return []

