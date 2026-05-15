from pydantic import BaseModel

class clienteBase (BaseModel):
  
    nombre:str
    edad:int
    descripcion:str |None

class clienteCrear(clienteBase):

    pass 

class ClienteEditar(clienteBase):
    pass 

class ClienteEliminar(clienteBase):
    pass 

class cliente(clienteBase):
    id:int | None = None