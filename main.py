from fastapi import FastAPI
from modelos.cliente import cliente,clienteCrear,ClienteEditar,ClienteEliminar

#listado de clientes en BD
lista_clientes:list[cliente] = []

app = FastAPI()


@app.get("/clientes")
async def Listar_clientes ():
    if len(lista_clientes) == 0:
        return{"clientes": "No hay clientes registrados"} 
    else:
        return{"clientes": lista_clientes} 

@app.get("/clientes/{id}")
async def listar_cliente (id:int):
        for cliente in lista_clientes:
            if cliente.id == id:
                return cliente
            
  
            

@app.post("/clientes" , response_model=cliente )
async def crear_cliente (datos_cliente:clienteCrear ):    
    cliente_val = cliente.model_validate(datos_cliente.model_dump())
    cliente_val.id = len(lista_clientes) + 1
    lista_clientes.append(cliente_val)
    return cliente_val


@app.put("/clientes/{id}")
def editar_cliente (id: int,datos_cliente: ClienteEditar):
    for i, obj_cliente in enumerate(lista_clientes):
        if obj_cliente.id == id:
            cliente_val = cliente.model_validate(datos_cliente.model_dump())
            cliente_val.id = id
            lista_clientes[i] = cliente_val

            return {"mensaje": "Se actualizo el clienten satisfactoriamente.", "cliente": cliente_val}


@app.delete("/clientes/{id}")
def eliminar_cliente (id:int, datos_cliente: ClienteEliminar):
    for i, obj_cliente in enumerate(lista_clientes):
        if obj_cliente.id == id:
            lista_clientes.pop(i)
            return {"mensaje": "Se elimino el cliente satisfactoriamente. ", "cliente": obj_cliente}
