from flask import Blueprint, render_template
from models import Fornecedor

fornecedor_bp = Blueprint("fornecedor", __name__)

@fornecedor_bp.route("/fornecedores")
def listar_fornecedores():
    fornecedores = Fornecedor.query.all()
    return render_template(
        "fornecedores.html",
        fornecedores=fornecedores
    )