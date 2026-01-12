# app.py
# Arquivo principal da aplicação com configuração de LOGS

import logging
import os
from flask import Flask
from dotenv import load_dotenv
from views.routes import init_routes

# Garante que as variáveis de ambiente sejam carregadas no início
load_dotenv()


def configure_logging(app):
    """Configura o sistema de logs da aplicação"""
    log_format = "%(asctime)s - %(levelname)s - %(message)s"

    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        handlers=[
            logging.FileHandler("sistema.log", encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )

    # Opcional: silenciar logs do werkzeug se estiver muito poluído
    # logging.getLogger('werkzeug').setLevel(logging.WARNING)

    app.logger.info("=" * 60)
    app.logger.info("SISTEMA INICIADO - LOGS ATIVADOS")
    app.logger.info("=" * 60)


def create_app(config_name="development"):
    """Factory para criar a aplicação Flask"""
    app = Flask(__name__)

    # Carrega a configuração baseada no nome do ambiente
    from config import config_by_name

    app.config.from_object(config_by_name[config_name])

    configure_logging(app)
    init_routes(app)

    return app


if __name__ == "__main__":
    print("=" * 80)
    print("SISTEMA DE PROJETOS, CÉLULAS E PRODUTOS")
    print("=" * 80)

    # Lê o ambiente da variável FLASK_ENV (padrão: development)
    env = os.getenv("FLASK_ENV", "development")
    app = create_app(env)

    print(f"🚀 Iniciando servidor em modo: {env.upper()}")
    print(f"📍 Acesse: http://localhost:{app.config['FLASK_PORT']}")
    print("📝 Logs sendo gravados em: sistema.log")
    print("🔒 Variáveis de ambiente (.env) carregadas")
    print("=" * 80 + "\n")

    # Debug mode e porta são controlados pela configuração do ambiente
    app.run(host="0.0.0.0", port=app.config["FLASK_PORT"], debug=app.config["DEBUG"])
