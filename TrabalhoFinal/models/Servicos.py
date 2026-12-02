from sqlalchemy import  Column, Integer, String, Float
from models.Conexao import Base

from sqlalchemy.orm import  relationship
from sqlalchemy import ForeignKey

class Servicos(Base):
    __tablename__ = "servicos"
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(50))
    descricao = Column(String(50))
    valor = Column(Float(10, 2))

    def __init__(self, id=None, nome=None, descricao=None, valor=None):
        self.id = id
        self.nome = nome
        self.descricao = descricao
        self.valor = valor
        
    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "valor": self.valor
        }   
    