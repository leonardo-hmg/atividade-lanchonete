from .base import ModeloBase, db

class Fornecedor(ModeloBase):
    __tablename__ = "tabela_fornecedor"

    nome_empresa = db.Column(db.String(100), nullable=False)
    cnpj = db.Column(db.String(20))
    produto_fornecido = db.Column(db.String(100))