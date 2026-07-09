from .base import ModeloBase, db

class Cliente(ModeloBase):
    __tablename__ = "tabela_cliente"

    nome = db.Column(db.String(100), nullable=False)
    telefone = db.Column(db.String(20))
    pontos_fidelidade = db.Column(db.Integer, default=0)