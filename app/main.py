from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app import models
from app.schemas import IncidenciaOut, IncidenciaCreate
from app.auth import FAKE_USER, create_access_token, get_current_user

app = FastAPI(title="API Incidencias - FastAPI + MySQL + JWT")

@app.get("/incidencias", response_model=list[IncidenciaOut])
def listar_incidencias(db: Session = Depends(get_db)):
    return db.query(models.Incidencia).all()

@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    if form_data.username != FAKE_USER["username"] or form_data.password != FAKE_USER["password"]:
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")

    token = create_access_token(username=form_data.username)
    return {"access_token": token, "token_type": "bearer"}

@app.get("/perfil")
def perfil(usuario: str = Depends(get_current_user)):
    return {"mensaje": "Acceso concedido", "usuario": usuario}

@app.post("/incidencias", response_model=IncidenciaOut)
def crear_incidencia(
    incidencia: IncidenciaCreate,
    db: Session = Depends(get_db),
    usuario: str = Depends(get_current_user),
):
    nueva = models.Incidencia(**incidencia.model_dump())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva
