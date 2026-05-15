
from pydantic import BaseModel
from datetime import date

class factura(BaseModel):
    id:int
    fecha:date
    total:float
    cliente_id:int