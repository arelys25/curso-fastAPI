# importar libreria 
from fastapi import FastAPI

# crear instancia (con eso ya se crea la aplicacion)
app = FastAPI()

#ruta que irá al root de la aplicacion
@app.get('/')
# funcion que ejecutará el codigo al acceder a la ruta
def home():
    return "Hello World, this is my home"

# ejecutar aplicacion:
# uvicorn main:app --reload

# cambiar el puerto del servidor local 
# uvicorn main:app --port 5000 --reload

# para hacer un host para que otros dispositivos vean mi proyecto
# uvicorn main:app --host 0.0.0.0 --port 5000 --reload (con la ip del dispositivo actual y devolviendole el puerto)