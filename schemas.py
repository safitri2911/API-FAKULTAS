from pydantic import BaseModel

class FakultasCreate(BaseModel):
    nama_fakultas: str

class FakultasResponse(FakultasCreate):
    id: int

    class Config:
        from_attributes = True