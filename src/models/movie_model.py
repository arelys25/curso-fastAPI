# creacion de una clase como si fuera una interfaz
import datetime
from pydantic import BaseModel, Field, field_validator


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
