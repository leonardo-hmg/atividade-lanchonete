from flask import Flask

from models import db
from controllers.home_controller import home_bp
from controllers.cliente_controller import cliente_bp
from controllers.fornecedor_controller import fornecedor_bp


def create_app():

    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///lanchonete.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    app.register_blueprint(home_bp)
    app.register_blueprint(cliente_bp)
    app.register_blueprint(fornecedor_bp)

    with app.app_context():
        db.create_all()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)