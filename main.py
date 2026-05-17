from fastapi import FastAPI, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# koneksi database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# GET semua fakultas
@app.get("/fakultas/")
def get_fakultas():
    db = SessionLocal()
    data = db.query(models.Fakultas).all()
    db.close()
    return data


# POST tambah fakultas
@app.post("/fakultas/")
def create_fakultas(fakultas: schemas.FakultasCreate):
    db = SessionLocal()

    new_fakultas = models.Fakultas(
        nama_fakultas=fakultas.nama_fakultas
    )

    db.add(new_fakultas)
    db.commit()
    db.refresh(new_fakultas)

    db.close()

    return new_fakultas


# GET fakultas by id
@app.get("/fakultas/{id}")
def get_fakultas_by_id(id: int):
    db = SessionLocal()

    fakultas = db.query(models.Fakultas).filter(
        models.Fakultas.id == id
    ).first()

    db.close()

    if not fakultas:
        raise HTTPException(
            status_code=404,
            detail="Fakultas tidak ditemukan"
        )

    return fakultas


# PUT update fakultas
@app.put("/fakultas/{id}")
def update_fakultas(id: int, data: schemas.FakultasCreate):
    db = SessionLocal()

    fakultas = db.query(models.Fakultas).filter(
        models.Fakultas.id == id
    ).first()

    if not fakultas:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Fakultas tidak ditemukan"
        )

    fakultas.nama_fakultas = data.nama_fakultas

    db.commit()
    db.refresh(fakultas)

    db.close()

    return fakultas


# DELETE fakultas
@app.delete("/fakultas/{id}")
def delete_fakultas(id: int):
    db = SessionLocal()

    fakultas = db.query(models.Fakultas).filter(
        models.Fakultas.id == id
    ).first()

    if not fakultas:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Fakultas tidak ditemukan"
        )

    db.delete(fakultas)
    db.commit()

    db.close()

    return {
        "message": "Data fakultas berhasil dihapus"
    }