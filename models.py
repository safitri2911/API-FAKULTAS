from sqlalchemy import Column, Integer, String
from database import Base

class Fakultas(Base):
    __tablename__ = "fakultas"

    id = Column(Integer, primary_key=True, index=True)
    nama_fakultas = Column(String(100))