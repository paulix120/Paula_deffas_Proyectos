from fastapi import FastAPI, HTTPException
from modelos import facturas
from modelos.clientes import Cliente, ClienteCrear, ClienteEditar
from modelos.facturas import Factura, FacturaCrear, FacturaEditar
from modelos.transacciones import Transaccion, TransaccionCrear, TransaccionEditar  


app = FastAPI()

lista_clientes:list[Cliente] = []
lista_facturas:list[facturas] = []
lista_transacciones:list[Transaccion] = []
  
 

@app.get("/clientes",response_model=list[Cliente])
async def listar_clientes():
    return lista_clientes      


@app.get("/clientes/{cliente_id}",response_model=Cliente)
async def listar_cliente(cliente_id: int):
    return {"error": "Cliente no encontrado"}


@app.post("/clientes",response_model=Cliente)
async def crear_cliente(datos_cliente: ClienteCrear): 
    cliente_val = Cliente.model_validate(datos_cliente.model_dump())

    #generar un id para el cliente
    id_cliente = len(lista_clientes) + 1
    cliente_val.id = id_cliente
    lista_clientes.append(cliente_val)
    return cliente_val

@app.patch("/clientes/{cliente_id}", response_model=Cliente)
async def editar_cliente(cliente_id: int, datos_cliente: ClienteEditar):
    for i, obj_cliente in enumerate(lista_clientes):
        if obj_cliente.id == cliente_id:
            cliente_val = Cliente.model_validate(datos_cliente.model_dump())
            cliente_val.id = cliente_id
            lista_clientes[i] = cliente_val
            return cliente_val
    raise HTTPException(
        status_code=400,
        detail=f"Cliente con id {cliente_id}, no existe."
    )

@app.delete("/clientes/{cliente_id}", response_model=Cliente)
async def eliminar_cliente(cliente_id: int):    
    for i, obj_cliente in enumerate(lista_clientes):
        if obj_cliente.id == cliente_id:
            cliente_eliminado = lista_clientes.pop(i)
            return cliente_eliminado
        raise HTTPException(
            status_code=400,    
            detail=f"Cliente con id {cliente_id}, no existe."
        )   


    
#endpoint para facturas

@app.get("/facturas",response_model=list[facturas.Factura])
async def listar_facturas():              
    return lista_facturas
    
@app.get("/facturas/{factura_id}",response_model=facturas.Factura)
async def listar_factura(factura_id: int):
    for i, obj_factura in enumerate(lista_facturas):
        if obj_factura.id == factura_id:
            return obj_factura
            pass

@app.post("/facturas/{id_cliente}",response_model=facturas.Factura)
async def crear_factura(id_cliente: int, datos_factura: facturas.FacturaEditar):
    pass

@app.patch("/facturas/{factura_id}", response_model=facturas.Factura)
async def editar_factura(factura_id: int, datos_factura: facturas.FacturaEditar):
    pass

@app.delete("/facturas/{id_factura}", response_model=facturas.Factura)
async def eliminar_factura(id_factura: int):
    pass

#endpoint para transacciones
@app.get("/transacciones", response_model=list[Transaccion])
async def listar_transacciones():
    pass

@app.get("/transacciones/{id_transaccion}", response_model=Transaccion)
async def listar_transaccion(id_transaccion: int):
    pass

@app.post("/transacciones/{id_factura}", response_model=Transaccion)
async def crear_transaccion(id_factura: int, datos_transaccion: TransaccionCrear):
    pass

@app.patch("/transacciones/{id_transaccion}", response_model=Transaccion)
async def editar_transaccion(id_transaccion: int, datos_transaccion: TransaccionEditar):
    pass

@app.delete("/transacciones/{id_transaccion}", response_model=Transaccion)
async def eliminar_transaccion(id_transaccion: int):
    pass    
