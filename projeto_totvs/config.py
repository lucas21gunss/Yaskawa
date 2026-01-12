# config.py
import os
import base64
from dotenv import load_dotenv

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()


class Config:
    """Configuração base da aplicação"""

    # ========== SEGURANÇA ==========
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "chave-padrao-dev-nao-usar-em-producao")

    # ========== MODO DE EXECUÇÃO ==========
    # DEBUG e TESTING podem ser sobrescritos pelas subclasses ou variáveis de ambiente
    DEBUG = os.getenv("FLASK_DEBUG", "True").lower() in ("true", "1", "yes")
    TESTING = os.getenv("FLASK_TESTING", "False").lower() in ("true", "1", "yes")

    # ========== SERVIDOR ==========
    FLASK_PORT = int(os.getenv("FLASK_PORT", "5000"))

    # ========== BANCO DE DADOS (SQL SERVER) ==========
    DB_SERVER = os.getenv("DB_SERVER", "172.22.8.25")
    DB_DATABASE = os.getenv("DB_DATABASE", "ZT8HTG_DEV")
    DB_USERNAME = os.getenv("DB_USERNAME", "sa")
    DB_PASSWORD_BASE64 = os.getenv("DB_PASSWORD_BASE64")

    @staticmethod
    def get_db_password():
        """Decodifica a senha do banco que está em Base64"""
        try:
            if not Config.DB_PASSWORD_BASE64:
                return ""
            decoded = base64.b64decode(Config.DB_PASSWORD_BASE64).decode("utf-8")
            return decoded
        except Exception as e:
            print(f"Erro ao decodificar senha do banco: {e}")
            return ""

    @staticmethod
    def get_connection_string():
        """Retorna a string de conexão do SQL Server"""
        return (
            f"DRIVER={{SQL Server}};"
            f"SERVER={Config.DB_SERVER};"
            f"DATABASE={Config.DB_DATABASE};"
            f"UID={Config.DB_USERNAME};"
            f"PWD={Config.get_db_password()}"
        )

    # ========== CONFIGURAÇÕES DE EMAIL ==========
    EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS", "senha.portal.mrb@motoman.com.br")
    EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
    SMTP_SERVER = os.getenv("SMTP_SERVER", "172.22.8.35")
    SMTP_PORT = int(os.getenv("SMTP_PORT", 25))

    # ========== INTEGRAÇÃO COM PROTHEUS ==========
    # URL base do REST do Protheus (sem a barra final)
    URL_REST_PROTHEUS = os.getenv("URL_REST_PROTHEUS", "http://172.22.8.25:4003/rest/")

    # Endpoint específico para ordem de separação
    ENDPOINT_ORDEM_SEPARACAO = "/mmacdw02/ordem_separacao_fabrica/"

    # Chave do coletor (se necessário)
    CHAVE_COLETOR = os.getenv("CHAVE_COLETOR")

    # ========== AUTENTICAÇÃO ==========
    # URL completa do endpoint de autenticação
    AUTH_ENDPOINT_URL = os.getenv("AUTH_ENDPOINT_URL", "http://172.22.8.25:8000/auth")

    @staticmethod
    def get_auth_endpoint():
        """Retorna a URL completa para o endpoint de autenticação"""
        return Config.AUTH_ENDPOINT_URL

    @staticmethod
    def get_url_ordem_separacao():
        """Retorna a URL completa para o endpoint de ordem de separação"""
        base = Config.URL_REST_PROTHEUS.rstrip("/")
        endpoint = Config.ENDPOINT_ORDEM_SEPARACAO
        return f"{base}{endpoint}"

    # ========== TIMEOUTS E LIMITES ==========
    REQUEST_TIMEOUT = 60  # segundos
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

    # ========== LOGGING ==========
    LOG_FILE = "sistema.log"
    LOG_LEVEL = "INFO"


# Todas as configurações agora são dinâmicas via variáveis de ambiente
# Não é mais necessário ter classes separadas para cada ambiente
config_by_name = {
    "development": Config,
    "production": Config,
    "testing": Config,
    "default": Config,
}
