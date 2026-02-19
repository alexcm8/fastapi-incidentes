from pydantic import BaseModel, Field

class IncidenciaBase(BaseModel):
    titulo: str = Field(..., max_length=150)
    descripcion: str
    prioridad: str = Field(..., max_length=20)
    estado: str = Field(..., max_length=20)

class IncidenciaCreate(IncidenciaBase):
    pass

class IncidenciaOut(IncidenciaBase):
    id: int
    class Config:
        from_attributes = True
