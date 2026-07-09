from flask import Blueprint, render_template
from models import Cliente

cliente_bp = Blueprint("cliente", __name__)

@cliente_bp.route("/clientes")
def listar_clientes():
    clientes = Cliente.query.all()
    return render_template(
        "clientes.html",
        clientes=clientes
    )