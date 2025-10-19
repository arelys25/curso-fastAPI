# importar libreria 
from fastapi import FastAPI

# crear instancia (con eso ya se crea la aplicacion)
app = FastAPI()

# al ponerle /docs a la url de la app, se genera la informacion de lo que estamos usando. Lo voy a modificar:

# modificar el titulo
#app.title = "Mi primera aplicacion con fastAPI"

# modificar la verion 
#app.version= "2.0.0"

#ruta que irá al root de la aplicacion
# tags es el nombre que le vamos a otorgar al endpoint
@app.get('/', tags=['Home'])
# funcion que ejecutará el codigo al acceder a la ruta
def home():
    return "Hello World, this is my home"

# ejecutar aplicacion:
# uvicorn main:app --reload

# cambiar el puerto del servidor local 
# uvicorn main:app --port 5000 --reload

# para hacer un host para que otros dispositivos vean mi proyecto
# uvicorn main:app --host 0.0.0.0 --port 5000 --reload (con la ip del dispositivo actual y devolviendole el puerto)

# AGregar endpoints a un mismo tag 
# crear una nueva ruta que también pertenezca a come
"""
@app.get('/home', tags=['Home'])
# funcion que ejecutará el codigo al acceder a la ruta
def home():
    return "Hello World, this is my home"
"""
